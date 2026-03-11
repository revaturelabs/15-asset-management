from motor.motor_asyncio import AsyncIOMotorDatabase
from app.services.asset_service import AssetService
from app.dao.asset_dao import AssetDAO
from app.models.schemas.asset import AssetCreateSchema, AssetUpdateSchema, AssetListParams
from app.utils.response_utils import success_response, paginated_response
from app.logger import get_logger

logger = get_logger(__name__)


class AssetController:
    def __init__(self, db: AsyncIOMotorDatabase):
        dao = AssetDAO(db)
        self.service = AssetService(dao)

    async def create_asset(self, data: AssetCreateSchema, user: dict) -> dict:
        logger.info(f"Controller: create_asset | user={user['_id']}")
        asset = await self.service.create_asset(data.model_dump(), user)
        return success_response(asset, "Asset registered successfully")

    async def get_asset(self, asset_id: str, user: dict) -> dict:
        logger.info(f"Controller: get_asset | id={asset_id} user={user['_id']}")
        asset = await self.service.get_asset(asset_id)
        return success_response(asset)

    async def list_assets(self, params: AssetListParams, user: dict) -> dict:
        logger.info(f"Controller: list_assets | user={user['_id']} page={params.page}")
        assets, total = await self.service.list_assets(
            page=params.page,
            limit=params.limit,
            status=params.status,
            category=params.category,
            location=params.location,
            search=params.search,
        )
        return paginated_response(assets, total, params.page, params.limit)

    async def update_asset(
        self, asset_id: str, data: AssetUpdateSchema, user: dict
    ) -> dict:
        logger.info(f"Controller: update_asset | id={asset_id} user={user['_id']}")
        asset = await self.service.update_asset(asset_id, data.model_dump(), user)
        return success_response(asset, "Asset updated successfully")
