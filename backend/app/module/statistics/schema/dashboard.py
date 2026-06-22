from datetime import datetime, date
from typing import List, Optional
from pydantic import BaseModel


class DashboardStats(BaseModel):
    today_task_count: int = 0
    today_completed: int = 0
    week_completion_rate: float = 0.0
    pending_abnormalities: int = 0
    equipment_health_rate: float = 0.0
    total_equipment: int = 0


class TaskTrendPoint(BaseModel):
    date: str
    completed: int = 0
    overdue: int = 0


class TaskTrendResponse(BaseModel):
    points: List[TaskTrendPoint] = []


class AbnormalityByType(BaseModel):
    abnormal_type: str
    count: int


class EquipmentByStatus(BaseModel):
    status: str
    count: int


class MonthlyCompletion(BaseModel):
    month: str
    completed: int
    total: int
    rate: float
