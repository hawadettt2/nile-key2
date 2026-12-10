"""Real PostgreSQL integration tests for the adapter and memory provider.

Skipped unless NILE_PG_TEST_URL points to an isolated local test database.
Never uses NEON_DATABASE_URL and never connects to Neon/Vercel.
"""

import asyncio
import os
import uuid
from datetime import datetime

import pytest

from app.agent.memory.sqlite_provider import create_memory_provider
from app.core import db_adapter
from app.core.config import settings
from app.core.database import DatabaseSession, get_db_connection, insert_returning_id

PG_URL = os.environ.get("NILE_PG_TEST_URL")
pytestmark = pytest.mark.skipif(not PG_URL, reason="NILE_PG_TEST_URL not set")


@pytest.fixture()
def pg(monkeypatch):
    monkeypatch.setattr(settings, "DATABASE_URL", PG_URL)
    return PG_URL


def _now() -> str:
    return datetime.utcnow().isoformat()


def test_connection_and_row_compat(pg):
    conn = db_adapter.create_connection(pg)
    try:
        row = conn.execute("SELECT current_database(), current_user").fetchone()
        assert row[0]
        assert row[1]

        rid = insert_returning_id(
            conn, "INSERT INTO roles (name, permissions) VALUES (?, ?)", ("pg_row_role", "p")
        )
        fetched = conn.execute("SELECT id, name FROM roles WHERE id = ?", (rid,)).fetchone()
        assert fetched[0] == rid
        assert fetched["id"] == rid
        assert fetched[1] == "pg_row_role"
        assert fetched["name"] == "pg_row_role"
        conn.rollback()
    finally:
        conn.close()


def test_transaction_commit_and_rollback(pg):
    conn = db_adapter.create_connection(pg)
    try:
        conn.execute("INSERT INTO roles (name, permissions) VALUES (?, ?)", ("pg_tx_1", "p"))
        conn.rollback()
        assert conn.execute("SELECT COUNT(*) FROM roles WHERE name = ?", ("pg_tx_1",)).fetchone()[0] == 0

        conn.execute("INSERT INTO roles (name, permissions) VALUES (?, ?)", ("pg_tx_2", "p"))
        conn.commit()
        assert conn.execute("SELECT COUNT(*) FROM roles WHERE name = ?", ("pg_tx_2",)).fetchone()[0] == 1

        conn.execute("DELETE FROM roles WHERE name = ?", ("pg_tx_2",))
        conn.commit()
    finally:
        conn.close()


def test_insert_returning_and_database_session(pg):
    conn = db_adapter.create_connection(pg)
    try:
        rid = insert_returning_id(
            conn, "INSERT INTO roles (name, permissions) VALUES (?, ?)", ("pg_ret_1", "p")
        )
        assert isinstance(rid, int) and rid > 0

        session = DatabaseSession(conn)
        rid2 = session.insert("roles", {"name": "pg_ret_2", "permissions": "p"})
        assert rid2 > rid
        assert session.update("roles", rid2, {"permissions": "p2"}) is True
        row = session.fetch_one("SELECT permissions FROM roles WHERE id = ?", (rid2,))
        assert row["permissions"] == "p2"
        conn.rollback()
    finally:
        conn.close()


def test_memory_provider_real_postgres(pg):
    user_id = 900000 + int(uuid.uuid4().hex[:6], 16)
    session_id = "pg-sess-" + uuid.uuid4().hex
    now = _now()
    try:
        with get_db_connection() as conn:
            conn.execute(
                "INSERT INTO users (id, email, password_hash, full_name, role, is_active, created_at)"
                " VALUES (?, ?, ?, ?, ?, ?, ?)",
                (user_id, f"pg{user_id}@test.local", "hash", "PG Test", "owner", 1, now),
            )
            conn.execute(
                "INSERT INTO agent_sessions (id, user_id, status, started_at) VALUES (?, ?, ?, ?)",
                (session_id, user_id, "active", now),
            )
            conn.commit()

        provider = create_memory_provider()
        memory_id = asyncio.run(provider.store(user_id, session_id, "pref", {"a": 1}))
        assert memory_id

        rows = asyncio.run(provider.recall(user_id, session_id, "pref"))
        assert any(row["key"] == "pref" for row in rows)

        assert asyncio.run(provider.forget(user_id, session_id, "pref")) is True
    finally:
        with get_db_connection() as conn:
            try:
                conn.execute("DELETE FROM agent_memory WHERE user_id = ?", (user_id,))
                conn.execute("DELETE FROM agent_sessions WHERE user_id = ?", (user_id,))
                conn.execute("DELETE FROM users WHERE id = ?", (user_id,))
                conn.commit()
            except Exception:
                try:
                    conn.rollback()
                except Exception:
                    pass


def test_schema_shape(pg):
    conn = db_adapter.create_connection(pg)
    try:
        assert conn.execute("SELECT count(*) FROM pg_tables WHERE schemaname='public'").fetchone()[0] == 40
        assert (
            conn.execute(
                "SELECT count(*) FROM information_schema.columns WHERE table_schema='public'"
            ).fetchone()[0]
            == 481
        )
        assert (
            conn.execute(
                "SELECT count(*) FROM pg_constraint c JOIN pg_namespace n ON n.oid=c.connamespace "
                "WHERE c.contype='f' AND n.nspname='public'"
            ).fetchone()[0]
            == 19
        )
        assert conn.execute("SELECT count(*) FROM pg_indexes WHERE schemaname='public'").fetchone()[0] == 64
    finally:
        conn.close()


def test_shipping_label_persistence_and_retrieval_postgres(pg, tmp_path, monkeypatch):
    """إثبات أن دورة حفظ واسترجاع Shipping Label تعمل على PostgreSQL الحقيقي.

    يغطي معيار T-016 رقم 2: دورة كتابة وقراءة واسترجاع Shipping Labels
    مع الحفاظ على مرجعها في قاعدة البيانات.

    المساران الإنتاجيان المختبران:
    1. _insert_shipping_label(): يُنشأ سجلاً في جدول shipping_labels عندما يكون
       provider_shipment_id و label_url موجودين ( shipments.label_url غير فارغ).
    2. get_label(): عندما يكون provider_shipment_id موجوداً و label_url غير موجود،
       يستدعي مزود الشحن، يكتب بايتات PDF إلى STORAGE_DIR، ويحدّث shipments.label_url.

    الملاحظة: get_label لا تقرئ محتوى الملف من القرص؛ تُنشئ الملف أثناء استدعاء مزود
    الشحن وتُعيد LabelResponse يحوي label_url فقط.
    """
    from app.services.shipping import _insert_shipping_label, get_label

    # محتوى PDF معروف يُعاد من مزود الشحن الوهمي
    pdf_content = b"%PDF-1.4\n% fake shipping label from get_label production path"

    # معرفات فريدة لكل تشغيل لتقليل احتمالات التداخل عند الإعادة
    tracking_insert = f"TRK-PG-INS-{uuid.uuid4().hex[:8]}"
    provider_shipment_insert = f"PSID-PG-INS-{uuid.uuid4().hex[:8]}"
    tracking_write = f"TRK-PG-WRT-{uuid.uuid4().hex[:8]}"
    provider_shipment_write = f"PSID-PG-WRT-{uuid.uuid4().hex[:8]}"

    # توجيه STORAGE_DIR إلى tmp_path (لا كتابة داخل مجلد المشروع)
    storage_dir = tmp_path / "labels"
    storage_dir.mkdir()
    monkeypatch.setattr("app.services.shipping.STORAGE_DIR", str(storage_dir))

    # محاكاة مزود الشحن الخارجي فقط — تعيد بايتات PDF معروفة
    class MockProvider:
        def get_label(self, provider_shipment_id_arg):
            return pdf_content

    monkeypatch.setattr(
        "app.services.shipping.get_provider",
        lambda name: MockProvider(),
    )

    shipment_insert_id = None
    shipment_write_id = None
    conn = db_adapter.create_connection(pg)
    try:
        # ===== الشحنة 1: اختبار _insert_shipping_label (label_url موجود) =====
        rid1 = insert_returning_id(
            conn,
            """INSERT INTO shipments (tracking_number, carrier, status, tracking_status,
               service_provider, provider_shipment_id, label_url, created_at,
               origin, destination, weight, weight_unit, value, currency, items_count,
               description, created_by)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (
                tracking_insert,
                "TestCarrier",
                "booked",
                "booked",
                "TestProvider",
                provider_shipment_insert,
                "/storage/labels/manual-label.pdf",
                datetime.utcnow().isoformat(),
                "EG",
                "US",
                1.0,
                "kg",
                100.0,
                "USD",
                1,
                "Insert label test shipment",
                1,
            ),
        )
        assert isinstance(rid1, int) and rid1 > 0
        shipment_insert_id = rid1

        # استدعاء دالة الإنتاج الحقيقية _insert_shipping_label
        _insert_shipping_label(
            rid1, "TestProvider", provider_shipment_insert, "/storage/labels/manual-label.pdf"
        )

        # التحقق من وجود سجل الملصق وربطه بالشحنة في جدول shipping_labels
        row = conn.execute(
            "SELECT * FROM shipping_labels WHERE shipment_id = ?", (rid1,)
        ).fetchone()
        assert row is not None
        assert row["shipment_id"] == rid1
        assert row["provider"] == "TestProvider"
        assert row["provider_shipment_id"] == provider_shipment_insert
        assert row["label_url"] == "/storage/labels/manual-label.pdf"

        # ===== الشحنة 2: اختبار مسار كتابة get_label (label_url غير موجود) =====
        rid2 = insert_returning_id(
            conn,
            """INSERT INTO shipments (tracking_number, carrier, status, tracking_status,
               service_provider, provider_shipment_id, label_url, created_at,
               origin, destination, weight, weight_unit, value, currency, items_count,
               description, created_by)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (
                tracking_write,
                "TestCarrier",
                "booked",
                "booked",
                "TestProvider",
                provider_shipment_write,
                None,  # label_url غير موجود → فرع الكتابة في get_label
                datetime.utcnow().isoformat(),
                "EG",
                "US",
                1.0,
                "kg",
                100.0,
                "USD",
                1,
                "Write label test shipment",
                1,
            ),
        )
        assert isinstance(rid2, int) and rid2 > 0
        shipment_write_id = rid2
        conn.commit()

        # استدعاء get_label الحقيقية — يجب أن تدخل إلى فرع الكتابة
        result = get_label(rid2)

        # التحقق من استرجاع البيانات الوصفية
        assert result["shipment_id"] == rid2
        expected_label_url = f"/storage/labels/label_{rid2}_{provider_shipment_write}.pdf"
        assert result["label_url"] == expected_label_url
        assert "success" in result["message"].lower()

        # التحقق من إنشاء ملف PDF فعلي في tmp_path
        expected_file = storage_dir / f"label_{rid2}_{provider_shipment_write}.pdf"
        assert expected_file.exists()
        assert expected_file.read_bytes() == pdf_content

        # التحقق من تحديث shipments.label_url في قاعدة البيانات
        updated_row = conn.execute(
            "SELECT label_url FROM shipments WHERE id = ?", (rid2,)
        ).fetchone()
        assert updated_row is not None
        assert updated_row["label_url"] == expected_label_url

        # التحقق من صحة العلاقة بين الشحنة 1 وسجل shipping_labels
        shipment_row = conn.execute(
            "SELECT id FROM shipments WHERE id = ?", (rid1,)
        ).fetchone()
        assert shipment_row is not None
        assert shipment_row["id"] == rid1

    finally:
        # تنظيف بيانات الاختبار من جميع الجداول المتأثرة حتى عند الاستثناء
        for sid in (shipment_insert_id, shipment_write_id):
            if sid is None:
                continue
            try:
                conn.execute("DELETE FROM shipping_logs WHERE shipment_id = ?", (sid,))
                conn.execute("DELETE FROM shipping_labels WHERE shipment_id = ?", (sid,))
                conn.execute("DELETE FROM shipments WHERE id = ?", (sid,))
            except Exception:
                pass
        try:
            conn.commit()
        except Exception:
            try:
                conn.rollback()
            except Exception:
                pass
        conn.close()
