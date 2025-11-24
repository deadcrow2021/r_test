from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text

from src.infrastructure.drivers.db.tables import QuestionHistory
from src.domain.dto.common_dto import QuestionHistoryDTO
from src.application.interfaces.repositories.postgres_repository import IPostgresRepository


class PostgresRepository(IPostgresRepository):
    def __init__(self, session: AsyncSession):
        self._session = session


    async def check_health(self) -> str:
        try:
            await self._session.execute(text("SELECT 1"))
            return "Healthy"
        except Exception:
            return "Unhealthy"


    async def add_question(self, question_dto: QuestionHistoryDTO) -> QuestionHistory:
        question = QuestionHistory(
            question=question_dto.question,
            answer=question_dto.answer,
            tokens_used=question_dto.tokens_used,
            sources=question_dto.sources,
        )

        self._session.add(question)
        await self._session.flush()

        return question
