import secrets

from starlette import status

from app.core.config import Settings
from app.core.errors import AppError, ErrorCode


async def verify_service_api_key(
    settings: Settings,
    x_api_key: str | None,
) -> None:
    if not settings.api_key_auth_enabled:
        return

    if not x_api_key or not secrets.compare_digest(x_api_key, settings.service_api_key):
        raise AppError(
            title="Authentication required",
            code=ErrorCode.AUTHENTICATION_REQUIRED,
            detail="A valid X-API-Key header is required.",
            status_code=status.HTTP_401_UNAUTHORIZED,
        )
