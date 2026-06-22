from datetime import datetime
from typing import Optional, List, Dict
from pydantic import BaseModel


class OrderListQuery(BaseModel):
    page: int = 1
    page_size: int = 20
    status: Optional[str] = None
    priority: Optional[str] = None
    equipment_id: Optional[int] = None


class RepairOrderCreate(BaseModel):
    equipment_id: int
    title: str
    description: Optional[str] = None
    priority: Optional[str] = None
    created_by: int


class RepairOrderUpdate(BaseModel):
    status: Optional[str] = None
    assigned_to: Optional[int] = None
    solution: Optional[str] = None


class RepairOrderResponse(BaseModel):
    id: int
    order_no: str
    equipment_id: int
    title: str
    description: Optional[str]
    priority: str
    status: str
    created_by: int
    assigned_to: Optional[int]
    created_at: datetime

    class Config:
        from_attributes = True