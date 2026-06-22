from datetime import datetime
from typing import Optional, List, Dict
from pydantic import BaseModel


class RecordListQuery(BaseModel):
    page: int = 1
    page_size: int = 20
    task_id: Optional[int] = None
    equipment_id: Optional[int] = None


class InspectionRecordCreate(BaseModel):
    task_id: int
    equipment_id: int
    inspector_id: int
    check_results: List[Dict]
    abnormal_items: Optional[List[Dict]] = None
    photo_urls: Optional[List[str]] = None
    notes: Optional[str] = None
    is_normal: bool = True


class InspectionRecordResponse(BaseModel):
    id: int
    task_id: int
    equipment_id: int
    inspector_id: int
    check_results: List[Dict]
    abnormal_items: Optional[List[Dict]]
    photo_urls: List[str]
    notes: Optional[str]
    is_normal: bool
    submitted_at: datetime

    class Config:
        from_attributes = True