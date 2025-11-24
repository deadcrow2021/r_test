from dishka import FromDishka
from dishka.integrations.fastapi import inject
from fastapi import APIRouter
from starlette import status

from src.application.interfaces.interactors.question_interactor import AskQuestionInteractor
from src.domain.dto.common_dto import AskRequest


router = APIRouter(prefix="/questions", tags=["Question"])

@router.post(
    '',
    status_code=status.HTTP_200_OK,
)
@inject
async def ask_questions(
    req: AskRequest,
    ask_question_intreractor: FromDishka[AskQuestionInteractor],
):
    return await ask_question_intreractor(req.question)
