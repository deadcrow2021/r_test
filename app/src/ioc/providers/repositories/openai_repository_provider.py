from dishka import provide, Provider, Scope
from openai import AsyncOpenAI

from src.application.interfaces.repositories.openai_repository import IOpenAIRepository
from src.infrastructure.adapters.repositories.openai_repository import OpenAIRepository
from src.config import Config


class OpenAIRepositoryProvider(Provider):
    @provide(scope=Scope.REQUEST)
    def openai_repository(self, client: AsyncOpenAI, config: Config) -> IOpenAIRepository:
        return OpenAIRepository(client, config)
