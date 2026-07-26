from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse
from starlette import status

from app.api.dependencies import SettingsDep
from app.schemas.health import HealthResponse, ReadinessResponse

router = APIRouter(prefix="/health", tags=["health"])


@router.get("/live", response_model=HealthResponse)
async def live(settings: SettingsDep) -> HealthResponse:
    return HealthResponse(status="ok", service=settings.app_name, version=settings.app_version)


@router.get("/ready", response_model=ReadinessResponse)
async def ready(request: Request, settings: SettingsDep) -> ReadinessResponse | JSONResponse:
    if not settings.llm_readiness_check_enabled:
        return ReadinessResponse(
            status="ok",
            service=settings.app_name,
            version=settings.app_version,
            provider=settings.llm_base_url,
            model=settings.llm_model,
        )

    try:
        await request.app.state.llm_client.check_ready()
    except Exception:
        return JSONResponse(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            content={
                "status": "not_ready",
                "service": settings.app_name,
                "version": settings.app_version,
                "provider": settings.llm_base_url,
                "model": settings.llm_model,
            },
        )

    return ReadinessResponse(
        status="ok",
        service=settings.app_name,
        version=settings.app_version,
        provider=settings.llm_base_url,
        model=settings.llm_model,
    )
