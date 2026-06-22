from typing import Optional, Tuple, List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from app.core.database import async_session
from app.common.models import Equipment
from app.module.equipment.schema.equipment import EquipmentCreate, EquipmentUpdate, EquipmentListQuery


class EquipmentCRUD:
    @staticmethod
    async def paginate(query: EquipmentListQuery) -> Tuple[List[Equipment], int]:
        async with async_session() as session:
            stmt = select(Equipment).where(Equipment.deleted_at.is_(None))

            if query.category_id:
                stmt = stmt.where(Equipment.category_id == query.category_id)
            if query.status:
                stmt = stmt.where(Equipment.status == query.status)
            if query.keyword:
                stmt = stmt.where(
                    Equipment.name.ilike(f"%{query.keyword}%") |
                    Equipment.code.ilike(f"%{query.keyword}%")
                )

            count_stmt = select(func.count()).select_from(stmt.subquery())
            total = (await session.execute(count_stmt)).scalar() or 0

            offset = (query.page - 1) * query.page_size
            stmt = stmt.offset(offset).limit(query.page_size).order_by(Equipment.id.desc())
            result = await session.execute(stmt)
            items = result.scalars().all()

            return list(items), total

    @staticmethod
    async def get(equipment_id: int) -> Optional[Equipment]:
        async with async_session() as session:
            stmt = select(Equipment).where(
                Equipment.id == equipment_id,
                Equipment.deleted_at.is_(None),
            )
            result = await session.execute(stmt)
            return result.scalar_one_or_none()

    @staticmethod
    async def get_by_code(code: str) -> Optional[Equipment]:
        async with async_session() as session:
            stmt = select(Equipment).where(
                Equipment.code == code,
                Equipment.deleted_at.is_(None),
            )
            result = await session.execute(stmt)
            return result.scalar_one_or_none()

    @staticmethod
    async def create(data: EquipmentCreate) -> Equipment:
        async with async_session() as session:
            equipment = Equipment(
                code=data.code,
                name=data.name,
                category_id=data.category_id,
                department_id=data.department_id,
                location=data.location,
                model=data.model,
                manufacturer=data.manufacturer,
                status=data.status or "normal",
                importance_level=data.importance_level or "C",
                description=data.description,
                created_by=1,
            )
            session.add(equipment)
            await session.commit()
            await session.refresh(equipment)
            return equipment

    @staticmethod
    async def update(equipment_id: int, data: EquipmentUpdate) -> Optional[Equipment]:
        async with async_session() as session:
            equipment = await EquipmentCRUD.get(equipment_id)
            if not equipment:
                return None

            if data.name:
                equipment.name = data.name
            if data.location:
                equipment.location = data.location
            if data.status:
                equipment.status = data.status
            if data.description:
                equipment.description = data.description

            await session.commit()
            await session.refresh(equipment)
            return equipment

    @staticmethod
    async def soft_delete(equipment_id: int) -> bool:
        async with async_session() as session:
            equipment = await EquipmentCRUD.get(equipment_id)
            if not equipment:
                return False

            from datetime import datetime
            equipment.deleted_at = datetime.utcnow()
            equipment.status = "scrapped"
            await session.commit()
            return True