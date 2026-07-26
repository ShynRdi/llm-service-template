import asyncio
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.router import api_router
from app.clients.openai_compatible import OpenAICompatibleClient
from app.core.config import Settings, get_settings
from app.core.errors import register_exception_handlers
from app.core.logging import configure_logging
from app.core.middleware import register_middleware
from app.services.generation import GenerationService


def create_app(settings: Settings | None = None) -> FastAPI:
    settings = settings or get_settings()
    configure_logging(settings)

    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        app.state.settings = settings
        client = OpenAICompatibleClient(settings)
        app.state.llm_client = client
        app.state.generation_service = GenerationService(
            client=client,
            settings=settings,
            semaphore=asyncio.Semaphore(settings.max_concurrent_llm_requests),
        )
        yield
        await client.close()

    app = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        description="A reusable FastAPI foundation for OpenAI-compatible LLM services.",
        lifespan=lifespan,
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_allow_origins,
        allow_credentials=False,
        allow_methods=["GET", "POST", "OPTIONS"],
        allow_headers=["Content-Type", "Authorization", "X-API-Key", "X-Request-ID"],
    )
    register_middleware(app)
    register_exception_handlers(app)
    app.include_router(api_router)
    return app


app = create_app()
