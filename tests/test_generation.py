from unittest.mock import AsyncMock, MagicMock

from fastapi import FastAPI
from httpx import AsyncClient


async def test_generate_success(
    app: FastAPI,
    client: AsyncClient,
    mocked_completion: MagicMock,
) -> None:
    app.state.llm_client.client.chat.completions.create = AsyncMock(
        return_value=mocked_completion
    )
    response = await client.post(
        "/v1/generate",
        json={"messages": [{"role": "user", "content": "Hello"}]},
    )
    assert response.status_code == 200
    assert response.json()["content"] == "Generated content"
    assert response.headers["X-Request-ID"]


async def test_generate_requires_user_message(client: AsyncClient) -> None:
    response = await client.post(
        "/v1/generate",
        json={"messages": [{"role": "system", "content": "Be concise"}]},
    )
    assert response.status_code == 422
    assert response.json()["code"] == "INVALID_REQUEST"
