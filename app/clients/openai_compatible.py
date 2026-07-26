from openai import AsyncOpenAI

from app.core.config import Settings


class OpenAICompatibleClient:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self.client = AsyncOpenAI(
            base_url=settings.llm_base_url,
            api_key=settings.llm_api_key,
            timeout=settings.llm_timeout_seconds,
            max_retries=settings.llm_max_retries,
        )

    async def close(self) -> None:
        await self.client.close()

    async def check_ready(self) -> None:
        await self.client.models.list()
