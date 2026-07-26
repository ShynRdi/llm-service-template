from fastapi import APIRouter, Depends, Request

from app.api.dependencies import GenerationServiceDep, require_api_key
from app.schemas.common import ErrorResponse
from app.schemas.generation import GenerateRequest, GenerateResponse

router = APIRouter(prefix="/v1", tags=["generation"])


@router.post(
    "/generate",
    response_model=GenerateResponse,
    dependencies=[Depends(require_api_key)],
    responses={
        400: {"model": ErrorResponse},
        401: {"model": ErrorResponse},
        502: {"model": ErrorResponse},
    },
)
async def generate(
    payload: GenerateRequest,
    request: Request,
    service: GenerationServiceDep,
) -> GenerateResponse:
    return await service.generate(payload, request.state.request_id)
