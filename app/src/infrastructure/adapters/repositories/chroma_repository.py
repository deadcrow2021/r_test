import chromadb

from src.application.interfaces.repositories.chroma_repository import IChromaRepository


class ChromaRepository(IChromaRepository):
    def __init__(self, client: chromadb.AsyncClientAPI):
        self._client = client

    async def check_health(self) -> str:
        try:
            await self._client.heartbeat()
            return "Healthy"
        except Exception as exc:
            print(exc)
            return "Unhealthy"
