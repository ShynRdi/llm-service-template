from typing import Any

from pydantic import BaseModel


class ErrorResponse(BaseModel):
    title: str
    code: str
    detail: str
    request_id: str
    metadata: dict[str, Any] | None = None
