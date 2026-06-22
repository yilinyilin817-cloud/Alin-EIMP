from fastapi import APIRouter, Query
from app.core.response import ApiResponse, PageResponse
from app.core.exceptions import NotFoundError
from app.module.repair.crud.order_crud import OrderCRUD
from app.module.repair.schema.order import (
    RepairOrderCreate, RepairOrderUpdate, RepairOrderResponse, OrderListQuery,
)

router = APIRouter(prefix="/repair", tags=["维修管理"])


@router.get("/orders", response_model=ApiResponse[PageResponse[RepairOrderResponse]])
async def list_orders(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    status: str = Query(None),
    priority: str = Query(None),
    equipment_id: int = Query(None),
):
    orders, total = await OrderCRUD.paginate(page, page_size, status, priority, equipment_id)
    return ApiResponse(data=PageResponse.from_query(orders, total, page, page_size))


@router.post("/orders", response_model=ApiResponse[RepairOrderResponse], status_code=201)
async def create_order(data: RepairOrderCreate):
    order = await OrderCRUD.create(data)
    return ApiResponse(data=order)


@router.get("/orders/{order_id}", response_model=ApiResponse[RepairOrderResponse])
async def get_order(order_id: int):
    order = await OrderCRUD.get(order_id)
    if not order:
        raise NotFoundError("工单不存在")
    return ApiResponse(data=order)


@router.put("/orders/{order_id}", response_model=ApiResponse[RepairOrderResponse])
async def update_order(order_id: int, data: RepairOrderUpdate):
    order = await OrderCRUD.update(order_id, data)
    if not order:
        raise NotFoundError("工单不存在")
    return ApiResponse(data=order)