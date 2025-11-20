from dishka import provide, Provider, Scope
from chromadb import AsyncClientAPI

from src.application.interfaces.repositories.chroma_repository import IChromaRepository
from src.infrastructure.adapters.repositories.chroma_repository import ChromaRepository


class ChromaRepositoryProvider(Provider):
    @provide(scope=Scope.REQUEST)
    def chroma_repository(self, client: AsyncClientAPI) -> IChromaRepository:
        return ChromaRepository(client)
