import pytest
from unittest.mock import AsyncMock

from src.application.interfaces.interactors.question_interactor import AskQuestionInteractor
from src.domain.dto.common_dto import LLMResponseDTO


@pytest.mark.asyncio
async def test_ask_question_cached_response(mock_config, mock_repos, mock_transaction_manager):
    # Arrange
    openai_repo, chroma_repo, redis_repo, postgres_repo = mock_repos.values()

    # Mock cached response
    cache_data = {
        "answer": "Cached answer",
        "sources": ["source1"],
        "tokens_used": 50,
        "processing_time": 0.1
    }
    redis_repo.get_question = AsyncMock(return_value=cache_data)

    interactor = AskQuestionInteractor(
        config=mock_config,
        openai_repo=openai_repo,
        chroma_repo=chroma_repo,
        redis_repo=redis_repo,
        postgres_repo=postgres_repo,
        transaction_manager=mock_transaction_manager
    )

    # Act
    result = await interactor("What is AI?")

    # Assert
    assert result.answer == "Cached answer"
    assert result.sources == ["source1"]
    assert result.tokens_used == 50
    # Ensure no further processing
    redis_repo.set_question.assert_not_called()
    postgres_repo.add_question.assert_not_called()


@pytest.mark.asyncio
async def test_ask_question_new_question(mock_config, mock_repos, mock_transaction_manager):
    # Arrange
    openai_repo, chroma_repo, redis_repo, postgres_repo = mock_repos.values()

    # No cache
    redis_repo.get_question = AsyncMock(return_value=None)
    chroma_repo.search = AsyncMock(return_value=["doc1", "doc2"])
    openai_repo.generate_answer = AsyncMock(return_value=LLMResponseDTO(
        answer="Generated answer",
        tokens_used=100,
        sources=["source1"]
    ))

    interactor = AskQuestionInteractor(
        config=mock_config,
        openai_repo=openai_repo,
        chroma_repo=chroma_repo,
        redis_repo=redis_repo,
        postgres_repo=postgres_repo,
        transaction_manager=mock_transaction_manager
    )

    # Act
    result = await interactor("What is AI?")

    # Assert
    assert result.answer == "Generated answer"
    assert result.sources == ["source1"]
    assert result.tokens_used == 100
    redis_repo.get_question.assert_called_once()
    chroma_repo.search.assert_called_once()
    openai_repo.generate_answer.assert_called_once()
    postgres_repo.add_question.assert_called_once()
    redis_repo.set_question.assert_called_once()


@pytest.mark.asyncio
async def test_ask_question_no_documents(mock_config, mock_repos, mock_transaction_manager):
    # Arrange
    openai_repo, chroma_repo, redis_repo, postgres_repo = mock_repos.values()

    redis_repo.get_question = AsyncMock(return_value=None)
    chroma_repo.search = AsyncMock(return_value=[])  # No documents

    interactor = AskQuestionInteractor(
        config=mock_config,
        openai_repo=openai_repo,
        chroma_repo=chroma_repo,
        redis_repo=redis_repo,
        postgres_repo=postgres_repo,
        transaction_manager=mock_transaction_manager
    )

    # Act & Assert
    with pytest.raises(Exception):  # HTTPException
        await interactor("What is AI?")
