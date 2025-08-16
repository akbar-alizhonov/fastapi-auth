from redis.asyncio import Redis, ConnectionPool

from src.config.settings import get_settings


async def get_redis_pool() -> Redis:
    settings = get_settings()
    redis_pool = ConnectionPool.from_url(settings.redis.url)
    redis = Redis(connection_pool=redis_pool, decode_responses=True)

    try:
        await redis.ping()
        yield redis
    finally:
        await redis.close()

