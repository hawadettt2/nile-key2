import os
import sqlite3
from contextlib import contextmanager
from unittest.mock import patch

import pytest

from app.schemas.customs import CustomsDeclarationCreate, CustomsDeclarationUpdate, DutyCalculationRequest
from app.services.customs import (
    calculate_duties,
    create_declaration,
    get_declaration,
    get_hs_code,
    list_declarations,
    list_hs_codes,
    submit_declaration,
    update_declaration,
)


def _init_db(db_path):
    conn = sqlite3.connect(db_path)
    c = conn.cursor()
    c.execute(
        """
        CREATE TABLE IF NOT EXISTS hs_codes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            code TEXT UNIQUE NOT NULL,
            description TEXT,
            category TEXT,
            duty_rate REAL DEFAULT 0.0,
            vat_rate REAL DEFAULT 14.0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    c.execute(
        """
        CREATE TABLE IF NOT EXISTS customs_declarations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            declaration_number TEXT,
            shipment_id INTEGER,
            hs_code_id INTEGER,
            origin_country TEXT DEFAULT 'EG',
            destination_country TEXT,
            total_value REAL,
            currency TEXT DEFAULT 'USD',
            status TEXT DEFAULT 'draft',
            documents TEXT,
            duty_amount REAL,
            tax_amount REAL,
            total_duties REAL,
            submitted_at TIMESTAMP,
            approved_at TIMESTAMP,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP,
            created_by INTEGER
        )
        """
    )
    conn.commit()
    conn.close()


@contextmanager
def _fake_conn(db_path):
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    try:
        yield conn
    finally:
        conn.close()


def _svc(db_path, fn, *args, **kwargs):
    with patch("app.services.customs.connection", lambda: _fake_conn(db_path)):
        with patch("app.services.customs.log_audit"):
            return fn(*args, **kwargs)


def _seed_hs(db_path, code, duty_rate=0.0, vat_rate=14.0):
    conn = sqlite3.connect(db_path)
    conn.execute(
        "INSERT INTO hs_codes (code, description, category, duty_rate, vat_rate) VALUES (?, ?, ?, ?, ?)",
        (code, "desc " + code, "cat", duty_rate, vat_rate),
    )
    conn.commit()
    conn.close()


# ========== HS Codes ==========

def test_list_and_get_hs_codes_real_db(tmp_path):
    db_path = str(tmp_path / "c.db")
    _init_db(db_path)
    _seed_hs(db_path, "0701.90")
    _seed_hs(db_path, "0805.10")

    rows = _svc(db_path, list_hs_codes)
    assert len(rows) == 2
    codes = {r["code"] for r in rows}
    assert codes == {"0701.90", "0805.10"}

    target = next(r for r in rows if r["code"] == "0805.10")
    got = _svc(db_path, get_hs_code, target["id"])
    assert got["code"] == "0805.10"


def test_calculate_duties_uses_stored_vat_rate(tmp_path):
    db_path = str(tmp_path / "c.db")
    _init_db(db_path)
    # vat_rate = 7.0 (NOT 14) to prove the stored rate is used.
    _seed_hs(db_path, "1234.56", duty_rate=10.0, vat_rate=7.0)

    req = DutyCalculationRequest(hs_code="1234.56", value=1000.0, currency="USD", destination_country="US")
    res = _svc(db_path, calculate_duties, req)

    expected_duty = 100.0
    expected_tax = (1000.0 + expected_duty) * 0.07
    assert res["duty_amount"] == pytest.approx(round(expected_duty, 2))
    assert res["tax_amount"] == pytest.approx(round(expected_tax, 2))


# ========== Declarations ==========

def test_declaration_crud_and_submit_real_db(tmp_path):
    db_path = str(tmp_path / "c.db")
    _init_db(db_path)

    created = _svc(db_path, create_declaration, CustomsDeclarationCreate(destination_country="US", total_value=1000.0), {"id": 1})
    decl_id = created["id"]
    assert created["declaration_number"]

    got = _svc(db_path, get_declaration, decl_id)
    assert got["id"] == decl_id
    assert got["status"] == "draft"

    _svc(db_path, update_declaration, decl_id, CustomsDeclarationUpdate(total_value=2000.0), {"id": 1})
    got = _svc(db_path, get_declaration, decl_id)
    assert got["total_value"] == pytest.approx(2000.0)

    _svc(db_path, submit_declaration, decl_id, {"id": 1})
    got = _svc(db_path, get_declaration, decl_id)
    assert got["status"] == "submitted"

    listed = _svc(db_path, list_declarations)
    assert any(d["id"] == decl_id for d in listed)


def test_declaration_documents_persist_as_list(tmp_path):
    db_path = str(tmp_path / "c.db")
    _init_db(db_path)

    created = _svc(
        db_path,
        create_declaration,
        CustomsDeclarationCreate(destination_country="US", total_value=500.0, documents=["invoice.pdf", "coo.pdf"]),
        {"id": 1},
    )
    got = _svc(db_path, get_declaration, created["id"])
    assert got["documents"] == ["invoice.pdf", "coo.pdf"]


# ========== Acceptance 13/0 ==========

def test_acceptance_13_hs_codes_0_declarations(tmp_path):
    db_path = str(tmp_path / "init.db")
    from app.core.config import settings as app_settings

    orig = app_settings.DATABASE_URL
    app_settings.DATABASE_URL = "sqlite:///" + db_path
    os.environ.setdefault("OWNER_PASSWORD", "TestOwnerPass123!")
    try:
        from app.core.database import init_db

        init_db()
    finally:
        app_settings.DATABASE_URL = orig

    conn = sqlite3.connect(db_path)
    try:
        hs = conn.execute("SELECT COUNT(*) FROM hs_codes").fetchone()[0]
        decl = conn.execute("SELECT COUNT(*) FROM customs_declarations").fetchone()[0]
    finally:
        conn.close()
    assert hs == 13
    assert decl == 0
