import json
from functools import lru_cache
from typing import Annotated, Literal

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, NoDecode, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    app_name: str = "LLM Service Template"
    app_version: str = "0.1.0"
    app_env: Literal["development", "test", "staging", "production"] = "development"
    app_host: str = "0.0.0.0"
    app_port: int = Field(default=8000, ge=1, le=65535)
    app_workers: int = Field(default=1, ge=1, le=32)
    app_reload: bool = False

    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = "INFO"
    log_json: bool = True

    llm_base_url: str = "http://localhost:8001/v1"
    llm_api_key: str = "change-me"
    llm_model: str = "your-model-name"
    llm_timeout_seconds: float = Field(default=60.0, gt=0, le=600)
    llm_max_retries: int = Field(default=2, ge=0, le=10)
    llm_default_temperature: float = Field(default=0.2, ge=0, le=2)
    llm_default_max_tokens: int = Field(default=512, ge=1, le=32768)
    llm_readiness_check_enabled: bool = True

    max_messages: int = Field(default=50, ge=1, le=500)
    max_message_chars: int = Field(default=50_000, ge=1, le=2_000_000)
    max_concurrent_llm_requests: int = Field(default=20, ge=1, le=1000)

    api_key_auth_enabled: bool = False
    service_api_key: str = "change-this-service-key"
    cors_allow_origins: Annotated[list[str], NoDecode] = Field(
        default_factory=lambda: ["http://localhost:3000", "http://localhost:5173"]
    )

    @field_validator("cors_allow_origins", mode="before")
    @classmethod
    def parse_origins(cls, value: object) -> object:
        if not isinstance(value, str):
            return value

        value = value.strip()
        if not value:
            return []
        if value.startswith("["):
            decoded = json.loads(value)
            if not isinstance(decoded, list):
                raise ValueError("CORS_ALLOW_ORIGINS JSON value must be an array.")
            return decoded
        return [origin.strip() for origin in value.split(",") if origin.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()
