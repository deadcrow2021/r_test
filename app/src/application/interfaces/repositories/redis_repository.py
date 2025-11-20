from abc import abstractmethod
from typing import Protocol


class IRedisRepository(Protocol):
    @abstractmethod
    async def check_health(self) -> str:
        raise NotImplementedError
