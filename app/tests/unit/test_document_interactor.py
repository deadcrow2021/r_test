import pytest
from unittest.mock import AsyncMock, MagicMock

from src.application.interfaces.interactors.document_interactor import AddDocumentIntreractor


@pytest.mark.asyncio
async def test_add_document_success(mock_config, mock_repos):
    # Arrange
    chroma_repo = mock_repos["chroma"]

    chroma_repo.add_document = AsyncMock(return_value="doc123")

    interactor = AddDocumentIntreractor(
        config=mock_config,
        chroma_repo=chroma_repo
    )

    # Mock file
    file = MagicMock()
    file.filename = "test.txt"
    file.read = AsyncMock(return_value=b"Test content")
    file.close = AsyncMock()

    # Act
    result = await interactor(file)

    # Assert
    assert result.message == "Document uploaded successfully"
    assert result.document_id == "doc123"
    assert result.filename == "test.txt"
    chroma_repo.add_document.assert_called_once()


@pytest.mark.asyncio
async def test_add_document_invalid_extension(mock_config, mock_repos):
    # Arrange
    chroma_repo = mock_repos["chroma"]

    interactor = AddDocumentIntreractor(
        config=mock_config,
        chroma_repo=chroma_repo
    )

    # Mock file with invalid extension
    file = MagicMock()
    file.filename = "test.pdf"

    # Act & Assert
    with pytest.raises(Exception):  # HTTPException
        await interactor(file)
