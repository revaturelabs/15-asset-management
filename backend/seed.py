import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import bcrypt
from datetime import datetime, timezone


MONGO_URI = "mongodb://localhost:27017"
MONGO_DB_NAME = "asset_management_db"

USERS = [
    {
        "name": "Admin User",
        "email": "admin@test.com",
        "password": "Admin@123",
        "role": "admin",
    },
    {
        "name": "IT Manager",
        "email": "manager@test.com",
        "password": "Manager@123",
        "role": "it_manager",
    },
    {
        "name": "Employee User",
        "email": "user@test.com",
        "password": "User@123",
        "role": "employee",
    },
]


async def seed():
    client = AsyncIOMotorClient(MONGO_URI)
    db = client[MONGO_DB_NAME]

    # Seed users
    user_ids = {}
    for user_data in USERS:
        existing = await db.users.find_one({"email": user_data["email"]})
        if existing:
            print(f"  User '{user_data['email']}' already exists, skipping.")
            user_ids[user_data["role"]] = str(existing["_id"])
            continue
        now = datetime.now(timezone.utc)
        doc = {
            "name": user_data["name"],
            "email": user_data["email"],
            "password": bcrypt.hashpw(user_data["password"].encode("utf-8"), bcrypt.gensalt(rounds=12)).decode("utf-8"),
            "role": user_data["role"],
            "created_at": now,
            "updated_at": now,
        }
        result = await db.users.insert_one(doc)
        user_ids[user_data["role"]] = str(result.inserted_id)
        print(f"  Created user: {user_data['email']} / {user_data['password']}")

    # Seed assets
    assets = [
        {
            "asset_tag": "AST-20260301-0001",
            "name": "MacBook Pro 16-inch",
            "category": "laptop",
            "serial_number": "SN-MBP-2026-001",
            "brand": "Apple",
            "model": "MacBook Pro 16 M3",
            "purchase_date": "2026-01-15",
            "purchase_cost": 2499.99,
            "warranty_expiry": "2029-01-15",
            "location": "office_floor_1",
            "status": "assigned",
            "assigned_to": user_ids.get("employee", ""),
            "assigned_to_name": "Employee User",
            "created_by": user_ids.get("admin", ""),
            "created_by_name": "Admin User",
            "version": 1,
        },
        {
            "asset_tag": "AST-20260301-0002",
            "name": "Dell UltraSharp 27 Monitor",
            "category": "monitor",
            "serial_number": "SN-DELL-2026-001",
            "brand": "Dell",
            "model": "U2723QE",
            "purchase_date": "2026-01-20",
            "purchase_cost": 619.99,
            "warranty_expiry": "2029-01-20",
            "location": "office_floor_1",
            "status": "available",
            "assigned_to": None,
            "assigned_to_name": None,
            "created_by": user_ids.get("admin", ""),
            "created_by_name": "Admin User",
            "version": 1,
        },
        {
            "asset_tag": "AST-20260302-0001",
            "name": "ThinkPad X1 Carbon",
            "category": "laptop",
            "serial_number": "SN-TP-2026-001",
            "brand": "Lenovo",
            "model": "ThinkPad X1 Carbon Gen 12",
            "purchase_date": "2026-02-01",
            "purchase_cost": 1899.00,
            "warranty_expiry": "2029-02-01",
            "location": "office_floor_2",
            "status": "in_repair",
            "assigned_to": None,
            "assigned_to_name": None,
            "created_by": user_ids.get("it_manager", ""),
            "created_by_name": "IT Manager",
            "version": 2,
        },
        {
            "asset_tag": "AST-20260302-0002",
            "name": "iPhone 15 Pro",
            "category": "phone",
            "serial_number": "SN-IPH-2026-001",
            "brand": "Apple",
            "model": "iPhone 15 Pro",
            "purchase_date": "2025-11-10",
            "purchase_cost": 999.00,
            "warranty_expiry": "2026-11-10",
            "location": "remote",
            "status": "assigned",
            "assigned_to": user_ids.get("it_manager", ""),
            "assigned_to_name": "IT Manager",
            "created_by": user_ids.get("admin", ""),
            "created_by_name": "Admin User",
            "version": 1,
        },
        {
            "asset_tag": "AST-20260303-0001",
            "name": "HP LaserJet Pro",
            "category": "printer",
            "serial_number": "SN-HP-2026-001",
            "brand": "HP",
            "model": "LaserJet Pro M404dn",
            "purchase_date": "2025-06-15",
            "purchase_cost": 349.99,
            "warranty_expiry": "2026-06-15",
            "location": "warehouse",
            "status": "retired",
            "assigned_to": None,
            "assigned_to_name": None,
            "created_by": user_ids.get("admin", ""),
            "created_by_name": "Admin User",
            "version": 2,
        },
    ]

    for asset in assets:
        existing = await db.assets.find_one({"asset_tag": asset["asset_tag"]})
        if existing:
            print(f"  Asset '{asset['asset_tag']}' already exists, skipping.")
            continue
        now = datetime.now(timezone.utc)
        asset["created_at"] = now
        asset["updated_at"] = now
        await db.assets.insert_one(asset)
        print(f"  Created asset: {asset['asset_tag']} — {asset['name']}")

    print("\n--- Seed Summary ---")
    print(f"Users: {await db.users.count_documents({})}")
    print(f"Assets: {await db.assets.count_documents({})}")
    print("Seed completed successfully.")

    client.close()


if __name__ == "__main__":
    asyncio.run(seed())
