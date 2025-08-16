from sqlalchemy.ext.asyncio import AsyncSession

from src.database.connection import session_maker


async def get_async_session() -> AsyncSession:
    async with session_maker() as session:
        try:
            yield session
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()