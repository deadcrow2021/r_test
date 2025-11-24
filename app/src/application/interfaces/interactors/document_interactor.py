from datetime import datetime

from fastapi import HTTPException, UploadFile

from src.domain.dto.common_dto import DocumentResponse
from src.config import Config
from src.application.interfaces.repositories.chroma_repository import IChromaRepository
from src.logger import logger


class AddDocumentIntreractor:
    def __init__(
        self,
        config: Config,
        chroma_repo: IChromaRepository,
    ):
        self._config = config
        self._chroma_repo = chroma_repo

    async def __call__(self, file: UploadFile):
        """Загрузка документов в базу знаний"""
        if not file.filename.endswith(('.txt', '.md')):
            raise HTTPException(status_code=400, detail="Only .txt and .md files are allowed")

        content = await file.read()
        content_str = content.decode('utf-8')
        await file.close()

        # Добавление в векторную БД
        doc_id = await self._chroma_repo.add_document(
            content=content_str,
            metadata={"filename": file.filename, "uploaded_at": datetime.now().isoformat()}
        )

        return DocumentResponse(
            message="Document uploaded successfully",
            document_id=doc_id,
            filename=file.filename
        )

