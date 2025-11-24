import hashlib
import json
from typing import Optional
from redis.asyncio import Redis

from src.application.interfaces.repositories.redis_repository import IRedisRepository
from src.logger import logger


class RedisRepository(IRedisRepository):
    def __init__(self, client: Redis, ttl: int = 3600):
        self._client = client
        self._ttl = ttl


    async def check_health(self) -> str:
        try:
            await self._client.ping()
            return "Healthy"
        except Exception:
            return "Unhealthy"


    async def get_question(self, question: str) -> Optional[dict]:
        """Получение ответа из кэша"""
        try:
            question = self._parse_question(question)
            logger.info(f"Cache used")

            cached = await self._client.get(f"question:{hashlib.sha256(question.encode('utf-8')).hexdigest()}")
            if cached:
                return json.loads(cached)
            return None
        except Exception as e:
            logger.error(f"Error getting from cache: {e}")
            return None


    async def set_question(self, question: str, response: dict) -> bool:
        """Сохранение ответа в кэш"""
        try:
            question = self._parse_question(question)

            await self._client.setex(
                f"question:{hashlib.sha256(question.encode('utf-8')).hexdigest()}",
                self._ttl,
                json.dumps(response)
            )

            return True

        except Exception as e:
            logger.error(f"Error setting cache: {e}")
            return False


    def _parse_question(self, question: str) -> str:
        question = question.strip().lower()
        res = ''

        for s in question:
            if s == ' ':
                res += s
            elif s.isalnum():
                res += s

        return res
