from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

from src.config.settings import get_settings

settings = get_settings()
engine = create_async_engine(settings.db.url)
session_maker = async_sessionmaker(
    bind=engine,
    autoflush=False,
    expire_on_commit=False,
)
