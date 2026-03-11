from pydantic import BaseModel, Field
from typing import Optional


class AssetCreateSchema(BaseModel):
    name: str = Field(..., min_length=1, max_length=200)
    category: str = Field(..., pattern="^(laptop|monitor|keyboard|mouse|phone|tablet|printer|other)$")
    serial_number: str = Field(..., min_length=1, max_length=100)
    brand: str = Field(..., min_length=1, max_length=100)
    model: str = Field(..., min_length=1, max_length=100)
    purchase_date: str = Field(..., min_length=1)
    purchase_cost: float = Field(..., ge=0)
    warranty_expiry: Optional[str] = None
    location: str = Field(..., pattern="^(office_floor_1|office_floor_2|warehouse|remote)$")
    assigned_to: Optional[str] = None
    assigned_to_name: Optional[str] = None


class AssetUpdateSchema(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=200)
    category: Optional[str] = Field(None, pattern="^(laptop|monitor|keyboard|mouse|phone|tablet|printer|other)$")
    serial_number: Optional[str] = Field(None, min_length=1, max_length=100)
    brand: Optional[str] = Field(None, min_length=1, max_length=100)
    model: Optional[str] = Field(None, min_length=1, max_length=100)
    purchase_date: Optional[str] = None
    purchase_cost: Optional[float] = Field(None, ge=0)
    warranty_expiry: Optional[str] = None
    location: Optional[str] = Field(None, pattern="^(office_floor_1|office_floor_2|warehouse|remote)$")
    status: Optional[str] = Field(None, pattern="^(available|assigned|in_repair|retired|lost)$")
    assigned_to: Optional[str] = None
    assigned_to_name: Optional[str] = None
    version: int


class AssetListParams(BaseModel):
    page: int = Field(1, ge=1)
    limit: int = Field(10, ge=1, le=100)
    status: Optional[str] = None
    category: Optional[str] = None
    location: Optional[str] = None
    search: Optional[str] = None
