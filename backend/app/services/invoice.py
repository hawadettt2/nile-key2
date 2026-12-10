import json
from datetime import datetime
from typing import Optional

from app.schemas.invoice import InvoiceCreate, InvoiceUpdate
from app.services.base import connection, build_list_query, now_iso, execute_update
from app.core.database import insert_returning_id
from app.services.audit import log_audit
from app.schemas.audit import AuditLogCreate


def _invoice_row_to_response(row: dict) -> dict:
    result = dict(row)
    if isinstance(result.get("items"), str):
        try:
            result["items"] = json.loads(result["items"])
        except (json.JSONDecodeError, TypeError):
            result["items"] = []
    if result.get("subtotal") is None:
        result["subtotal"] = 0.0
    if result.get("total") is None:
        result["total"] = 0.0
    if result.get("issue_date") is None:
        result["issue_date"] = row.get("created_at", datetime.utcnow().isoformat())
    if result.get("tax_rate") is None:
        result["tax_rate"] = 14.0
    return result


def list_invoices(
    status: Optional[str] = None,
    customer_id: Optional[int] = None,
    skip: int = 0,
    limit: int = 100,
) -> list[dict]:
    with connection() as conn:
        query, params = build_list_query(
            "invoices",
            filters={"status": status, "customer_id": customer_id},
            limit=limit,
            offset=skip,
        )
        cursor = conn.cursor()
        cursor.execute(query, params)
        rows = cursor.fetchall()
        return [_invoice_row_to_response(dict(r)) for r in rows]


def get_invoice(invoice_id: int) -> dict:
    with connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM invoices WHERE id = ?", (invoice_id,))
        row = cursor.fetchone()
        if not row:
            raise ValueError("Invoice not found")
        return _invoice_row_to_response(dict(row))


def create_invoice(data: InvoiceCreate, current_user: dict) -> dict:
    with connection() as conn:
        cursor = conn.cursor()
        now = now_iso()
        inv_num = f"INV-{datetime.utcnow().strftime('%Y%m%d')}-{cursor.execute('SELECT COUNT(*) FROM invoices').fetchone()[0] + 1:04d}"
        tax = data.subtotal * (data.tax_rate / 100)
        total = data.subtotal + tax
        items_str = json.dumps([i.model_dump() for i in data.items])
        inv_id = insert_returning_id(
            conn,
            """INSERT INTO invoices (invoice_number, customer_id, supplier_id, shipment_id, subtotal, tax_rate,
               tax_amount, total, currency, issue_date, due_date, status, items, notes, created_at, created_by)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (inv_num, data.customer_id, data.supplier_id, data.shipment_id, data.subtotal, data.tax_rate,
             tax, total, data.currency, data.issue_date.isoformat(),
             data.due_date.isoformat() if data.due_date else None, "draft", items_str,
             data.notes, now, current_user["id"])
        )
        conn.commit()
        log_audit(
            current_user=current_user,
            data=AuditLogCreate(action="create", entity_type="invoice", entity_id=inv_id, details=inv_num),
        )
        return {"id": inv_id, "invoice_number": inv_num, "message": "Invoice created successfully"}


def update_invoice(invoice_id: int, data: InvoiceUpdate, current_user: dict) -> dict:
    with connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM invoices WHERE id = ?", (invoice_id,))
        row = cursor.fetchone()
        if not row:
            raise ValueError("Invoice not found")
        try:
            current = dict(row)
        except (TypeError, ValueError):
            current = {}
        payload = data.model_dump(exclude_unset=True)
        extra_fields = {}
        if "subtotal" in payload or "tax_rate" in payload:
            subtotal = payload.get("subtotal", current.get("subtotal"))
            tax_rate = payload.get("tax_rate", current.get("tax_rate"))
            subtotal = 0.0 if subtotal is None else float(subtotal)
            tax_rate = 14.0 if tax_rate is None else float(tax_rate)
            tax = subtotal * (tax_rate / 100)
            extra_fields = {"tax_amount": tax, "total": subtotal + tax}
        if not execute_update(
            conn=conn,
            table_name="invoices",
            record_id=invoice_id,
            data=data,
            coerce_fields={
                "items": lambda v: json.dumps([i.model_dump() for i in v]) if isinstance(v, list) else v,
            },
            extra_fields=extra_fields,
        ):
            return {"message": "No changes"}
        log_audit(
            current_user=current_user,
            data=AuditLogCreate(action="update", entity_type="invoice", entity_id=invoice_id),
        )
        return {"message": "Invoice updated successfully"}


def validate_invoice(invoice_id: int, current_user: dict) -> dict:
    with connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM invoices WHERE id = ?", (invoice_id,))
        row = cursor.fetchone()
        if not row:
            raise ValueError("Invoice not found")
        if not execute_update(
            conn=conn,
            table_name="invoices",
            record_id=invoice_id,
            data=None,
            extra_fields={"status": "validated"},
        ):
            return {"message": "No changes"}
        log_audit(
            current_user=current_user,
            data=AuditLogCreate(action="validate", entity_type="invoice", entity_id=invoice_id),
        )
        return {"message": "Invoice validated successfully", "status": "validated"}


def cancel_invoice(invoice_id: int, current_user: dict) -> dict:
    with connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT status FROM invoices WHERE id = ?", (invoice_id,))
        row = cursor.fetchone()
        if not row:
            raise ValueError("Invoice not found")
        if dict(row)["status"] == "cancelled":
            raise ValueError("Invoice already cancelled")
        if not execute_update(
            conn=conn,
            table_name="invoices",
            record_id=invoice_id,
            data=None,
            extra_fields={"status": "cancelled"},
        ):
            return {"message": "No changes"}
        log_audit(
            current_user=current_user,
            data=AuditLogCreate(action="cancel", entity_type="invoice", entity_id=invoice_id),
        )
        return {"message": "Invoice cancelled successfully"}


def get_invoice_status(invoice_id: int) -> dict:
    with connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM invoices WHERE id = ?", (invoice_id,))
        row = cursor.fetchone()
        if not row:
            raise ValueError("Invoice not found")
        return _invoice_row_to_response(dict(row))
