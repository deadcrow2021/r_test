from redis.asyncio import Redis

from src.application.interfaces.repositories.redis_repository import IRedisRepository


class RedisRepository(IRedisRepository):
    def __init__(self, client: Redis):
        self._client = client

    async def check_health(self) -> str:
        try:
            await self._client.ping()
            return "Healthy"
        except Exception:
            return "Unhealthy"
