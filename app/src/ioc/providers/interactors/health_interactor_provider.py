from dishka import provide, Provider, Scope

from src.application.interfaces.interactors.health_interactor import HealthInteractor
from src.application.interfaces.repositories.openai_repository import IOpenAIRepository
from src.application.interfaces.repositories.chroma_repository import IChromaRepository
from src.application.interfaces.repositories.redis_repository import IRedisRepository
from src.application.interfaces.repositories.postgres_repository import IPostgresRepository
from src.config import Config


class HealthInteractorProvider(Provider):
    @provide(scope=Scope.REQUEST)
    def health_interactor(
        self,
        config: Config,
        openai_repo: IOpenAIRepository,
        chroma_repo: IChromaRepository,
        redis_repo: IRedisRepository,
        postgres_repo: IPostgresRepository
    ) -> HealthInteractor:
        return HealthInteractor(
            config,
            openai_repo,
            chroma_repo,
            redis_repo,
            postgres_repo
        )
