from dishka import Provider, provide, Scope
from redis.asyncio import Redis

from src.config import Config


class RedisProvider(Provider):
    @provide(scope=Scope.APP)
    async def provide_redis(self, config: Config) -> Redis:
        return Redis.from_url(config.redis.build_url())
