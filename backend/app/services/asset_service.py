from app.dao.asset_dao import AssetDAO
from app.exceptions import (
    ResourceNotFoundException,
    DuplicateResourceException,
    ConflictException,
    ValidationException,
    ForbiddenException,
)
from app.models.domain.asset import VALID_STATUS_TRANSITIONS
from app.utils.id_generator import generate_asset_tag
from app.utils.date_utils import utc_now
from app.logger import get_logger

logger = get_logger(__name__)


class AssetService:
    def __init__(self, dao: AssetDAO):
        self.dao = dao

    async def create_asset(self, data: dict, user: dict) -> dict:
        role = user.get("role", "")
        if role not in ("admin", "it_manager"):
            raise ForbiddenException("register assets — only admin or it_manager allowed")

        logger.info(f"Creating asset | user={user['_id']} name={data['name']}")

        # Check serial_number uniqueness
        existing = await self.dao.find_by_serial_number(data["serial_number"])
        if existing:
            raise DuplicateResourceException("serial_number", data["serial_number"])

        # Generate unique asset_tag
        asset_tag = generate_asset_tag()
        while await self.dao.find_by_asset_tag_exists(asset_tag):
            asset_tag = generate_asset_tag()

        now = utc_now()
        asset_doc = {
            "asset_tag": asset_tag,
            "name": data["name"],
            "category": data["category"],
            "serial_number": data["serial_number"],
            "brand": data["brand"],
            "model": data["model"],
            "purchase_date": data["purchase_date"],
            "purchase_cost": data["purchase_cost"],
            "warranty_expiry": data.get("warranty_expiry"),
            "location": data["location"],
            "status": "available",
            "assigned_to": data.get("assigned_to"),
            "assigned_to_name": data.get("assigned_to_name"),
            "created_by": user["_id"],
            "created_by_name": user.get("name", ""),
            "version": 1,
            "created_at": now,
            "updated_at": now,
        }
        result = await self.dao.create(asset_doc)
        logger.info(f"Asset created | asset_tag={asset_tag}")
        return self._serialize(result)

    async def get_asset(self, asset_id: str) -> dict:
        logger.info(f"Fetching asset | id={asset_id}")
        asset = await self.dao.find_by_id(asset_id)
        if not asset:
            logger.warning(f"Asset not found | id={asset_id}")
            raise ResourceNotFoundException("Asset", asset_id)
        return self._serialize(asset)

    async def list_assets(
        self,
        page: int,
        limit: int,
        status: str | None = None,
        category: str | None = None,
        location: str | None = None,
        search: str | None = None,
    ) -> tuple[list[dict], int]:
        logger.info(f"Listing assets | page={page} limit={limit} status={status}")
        filter_dict: dict = {}
        if status:
            filter_dict["status"] = status
        if category:
            filter_dict["category"] = category
        if location:
            filter_dict["location"] = location
        if search:
            filter_dict["$or"] = [
                {"name": {"$regex": search, "$options": "i"}},
                {"asset_tag": {"$regex": search, "$options": "i"}},
                {"serial_number": {"$regex": search, "$options": "i"}},
            ]

        skip = (page - 1) * limit
        assets = await self.dao.find_many(filter_dict, skip, limit)
        total = await self.dao.count(filter_dict)
        return [self._serialize(a) for a in assets], total

    async def update_asset(self, asset_id: str, data: dict, user: dict) -> dict:
        role = user.get("role", "")
        if role not in ("admin", "it_manager"):
            raise ForbiddenException("update assets — only admin or it_manager allowed")

        logger.info(f"Updating asset | id={asset_id} user={user['_id']}")
        version = data.pop("version")
        existing = await self.dao.find_by_id(asset_id)
        if not existing:
            logger.warning(f"Asset not found for update | id={asset_id}")
            raise ResourceNotFoundException("Asset", asset_id)

        # Check serial_number uniqueness if being changed
        if "serial_number" in data and data["serial_number"]:
            if data["serial_number"] != existing.get("serial_number"):
                dup = await self.dao.find_by_serial_number(data["serial_number"])
                if dup:
                    raise DuplicateResourceException("serial_number", data["serial_number"])

        # Validate status transition if status is being changed
        if "status" in data and data["status"]:
            current_status = existing["status"]
            new_status = data["status"]
            allowed = VALID_STATUS_TRANSITIONS.get(current_status, [])
            if new_status not in allowed:
                msg = f"Cannot transition from '{current_status}' to '{new_status}'"
                logger.warning(f"Invalid status transition | {msg}")
                raise ValidationException(msg)

        update_data = {k: v for k, v in data.items() if v is not None}
        update_data["updated_at"] = utc_now()

        result = await self.dao.update(asset_id, version, update_data)
        if not result:
            logger.warning(f"Concurrent edit conflict | id={asset_id}")
            raise ConflictException(
                "Record was modified by another user. Please refresh and try again."
            )
        logger.info(f"Asset updated | id={asset_id}")
        return self._serialize(result)

    @staticmethod
    def _serialize(doc: dict) -> dict:
        doc["_id"] = str(doc["_id"])
        if doc.get("created_at"):
            doc["created_at"] = doc["created_at"].isoformat()
        if doc.get("updated_at"):
            doc["updated_at"] = doc["updated_at"].isoformat()
        return doc
