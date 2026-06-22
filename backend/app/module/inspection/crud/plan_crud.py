from typing import Optional, Tuple, List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from app.core.database import async_session
from app.common.models import InspectionPlan
from app.module.inspection.schema.plan import InspectionPlanCreate, InspectionPlanUpdate, PlanListQuery


class PlanCRUD:
    @staticmethod
    async def paginate(query: PlanListQuery) -> Tuple[List[InspectionPlan], int]:
        async with async_session() as session:
            stmt = select(InspectionPlan).where(InspectionPlan.deleted_at.is_(None))

            if query.type:
                stmt = stmt.where(InspectionPlan.plan_type == query.type)
            if query.status:
                stmt = stmt.where(InspectionPlan.status == query.status)
            if query.keyword:
                stmt = stmt.where(InspectionPlan.name.ilike(f"%{query.keyword}%"))

            count_stmt = select(func.count()).select_from(stmt.subquery())
            total = (await session.execute(count_stmt)).scalar() or 0

            offset = (query.page - 1) * query.page_size
            stmt = stmt.offset(offset).limit(query.page_size).order_by(InspectionPlan.id.desc())
            result = await session.execute(stmt)
            items = result.scalars().all()

            return list(items), total

    @staticmethod
    async def get(plan_id: int) -> Optional[InspectionPlan]:
        async with async_session() as session:
            stmt = select(InspectionPlan).where(
                InspectionPlan.id == plan_id,
                InspectionPlan.deleted_at.is_(None),
            )
            result = await session.execute(stmt)
            return result.scalar_one_or_none()

    @staticmethod
    async def create(data: InspectionPlanCreate) -> InspectionPlan:
        async with async_session() as session:
            plan = InspectionPlan(
                name=data.name,
                description=data.description,
                plan_type=data.plan_type,
                equipment_ids=data.equipment_ids,
                check_item_ids=data.check_item_ids,
                inspectors=data.inspectors,
                start_date=data.start_date,
                end_date=data.end_date,
                frequency=data.frequency,
                status="draft",
                created_by=1,
            )
            session.add(plan)
            await session.commit()
            await session.refresh(plan)
            return plan

    @staticmethod
    async def update(plan_id: int, data: InspectionPlanUpdate) -> Optional[InspectionPlan]:
        async with async_session() as session:
            plan = await PlanCRUD.get(plan_id)
            if not plan:
                return None

            if data.name:
                plan.name = data.name
            if data.description:
                plan.description = data.description
            if data.status:
                plan.status = data.status
            if data.inspectors:
                plan.inspectors = data.inspectors

            await session.commit()
            await session.refresh(plan)
            return plan

    @staticmethod
    async def soft_delete(plan_id: int) -> bool:
        async with async_session() as session:
            plan = await PlanCRUD.get(plan_id)
            if not plan:
                return False

            from datetime import datetime
            plan.deleted_at = datetime.utcnow()
            plan.status = "cancelled"
            await session.commit()
            return True