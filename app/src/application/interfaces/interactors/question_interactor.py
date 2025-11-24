import time

from fastapi import HTTPException

from src.domain.dto.common_dto import AskResponseDTO, QuestionHistoryDTO
from src.config import Config
from src.application.interfaces.repositories.openai_repository import IOpenAIRepository
from src.application.interfaces.repositories.chroma_repository import IChromaRepository
from src.application.interfaces.repositories.redis_repository import IRedisRepository
from src.application.interfaces.repositories.postgres_repository import IPostgresRepository
from src.application.interfaces.transaction_manager import ITransactionManager
from src.logger import logger


class AskQuestionInteractor:
    def __init__(
        self,
        config: Config,
        openai_repo: IOpenAIRepository,
        chroma_repo: IChromaRepository,
        redis_repo: IRedisRepository,
        postgres_repo: IPostgresRepository,
        transaction_manager: ITransactionManager
    ):
        self._config = config
        self._openai_repo = openai_repo
        self._chroma_repo = chroma_repo
        self._redis_repo = redis_repo
        self._postgres_repo = postgres_repo
        self._transaction_manager = transaction_manager

    async def __call__(self, question: str):
        start_time = time.time()

        # Проверка кэша
        cached_response = await self._redis_repo.get_question(question)
        if cached_response:
            logger.info(f"Cache hit for question: {question}")
            return AskResponseDTO(
                answer=cached_response["answer"],
                sources=cached_response["sources"],
                tokens_used=cached_response["tokens_used"],
                processing_time=cached_response["processing_time"],
            )

        logger.info(f"Processing new question: {question}")

        # Поиск релевантных документов
        relevant_docs = await self._chroma_repo.search(question, k=3)

        if not relevant_docs:
            raise HTTPException(status_code=404, detail="No relevant documents found")

        # Генерация ответа через LLM
        llm_response = await self._openai_repo.generate_answer(
            question=question,
            context=relevant_docs
        )

        # Сохранение в историю
        question_dto = QuestionHistoryDTO(
            question=question,
            answer=llm_response.answer,
            tokens_used=llm_response.tokens_used,
            sources=llm_response.sources
        )

        await self._postgres_repo.add_question(question_dto)
        await self._transaction_manager.commit()

        response_data = {
            "answer": llm_response.answer,
            "sources": llm_response.sources,
            "tokens_used": llm_response.tokens_used,
            "processing_time": time.time() - start_time
        }

        # Сохранение в кэш
        await self._redis_repo.set_question(question, response_data)

        return AskResponseDTO(
            answer=response_data["answer"],
            sources=response_data["sources"],
            tokens_used=response_data["tokens_used"],
            processing_time=response_data["processing_time"]
        )
