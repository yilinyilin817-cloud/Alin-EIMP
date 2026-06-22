from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field


class EquipmentListQuery(BaseModel):
    page: int = Field(1, ge=1)
    page_size: int = Field(20, ge=1, le=100)
    category_id: Optional[int] = None
    status: Optional[str] = None
    keyword: Optional[str] = None


class EquipmentCreate(BaseModel):
    code: str = Field(..., min_length=1, max_length=50)
    name: str = Field(..., min_length=1, max_length=100)
    category_id: int
    department_id: Optional[int] = None
    location: Optional[str] = None
    model: Optional[str] = None
    manufacturer: Optional[str] = None
    status: Optional[str] = None
    importance_level: Optional[str] = None
    description: Optional[str] = None


class EquipmentUpdate(BaseModel):
    name: Optional[str] = None
    location: Optional[str] = None
    status: Optional[str] = None
    description: Optional[str] = None


class EquipmentResponse(BaseModel):
    id: int
    code: str
    name: str
    category_id: int
    department_id: Optional[int]
    location: Optional[str]
    model: Optional[str]
    manufacturer: Optional[str]
    status: str
    importance_level: str
    qrcode_url: Optional[str]
    photo_urls: List[str]
    description: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True