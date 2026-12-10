import json
import os
import sqlite3
from contextlib import contextmanager
from unittest.mock import patch

import pytest

from app.schemas.workflow import (
    ExportWorkflowBase,
    ExportWorkflowItemCreate,
    ExportWorkflowUpdate,
)
from app.services.workflow import (
    add_workflow_item,
    create_workflow,
    get_workflow,
    list_workflows,
    transition_workflow,
    update_workflow,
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
    with patch("app.services.workflow.connection", lambda: _conn(db_path)):
        with patch("app.services.workflow.log_audit"):
            return fn(*args, **kwargs)


def _insert_workflow(db_path, state="draft", **cols):
    base = dict(workflow_number="WF-TEST", state=state, customer_id=1, supplier_id=1,
                invoice_id=None, customs_declaration_id=None, shipment_id=None, notes=None)
    base.update(cols)
    conn = sqlite3.connect(db_path)
    try:
        cur = conn.execute(
            """INSERT INTO export_workflows
               (workflow_number, state, customer_id, supplier_id, invoice_id,
                customs_declaration_id, shipment_id, notes, created_at)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, datetime('now'))""",
            (base["workflow_number"], base["state"], base["customer_id"], base["supplier_id"],
             base["invoice_id"], base["customs_declaration_id"], base["shipment_id"], base["notes"]),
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


def test_workflow_crud_persistence_real_db(tmp_path):
    db_path = str(tmp_path / "w.db")
    _init_real_db(db_path)

    created = _svc(db_path, create_workflow, ExportWorkflowBase(customer_id=1, supplier_id=2, notes="first"), {"id": 1})
    wid = created["id"]

    got = _svc(db_path, get_workflow, wid)
    assert got["id"] == wid
    assert got["state"] == "draft"
    assert got["customer_id"] == 1
    assert got["notes"] == "first"

    listed = _svc(db_path, list_workflows)
    assert any(w["id"] == wid for w in listed)

    _svc(db_path, update_workflow, wid, ExportWorkflowUpdate(notes="updated"), {"id": 1})
    got = _svc(db_path, get_workflow, wid)
    assert got["notes"] == "updated"


def test_valid_transition_to_completed_persists(tmp_path):
    db_path = str(tmp_path / "w.db")
    _init_real_db(db_path)
    wid = _insert_workflow(db_path, state="delivered")

    res = _svc(db_path, transition_workflow, wid, "completed", {"id": 1})
    assert res["state"] == "completed"

    got = _svc(db_path, get_workflow, wid)
    assert got["state"] == "completed"
    assert got["completed_at"] is not None


def test_add_workflow_item_service_persists(tmp_path):
    db_path = str(tmp_path / "w.db")
    _init_real_db(db_path)
    wid = _insert_workflow(db_path, state="draft")

    res = _svc(
        db_path,
        add_workflow_item,
        ExportWorkflowItemCreate(workflow_id=wid, entity_type="document", entity_id=5, metadata={"k": "v"}),
        {"id": 1},
    )
    item_id = res["id"]

    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    try:
        row = conn.execute("SELECT * FROM export_workflow_items WHERE id = ?", (item_id,)).fetchone()
    finally:
        conn.close()
    assert row is not None
    assert row["workflow_id"] == wid
    assert row["entity_type"] == "document"
    assert row["entity_id"] == 5
    assert json.loads(row["metadata"]) == {"k": "v"}


def test_acceptance_0_0(tmp_path):
    db_path = str(tmp_path / "init.db")
    _init_real_db(db_path)

    assert _count(db_path, "export_workflows") == 0
    assert _count(db_path, "export_workflow_items") == 0
