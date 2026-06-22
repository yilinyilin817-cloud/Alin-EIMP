from typing import Optional, Tuple, List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from app.core.database import async_session
from app.common.models import InspectionRecord
from app.module.inspection.schema.record import InspectionRecordCreate


class RecordCRUD:
    @staticmethod
    async def paginate(
        page: int, page_size: int, task_id: Optional[int] = None,
        equipment_id: Optional[int] = None
    ) -> Tuple[List[InspectionRecord], int]:
        async with async_session() as session:
            stmt = select(InspectionRecord)

            if task_id:
                stmt = stmt.where(InspectionRecord.task_id == task_id)
            if equipment_id:
                stmt = stmt.where(InspectionRecord.equipment_id == equipment_id)

            count_stmt = select(func.count()).select_from(stmt.subquery())
            total = (await session.execute(count_stmt)).scalar() or 0

            offset = (page - 1) * page_size
            stmt = stmt.offset(offset).limit(page_size).order_by(InspectionRecord.submitted_at.desc())
            result = await session.execute(stmt)
            items = result.scalars().all()

            return list(items), total

    @staticmethod
    async def get(record_id: int) -> Optional[InspectionRecord]:
        async with async_session() as session:
            stmt = select(InspectionRecord).where(InspectionRecord.id == record_id)
            result = await session.execute(stmt)
            return result.scalar_one_or_none()

    @staticmethod
    async def create(data: InspectionRecordCreate) -> InspectionRecord:
        async with async_session() as session:
            record = InspectionRecord(
                task_id=data.task_id,
                equipment_id=data.equipment_id,
                inspector_id=data.inspector_id,
                check_results=data.check_results,
                abnormal_items=data.abnormal_items,
                photo_urls=data.photo_urls or [],
                notes=data.notes,
                is_normal=data.is_normal,
            )
            session.add(record)
            await session.commit()
            await session.refresh(record)
            return record