from typing import Literal

from pydantic import BaseModel


class HealthResponse(BaseModel):
    status: Literal["ok", "not_ready"]
    service: str
    version: str


class ReadinessResponse(HealthResponse):
    provider: str | None = None
    model: str | None = None
