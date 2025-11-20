from dishka import Provider, provide, Scope
from openai import AsyncOpenAI

from src.config import Config


class OpenAIProvider(Provider):
    @provide(scope=Scope.APP)
    async def provide_async_openai(self, config: Config) -> AsyncOpenAI:
        return AsyncOpenAI(api_key=config.openai.api_key.get_secret_value())
