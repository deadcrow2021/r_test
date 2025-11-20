from dishka import provide, Provider, Scope
from redis.asyncio import Redis

from src.application.interfaces.repositories.redis_repository import IRedisRepository
from src.infrastructure.adapters.repositories.redis_repository import RedisRepository


class RedisRepositoryProvider(Provider):
    @provide(scope=Scope.REQUEST)
    def redis_repository(self, client: Redis) -> IRedisRepository:
        return RedisRepository(client)
