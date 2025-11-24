from abc import abstractmethod
from typing import Any, Dict, List, Protocol

from src.domain.dto.common_dto import AskResponseDTO


class IOpenAIRepository(Protocol):
    @abstractmethod
    async def check_health(self) -> str:
        raise NotImplementedError
        
    @abstractmethod
    async def generate_answer(self, question: str, context: List[Dict[str, Any]]) -> AskResponseDTO:
        raise NotImplementedError
