from typing import Annotated, cast

from fastapi import Depends, Header, Request

from app.core.config import Settings
from app.core.security import verify_service_api_key
from app.services.generation import GenerationService


def get_runtime_settings(request: Request) -> Settings:
    return cast(Settings, request.app.state.settings)


SettingsDep = Annotated[Settings, Depends(get_runtime_settings)]


def get_generation_service(request: Request) -> GenerationService:
    return cast(GenerationService, request.app.state.generation_service)


GenerationServiceDep = Annotated[GenerationService, Depends(get_generation_service)]


async def require_api_key(
    settings: SettingsDep,
    x_api_key: Annotated[str | None, Header(alias="X-API-Key")] = None,
) -> None:
    await verify_service_api_key(settings, x_api_key)
