from openai import AsyncOpenAI

from src.application.interfaces.repositories.openai_repository import IOpenAIRepository


class OpenAIRepository(IOpenAIRepository):
    def __init__(self, client: AsyncOpenAI):
        self._client = client

    async def check_health(self) -> str:
        try:
            # await self._client.models.list()
            return "Healthy"
        except Exception:
            return "Unhealthy"
