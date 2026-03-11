import pytest
import time

_ts = int(time.time() * 1000)


@pytest.mark.asyncio
async def test_create_asset_success(client, auth_headers):
    payload = {
        "name": "Test Monitor",
        "category": "monitor",
        "serial_number": f"SN-MON-TEST-{_ts}",
        "brand": "Samsung",
        "model": "Odyssey G7",
        "purchase_date": "2026-03-01",
        "purchase_cost": 699.99,
        "warranty_expiry": "2029-03-01",
        "location": "office_floor_1",
    }
    response = await client.post(
        "/api/v1/assets", json=payload, headers=auth_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert "asset_tag" in data["data"]
    assert data["data"]["status"] == "available"
    assert data["data"]["serial_number"] == f"SN-MON-TEST-{_ts}"


@pytest.mark.asyncio
async def test_create_asset_missing_name(client, auth_headers):
    payload = {
        "category": "monitor",
        "serial_number": f"SN-MON-TEST-{_ts}-2",
        "brand": "Samsung",
        "model": "Odyssey G7",
        "purchase_date": "2026-03-01",
        "purchase_cost": 699.99,
        "location": "office_floor_1",
    }
    response = await client.post(
        "/api/v1/assets", json=payload, headers=auth_headers
    )
    assert response.status_code == 422


@pytest.mark.asyncio
async def test_create_asset_duplicate_serial(client, auth_headers):
    # First create
    first_payload = {
        "name": "First Monitor",
        "category": "monitor",
        "serial_number": f"SN-DUP-TEST-{_ts}",
        "brand": "Samsung",
        "model": "Odyssey G7",
        "purchase_date": "2026-03-01",
        "purchase_cost": 699.99,
        "location": "office_floor_1",
    }
    resp1 = await client.post(
        "/api/v1/assets", json=first_payload, headers=auth_headers
    )
    assert resp1.status_code == 200

    # Duplicate create with same serial
    payload = {
        "name": "Another Monitor",
        "category": "monitor",
        "serial_number": f"SN-DUP-TEST-{_ts}",
        "brand": "Samsung",
        "model": "Odyssey G7",
        "purchase_date": "2026-03-01",
        "purchase_cost": 699.99,
        "location": "office_floor_1",
    }
    response = await client.post(
        "/api/v1/assets", json=payload, headers=auth_headers
    )
    assert response.status_code == 409
    data = response.json()
    assert data["error_code"] == "DUPLICATE_RESOURCE"


@pytest.mark.asyncio
async def test_create_asset_forbidden_for_employee(client, employee_auth_headers):
    payload = {
        "name": "Employee Laptop",
        "category": "laptop",
        "serial_number": f"SN-EMP-TEST-{_ts}",
        "brand": "HP",
        "model": "EliteBook 850",
        "purchase_date": "2026-03-01",
        "purchase_cost": 1500.00,
        "location": "office_floor_2",
    }
    response = await client.post(
        "/api/v1/assets", json=payload, headers=employee_auth_headers
    )
    assert response.status_code == 403


@pytest.mark.asyncio
async def test_list_assets_success(client, auth_headers):
    response = await client.get("/api/v1/assets", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert "pagination" in data


@pytest.mark.asyncio
async def test_list_assets_with_filter(client, auth_headers):
    response = await client.get(
        "/api/v1/assets?status=available&category=monitor", headers=auth_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True


@pytest.mark.asyncio
async def test_get_asset_not_found(client, auth_headers):
    response = await client.get(
        "/api/v1/assets/000000000000000000000000", headers=auth_headers
    )
    assert response.status_code == 404
    data = response.json()
    assert data["success"] is False
    assert data["error_code"] == "RESOURCE_NOT_FOUND"


@pytest.mark.asyncio
async def test_get_asset_success(client, auth_headers, sample_asset):
    asset_id = str(sample_asset["_id"])
    response = await client.get(
        f"/api/v1/assets/{asset_id}", headers=auth_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["data"]["asset_tag"] == sample_asset["asset_tag"]


@pytest.mark.asyncio
async def test_stub_assign_returns_501(client, auth_headers):
    response = await client.post(
        "/api/v1/assets/fakeid/assign", headers=auth_headers
    )
    assert response.status_code == 501


@pytest.mark.asyncio
async def test_stub_return_returns_501(client, auth_headers):
    response = await client.post(
        "/api/v1/assets/fakeid/return", headers=auth_headers
    )
    assert response.status_code == 501


@pytest.mark.asyncio
async def test_unauthenticated_request_returns_error(client):
    response = await client.get("/api/v1/assets")
    assert response.status_code in [403, 422]
