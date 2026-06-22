from datetime import datetime
from typing import Optional, Any
from pydantic import BaseModel, field_validator


class NotificationResponse(BaseModel):
    id: int
    type: str
    level: str
    title: str
    content: Optional[str] = None
    data: Optional[Any] = None
    is_read: bool
    read_at: Optional[datetime] = None
    sent_at: datetime
    created_at: datetime

    class Config:
        from_attributes = True


class NotificationUpdate(BaseModel):
    is_read: bool = True


class UnreadCountResponse(BaseModel):
    count: int = 0


class NotificationCreate(BaseModel):
    user_id: int
    type: str
    level: str = "info"
    title: str
    content: Optional[str] = None
    data: Optional[dict] = None
