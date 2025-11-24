from abc import abstractmethod
from typing import Protocol

from src.domain.dto.common_dto import QuestionHistoryDTO
from src.infrastructure.drivers.db.tables import QuestionHistory


class IPostgresRepository(Protocol):
    @abstractmethod
    async def check_health(self) -> str:
        raise NotImplementedError

    @abstractmethod
    async def add_question(self, question_dto: QuestionHistoryDTO) -> QuestionHistory:
        raise NotImplementedError
