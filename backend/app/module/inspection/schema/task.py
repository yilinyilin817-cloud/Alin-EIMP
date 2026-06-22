from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class TaskListQuery(BaseModel):
    page: int = 1
    page_size: int = 20
    status: Optional[str] = None
    equipment_id: Optional[int] = None
    assigned_to: Optional[int] = None


class InspectionTaskResponse(BaseModel):
    id: int
    plan_id: Optional[int]
    equipment_id: int
    assigned_to: int
    scheduled_date: datetime
    scheduled_time_start: Optional[datetime]
    status: str
    priority: str
    started_at: Optional[datetime]
    completed_at: Optional[datetime]
    created_at: datetime

    class Config:
        from_attributes = True