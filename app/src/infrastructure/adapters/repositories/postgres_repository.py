from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text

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
