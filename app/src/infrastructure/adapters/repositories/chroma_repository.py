from typing import Any, Dict, List

import chromadb

from src.application.interfaces.repositories.chroma_repository import IChromaRepository
from src.logger import logger


class ChromaRepository(IChromaRepository):
    def __init__(self, client: chromadb.AsyncClientAPI):
        self._client = client
        self._collection_initialized = False

    async def add_document(self, content: str, metadata: Dict[str, Any] = None) -> str:
        """Добавление документа в векторную БД"""
        await self._ensure_initialized()

        collection_data = await self.collection.get()
        doc_id = f"doc_{len(collection_data['ids']) + 1}"
        
        await self.collection.add(
            documents=[content],
            metadatas=[metadata or {}],
            ids=[doc_id]
        )
        logger.info(f"Document {doc_id} added successfully")
        return doc_id


    async def search(self, query: str, k: int = 3) -> List[Dict[str, Any]]:
        """Поиск релевантных документов"""
        await self._ensure_initialized()

        try:
            results = await self.collection.query(
                query_texts=[query],
                n_results=k
            )
            
            documents = []
            for i, (doc, metadata) in enumerate(zip(
                results['documents'][0], 
                results['metadatas'][0]
            )):
                documents.append({
                    'content': doc,
                    'metadata': metadata,
                    'distance': results['distances'][0][i] if results['distances'] else None
                })
            
            return documents
        except Exception as e:
            logger.error(f"Error searching documents: {e}")
            return []


    async def check_health(self) -> str:
        try:
            await self._client.heartbeat()
            return "Healthy"
        except Exception as exc:
            print(exc)
            return "Unhealthy"


    async def _ensure_initialized(self):
        if not self._collection_initialized:
            self.collection = await self._client.get_or_create_collection(
                name="documents",
                metadata={"hnsw:space": "cosine"}
            )
            self._collection_initialized = True
