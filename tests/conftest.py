from collections.abc import AsyncIterator
from unittest.mock import MagicMock

import pytest
from fastapi import FastAPI
from httpx import ASGITransport, AsyncClient

from app.core.config import Settings, get_settings
from app.main import create_app


@pytest.fixture
def settings() -> Settings:
    return Settings(
        _env_file=None,
        app_env="test",
        log_json=False,
        llm_readiness_check_enabled=False,
        api_key_auth_enabled=False,
    )


@pytest.fixture
def app(settings: Settings) -> FastAPI:
    get_settings.cache_clear()
    return create_app(settings)


@pytest.fixture
async def client(app: FastAPI) -> AsyncIterator[AsyncClient]:
    async with app.router.lifespan_context(app):
        transport = ASGITransport(app=app)
        async with AsyncClient(transport=transport, base_url="http://test") as test_client:
            yield test_client


@pytest.fixture
def mocked_completion() -> MagicMock:
    response = MagicMock()
    response.model = "test-model"
    response.usage = None
    choice = MagicMock()
    choice.message.content = "Generated content"
    choice.finish_reason = "stop"
    response.choices = [choice]
    return response
