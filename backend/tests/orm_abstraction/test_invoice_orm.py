import sqlite3
from contextlib import contextmanager
from datetime import date
from unittest.mock import patch

import pytest

from app.schemas.invoice import InvoiceCreate, InvoiceItem, InvoiceUpdate
from app.services.invoice import (
    create_invoice,
    get_invoice,
    list_invoices,
    update_invoice,
)


def _init_db(db_path):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS invoices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            invoice_number TEXT,
            customer_id INTEGER,
            supplier_id INTEGER,
            shipment_id INTEGER,
            subtotal REAL,
            tax_rate REAL DEFAULT 14.0,
            tax_amount REAL,
            total REAL,
            currency TEXT DEFAULT 'EGP',
            issue_date TIMESTAMP,
            due_date TIMESTAMP,
            status TEXT DEFAULT 'draft',
            items TEXT,
            notes TEXT,
            internal_id TEXT,
            eta_uuid TEXT,
            eta_status TEXT,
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
    with patch("app.services.invoice.connection", lambda: _fake_conn(db_path)):
        with patch("app.services.invoice.log_audit"):
            return fn(*args, **kwargs)


def _make_invoice(db_path, subtotal=100.0, tax_rate=14.0, items=None):
    payload = InvoiceCreate(
        subtotal=subtotal,
        tax_rate=tax_rate,
        total=subtotal * (1 + tax_rate / 100),
        issue_date=date(2026, 7, 5),
        items=items or [InvoiceItem(description="Item 1", quantity=1.0, unit_price=subtotal, total=subtotal)],
    )
    return _svc(db_path, create_invoice, payload, {"id": 1})


def test_list_invoices_limit(tmp_path):
    db_path = str(tmp_path / "inv.db")
    _init_db(db_path)
    ids = [_make_invoice(db_path, subtotal=float(i + 1))["id"] for i in range(3)]

    rows = _svc(db_path, list_invoices, limit=2)
    assert len(rows) == 2
    assert all(r["id"] in ids for r in rows)


def test_list_invoices_skip(tmp_path):
    db_path = str(tmp_path / "inv.db")
    _init_db(db_path)
    ids = [_make_invoice(db_path, subtotal=float(i + 1))["id"] for i in range(3)]

    rows = _svc(db_path, list_invoices, skip=1)
    assert len(rows) == 2
    assert all(r["id"] in ids for r in rows)


def test_list_invoices_skip_and_limit(tmp_path):
    db_path = str(tmp_path / "inv.db")
    _init_db(db_path)
    ids = [_make_invoice(db_path, subtotal=float(i + 1))["id"] for i in range(3)]

    rows = _svc(db_path, list_invoices, skip=1, limit=1)
    assert len(rows) == 1
    assert rows[0]["id"] in ids


def test_update_invoice_recomputes_tax_on_subtotal_change(tmp_path):
    db_path = str(tmp_path / "inv.db")
    _init_db(db_path)
    inv_id = _make_invoice(db_path, subtotal=100.0, tax_rate=14.0)["id"]

    _svc(db_path, update_invoice, inv_id, InvoiceUpdate(subtotal=200.0), {"id": 1})
    inv = _svc(db_path, get_invoice, inv_id)
    assert inv["subtotal"] == pytest.approx(200.0)
    assert inv["tax_amount"] == pytest.approx(28.0)
    assert inv["total"] == pytest.approx(228.0)


def test_update_invoice_recomputes_tax_on_tax_rate_change(tmp_path):
    db_path = str(tmp_path / "inv.db")
    _init_db(db_path)
    inv_id = _make_invoice(db_path, subtotal=100.0, tax_rate=14.0)["id"]

    _svc(db_path, update_invoice, inv_id, InvoiceUpdate(tax_rate=28.0), {"id": 1})
    inv = _svc(db_path, get_invoice, inv_id)
    assert inv["tax_rate"] == pytest.approx(28.0)
    assert inv["tax_amount"] == pytest.approx(28.0)
    assert inv["total"] == pytest.approx(128.0)


def test_update_invoice_clears_stale_tax_values(tmp_path):
    db_path = str(tmp_path / "inv.db")
    _init_db(db_path)
    inv_id = _make_invoice(db_path, subtotal=100.0, tax_rate=14.0)["id"]

    _svc(db_path, update_invoice, inv_id, InvoiceUpdate(subtotal=200.0), {"id": 1})
    inv = _svc(db_path, get_invoice, inv_id)
    assert inv["tax_amount"] != pytest.approx(14.0)
    assert inv["total"] != pytest.approx(114.0)


def test_invoice_items_persist_roundtrip(tmp_path):
    db_path = str(tmp_path / "inv.db")
    _init_db(db_path)
    items = [
        InvoiceItem(description="A", quantity=2.0, unit_price=10.0, total=20.0),
        InvoiceItem(description="B", quantity=1.0, unit_price=50.0, total=50.0),
    ]
    inv_id = _make_invoice(db_path, subtotal=70.0, items=items)["id"]

    inv = _svc(db_path, get_invoice, inv_id)
    assert [i["description"] for i in inv["items"]] == ["A", "B"]
    assert inv["items"][0]["quantity"] == pytest.approx(2.0)
    assert inv["items"][1]["total"] == pytest.approx(50.0)
