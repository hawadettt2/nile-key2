import sqlite3
from unittest.mock import patch

import pytest

from app.core.database import DatabaseSession, get_db, init_db
from app.services.supplier import (
    _supplier_row_to_response,
    create_supplier,
    delete_supplier,
    get_supplier,
    list_suppliers,
    update_supplier,
    create_accreditation,
    list_accreditations,
    update_accreditation,
    verify_accreditation,
    delete_accreditation,
)
from app.schemas.supplier import (
    SupplierCreate,
    SupplierUpdate,
    SupplierAccreditationCreate,
    SupplierAccreditationUpdate,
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
                CREATE TABLE IF NOT EXISTS suppliers (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    name_en TEXT,
                    contact_person TEXT,
                    email TEXT,
                    phone TEXT,
                    address TEXT,
                    city TEXT,
                    country TEXT DEFAULT 'Egypt',
                    tax_id TEXT,
                    commercial_registry TEXT,
                    certificates TEXT,
                    status TEXT DEFAULT 'active',
                    notes TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    created_by INTEGER,
                    facility_type TEXT,
                    station_code TEXT,
                    province TEXT,
                    parent_company_id INTEGER,
                    data_status TEXT DEFAULT 'raw',
                    verification_status TEXT DEFAULT 'unverified',
                    updated_at TIMESTAMP,
                    source_serial TEXT,
                    activity TEXT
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
                CREATE TABLE IF NOT EXISTS supplier_accreditations (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    supplier_id INTEGER NOT NULL,
                    source_type TEXT NOT NULL,
                    accrediting_body TEXT,
                    accreditation_number TEXT,
                    scope TEXT,
                    season TEXT,
                    accreditation_date TEXT,
                    validity_date TEXT,
                    status TEXT DEFAULT 'unverified',
                    source_document TEXT,
                    source_page TEXT,
                    source_reference TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    created_by INTEGER
                )
                """
            )
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS supplier_accreditation_crops (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    accreditation_id INTEGER,
                    crop_name TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
                """
            )
            conn.commit()


def test_supplier_row_to_response():
    row = {"id": 1, "name": "S", "country": None, "certificates": "[]"}
    result = _supplier_row_to_response(row)
    assert result["country"] == "Egypt"


def test_create_and_get_supplier(tmp_path):
    db_path = str(tmp_path / "suppliers.db")
    _init_db(db_path)

    payload = SupplierCreate(
        name="Test Supplier",
        name_en="Test Supplier EN",
        contact_person="Contact",
        email="test@example.com",
        phone="01000000000",
        address="Cairo",
        city="Cairo",
        country="Egypt",
        facility_type="company",
        tax_id="123",
        commercial_registry="456",
        certificates=["ISO"],
        notes="notes",
    )

    with patch("app.services.supplier.get_db") as mock_get_db:
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        mock_get_db.return_value = conn
        with patch("app.services.supplier.log_audit"):
            result = create_supplier(payload, {"id": 1})
    assert result["message"] == "Supplier created successfully"
    supplier_id = result["id"]

    with patch("app.services.supplier.get_db") as mock_get_db:
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        mock_get_db.return_value = conn
        fetched = get_supplier(supplier_id)
    assert fetched["name"] == "Test Supplier"
    assert fetched["certificates"] == ["ISO"]
    assert fetched["country"] == "Egypt"


def test_list_suppliers(tmp_path):
    db_path = str(tmp_path / "suppliers.db")
    _init_db(db_path)

    with patch("app.services.supplier.log_audit"):
        with patch("app.services.supplier.get_db") as mock_get_db:
            conn1 = sqlite3.connect(db_path)
            conn1.row_factory = sqlite3.Row
            conn1.execute("PRAGMA foreign_keys = ON")
            mock_get_db.return_value = conn1
            create_supplier(SupplierCreate(name="S1", email="s1@example.com", facility_type="company"), {"id": 1})

        with patch("app.services.supplier.get_db") as mock_get_db:
            conn2 = sqlite3.connect(db_path)
            conn2.row_factory = sqlite3.Row
            conn2.execute("PRAGMA foreign_keys = ON")
            mock_get_db.return_value = conn2
            create_supplier(SupplierCreate(name="S2", email="s2@example.com", facility_type="company"), {"id": 1})

        with patch("app.services.supplier.get_db") as mock_get_db:
            conn3 = sqlite3.connect(db_path)
            conn3.row_factory = sqlite3.Row
            conn3.execute("PRAGMA foreign_keys = ON")
            mock_get_db.return_value = conn3
            with patch("app.services.base.build_list_query", return_value=("SELECT * FROM suppliers", [])):
                rows = list_suppliers()
    assert len(rows) >= 2


def test_update_supplier(tmp_path):
    db_path = str(tmp_path / "suppliers.db")
    _init_db(db_path)

    with patch("app.services.supplier.get_db") as mock_get_db:
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        mock_get_db.return_value = conn
        with patch("app.services.supplier.log_audit"):
            result = create_supplier(SupplierCreate(name="Old", email="old@example.com", facility_type="company"), {"id": 1})
    supplier_id = result["id"]

    with patch("app.services.supplier.get_db") as mock_get_db:
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        mock_get_db.return_value = conn
        with patch("app.services.supplier.log_audit"):
            update_result = update_supplier(supplier_id, SupplierUpdate(name="New"), {"id": 1})
    assert update_result["message"] == "Supplier updated successfully"


def test_delete_supplier(tmp_path):
    db_path = str(tmp_path / "suppliers.db")
    _init_db(db_path)

    with patch("app.services.supplier.get_db") as mock_get_db:
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        mock_get_db.return_value = conn
        with patch("app.services.supplier.log_audit"):
            result = create_supplier(SupplierCreate(name="Del", email="del@example.com", facility_type="company"), {"id": 1})
    supplier_id = result["id"]

    with patch("app.services.supplier.get_db") as mock_get_db:
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        mock_get_db.return_value = conn
        with patch("app.services.supplier.log_audit"):
            delete_result = delete_supplier(supplier_id, {"id": 1})
    assert delete_result["message"] == "Supplier deactivated successfully"


# ========== Regression: list_suppliers crop/season param ordering ==========
# These tests exercise the real query builder (no build_list_query patch) and
# assert the *actual* rows returned, so a param/placeholder order mismatch
# (which silently returns wrong rows) is caught.


def _seed_supplier_with_accreditation(db_path, name, email, crop=None, season=None):
    """Create a supplier plus one accreditation (and optional crop) directly."""
    with patch("app.services.supplier.get_db") as mock_get_db:
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        mock_get_db.return_value = conn
        with patch("app.services.supplier.log_audit"):
            created = create_supplier(
                SupplierCreate(name=name, email=email, facility_type="company"),
                {"id": 1},
            )
    supplier_id = created["id"]

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO supplier_accreditations (supplier_id, source_type, season, status, created_at) "
        "VALUES (?, ?, ?, ?, datetime('now'))",
        (supplier_id, "document", season, "unverified"),
    )
    accreditation_id = cursor.lastrowid
    if crop:
        cursor.execute(
            "INSERT INTO supplier_accreditation_crops (accreditation_id, crop_name, created_at) "
            "VALUES (?, ?, datetime('now'))",
            (accreditation_id, crop),
        )
    conn.commit()
    conn.close()
    return supplier_id


def _run_list_suppliers(db_path, **kwargs):
    with patch("app.services.supplier.get_db") as mock_get_db:
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        mock_get_db.return_value = conn
        return list_suppliers(**kwargs)


def test_list_suppliers_crop_with_status(tmp_path):
    db_path = str(tmp_path / "suppliers.db")
    _init_db(db_path)
    _seed_supplier_with_accreditation(db_path, "Citrus Co", "citrus@example.com", crop="Citrus")
    _seed_supplier_with_accreditation(db_path, "Grape Co", "grape@example.com", crop="Grapes")

    rows = _run_list_suppliers(db_path, crop="Citrus", status="active")
    names = [r["name"] for r in rows]
    assert names == ["Citrus Co"]


def test_list_suppliers_season_with_search(tmp_path):
    db_path = str(tmp_path / "suppliers.db")
    _init_db(db_path)
    _seed_supplier_with_accreditation(db_path, "Alpha Farm", "alpha@example.com", season="2025")
    _seed_supplier_with_accreditation(db_path, "Beta Farm", "beta@example.com", season="2024")

    rows = _run_list_suppliers(db_path, season="2025", search="Alpha")
    names = [r["name"] for r in rows]
    assert names == ["Alpha Farm"]


def test_list_suppliers_crop_season_search_and_status(tmp_path):
    db_path = str(tmp_path / "suppliers.db")
    _init_db(db_path)
    _seed_supplier_with_accreditation(db_path, "Citrus Alpha", "ca@example.com", crop="Citrus", season="2025")
    _seed_supplier_with_accreditation(db_path, "Citrus Beta", "cb@example.com", crop="Citrus", season="2024")
    _seed_supplier_with_accreditation(db_path, "Grape Alpha", "ga@example.com", crop="Grapes", season="2025")

    rows = _run_list_suppliers(
        db_path, crop="Citrus", season="2025", search="Alpha", status="active"
    )
    names = [r["name"] for r in rows]
    assert names == ["Citrus Alpha"]


# ========== Accreditations / Crops / Hierarchy (service-level) ==========

def _svc(db_path, fn, *args, **kwargs):
    with patch("app.services.supplier.get_db") as mock_get_db:
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        mock_get_db.return_value = conn
        with patch("app.services.supplier.log_audit"):
            return fn(*args, **kwargs)


def _fetch_one(db_path, sql, params=()):
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    try:
        row = conn.execute(sql, params).fetchone()
        return dict(row) if row else None
    finally:
        conn.close()


def _fetch_all(db_path, sql, params=()):
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    try:
        return [dict(r) for r in conn.execute(sql, params).fetchall()]
    finally:
        conn.close()


def _make_supplier(db_path, name, email, facility_type="company", parent_company_id=None, station_code=None):
    payload = SupplierCreate(
        name=name,
        email=email,
        facility_type=facility_type,
        parent_company_id=parent_company_id,
        station_code=station_code,
    )
    return _svc(db_path, create_supplier, payload, {"id": 1})


def test_accreditation_service_lifecycle(tmp_path):
    db_path = str(tmp_path / "s.db")
    _init_db(db_path)
    sid = _make_supplier(db_path, "Acc Co", "acc@example.com")["id"]

    created = _svc(
        db_path,
        create_accreditation,
        sid,
        SupplierAccreditationCreate(
            source_type="document",
            source_reference="REF-1",
            season="2025",
            crops=["Citrus", "Grapes"],
        ),
        {"id": 1},
    )
    aid = created["id"]

    row = _fetch_one(db_path, "SELECT * FROM supplier_accreditations WHERE id = ?", (aid,))
    assert row["supplier_id"] == sid
    assert row["status"] == "unverified"
    assert row["season"] == "2025"
    assert row["source_reference"] == "REF-1"

    crops = _fetch_all(
        db_path,
        "SELECT crop_name FROM supplier_accreditation_crops WHERE accreditation_id = ? ORDER BY crop_name",
        (aid,),
    )
    assert [x["crop_name"] for x in crops] == ["Citrus", "Grapes"]

    listed = _svc(db_path, list_accreditations, sid)
    assert len(listed) == 1
    assert listed[0]["id"] == aid
    assert set(listed[0]["crops"]) == {"Citrus", "Grapes"}

    _svc(
        db_path,
        update_accreditation,
        aid,
        SupplierAccreditationUpdate(crops=["Wheat"], scope="grains"),
        {"id": 1},
    )
    row = _fetch_one(db_path, "SELECT * FROM supplier_accreditations WHERE id = ?", (aid,))
    assert row["scope"] == "grains"
    crops = _fetch_all(
        db_path,
        "SELECT crop_name FROM supplier_accreditation_crops WHERE accreditation_id = ? ORDER BY crop_name",
        (aid,),
    )
    assert [x["crop_name"] for x in crops] == ["Wheat"]

    _svc(db_path, verify_accreditation, aid, {"id": 1})
    row = _fetch_one(db_path, "SELECT status FROM supplier_accreditations WHERE id = ?", (aid,))
    assert row["status"] == "current"

    _svc(db_path, delete_accreditation, aid, {"id": 1})
    assert _fetch_one(db_path, "SELECT id FROM supplier_accreditations WHERE id = ?", (aid,)) is None
    assert _fetch_all(db_path, "SELECT id FROM supplier_accreditation_crops WHERE accreditation_id = ?", (aid,)) == []


def test_accreditation_crops_replace_and_delete(tmp_path):
    db_path = str(tmp_path / "s.db")
    _init_db(db_path)
    sid = _make_supplier(db_path, "Crop Co", "crop@example.com")["id"]
    aid = _svc(
        db_path,
        create_accreditation,
        sid,
        SupplierAccreditationCreate(source_type="document", crops=["A", "B"]),
        {"id": 1},
    )["id"]

    _svc(db_path, update_accreditation, aid, SupplierAccreditationUpdate(crops=["C"]), {"id": 1})
    crops = _fetch_all(
        db_path,
        "SELECT crop_name FROM supplier_accreditation_crops WHERE accreditation_id = ? ORDER BY crop_name",
        (aid,),
    )
    assert [x["crop_name"] for x in crops] == ["C"]

    _svc(db_path, delete_accreditation, aid, {"id": 1})
    assert _fetch_all(db_path, "SELECT id FROM supplier_accreditation_crops WHERE accreditation_id = ?", (aid,)) == []


def test_supplier_hierarchy_valid(tmp_path):
    db_path = str(tmp_path / "s.db")
    _init_db(db_path)
    company = _make_supplier(db_path, "Parent Co", "parent@example.com", facility_type="company")
    assert company["message"] == "Supplier created successfully"
    company_id = company["id"]
    row = _fetch_one(db_path, "SELECT facility_type, parent_company_id FROM suppliers WHERE id = ?", (company_id,))
    assert row["parent_company_id"] is None

    station = _make_supplier(db_path, "Station 1", "st@example.com", facility_type="packing_station", parent_company_id=company_id, station_code="ST-1")
    station_id = station["id"]
    row = _fetch_one(db_path, "SELECT facility_type, parent_company_id, station_code FROM suppliers WHERE id = ?", (station_id,))
    assert row["facility_type"] == "packing_station"
    assert row["parent_company_id"] == company_id
    assert row["station_code"] == "ST-1"

    farm = _make_supplier(db_path, "Farm 1", "farm@example.com", facility_type="farm", parent_company_id=company_id)
    farm_id = farm["id"]
    row = _fetch_one(db_path, "SELECT facility_type, parent_company_id FROM suppliers WHERE id = ?", (farm_id,))
    assert row["facility_type"] == "farm"
    assert row["parent_company_id"] == company_id


def test_supplier_hierarchy_invalid(tmp_path):
    db_path = str(tmp_path / "s.db")
    _init_db(db_path)
    company_id = _make_supplier(db_path, "Parent Co", "parent@example.com", facility_type="company")["id"]

    with pytest.raises(ValueError, match="A company cannot have a parent company"):
        _make_supplier(db_path, "Bad Co", "bad@example.com", facility_type="company", parent_company_id=company_id)

    with pytest.raises(ValueError, match="Station or farm must belong to a company"):
        _make_supplier(db_path, "Orphan Station", "orphan@example.com", facility_type="packing_station", station_code="ST-9")

    farm_id = _make_supplier(db_path, "Farm Co", "farmco@example.com", facility_type="farm", parent_company_id=company_id)["id"]
    with pytest.raises(ValueError, match="Parent must be a company"):
        _make_supplier(db_path, "Bad Station", "badst@example.com", facility_type="packing_station", parent_company_id=farm_id, station_code="ST-10")

    with pytest.raises(ValueError, match="Invalid facility_type"):
        _make_supplier(db_path, "Weird", "weird@example.com", facility_type="warehouse")


def test_supplier_station_code_unique(tmp_path):
    db_path = str(tmp_path / "s.db")
    _init_db(db_path)
    company_id = _make_supplier(db_path, "Parent Co", "parent@example.com", facility_type="company")["id"]
    _make_supplier(db_path, "Station A", "sa@example.com", facility_type="packing_station", parent_company_id=company_id, station_code="DUP")

    with pytest.raises(ValueError, match="Station code already exists"):
        _make_supplier(db_path, "Station B", "sb@example.com", facility_type="packing_station", parent_company_id=company_id, station_code="DUP")
