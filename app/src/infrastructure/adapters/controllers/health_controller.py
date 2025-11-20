from dishka import FromDishka
from dishka.integrations.fastapi import inject
from fastapi import APIRouter
from starlette import status

from src.application.interfaces.interactors.health_interactor import HealthInteractor


router = APIRouter(prefix="/health", tags=["Health"])

@router.get(
    "",
    status_code=status.HTTP_200_OK,
)
@inject
async def get_health_endpoint(
    health_interactor: FromDishka[HealthInteractor]
):
    return await health_interactor()
