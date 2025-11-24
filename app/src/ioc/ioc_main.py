from dishka import AsyncContainer, make_async_container
from dishka.integrations.fastapi import FastapiProvider

from src.ioc.providers.repositories.openai_repository_provider import OpenAIRepositoryProvider
from src.ioc.providers.repositories.chroma_repository_provider import ChromaRepositoryProvider
from src.ioc.providers.repositories.redis_repository_provider import RedisRepositoryProvider
from src.ioc.providers.repositories.postgres_repository_provider import PostgresRepositoryProvider
from src.ioc.providers.interactors.health_interactor_provider import HealthInteractorProvider
from src.ioc.providers.interactors.document_interactor_provider import AddDocumentInteractorProvider
from src.ioc.providers.interactors.question_interactor_provider import AskQuestionInteractorProvider
from src.ioc.providers.database import DatabaseProvider
from src.ioc.providers.redis_provider import RedisProvider
from src.ioc.providers.chromadb_provider import ChromaDBProvider
from src.ioc.providers.openai_provider import OpenAIProvider
from src.ioc.providers.config import ConfigProvider


def create_container() -> AsyncContainer:
    return make_async_container(
        FastapiProvider(),
        # Connections
        DatabaseProvider(),
        RedisProvider(),
        ChromaDBProvider(),
        OpenAIProvider(),
        # Interactors
        HealthInteractorProvider(),
        AddDocumentInteractorProvider(),
        AskQuestionInteractorProvider(),
        # Repositories
        OpenAIRepositoryProvider(),
        ChromaRepositoryProvider(),
        RedisRepositoryProvider(),
        PostgresRepositoryProvider(),
        # Others
        ConfigProvider(),
    )
