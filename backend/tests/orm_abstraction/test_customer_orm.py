import io
import sqlite3
from unittest.mock import patch

import pytest

from app.core.database import DatabaseSession, get_db
from app.services.customer import (
    _customer_row_to_response,
    create_customer,
    delete_customer,
    get_customer,
    import_customers,
    list_customers,
    update_customer,
    create_product,
    list_products,
    delete_product,
    create_evidence,
    list_evidence,
    get_countries,
    list_source_batches,
    import_preview,
    import_review,
    import_confirm,
    import_cancel,
)
from app.schemas.customer import (
    CustomerCreate,
    CustomerUpdate,
    ImportConfirmRequest,
    ImportReviewRequest,
)


def _init_db(db_path):
    import os
    import tempfile
    from app.core.config import Settings
    from unittest.mock import patch

    settings = Settings()
    settings.DATABASE_URL = f"sqlite:///{db_path}"

    with patch("app.core.database.settings", settings):
        with get_db() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS customers (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    name_en TEXT,
                    contact_person TEXT,
                    email TEXT,
                    phone TEXT,
                    mobile TEXT,
                    whatsapp TEXT,
                    website TEXT,
                    address TEXT,
                    city TEXT,
                    country TEXT NOT NULL,
                    tax_id TEXT,
                    import_license TEXT,
                    commercial_registration TEXT,
                    job_title TEXT,
                    category TEXT,
                    notes TEXT,
                    status TEXT DEFAULT 'active',
                    data_status TEXT DEFAULT 'raw',
                    verification_status TEXT DEFAULT 'unverified',
                    crm_status TEXT DEFAULT 'prospect',
                    activity_status TEXT DEFAULT 'unknown',
                    activity_window_start TIMESTAMP,
                    activity_window_end TIMESTAMP,
                    activity_window_label TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    created_by INTEGER
                )
                """
            )
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    email TEXT UNIQUE NOT NULL,
                    password_hash TEXT NOT NULL,
                    full_name TEXT NOT NULL,
                    username TEXT UNIQUE,
                    phone TEXT,
                    company TEXT,
                    role TEXT NOT NULL DEFAULT 'customer',
                    is_active INTEGER DEFAULT 1,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP
                )
                """
            )
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS audit_logs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER,
                    action TEXT NOT NULL,
                    entity_type TEXT,
                    entity_id INTEGER,
                    details TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
                """
            )
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS customer_source_batches (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    source_type TEXT NOT NULL,
                    source_format TEXT,
                    source_name TEXT,
                    source_reference TEXT,
                    source_url TEXT,
                    file_name TEXT,
                    row_count INTEGER,
                    success_count INTEGER,
                    skip_count INTEGER,
                    error_count INTEGER,
                    status TEXT DEFAULT 'preview',
                    mapping_metadata TEXT,
                    imported_at TIMESTAMP,
                    imported_by INTEGER,
                    expires_at TIMESTAMP,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
                """
            )
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS customer_raw_records (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    batch_id INTEGER NOT NULL,
                    sheet_name TEXT,
                    row_number INTEGER,
                    raw_data TEXT NOT NULL,
                    normalized_customer_id INTEGER,
                    validation_errors TEXT,
                    conflict_resolution TEXT,
                    conflict_details TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (batch_id) REFERENCES customer_source_batches(id)
                )
                """
            )
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS customer_products (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    customer_id INTEGER NOT NULL,
                    raw_record_id INTEGER,
                    product_description TEXT,
                    hs_code TEXT,
                    hs_code_description TEXT,
                    quantity REAL,
                    unit TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (customer_id) REFERENCES customers(id),
                    FOREIGN KEY (raw_record_id) REFERENCES customer_raw_records(id)
                )
                """
            )
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS customer_evidence (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    customer_id INTEGER NOT NULL,
                    raw_record_id INTEGER,
                    evidence_type TEXT NOT NULL,
                    evidence_data TEXT,
                    observed_at TIMESTAMP,
                    activity_window_start TIMESTAMP,
                    activity_window_end TIMESTAMP,
                    activity_window_label TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (customer_id) REFERENCES customers(id),
                    FOREIGN KEY (raw_record_id) REFERENCES customer_raw_records(id)
                )
                """
            )
            conn.commit()


def test_customer_row_to_response_prefers_new_name():
    row = {
        "id": 1,
        "company_name": "Legacy Co",
        "name": "New Name",
        "contact_name": "Legacy Contact",
        "contact_person": "New Contact",
        "email": "new@example.com",
        "country": "Egypt",
    }
    result = _customer_row_to_response(row)
    assert result["name"] == "New Name"
    assert result["contact_person"] == "New Contact"


def test_create_and_get_customer(tmp_path):
    db_path = str(tmp_path / "customers.db")
    _init_db(db_path)

    payload = CustomerCreate(
        name="Test Customer",
        name_en="Test Customer EN",
        contact_person="Contact",
        email="test@example.com",
        phone="01000000000",
        address="Cairo",
        city="Cairo",
        country="Egypt",
        tax_id="123",
        import_license="456",
        category="food",
        notes="notes",
    )

    with patch("app.core.database.get_db") as mock_core_get_db, \
         patch("app.services.customer.get_db") as mock_get_db:
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        mock_core_get_db.return_value = conn
        mock_get_db.return_value = conn
        with patch("app.services.customer.log_audit"):
            result = create_customer(payload, {"id": 1})
    assert result["message"] == "Customer created successfully"
    customer_id = result["id"]

    with patch("app.core.database.get_db") as mock_core_get_db, \
         patch("app.services.customer.get_db") as mock_get_db:
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        mock_core_get_db.return_value = conn
        mock_get_db.return_value = conn
        fetched = get_customer(customer_id)
    assert fetched["name"] == "Test Customer"
    assert fetched["country"] == "Egypt"


def test_list_customers(tmp_path):
    db_path = str(tmp_path / "customers.db")
    _init_db(db_path)

    with patch("app.services.customer.log_audit"):
        with patch("app.core.database.get_db") as mock_core_get_db, \
             patch("app.services.customer.get_db") as mock_get_db:
            conn1 = sqlite3.connect(db_path)
            conn1.row_factory = sqlite3.Row
            conn1.execute("PRAGMA foreign_keys = ON")
            mock_core_get_db.return_value = conn1
            mock_get_db.return_value = conn1
            create_customer(CustomerCreate(name="C1", name_en="C1 EN", email="c1@example.com", country="Egypt"), {"id": 1})

        with patch("app.core.database.get_db") as mock_core_get_db, \
             patch("app.services.customer.get_db") as mock_get_db:
            conn2 = sqlite3.connect(db_path)
            conn2.row_factory = sqlite3.Row
            conn2.execute("PRAGMA foreign_keys = ON")
            mock_core_get_db.return_value = conn2
            mock_get_db.return_value = conn2
            create_customer(CustomerCreate(name="C2", name_en="C2 EN", email="c2@example.com", country="Egypt"), {"id": 1})

    with patch("app.core.database.get_db") as mock_core_get_db, \
         patch("app.services.customer.get_db") as mock_get_db:
        conn3 = sqlite3.connect(db_path)
        conn3.row_factory = sqlite3.Row
        conn3.execute("PRAGMA foreign_keys = ON")
        mock_core_get_db.return_value = conn3
        mock_get_db.return_value = conn3
        with patch("app.services.base.build_list_query", return_value=("SELECT * FROM customers", [])):
            rows = list_customers()
    assert len(rows) >= 2


def test_update_customer(tmp_path):
    db_path = str(tmp_path / "customers.db")
    _init_db(db_path)

    with patch("app.core.database.get_db") as mock_core_get_db, \
         patch("app.services.customer.get_db") as mock_get_db:
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        mock_core_get_db.return_value = conn
        mock_get_db.return_value = conn
        with patch("app.services.customer.log_audit"):
            result = create_customer(CustomerCreate(name="Old", name_en="Old EN", email="old@example.com", country="Egypt"), {"id": 1})
    customer_id = result["id"]

    with patch("app.core.database.get_db") as mock_core_get_db, \
         patch("app.services.customer.get_db") as mock_get_db:
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        mock_core_get_db.return_value = conn
        mock_get_db.return_value = conn
        with patch("app.services.customer.log_audit"):
            update_result = update_customer(customer_id, CustomerUpdate(name="New"), {"id": 1})
    assert update_result["message"] == "Customer updated successfully"


def test_delete_customer(tmp_path):
    db_path = str(tmp_path / "customers.db")
    _init_db(db_path)

    with patch("app.core.database.get_db") as mock_core_get_db, \
         patch("app.services.customer.get_db") as mock_get_db:
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        mock_core_get_db.return_value = conn
        mock_get_db.return_value = conn
        with patch("app.services.customer.log_audit"):
            result = create_customer(CustomerCreate(name="Del", name_en="Del EN", email="del@example.com", country="Egypt"), {"id": 1})
    customer_id = result["id"]

    with patch("app.core.database.get_db") as mock_core_get_db, \
         patch("app.services.customer.get_db") as mock_get_db:
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        mock_core_get_db.return_value = conn
        mock_get_db.return_value = conn
        with patch("app.services.customer.log_audit"):
            delete_result = delete_customer(customer_id, {"id": 1})
    assert delete_result["message"] == "Customer deleted successfully"


def test_import_customers(tmp_path):
    db_path = str(tmp_path / "customers.db")
    _init_db(db_path)

    csv_content = "name,name_en,email,phone,address,city,country,category\nC1,C1 EN,c1@example.com,010,addr,cai,Egypt,food\n"
    with patch("app.services.customer.get_db") as mock_get_db:
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        mock_get_db.return_value = conn
        with patch("app.services.customer.log_audit"):
            result = import_customers(io.BytesIO(csv_content.encode()), "customers.csv", {"id": 1})
    assert result["count"] == 1
    assert "Imported 1 customers" in result["message"]


# ========== Customers: products / evidence / countries / sources ==========

def _csvc(db_path, fn, *args, **kwargs):
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    with patch("app.core.database.get_db", return_value=conn):
        with patch("app.services.customer.get_db", return_value=conn):
            with patch("app.services.customer.log_audit"):
                return fn(*args, **kwargs)


def _q1(db_path, sql, params=()):
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    try:
        row = conn.execute(sql, params).fetchone()
        return dict(row) if row else None
    finally:
        conn.close()


def _qall(db_path, sql, params=()):
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    try:
        return [dict(r) for r in conn.execute(sql, params).fetchall()]
    finally:
        conn.close()


def _make_customer(db_path, name="Cust", name_en="Cust EN", country="Egypt", **extra):
    payload = CustomerCreate(name=name, name_en=name_en, country=country, **extra)
    return _csvc(db_path, create_customer, payload, {"id": 1})


def test_customer_products_and_evidence_service(tmp_path):
    db_path = str(tmp_path / "c.db")
    _init_db(db_path)
    cid = _make_customer(db_path)["id"]

    pid = _csvc(db_path, create_product, cid, {"product_description": "Widget", "hs_code": "1234", "quantity": 5, "unit": "kg"}, {"id": 1})["id"]
    prods = _csvc(db_path, list_products, cid)
    assert [p["product_description"] for p in prods] == ["Widget"]
    assert prods[0]["hs_code"] == "1234"

    _csvc(db_path, create_evidence, cid, {"evidence_type": "email", "evidence_data": {"k": "v"}}, {"id": 1})
    evs = _csvc(db_path, list_evidence, cid)
    assert len(evs) == 1
    assert evs[0]["evidence_type"] == "email"
    assert evs[0]["evidence_data"] == {"k": "v"}

    _csvc(db_path, delete_product, cid, pid, {"id": 1})
    assert _csvc(db_path, list_products, cid) == []


def test_customer_countries_and_source_batches_service(tmp_path):
    db_path = str(tmp_path / "c.db")
    _init_db(db_path)
    _make_customer(db_path, name="A", name_en="A EN", country="Egypt")
    _make_customer(db_path, name="B", name_en="B EN", country="USA")

    countries = _csvc(db_path, get_countries)
    assert "Egypt" in countries and "USA" in countries

    _csvc(db_path, create_customer, CustomerCreate(name="C", name_en="C EN", country="Egypt", source_type="manual", raw_record={"x": 1}), {"id": 1})
    batches = _csvc(db_path, list_source_batches)
    assert len(batches) >= 1


# ========== Customers: import flow (preview/review/confirm/cancel) ==========

def test_customer_import_flow_service(tmp_path):
    db_path = str(tmp_path / "c.db")
    _init_db(db_path)
    csv = b"name,name_en,country,email\nImp,Imp EN,Egypt,imp@example.com\n"

    prev = _csvc(db_path, import_preview, io.BytesIO(csv), "c.csv", {"id": 1})
    bid = prev["batch_id"]
    assert prev["total_rows"] == 1
    raws = _qall(db_path, "SELECT * FROM customer_raw_records WHERE batch_id = ?", (bid,))
    assert len(raws) == 1

    review = _csvc(db_path, import_review, ImportReviewRequest(batch_id=bid, field_mapping={}), {"id": 1})
    assert review["can_confirm"] is True
    assert review["errors"] == [] and review["conflicts"] == []

    confirm = _csvc(db_path, import_confirm, ImportConfirmRequest(batch_id=bid, field_mapping={}, duplicate_policy="create_new"), {"id": 1})
    assert confirm["imported"] == 1

    batch = _q1(db_path, "SELECT status FROM customer_source_batches WHERE id = ?", (bid,))
    assert batch["status"] == "confirmed"
    custs = _qall(db_path, "SELECT id FROM customers")
    assert len(custs) == 1
    raw = _q1(db_path, "SELECT normalized_customer_id FROM customer_raw_records WHERE id = ?", (raws[0]["id"],))
    assert raw["normalized_customer_id"] == custs[0]["id"]


def test_customer_import_cancel_service(tmp_path):
    db_path = str(tmp_path / "c.db")
    _init_db(db_path)
    csv = b"name,name_en,country\nX,X EN,Egypt\n"
    prev = _csvc(db_path, import_preview, io.BytesIO(csv), "c.csv", {"id": 1})
    bid = prev["batch_id"]

    res = _csvc(db_path, import_cancel, bid, {"id": 1})
    assert res["message"] == "Import cancelled successfully"
    batch = _q1(db_path, "SELECT status FROM customer_source_batches WHERE id = ?", (bid,))
    assert batch["status"] == "cancelled"
    assert _qall(db_path, "SELECT id FROM customers") == []


def test_customer_import_acceptance_1_1_1(tmp_path):
    db_path = str(tmp_path / "accept.db")
    _init_db(db_path)
    csv = b"name,name_en,country\nAccept Co,Accept Co EN,Egypt\n"

    prev = _csvc(db_path, import_preview, io.BytesIO(csv), "accept.csv", {"id": 1})
    bid = prev["batch_id"]
    confirm = _csvc(db_path, import_confirm, ImportConfirmRequest(batch_id=bid, field_mapping={}, duplicate_policy="create_new"), {"id": 1})
    assert confirm["imported"] == 1

    batches = _qall(db_path, "SELECT id FROM customer_source_batches")
    raws = _qall(db_path, "SELECT id FROM customer_raw_records")
    custs = _qall(db_path, "SELECT id FROM customers")
    assert len(batches) == 1
    assert len(raws) == 1
    assert len(custs) == 1
