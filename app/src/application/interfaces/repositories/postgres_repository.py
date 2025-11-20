from abc import abstractmethod
from typing import Protocol


class IPostgresRepository(Protocol):
    @abstractmethod
    async def check_health(self) -> str:
        raise NotImplementedError
