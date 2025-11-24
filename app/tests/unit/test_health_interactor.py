import pytest
from unittest.mock import AsyncMock

from src.application.interfaces.interactors.health_interactor import HealthInteractor


@pytest.mark.asyncio
async def test_health_interactor_all_healthy(mock_config, mock_repos):
    # Arrange
    openai_repo, chroma_repo, redis_repo, postgres_repo = mock_repos.values()

    interactor = HealthInteractor(
        config=mock_config,
        openai_repo=openai_repo,
        chroma_repo=chroma_repo,
        redis_repo=redis_repo,
        postgres_repo=postgres_repo
    )

    # Act
    result = await interactor()

    # Assert
    assert result["status"] == "Healthy"
    assert len(result["components"]) == 4
    for component in ["openai", "chroma", "redis", "postgres"]:
        assert result["components"][component]["status"] == "Healthy"


@pytest.mark.asyncio
async def test_health_interactor_one_unhealthy(mock_config, mock_repos):
    # Arrange
    openai_repo, chroma_repo, redis_repo, postgres_repo = mock_repos.values()

    # Make one repo raise exception
    postgres_repo.check_health = AsyncMock(side_effect=Exception("Connection failed"))

    interactor = HealthInteractor(
        config=mock_config,
        openai_repo=openai_repo,
        chroma_repo=chroma_repo,
        redis_repo=redis_repo,
        postgres_repo=postgres_repo
    )

    # Act
    result = await interactor()

    # Assert
    assert result["status"] == "degraded"
    assert result["components"]["postgres"]["status"] == "Unhealthy"
    assert "Connection failed" in result["components"]["postgres"]["detail"]
