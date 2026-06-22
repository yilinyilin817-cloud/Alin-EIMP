from fastapi import APIRouter

from app.core.response import ApiResponse
from app.module.statistics.crud.stats_crud import StatsCRUD
from app.module.statistics.schema.dashboard import (
    DashboardStats, TaskTrendResponse, TaskTrendPoint,
    AbnormalityByType, EquipmentByStatus, MonthlyCompletion,
)

router = APIRouter(prefix="/statistics", tags=["统计分析"])


@router.get("/dashboard", response_model=ApiResponse[DashboardStats])
async def get_dashboard_stats():
    (today_task_count, today_completed, week_completion_rate, pending_abnormalities, equipment_health_rate, total_equipment) = await StatsCRUD.get_dashboard_stats()
    return ApiResponse(
        data=DashboardStats(
            today_task_count=today_task_count,
            today_completed=today_completed,
            week_completion_rate=week_completion_rate,
            pending_abnormalities=pending_abnormalities,
            equipment_health_rate=equipment_health_rate,
            total_equipment=total_equipment,
        )
    )


@router.get("/task-trends", response_model=ApiResponse[TaskTrendResponse])
async def get_task_trends():
    points_data = await StatsCRUD.get_task_trends()
    points = [TaskTrendPoint(**p) for p in points_data]
    return ApiResponse(data=TaskTrendResponse(points=points))


@router.get("/abnormality-distribution", response_model=ApiResponse[list[AbnormalityByType]])
async def get_abnormality_distribution():
    data = await StatsCRUD.get_abnormality_distribution()
    result = [AbnormalityByType(**d) for d in data]
    return ApiResponse(data=result)


@router.get("/equipment-status", response_model=ApiResponse[list[EquipmentByStatus]])
async def get_equipment_by_status():
    data = await StatsCRUD.get_equipment_by_status()
    result = [EquipmentByStatus(**d) for d in data]
    return ApiResponse(data=result)


@router.get("/inspection-completion", response_model=ApiResponse[list[MonthlyCompletion]])
async def get_monthly_completion():
    data = await StatsCRUD.get_monthly_completion()
    result = [MonthlyCompletion(**d) for d in data]
    return ApiResponse(data=result)
