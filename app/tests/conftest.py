import pytest
import asyncio
from unittest.mock import AsyncMock

from src.config import Config, AppConfig, CORSConfig, PostgresConfig, RedisConfig, ChromaDBConfig, OpenAIConfig
from pydantic import SecretStr
from src.domain.dto.common_dto import LLMResponseDTO


@pytest.fixture
def mock_config():
    config = Config(
        app=AppConfig(
            port=8000,
            environment="test",
            log_level="INFO"
        ),
        cors=CORSConfig(
            allow_origins="*",
            allow_methods="GET,POST,PUT,DELETE",
            allow_headers="*",
            allow_credentials=True
        ),
        postgres=PostgresConfig(
            host="localhost",
            port=5432,
            user="test",
            password=SecretStr("test"),
            db="test",
            debug="false"
        ),
        redis=RedisConfig(
            host="localhost",
            port=6379,
            password=None,
            db=0
        ),
        chromadb=ChromaDBConfig(
            host="localhost",
            port=8000
        ),
        openai=OpenAIConfig(
            openai_api_key=SecretStr("test_key"),
            api_url="",
            max_tokens=1000
        )
    )
    return config


@pytest.fixture
def mock_repos():
    class MockRepo:
        async def check_health(self):
            return "Healthy"

        async def get_question(self, question):
            return None

        async def search(self, question, k):
            return ["doc1", "doc2"]

        async def generate_answer(self, question, context):
            return LLMResponseDTO(answer="Answer", tokens_used=100, sources=["source1"])

        async def add_question(self, dto):
            pass

        async def set_question(self, question, data):
            pass

    from unittest.mock import AsyncMock

    # Create repos with properly mocked methods for assertions
    repos = {}
    for name in ["openai", "chroma", "redis", "postgres"]:
        repo = MockRepo()
        repo.add_question = AsyncMock()
        repo.set_question = AsyncMock()
        repos[name] = repo

    return repos


@pytest.fixture
def mock_transaction_manager():
    class MockTransMgr:
        async def commit(self):
            pass
    return MockTransMgr()


@pytest.fixture
def event_loop():
    return asyncio.get_event_loop()
