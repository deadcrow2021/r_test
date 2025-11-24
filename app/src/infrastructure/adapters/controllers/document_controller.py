from dishka import FromDishka
from dishka.integrations.fastapi import inject
from fastapi import APIRouter, File, UploadFile
from starlette import status

from src.application.interfaces.interactors.document_interactor import AddDocumentIntreractor


router = APIRouter(prefix="/document", tags=["Document"])

@router.post(
    '',
    status_code=status.HTTP_201_CREATED,
)
@inject
async def add_document(
    add_document_intreractor: FromDishka[AddDocumentIntreractor],
    file: UploadFile = File(...),
):
    return await add_document_intreractor(file)
