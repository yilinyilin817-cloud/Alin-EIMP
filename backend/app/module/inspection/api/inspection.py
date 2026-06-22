from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.response import ApiResponse, PageResponse
from app.core.exceptions import NotFoundError
from app.module.inspection.crud.plan_crud import PlanCRUD
from app.module.inspection.crud.task_crud import TaskCRUD
from app.module.inspection.crud.record_crud import RecordCRUD
from app.module.inspection.schema.plan import (
    InspectionPlanCreate, InspectionPlanUpdate, InspectionPlanResponse, PlanListQuery,
)
from app.module.inspection.schema.task import (
    InspectionTaskResponse, TaskListQuery,
)
from app.module.inspection.schema.record import (
    InspectionRecordCreate, InspectionRecordResponse, RecordListQuery,
)

router = APIRouter(prefix="/inspection", tags=["点检管理"])


@router.get("/plans", response_model=ApiResponse[PageResponse[InspectionPlanResponse]])
async def list_plans(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    type: str = Query(None),
    status: str = Query(None),
    keyword: str = Query(None),
):
    query = PlanListQuery(page=page, page_size=page_size, type=type, status=status, keyword=keyword)
    plans, total = await PlanCRUD.paginate(query)
    return ApiResponse(data=PageResponse.from_query(plans, total, page, page_size))


@router.post("/plans", response_model=ApiResponse[InspectionPlanResponse], status_code=201)
async def create_plan(data: InspectionPlanCreate):
    plan = await PlanCRUD.create(data)
    return ApiResponse(data=plan)


@router.get("/plans/{plan_id}", response_model=ApiResponse[InspectionPlanResponse])
async def get_plan(plan_id: int):
    plan = await PlanCRUD.get(plan_id)
    if not plan:
        raise NotFoundError("点检计划不存在")
    return ApiResponse(data=plan)


@router.put("/plans/{plan_id}", response_model=ApiResponse[InspectionPlanResponse])
async def update_plan(plan_id: int, data: InspectionPlanUpdate):
    plan = await PlanCRUD.update(plan_id, data)
    if not plan:
        raise NotFoundError("点检计划不存在")
    return ApiResponse(data=plan)


@router.delete("/plans/{plan_id}", response_model=ApiResponse)
async def delete_plan(plan_id: int):
    success = await PlanCRUD.soft_delete(plan_id)
    if not success:
        raise NotFoundError("点检计划不存在")
    return ApiResponse(message="删除成功")


@router.get("/tasks", response_model=ApiResponse[PageResponse[InspectionTaskResponse]])
async def list_tasks(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    status: str = Query(None),
    equipment_id: int = Query(None),
    assigned_to: int = Query(None),
):
    tasks, total = await TaskCRUD.paginate(page, page_size, status, equipment_id, assigned_to)
    return ApiResponse(data=PageResponse.from_query(tasks, total, page, page_size))


@router.get("/tasks/{task_id}", response_model=ApiResponse[InspectionTaskResponse])
async def get_task(task_id: int):
    task = await TaskCRUD.get(task_id)
    if not task:
        raise NotFoundError("点检任务不存在")
    return ApiResponse(data=task)


@router.post("/records", response_model=ApiResponse[InspectionRecordResponse], status_code=201)
async def submit_record(data: InspectionRecordCreate):
    record = await RecordCRUD.create(data)
    return ApiResponse(data=record)


@router.get("/records", response_model=ApiResponse[PageResponse[InspectionRecordResponse]])
async def list_records(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    task_id: int = Query(None),
    equipment_id: int = Query(None),
):
    records, total = await RecordCRUD.paginate(page, page_size, task_id, equipment_id)
    return ApiResponse(data=PageResponse.from_query(records, total, page, page_size))