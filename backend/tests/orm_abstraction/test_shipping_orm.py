import os
import sqlite3
from contextlib import contextmanager
from unittest.mock import patch

import pytest

from app.schemas.shipping import RateRequest
from app.services.shipping import (
    _insert_shipping_label,
    get_label,
    get_rates,
    track_shipment,
)


def _init_real_db(db_path):
    from app.core.config import settings as app_settings

    orig = app_settings.DATABASE_URL
    app_settings.DATABASE_URL = "sqlite:///" + db_path
    os.environ.setdefault("OWNER_PASSWORD", "TestOwnerPass123!")
    try:
        from app.core.database import init_db

        init_db()
    finally:
        app_settings.DATABASE_URL = orig


@contextmanager
def _conn(db_path):
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    try:
        yield conn
    finally:
        conn.close()


def _svc(db_path, fn, *args, **kwargs):
    with patch("app.services.shipping.get_db_connection", lambda: _conn(db_path)):
        with patch("app.services.shipping.log_audit"):
            return fn(*args, **kwargs)


def _insert_shipment(db_path, **cols):
    base = dict(tracking_number=None, carrier=None, status="pending", tracking_status=None,
                service_provider="", provider_shipment_id=None, label_url=None)
    base.update(cols)
    conn = sqlite3.connect(db_path)
    try:
        cur = conn.execute(
            """INSERT INTO shipments (tracking_number, carrier, status, tracking_status,
               service_provider, provider_shipment_id, label_url, created_at)
               VALUES (?, ?, ?, ?, ?, ?, ?, datetime('now'))""",
            (base["tracking_number"], base["carrier"], base["status"], base["tracking_status"],
             base["service_provider"], base["provider_shipment_id"], base["label_url"]),
        )
        conn.commit()
        return cur.lastrowid
    finally:
        conn.close()


def _count(db_path, table):
    conn = sqlite3.connect(db_path)
    try:
        return conn.execute("SELECT COUNT(*) FROM %s" % table).fetchone()[0]
    finally:
        conn.close()


def test_shipping_label_persists_and_links_to_shipment(tmp_path):
    db_path = str(tmp_path / "s.db")
    _init_real_db(db_path)
    sid = _insert_shipment(db_path, tracking_number="TRK-LBL", status="booked",
                           label_url="/storage/labels/f.pdf")

    _svc(db_path, _insert_shipping_label, sid, "DHL", "PSID-1", "/storage/labels/f.pdf")

    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    try:
        rows = conn.execute("SELECT * FROM shipping_labels WHERE shipment_id = ?", (sid,)).fetchall()
    finally:
        conn.close()
    assert len(rows) == 1
    assert rows[0]["provider"] == "DHL"
    assert rows[0]["provider_shipment_id"] == "PSID-1"
    assert rows[0]["label_url"] == "/storage/labels/f.pdf"

    res = _svc(db_path, get_label, sid)
    assert res["shipment_id"] == sid
    assert res["label_url"] == "/storage/labels/f.pdf"


def test_shipment_tracking_status_persists(tmp_path):
    db_path = str(tmp_path / "s.db")
    _init_real_db(db_path)
    _insert_shipment(db_path, tracking_number="TRK-1", status="in_transit", tracking_status="in_transit")

    res = _svc(db_path, track_shipment, "TRK-1")
    assert res["tracking_number"] == "TRK-1"
    assert res["status"] == "in_transit"
    assert isinstance(res["tracking_events"], list) and len(res["tracking_events"]) >= 1

    conn = sqlite3.connect(db_path)
    conn.execute("UPDATE shipments SET tracking_status = 'delivered' WHERE tracking_number = 'TRK-1'")
    conn.commit()
    conn.close()

    res2 = _svc(db_path, track_shipment, "TRK-1")
    assert res2["status"] == "delivered"


def test_acceptance_0_0_0(tmp_path):
    db_path = str(tmp_path / "init.db")
    _init_real_db(db_path)

    providers = _count(db_path, "shipping_providers")
    labels = _count(db_path, "shipping_labels")
    rates = _svc(db_path, get_rates, RateRequest(origin="EG", destination="US", weight=1.0))

    assert providers == 0
    assert labels == 0
    assert rates == []
