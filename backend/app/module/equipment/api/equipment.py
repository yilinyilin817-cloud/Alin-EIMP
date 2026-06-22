import io
from fastapi import APIRouter, Depends, Query
from fastapi.responses import StreamingResponse
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.response import ApiResponse, PageResponse
from app.core.exceptions import NotFoundError
from app.module.equipment.crud.equipment_crud import EquipmentCRUD
from app.module.equipment.schema.equipment import (
    EquipmentCreate, EquipmentUpdate, EquipmentResponse, EquipmentListQuery,
)

router = APIRouter(prefix="/equipment", tags=["设备管理"])


@router.get("", response_model=ApiResponse[PageResponse[EquipmentResponse]])
async def list_equipment(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    category_id: int = Query(None),
    status: str = Query(None),
    keyword: str = Query(None),
):
    query = EquipmentListQuery(page=page, page_size=page_size, category_id=category_id, status=status, keyword=keyword)
    equipments, total = await EquipmentCRUD.paginate(query)
    return ApiResponse(data=PageResponse.from_query(equipments, total, page, page_size))


@router.post("", response_model=ApiResponse[EquipmentResponse], status_code=201)
async def create_equipment(data: EquipmentCreate):
    equipment = await EquipmentCRUD.create(data)
    return ApiResponse(data=equipment)


@router.get("/{equipment_id}", response_model=ApiResponse[EquipmentResponse])
async def get_equipment(equipment_id: int):
    equipment = await EquipmentCRUD.get(equipment_id)
    if not equipment:
        raise NotFoundError("设备不存在")
    return ApiResponse(data=equipment)


@router.get("/scan/{code}", response_model=ApiResponse[EquipmentResponse])
async def scan_equipment(code: str):
    equipment = await EquipmentCRUD.get_by_code(code)
    if not equipment:
        raise NotFoundError("设备不存在")
    return ApiResponse(data=equipment)


@router.put("/{equipment_id}", response_model=ApiResponse[EquipmentResponse])
async def update_equipment(equipment_id: int, data: EquipmentUpdate):
    equipment = await EquipmentCRUD.update(equipment_id, data)
    if not equipment:
        raise NotFoundError("设备不存在")
    return ApiResponse(data=equipment)


@router.delete("/{equipment_id}", response_model=ApiResponse)
async def delete_equipment(equipment_id: int):
    success = await EquipmentCRUD.soft_delete(equipment_id)
    if not success:
        raise NotFoundError("设备不存在")
    return ApiResponse(message="删除成功")


@router.get("/{equipment_id}/qrcode")
async def get_equipment_qrcode(equipment_id: int, base_url: str = ""):
    import qrcode
    equipment = await EquipmentCRUD.get(equipment_id)
    if not equipment:
        raise NotFoundError("设备不存在")
    content = f"{base_url}equipment/{equipment.code}" if base_url else f"equipment:{equipment.code}"
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=8,
        border=2,
    )
    qr.add_data(content)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)
    return StreamingResponse(buf, media_type="image/png")