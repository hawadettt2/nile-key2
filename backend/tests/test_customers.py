import io
import uuid

import pytest


def _unique_credentials(role: str = "customer") -> dict:
    unique_id = str(uuid.uuid4())[:8]
    return {
        "email": f"test_{unique_id}@example.com",
        "username": f"test_user_{unique_id}",
        "full_name": "Test User",
        "password": "TestPassword123!",
    }


def _register_and_login(client, role: str = "customer") -> tuple[dict, str]:
    user = _unique_credentials(role=role)
    if "role" in user:
        del user["role"]
    reg_resp = client.post("/api/v1/auth/register", json=user)
    assert reg_resp.status_code == 200
    user_id = reg_resp.json().get("user_id") or reg_resp.json().get("id")
    owner_resp = client.post("/api/v1/auth/login", json={
        "username": "owner",
        "password": "TestOwnerPass123!"
    })
    assert owner_resp.status_code == 200
    client.post(f"/api/v1/users/{user_id}/approve?role={role}", json={})
    response = client.post("/api/v1/auth/login", json={
        "username": user["username"],
        "password": user["password"],
    })
    token = response.json()["access_token"]
    return user, token


def test_list_customers_authorized(client):
    _, token = _register_and_login(client)
    response = client.get("/api/v1/customers/", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_list_customers_unauthorized(client):
    response = client.get("/api/v1/customers/")
    assert response.status_code == 401


def test_get_customer_authorized(client):
    _, token = _register_and_login(client, role="owner")
    create_resp = client.post("/api/v1/customers/", json={
        "name": "Test Customer",
        "name_en": "Test Customer EN",
        "country": "Egypt",
    }, headers={"Authorization": f"Bearer {token}"})
    customer_id = create_resp.json()["id"]
    response = client.get(f"/api/v1/customers/{customer_id}", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    assert response.json()["id"] == customer_id


def test_get_customer_not_found(client):
    _, token = _register_and_login(client)
    response = client.get("/api/v1/customers/999999", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 404
    assert "Customer not found" in response.json().get("detail", "")


def test_create_customer_with_owner_role(client):
    _, token = _register_and_login(client, role="owner")
    response = client.post("/api/v1/customers/", json={
        "name": "Test Customer",
        "name_en": "Test Customer EN",
        "country": "Egypt",
    }, headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    data = response.json()
    assert "id" in data
    assert data["message"] == "Customer created successfully"


def test_create_customer_with_staff_role_forbidden(client):
    _, token = _register_and_login(client, role="staff")
    response = client.post("/api/v1/customers/", json={
        "name": "Test Customer",
        "name_en": "Test Customer EN",
        "country": "Egypt",
    }, headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 403
    assert "Insufficient permissions" in response.json().get("detail", "")


def test_update_customer_with_manager_role(client):
    _, token = _register_and_login(client, role="manager")
    create_resp = client.post("/api/v1/customers/", json={
        "name": "Test Customer",
        "name_en": "Test Customer EN",
        "country": "Egypt",
    }, headers={"Authorization": f"Bearer {token}"})
    customer_id = create_resp.json()["id"]
    response = client.put(f"/api/v1/customers/{customer_id}", json={
        "name": "Updated Customer",
    }, headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    assert "Customer updated successfully" in response.json().get("message", "")


def test_delete_customer_with_owner_role(client):
    _, token = _register_and_login(client, role="owner")
    create_resp = client.post("/api/v1/customers/", json={
        "name": "Test Customer",
        "name_en": "Test Customer EN",
        "country": "Egypt",
    }, headers={"Authorization": f"Bearer {token}"})
    customer_id = create_resp.json()["id"]
    response = client.delete(f"/api/v1/customers/{customer_id}", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    assert "deleted" in response.json().get("message", "").lower()


def test_import_customers_with_sales_role(client):
    _, token = _register_and_login(client, role="sales")
    csv_content = "name,name_en,country,email\nImport Customer,Import Customer EN,Egypt,import@example.com\n"
    response = client.post(
        "/api/v1/customers/import",
        files={"file": ("customers.csv", csv_content, "text/csv")},
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert "count" in data


def test_create_customer_without_english_name_returns_400(client):
    _, token = _register_and_login(client, role="owner")
    response = client.post("/api/v1/customers/", json={
        "name": "Test Customer",
        "country": "Egypt",
    }, headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 400
    assert "name_en" in response.json().get("detail", "")


def test_create_customer_without_arabic_name_returns_400(client):
    _, token = _register_and_login(client, role="owner")
    response = client.post("/api/v1/customers/", json={
        "name": "",
        "name_en": "Test Customer EN",
        "country": "Egypt",
    }, headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 400
    assert "name" in response.json().get("detail", "")


def test_create_customer_with_empty_english_name_returns_400(client):
    _, token = _register_and_login(client, role="owner")
    response = client.post("/api/v1/customers/", json={
        "name": "Test Customer",
        "name_en": "",
        "country": "Egypt",
    }, headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 400
    assert "name_en" in response.json().get("detail", "")


def test_create_customer_with_both_names_succeeds(client):
    _, token = _register_and_login(client, role="owner")
    response = client.post("/api/v1/customers/", json={
        "name": "Test Customer",
        "name_en": "Test Customer EN",
        "country": "Egypt",
    }, headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    assert response.json().get("message") == "Customer created successfully"


def test_customer_products_and_evidence_api(client):
    _, token = _register_and_login(client, role="owner")
    headers = {"Authorization": f"Bearer {token}"}
    cid = client.post("/api/v1/customers/", json={"name": "Prod Co", "name_en": "Prod Co EN", "country": "Egypt"}, headers=headers).json()["id"]

    pid = client.post(f"/api/v1/customers/{cid}/products", json={"product_description": "Widget", "hs_code": "9999"}, headers=headers).json()["id"]
    prods = client.get(f"/api/v1/customers/{cid}/products", headers=headers)
    assert prods.status_code == 200 and any(p["id"] == pid for p in prods.json())

    eid = client.post(f"/api/v1/customers/{cid}/evidence", json={"evidence_type": "note", "evidence_data": {"a": 1}}, headers=headers).json()["id"]
    evs = client.get(f"/api/v1/customers/{cid}/evidence", headers=headers)
    assert evs.status_code == 200 and any(e["id"] == eid for e in evs.json())

    delete = client.delete(f"/api/v1/customers/{cid}/products/{pid}", headers=headers)
    assert delete.status_code == 200


def test_customer_import_flow_api(client):
    _, token = _register_and_login(client, role="owner")
    headers = {"Authorization": f"Bearer {token}"}
    csv = "name,name_en,country\nImp Co,Imp Co EN,Egypt\n"

    prev = client.post("/api/v1/customers/import/preview", files={"file": ("c.csv", csv, "text/csv")}, headers=headers)
    assert prev.status_code == 200
    bid = prev.json()["batch_id"]

    review = client.post("/api/v1/customers/import/review", json={"batch_id": bid, "field_mapping": {}}, headers=headers)
    assert review.status_code == 200
    assert review.json()["can_confirm"] is True

    confirm = client.post("/api/v1/customers/import/confirm", json={"batch_id": bid, "field_mapping": {}, "duplicate_policy": "create_new"}, headers=headers)
    assert confirm.status_code == 200
    assert confirm.json()["imported"] == 1

    batches = client.get("/api/v1/customers/source-batches", headers=headers)
    assert batches.status_code == 200
    assert any(b["id"] == bid and b["status"] == "confirmed" for b in batches.json())

    csv2 = "name,name_en,country\nCancel Co,Cancel Co EN,Egypt\n"
    prev2 = client.post("/api/v1/customers/import/preview", files={"file": ("c2.csv", csv2, "text/csv")}, headers=headers)
    bid2 = prev2.json()["batch_id"]
    cancel = client.post(f"/api/v1/customers/import/cancel?batch_id={bid2}", headers=headers)
    assert cancel.status_code == 200


def test_customer_countries_and_check_source_api(client):
    _, token = _register_and_login(client, role="owner")
    headers = {"Authorization": f"Bearer {token}"}
    client.post("/api/v1/customers/", json={"name": "Check Co", "name_en": "Check Co EN", "country": "Egypt"}, headers=headers)

    countries = client.get("/api/v1/customers/countries", headers=headers)
    assert countries.status_code == 200 and "Egypt" in countries.json()

    check = client.get("/api/v1/customers/check-source", params={"company_name": "Check Co"}, headers=headers)
    assert check.status_code == 200 and check.json()["exists"] is True
