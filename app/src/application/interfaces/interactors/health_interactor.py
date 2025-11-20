from typing import Dict, Any
import time
import asyncio

from src.config import Config
from src.application.interfaces.repositories.openai_repository import IOpenAIRepository
from src.application.interfaces.repositories.chroma_repository import IChromaRepository
from src.application.interfaces.repositories.redis_repository import IRedisRepository
from src.application.interfaces.repositories.postgres_repository import IPostgresRepository


class HealthInteractor:
    def __init__(
        self,
        config: Config,
        openai_repo: IOpenAIRepository,
        chroma_repo: IChromaRepository,
        redis_repo: IRedisRepository,
        postgres_repo: IPostgresRepository
    ):
        self._config = config
        self._openai_repo = openai_repo
        self._chroma_repo = chroma_repo
        self._redis_repo = redis_repo
        self._postgres_repo = postgres_repo

    # async def check_openai(self) -> str:
    #     return await self._openai_repo.check_health()

    # async def check_chroma(self) -> str:
    #     return await self._chroma_repo.check_health()

    # async def check_redis(self) -> str:
    #     return await self._redis_repo.check_health()

    # async def check_postgres(self) -> str:
    #     return await self._postgres_repo.check_health()

    async def __call__(self) -> Dict[str, Any]:
        start_time = time.time()

        results = await asyncio.gather(
            self._openai_repo.check_health(),
            self._chroma_repo.check_health(),
            self._redis_repo.check_health(),
            self._postgres_repo.check_health(),
            return_exceptions=True
        )

        elapsed_time = time.time() - start_time

        statuses = {}
        components = ["openai", "chroma", "redis", "postgres"]

        for i, component in enumerate(components):
            result = results[i]
            if isinstance(result, Exception):
                statuses[component] = {"status": "Unhealthy", "detail": str(result)}
            else:
                statuses[component] = {"status": result, "detail": ""}

        overall_status = "Healthy"
        if any(status["status"] == "Unhealthy" for status in statuses.values()):
            overall_status = "degraded"

        return {
            "response_time": round(elapsed_time, 4),
            "status": overall_status,
            "components": statuses
        }
