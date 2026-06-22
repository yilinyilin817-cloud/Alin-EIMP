from typing import Optional, Tuple, List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from app.core.database import async_session
from app.common.models import InspectionTask


class TaskCRUD:
    @staticmethod
    async def paginate(
        page: int, page_size: int, status: Optional[str] = None,
        equipment_id: Optional[int] = None, assigned_to: Optional[int] = None
    ) -> Tuple[List[InspectionTask], int]:
        async with async_session() as session:
            stmt = select(InspectionTask).where(InspectionTask.deleted_at.is_(None))

            if status:
                stmt = stmt.where(InspectionTask.status == status)
            if equipment_id:
                stmt = stmt.where(InspectionTask.equipment_id == equipment_id)
            if assigned_to:
                stmt = stmt.where(InspectionTask.assigned_to == assigned_to)

            count_stmt = select(func.count()).select_from(stmt.subquery())
            total = (await session.execute(count_stmt)).scalar() or 0

            offset = (page - 1) * page_size
            stmt = stmt.offset(offset).limit(page_size).order_by(InspectionTask.scheduled_date.desc())
            result = await session.execute(stmt)
            items = result.scalars().all()

            return list(items), total

    @staticmethod
    async def get(task_id: int) -> Optional[InspectionTask]:
        async with async_session() as session:
            stmt = select(InspectionTask).where(
                InspectionTask.id == task_id,
                InspectionTask.deleted_at.is_(None),
            )
            result = await session.execute(stmt)
            return result.scalar_one_or_none()