from dishka import provide, Provider, Scope

from src.application.interfaces.interactors.question_interactor import AskQuestionInteractor
from src.application.interfaces.repositories.openai_repository import IOpenAIRepository
from src.application.interfaces.repositories.chroma_repository import IChromaRepository
from src.application.interfaces.repositories.redis_repository import IRedisRepository
from src.application.interfaces.repositories.postgres_repository import IPostgresRepository
from src.application.interfaces.transaction_manager import ITransactionManager
from src.config import Config


class AskQuestionInteractorProvider(Provider):
    @provide(scope=Scope.REQUEST)
    def ask_question_interactor_provider(
        self,
        config: Config,
        openai_repo: IOpenAIRepository,
        chroma_repo: IChromaRepository,
        redis_repo: IRedisRepository,
        postgres_repo: IPostgresRepository,
        transaction_manager: ITransactionManager
    ) -> AskQuestionInteractor:
        return AskQuestionInteractor(
            config,
            openai_repo,
            chroma_repo,
            redis_repo,
            postgres_repo,
            transaction_manager,
        )
