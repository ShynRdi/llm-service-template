from collections.abc import AsyncIterator

from fastapi import FastAPI
from httpx import ASGITransport, AsyncClient

from app.core.config import Settings
from app.main import create_app


async def test_api_key_auth_rejects_missing_key() -> None:
    app: FastAPI = create_app(
        Settings(
            app_env="test",
            log_json=False,
            llm_readiness_check_enabled=False,
            api_key_auth_enabled=True,
            service_api_key="secret",
        )
    )
    async with app.router.lifespan_context(app):
        async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
            response = await client.post(
                "/v1/generate",
                json={"messages": [{"role": "user", "content": "Hello"}]},
            )
    assert response.status_code == 401
