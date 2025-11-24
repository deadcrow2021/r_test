from abc import abstractmethod
from typing import Optional, Protocol


class IRedisRepository(Protocol):
    @abstractmethod
    async def check_health(self) -> str:
        raise NotImplementedError

    @abstractmethod
    async def get_question(self, question: str) -> Optional[dict]:
        raise NotImplementedError

    @abstractmethod
    async def set_question(self, question: str, response: dict) -> bool:
        raise NotImplementedError
