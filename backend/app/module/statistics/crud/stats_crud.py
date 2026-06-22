from typing import List, Tuple
from datetime import datetime, timedelta
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, and_

from app.core.database import async_session
from app.common.models import InspectionTask, AbnormalityReport, Equipment, InspectionRecord


class StatsCRUD:
    @staticmethod
    async def get_dashboard_stats() -> Tuple[int, int, int, int, int, float, float]:
        async with async_session() as session:
            today_start = datetime.utcnow().replace(hour=0, minute=0, second=0, microsecond=0)
            today_end = today_start + timedelta(days=1)

            today_total = await session.execute(
                select(func.count(InspectionTask.id)).where(
                    InspectionTask.scheduled_date >= today_start,
                    InspectionTask.scheduled_date < today_end,
                    InspectionTask.deleted_at.is_(None),
                )
            )
            today_task_count = today_total.scalar() or 0

            today_completed_q = await session.execute(
                select(func.count(InspectionTask.id)).where(
                    InspectionTask.completed_at >= today_start,
                    InspectionTask.completed_at < today_end,
                    InspectionTask.status == "completed",
                    InspectionTask.deleted_at.is_(None),
                )
            )
            today_completed = today_completed_q.scalar() or 0

            week_end = today_end
            week_start = today_end - timedelta(days=7)
            week_total_q = await session.execute(
                select(func.count(InspectionTask.id)).where(
                    InspectionTask.scheduled_date >= week_start,
                    InspectionTask.scheduled_date < week_end,
                    InspectionTask.deleted_at.is_(None),
                )
            )
            week_total = week_total_q.scalar() or 0

            week_completed_q = await session.execute(
                select(func.count(InspectionTask.id)).where(
                    InspectionTask.completed_at >= week_start,
                    InspectionTask.completed_at < week_end,
                    InspectionTask.status == "completed",
                    InspectionTask.deleted_at.is_(None),
                )
            )
            week_completed = week_completed_q.scalar() or 0

            week_completion_rate = round(week_completed / week_total, 2) if week_total > 0 else 0.0

            pending_abn_q = await session.execute(
                select(func.count(AbnormalityReport.id)).where(
                    AbnormalityReport.status.notin_(["resolved", "closed"]),
                    AbnormalityReport.deleted_at.is_(None),
                )
            )
            pending_abnormalities = pending_abn_q.scalar() or 0

            total_eq_q = await session.execute(
                select(func.count(Equipment.id)).where(
                    Equipment.deleted_at.is_(None),
                )
            )
            total_equipment = total_eq_q.scalar() or 0

            normal_eq_q = await session.execute(
                select(func.count(Equipment.id)).where(
                    Equipment.status == "normal",
                    Equipment.deleted_at.is_(None),
                )
            )
            normal_equipment = normal_eq_q.scalar() or 0
            equipment_health_rate = round(normal_equipment / total_equipment, 2) if total_equipment > 0 else 0.0

            return today_task_count, today_completed, week_completion_rate, pending_abnormalities, equipment_health_rate, total_equipment

    @staticmethod
    async def get_task_trends() -> List[dict]:
        async with async_session() as session:
            points = []
            today = datetime.utcnow().date()
            for i in range(6, -1, -1):
                day = today - timedelta(days=i)
                day_start = datetime.combine(day, datetime.min.time())
                day_end = day_start + timedelta(days=1)

                completed_q = await session.execute(
                    select(func.count(InspectionTask.id)).where(
                        InspectionTask.completed_at >= day_start,
                        InspectionTask.completed_at < day_end,
                        InspectionTask.status == "completed",
                        InspectionTask.deleted_at.is_(None),
                    )
                )
                completed = completed_q.scalar() or 0

                overdue_q = await session.execute(
                    select(func.count(InspectionTask.id)).where(
                        InspectionTask.scheduled_date >= day_start,
                        InspectionTask.scheduled_date < day_end,
                        InspectionTask.status == "overdue",
                        InspectionTask.deleted_at.is_(None),
                    )
                )
                overdue = overdue_q.scalar() or 0

                points.append({
                    "date": day.strftime("%Y-%m-%d"),
                    "completed": completed,
                    "overdue": overdue,
                })
            return points

    @staticmethod
    async def get_abnormality_distribution() -> List[dict]:
        async with async_session() as session:
            stmt = select(
                AbnormalityReport.abnormal_type,
                func.count(AbnormalityReport.id).label("count"),
            ).where(
                AbnormalityReport.deleted_at.is_(None),
            ).group_by(
                AbnormalityReport.abnormal_type,
            )
            result = await session.execute(stmt)
            rows = result.all()
            type_map = {"equipment": "设备故障", "safety": "安全隐患", "environmental": "环境问题", "quality": "质量问题", "other": "其他"}
            return [{"abnormal_type": type_map.get(row[0], row[0]), "count": row[1]} for row in rows]

    @staticmethod
    async def get_equipment_by_status() -> List[dict]:
        async with async_session() as session:
            stmt = select(
                Equipment.status,
                func.count(Equipment.id).label("count"),
            ).where(
                Equipment.deleted_at.is_(None),
            ).group_by(
                Equipment.status,
            )
            result = await session.execute(stmt)
            rows = result.all()
            status_map = {"normal": "正常运行", "idle": "闲置", "maintenance": "维护中", "fault": "故障", "scrapped": "已报废"}
            return [{"status": status_map.get(row[0], row[0]), "count": row[1]} for row in rows]

    @staticmethod
    async def get_monthly_completion() -> List[dict]:
        async with async_session() as session:
            results = []
            today = datetime.utcnow()
            for i in range(5, -1, -1):
                month_date = today.replace(day=1) - timedelta(days=i * 30)
                month_start = month_date.replace(day=1)
                if month_start.month == 12:
                    month_end = month_start.replace(year=month_start.year + 1, month=1, day=1)
                else:
                    month_end = month_start.replace(month=month_start.month + 1, day=1)
                month_label = month_start.strftime("%Y-%m")

                total_q = await session.execute(
                    select(func.count(InspectionTask.id)).where(
                        InspectionTask.scheduled_date >= month_start,
                        InspectionTask.scheduled_date < month_end,
                        InspectionTask.deleted_at.is_(None),
                    )
                )
                total = total_q.scalar() or 0

                completed_q = await session.execute(
                    select(func.count(InspectionTask.id)).where(
                        InspectionTask.completed_at >= month_start,
                        InspectionTask.completed_at < month_end,
                        InspectionTask.status == "completed",
                        InspectionTask.deleted_at.is_(None),
                    )
                )
                completed = completed_q.scalar() or 0

                rate = round(completed / total, 2) if total > 0 else 0.0
                results.append({
                    "month": month_label,
                    "completed": completed,
                    "total": total,
                    "rate": rate,
                })
            return results
