import asyncio
import logging
from typing import cast

from openai import APIConnectionError, APIStatusError, APITimeoutError, BadRequestError
from openai.types.chat import ChatCompletionMessageParam
from starlette import status

from app.clients.openai_compatible import OpenAICompatibleClient
from app.core.config import Settings
from app.core.errors import AppError, ErrorCode
from app.schemas.generation import GenerateRequest, GenerateResponse, Usage

logger = logging.getLogger("llm_service.generation")


class GenerationService:
    def __init__(
        self,
        client: OpenAICompatibleClient,
        settings: Settings,
        semaphore: asyncio.Semaphore,
    ) -> None:
        self.client = client
        self.settings = settings
        self.semaphore = semaphore

    def validate_request_limits(self, payload: GenerateRequest) -> None:
        if len(payload.messages) > self.settings.max_messages:
            raise AppError(
                title="Too many messages",
                code=ErrorCode.INVALID_REQUEST,
                detail=f"A maximum of {self.settings.max_messages} messages is allowed.",
                status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            )

        total_chars = sum(len(message.content) for message in payload.messages)
        if total_chars > self.settings.max_message_chars:
            raise AppError(
                title="Input is too large",
                code=ErrorCode.INVALID_REQUEST,
                detail=f"Message content exceeds {self.settings.max_message_chars} characters.",
                status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            )

    async def generate(self, payload: GenerateRequest, request_id: str) -> GenerateResponse:
        self.validate_request_limits(payload)

        try:
            async with self.semaphore:
                response = await self.client.client.chat.completions.create(
                    model=self.settings.llm_model,
                    messages=[
                        cast(ChatCompletionMessageParam, message.model_dump())
                        for message in payload.messages
                    ],
                    temperature=(
                        payload.temperature
                        if payload.temperature is not None
                        else self.settings.llm_default_temperature
                    ),
                    max_tokens=(
                        payload.max_tokens
                        if payload.max_tokens is not None
                        else self.settings.llm_default_max_tokens
                    ),
                )
        except APITimeoutError as exc:
            raise AppError(
                title="LLM request timed out",
                code=ErrorCode.LLM_TIMEOUT,
                detail="The upstream model did not respond before the configured timeout.",
                status_code=status.HTTP_504_GATEWAY_TIMEOUT,
            ) from exc
        except APIConnectionError as exc:
            raise AppError(
                title="LLM connection failed",
                code=ErrorCode.LLM_CONNECTION_ERROR,
                detail="The service could not connect to the configured LLM provider.",
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            ) from exc
        except BadRequestError as exc:
            detail = str(exc).lower()
            code = (
                ErrorCode.LLM_CONTEXT_LIMIT if "context" in detail else ErrorCode.LLM_UPSTREAM_ERROR
            )
            raise AppError(
                title="LLM rejected the request",
                code=code,
                detail="The upstream provider rejected the generation request.",
                status_code=status.HTTP_400_BAD_REQUEST,
                metadata={"upstream_status": exc.status_code},
            ) from exc
        except APIStatusError as exc:
            raise AppError(
                title="LLM provider error",
                code=ErrorCode.LLM_UPSTREAM_ERROR,
                detail="The upstream provider returned an error.",
                status_code=status.HTTP_502_BAD_GATEWAY,
                metadata={"upstream_status": exc.status_code},
            ) from exc

        if not response.choices or not response.choices[0].message.content:
            raise AppError(
                title="Empty LLM response",
                code=ErrorCode.LLM_EMPTY_RESPONSE,
                detail="The upstream provider returned no generated content.",
                status_code=status.HTTP_502_BAD_GATEWAY,
            )

        usage = None
        if response.usage is not None:
            usage = Usage(
                prompt_tokens=response.usage.prompt_tokens,
                completion_tokens=response.usage.completion_tokens,
                total_tokens=response.usage.total_tokens,
            )

        choice = response.choices[0]
        logger.info(
            "generation_completed",
            extra={"request_id": request_id, "model": response.model},
        )
        return GenerateResponse(
            content=choice.message.content,
            model=response.model,
            request_id=request_id,
            finish_reason=choice.finish_reason,
            usage=usage,
        )
