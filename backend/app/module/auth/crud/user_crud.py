from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.core.database import async_session
from app.common.models import User


class UserCRUD:
    @staticmethod
    async def get_by_username(username: str) -> Optional[User]:
        async with async_session() as session:
            stmt = select(User).where(User.username == username, User.deleted_at.is_(None))
            result = await session.execute(stmt)
            return result.scalar_one_or_none()

    @staticmethod
    async def get_by_id(user_id: int) -> Optional[User]:
        async with async_session() as session:
            stmt = select(User).where(User.id == user_id, User.deleted_at.is_(None))
            result = await session.execute(stmt)
            return result.scalar_one_or_none()

    @staticmethod
    async def get_by_email(email: str) -> Optional[User]:
        async with async_session() as session:
            stmt = select(User).where(User.email == email, User.deleted_at.is_(None))
            result = await session.execute(stmt)
            return result.scalar_one_or_none()