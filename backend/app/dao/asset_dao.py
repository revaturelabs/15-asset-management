from motor.motor_asyncio import AsyncIOMotorDatabase
from bson import ObjectId
from pymongo import ReturnDocument


class AssetDAO:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.collection = db.assets

    async def create(self, data: dict) -> dict:
        result = await self.collection.insert_one(data)
        data["_id"] = result.inserted_id
        return data

    async def find_by_id(self, asset_id: str) -> dict | None:
        return await self.collection.find_one({"_id": ObjectId(asset_id)})

    async def find_by_asset_tag(self, asset_tag: str) -> dict | None:
        return await self.collection.find_one({"asset_tag": asset_tag})

    async def find_by_serial_number(self, serial_number: str) -> dict | None:
        return await self.collection.find_one({"serial_number": serial_number})

    async def update(self, asset_id: str, version: int, data: dict) -> dict | None:
        return await self.collection.find_one_and_update(
            {"_id": ObjectId(asset_id), "version": version},
            {"$set": data, "$inc": {"version": 1}},
            return_document=ReturnDocument.AFTER,
        )

    async def find_many(self, filter_dict: dict, skip: int, limit: int) -> list[dict]:
        cursor = (
            self.collection.find(filter_dict)
            .sort("created_at", -1)
            .skip(skip)
            .limit(limit)
        )
        return await cursor.to_list(length=limit)

    async def count(self, filter_dict: dict) -> int:
        return await self.collection.count_documents(filter_dict)

    async def find_by_asset_tag_exists(self, asset_tag: str) -> bool:
        doc = await self.collection.find_one(
            {"asset_tag": asset_tag}, {"_id": 1}
        )
        return doc is not None
