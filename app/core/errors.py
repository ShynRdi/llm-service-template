from enum import StrEnum
from typing import Any

from fastapi import FastAPI, Request
from fastapi.encoders import jsonable_encoder
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette import status


class ErrorCode(StrEnum):
    AUTHENTICATION_REQUIRED = "AUTHENTICATION_REQUIRED"
    INVALID_REQUEST = "INVALID_REQUEST"
    LLM_CONNECTION_ERROR = "LLM_CONNECTION_ERROR"
    LLM_TIMEOUT = "LLM_TIMEOUT"
    LLM_UPSTREAM_ERROR = "LLM_UPSTREAM_ERROR"
    LLM_EMPTY_RESPONSE = "LLM_EMPTY_RESPONSE"
    LLM_CONTEXT_LIMIT = "LLM_CONTEXT_LIMIT"
    INTERNAL_SERVER_ERROR = "INTERNAL_SERVER_ERROR"


class AppError(Exception):
    def __init__(
        self,
        *,
        title: str,
        code: ErrorCode,
        detail: str,
        status_code: int,
        metadata: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(detail)
        self.title = title
        self.code = code
        self.detail = detail
        self.status_code = status_code
        self.metadata = metadata or {}


def _request_id(request: Request) -> str:
    return getattr(request.state, "request_id", "unknown")


def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(AppError)
    async def app_error_handler(request: Request, exc: AppError) -> JSONResponse:
        return JSONResponse(
            status_code=exc.status_code,
            content=jsonable_encoder(
                {
                    "title": exc.title,
                    "code": exc.code,
                    "detail": exc.detail,
                    "request_id": _request_id(request),
                    "metadata": exc.metadata or None,
                }
            ),
        )

    @app.exception_handler(RequestValidationError)
    async def validation_error_handler(
        request: Request, exc: RequestValidationError
    ) -> JSONResponse:
        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            content=jsonable_encoder(
                {
                    "title": "Request validation failed",
                    "code": ErrorCode.INVALID_REQUEST,
                    "detail": "One or more request fields are invalid.",
                    "request_id": _request_id(request),
                    "errors": exc.errors(),
                }
            ),
        )

    @app.exception_handler(Exception)
    async def unexpected_error_handler(request: Request, exc: Exception) -> JSONResponse:
        import logging

        logging.getLogger("llm_service.error").exception(
            "unexpected_error",
            extra={"request_id": _request_id(request)},
        )
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={
                "title": "Internal server error",
                "code": ErrorCode.INTERNAL_SERVER_ERROR,
                "detail": "An unexpected error occurred.",
                "request_id": _request_id(request),
            },
        )
