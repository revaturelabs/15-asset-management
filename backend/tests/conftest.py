import pytest
import pytest_asyncio
import time
from httpx import AsyncClient, ASGITransport
from motor.motor_asyncio import AsyncIOMotorClient
import bcrypt
from datetime import datetime, timezone
from app.main import app
from app.database import get_db
from app.utils.auth import create_access_token

TEST_MONGO_URI = "mongodb://localhost:27017"
TEST_DB_NAME = "asset_management_test_db"

_ts = int(time.time() * 1000)


@pytest_asyncio.fixture
async def test_db():
    client = AsyncIOMotorClient(TEST_MONGO_URI)
    db = client[TEST_DB_NAME]
    await db.users.drop()
    await db.assets.drop()
    yield db
    await db.users.drop()
    await db.assets.drop()
    client.close()


@pytest_asyncio.fixture
async def admin_user(test_db):
    now = datetime.now(timezone.utc)
    user_doc = {
        "name": "Test Admin",
        "email": f"testadmin_{_ts}@test.com",
        "password": bcrypt.hashpw("Admin@123".encode("utf-8"), bcrypt.gensalt(rounds=12)).decode("utf-8"),
        "role": "admin",
        "created_at": now,
        "updated_at": now,
    }
    result = await test_db.users.insert_one(user_doc)
    user_doc["_id"] = result.inserted_id
    return user_doc


@pytest_asyncio.fixture
async def employee_user(test_db):
    now = datetime.now(timezone.utc)
    user_doc = {
        "name": "Test Employee",
        "email": f"testemployee_{_ts}@test.com",
        "password": bcrypt.hashpw("User@123".encode("utf-8"), bcrypt.gensalt(rounds=12)).decode("utf-8"),
        "role": "employee",
        "created_at": now,
        "updated_at": now,
    }
    result = await test_db.users.insert_one(user_doc)
    user_doc["_id"] = result.inserted_id
    return user_doc


@pytest_asyncio.fixture
async def auth_headers(admin_user):
    token = create_access_token(
        {"sub": str(admin_user["_id"]), "role": admin_user["role"]}
    )
    return {"Authorization": f"Bearer {token}"}


@pytest_asyncio.fixture
async def employee_auth_headers(employee_user):
    token = create_access_token(
        {"sub": str(employee_user["_id"]), "role": employee_user["role"]}
    )
    return {"Authorization": f"Bearer {token}"}


@pytest_asyncio.fixture
async def client(test_db):
    async def override_get_db():
        return test_db

    app.dependency_overrides[get_db] = override_get_db
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac
    app.dependency_overrides.clear()


@pytest_asyncio.fixture
async def sample_asset(test_db, admin_user):
    now = datetime.now(timezone.utc)
    asset = {
        "asset_tag": f"AST-TEST-{_ts}",
        "name": "Sample Test Laptop",
        "category": "laptop",
        "serial_number": f"SN-TEST-{_ts}",
        "brand": "Dell",
        "model": "Latitude 5540",
        "purchase_date": "2026-01-01",
        "purchase_cost": 1200.00,
        "warranty_expiry": "2029-01-01",
        "location": "office_floor_1",
        "status": "available",
        "assigned_to": None,
        "assigned_to_name": None,
        "created_by": str(admin_user["_id"]),
        "created_by_name": "Test Admin",
        "version": 1,
        "created_at": now,
        "updated_at": now,
    }
    result = await test_db.assets.insert_one(asset)
    asset["_id"] = result.inserted_id
    return asset
