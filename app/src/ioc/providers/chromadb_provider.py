from dishka import Provider, provide, Scope
import chromadb

from src.config import Config
from src.logger import logger


class ChromaDBProvider(Provider):
    @provide(scope=Scope.APP)
    async def provide_chromadb_client(self, config: Config) -> chromadb.AsyncClientAPI:
        logger.info(f"Connecting with host: {config.chromadb.host}, port: {config.chromadb.port}")
        return await chromadb.AsyncHttpClient(
            host=config.chromadb.host,
            port=config.chromadb.port
        )
