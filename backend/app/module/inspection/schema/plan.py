from datetime import date, datetime
from typing import Optional, List, Dict
from pydantic import BaseModel, Field, field_validator


class PlanListQuery(BaseModel):
    page: int = Field(1, ge=1)
    page_size: int = Field(20, ge=1, le=100)
    type: Optional[str] = None
    status: Optional[str] = None
    keyword: Optional[str] = None


class InspectionPlanBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    plan_type: str
    equipment_ids: List[int] = Field(..., min_length=1)
    check_item_ids: List[int] = Field(..., min_length=1)
    inspectors: List[int] = Field(..., min_length=1)
    start_date: date
    end_date: Optional[date] = None
    frequency: Optional[Dict] = None

    @field_validator("plan_type")
    @classmethod
    def validate_type(cls, v):
        allowed = {"daily", "weekly", "monthly", "custom", "temporary"}
        if v not in allowed:
            raise ValueError(f"plan_type 必须是 {allowed} 之一")
        return v


class InspectionPlanCreate(InspectionPlanBase):
    pass


class InspectionPlanUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None
    inspectors: Optional[List[int]] = None


class InspectionPlanResponse(InspectionPlanBase):
    id: int
    status: str
    created_by: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True