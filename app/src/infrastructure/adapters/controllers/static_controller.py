from dishka import FromDishka
from dishka.integrations.fastapi import inject
from fastapi import APIRouter
from fastapi.responses import HTMLResponse
from starlette import status

from src.application.interfaces.interactors.question_interactor import AskQuestionInteractor
from src.domain.dto.common_dto import AskRequest


router = APIRouter(prefix='', tags=["HomePage"])

@router.get(
    '/',
    response_class=HTMLResponse,
    status_code=status.HTTP_200_OK,
)
@inject
async def read_root():
    with open("static/index.html", "r", encoding="utf-8") as f:
        return HTMLResponse(content=f.read())
