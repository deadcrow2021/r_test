from dishka import provide, Provider, Scope
from sqlalchemy.ext.asyncio import AsyncSession

from src.application.interfaces.repositories.postgres_repository import IPostgresRepository
from src.infrastructure.adapters.repositories.postgres_repository import PostgresRepository


class PostgresRepositoryProvider(Provider):
    @provide(scope=Scope.REQUEST)
    def postgres_repository(self, session: AsyncSession) -> IPostgresRepository:
        return PostgresRepository(session)
