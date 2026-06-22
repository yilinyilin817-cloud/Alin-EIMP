from typing import Optional, Tuple, List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from app.core.database import async_session
from app.common.models import RepairOrder


class OrderCRUD:
    @staticmethod
    async def paginate(
        page: int, page_size: int, status: Optional[str] = None,
        priority: Optional[str] = None, equipment_id: Optional[int] = None
    ) -> Tuple[List[RepairOrder], int]:
        async with async_session() as session:
            stmt = select(RepairOrder).where(RepairOrder.deleted_at.is_(None))

            if status:
                stmt = stmt.where(RepairOrder.status == status)
            if priority:
                stmt = stmt.where(RepairOrder.priority == priority)
            if equipment_id:
                stmt = stmt.where(RepairOrder.equipment_id == equipment_id)

            count_stmt = select(func.count()).select_from(stmt.subquery())
            total = (await session.execute(count_stmt)).scalar() or 0

            offset = (page - 1) * page_size
            stmt = stmt.offset(offset).limit(page_size).order_by(RepairOrder.id.desc())
            result = await session.execute(stmt)
            items = result.scalars().all()

            return list(items), total

    @staticmethod
    async def get(order_id: int) -> Optional[RepairOrder]:
        async with async_session() as session:
            stmt = select(RepairOrder).where(
                RepairOrder.id == order_id,
                RepairOrder.deleted_at.is_(None),
            )
            result = await session.execute(stmt)
            return result.scalar_one_or_none()

    @staticmethod
    async def create(data) -> RepairOrder:
        async with async_session() as session:
            order = RepairOrder(
                order_no=f"WO{data.equipment_id}{data.created_by}{len(str(data.equipment_id))}",
                equipment_id=data.equipment_id,
                title=data.title,
                description=data.description,
                priority=data.priority or "normal",
                status="pending",
                created_by=data.created_by,
            )
            session.add(order)
            await session.commit()
            await session.refresh(order)
            return order

    @staticmethod
    async def update(order_id: int, data) -> Optional[RepairOrder]:
        async with async_session() as session:
            order = await OrderCRUD.get(order_id)
            if not order:
                return None

            if data.status:
                order.status = data.status
            if data.assigned_to:
                order.assigned_to = data.assigned_to
            if data.solution:
                order.solution = data.solution

            await session.commit()
            await session.refresh(order)
            return order