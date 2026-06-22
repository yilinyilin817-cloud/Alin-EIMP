from typing import List, Optional, Tuple
from datetime import datetime
from sqlalchemy import select, update, delete, and_, func

from app.core.database import async_session
from app.common.models import Notification


class NotificationCRUD:
    @staticmethod
    async def list_by_user(user_id: int, status: str = "all", page: int = 1, page_size: int = 20) -> Tuple[List[Notification], int]:
        async with async_session() as session:
            stmt = select(Notification).where(
                Notification.user_id == user_id,
            )
            if status == "unread":
                stmt = stmt.where(Notification.is_read == False)
            elif status == "read":
                stmt = stmt.where(Notification.is_read == True)
            stmt = stmt.order_by(Notification.created_at.desc())
            stmt = stmt.offset((page - 1) * page_size).limit(page_size)

            result = await session.execute(stmt)
            items = result.scalars().all()

            count_stmt = select(func.count(Notification.id)).where(
                Notification.user_id == user_id,
            )
            if status == "unread":
                count_stmt = count_stmt.where(Notification.is_read == False)
            elif status == "read":
                count_stmt = count_stmt.where(Notification.is_read == True)

            count_result = await session.execute(count_stmt)
            total = count_result.scalar() or 0

            return list(items), total

    @staticmethod
    async def get_unread_count(user_id: int) -> int:
        async with async_session() as session:
            stmt = select(func.count(Notification.id)).where(
                Notification.user_id == user_id,
                Notification.is_read == False,
            )
            result = await session.execute(stmt)
            return result.scalar() or 0

    @staticmethod
    async def mark_read(notification_id: int, user_id: int) -> bool:
        async with async_session() as session:
            stmt = update(Notification).where(
                Notification.id == notification_id,
                Notification.user_id == user_id,
            ).values(
                is_read=True,
                read_at=datetime.utcnow(),
            )
            result = await session.execute(stmt)
            await session.commit()
            return result.rowcount > 0 if result.rowcount is not None else False

    @staticmethod
    async def mark_all_read(user_id: int) -> int:
        async with async_session() as session:
            stmt = update(Notification).where(
                Notification.user_id == user_id,
                Notification.is_read == False,
            ).values(
                is_read=True,
                read_at=datetime.utcnow(),
            )
            result = await session.execute(stmt)
            await session.commit()
            return result.rowcount or 0

    @staticmethod
    async def delete(notification_id: int, user_id: int) -> bool:
        async with async_session() as session:
            stmt = delete(Notification).where(
                Notification.id == notification_id,
                Notification.user_id == user_id,
            )
            result = await session.execute(stmt)
            await session.commit()
            return result.rowcount > 0 if result.rowcount is not None else False

    @staticmethod
    async def create(user_id: int, notif_type: str, level: str, title: str, content: Optional[str] = None, data: Optional[dict] = None) -> Notification:
        async with async_session() as session:
            notif = Notification(
                user_id=user_id,
                type=notif_type,
                level=level,
                title=title,
                content=content,
                data=data,
                is_read=False,
                sent_at=datetime.utcnow(),
                created_at=datetime.utcnow(),
            )
            session.add(notif)
            await session.commit()
            await session.refresh(notif)
            return notif
