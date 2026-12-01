from sqlmodel import SQLModel, create_engine, Session
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from contextlib import asynccontextmanager
from config import settings
import os


# Convert sync URL to async if needed
def get_async_database_url(url: str) -> str:
    if url.startswith("sqlite:///"):
        return url.replace("sqlite:///", "sqlite+aiosqlite:///")
    elif url.startswith("postgresql://"):
        return url.replace("postgresql://", "postgresql+asyncpg://")
    return url


async_database_url = get_async_database_url(settings.database_url)

# Async engine for FastAPI
async_engine = create_async_engine(
    async_database_url,
    echo=settings.debug,
    future=True,
)

# Sync engine for migrations/seeding
sync_database_url = settings.database_url.replace("sqlite+aiosqlite://", "sqlite:///").replace("postgresql+asyncpg://", "postgresql://")
sync_engine = create_engine(sync_database_url, echo=settings.debug)

# Session makers
AsyncSessionLocal = async_sessionmaker(
    async_engine, class_=AsyncSession, expire_on_commit=False
)

SyncSessionLocal = Session


async def init_db():
    """Initialize database tables."""
    async with async_engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)


async def close_db():
    """Close database connections."""
    await async_engine.dispose()


async def get_async_session():
    """Dependency for FastAPI to get async DB session."""
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()


def get_sync_session():
    """Get sync session for seeding/scripts."""
    with SyncSessionLocal(sync_engine) as session:
        yield session