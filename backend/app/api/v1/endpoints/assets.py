from fastapi import APIRouter, Depends, HTTPException, Query
from motor.motor_asyncio import AsyncIOMotorDatabase
from typing import Optional
from app.database import get_db
from app.utils.auth import get_current_user
from app.controllers.asset_controller import AssetController
from app.models.schemas.asset import AssetCreateSchema, AssetUpdateSchema, AssetListParams

router = APIRouter(prefix="/assets", tags=["Assets"])


@router.post("")
async def create_asset(
    body: AssetCreateSchema,
    db: AsyncIOMotorDatabase = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    controller = AssetController(db)
    return await controller.create_asset(body, current_user)


@router.get("")
async def list_assets(
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
    status: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    location: Optional[str] = Query(None),
    search: Optional[str] = Query(None),
    db: AsyncIOMotorDatabase = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    params = AssetListParams(
        page=page,
        limit=limit,
        status=status,
        category=category,
        location=location,
        search=search,
    )
    controller = AssetController(db)
    return await controller.list_assets(params, current_user)


@router.get("/{asset_id}")
async def get_asset(
    asset_id: str,
    db: AsyncIOMotorDatabase = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    controller = AssetController(db)
    return await controller.get_asset(asset_id, current_user)


@router.put("/{asset_id}")
async def update_asset(
    asset_id: str,
    body: AssetUpdateSchema,
    db: AsyncIOMotorDatabase = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    controller = AssetController(db)
    return await controller.update_asset(asset_id, body, current_user)


# --- UC-03 Stub: Assign/Return Asset ---
@router.post("/{asset_id}/assign")
async def assign_asset(asset_id: str):
    raise HTTPException(
        status_code=501,
        detail="Not implemented — reserved for candidate assessment",
    )


@router.post("/{asset_id}/return")
async def return_asset(asset_id: str):
    raise HTTPException(
        status_code=501,
        detail="Not implemented — reserved for candidate assessment",
    )


# --- UC-04 Stub: Asset Audit Report ---
@router.get("/reports/audit")
async def asset_audit_report():
    raise HTTPException(
        status_code=501,
        detail="Not implemented — reserved for candidate assessment",
    )
