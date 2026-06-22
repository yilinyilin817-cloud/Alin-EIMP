from sqlalchemy import create_engine
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import declarative_base, sessionmaker

from app.core.config import settings

# 同步引擎（用于迁移）
sync_engine = create_engine(
    settings.DATABASE_URL.replace("+asyncmy", ""),
    echo=settings.DEBUG,
)

# 异步引擎
async_engine = create_async_engine(
    settings.DATABASE_URL,
    echo=settings.DEBUG,
)

# 会话工厂
async_session = sessionmaker(
    async_engine,
    class_=AsyncSession,
    expire_on_commit=False,
)

# 基类
Base = declarative_base()


async def get_db() -> AsyncSession:
    async with async_session() as session:
        yield session