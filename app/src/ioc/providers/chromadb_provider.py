from dishka import Provider, provide, Scope
import chromadb

from src.config import Config


class ChromaDBProvider(Provider):
    @provide(scope=Scope.APP)
    async def provide_chromadb_client(self, config: Config) -> chromadb.AsyncClientAPI:
        return await chromadb.AsyncHttpClient(
            host=config.chromadb.host,
            port=config.chromadb.port
        )
