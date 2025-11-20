from abc import abstractmethod
from typing import Protocol


class IOpenAIRepository(Protocol):
    @abstractmethod
    async def check_health(self) -> str:
        raise NotImplementedError
