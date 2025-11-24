import os
from typing import Any, Dict, List
from openai import AsyncOpenAI

from src.domain.dto.common_dto import AskResponseDTO
from src.application.interfaces.repositories.openai_repository import IOpenAIRepository
from src.config import Config
from src.logger import logger


class OpenAIRepository(IOpenAIRepository):
    def __init__(self, client: AsyncOpenAI, config: Config):
        self._client = client
        self._config = config
        # self._model = "gpt-5-mini"
        self._model = "gpt-3.5-turbo"

    async def check_health(self) -> str:
        try:
            await self._client.models.list()
            return "Healthy"
        except Exception:
            return "Unhealthy"


    async def generate_answer(self, question: str, context: List[Dict[str, Any]]) -> AskResponseDTO:
        """Генерация ответа на основе контекста"""
        try:
            # Формирование контекста из найденных документов
            context_text = "\n\n".join([
                f"Источник {i+1}:\n{doc['content']}" 
                for i, doc in enumerate(context)
            ])

            prompt = (
                f"На основе предоставленных документов ответь на вопрос пользователя.\n" +
                "Если в документах нет информации для ответа, скажи об этом.\n" +
                "Документы:\n" +
                f"{context_text}\n" +
                f"Вопрос: {question}\n" +
                "Ответь на русском языке и укажи номера источников, которые ты использовал.\n"
            )

            response = await self._client.chat.completions.create(
                model=self._model,
                messages=[
                    {"role": "system", "content": "Ты - полезный ассистент, который отвечает на вопросы на основе предоставленных документов."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=self._config.openai.max_tokens,
                temperature=0.1
            )

            answer = response.choices[0].message.content
            tokens_used = response.usage.total_tokens

            # Извлечение источников из ответа
            sources = [
                doc['metadata'].get('filename', f"Источник {i+1}") 
                for i, doc in enumerate(context)
            ]

            return AskResponseDTO(
                answer=answer,
                sources=sources,
                tokens_used=tokens_used,
                processing_time=0  # Заполняется в основном обработчике
            )

        except Exception as e:
            logger.error(f"Error generating answer: {e}")
            raise
