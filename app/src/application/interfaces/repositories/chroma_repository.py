from abc import abstractmethod
from typing import Any, Dict, List, Protocol


class IChromaRepository(Protocol):
    @abstractmethod
    async def add_document(self, content: str, metadata: Dict[str, Any] = None) -> str:
        raise NotImplementedError

    @abstractmethod
    async def search(self, query: str, k: int = 3) -> List[Dict[str, Any]]:
        raise NotImplementedError

    @abstractmethod
    async def check_health(self) -> str:
        raise NotImplementedError
