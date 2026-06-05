from functools import lru_cache
from typing import Literal

from pydantic import Field, SecretStr, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=(".env", ".env.local", ".env.production"),
        extra="ignore",
        case_sensitive=False,
    )

    nvidia_api_key: SecretStr | None = None
    ai_model: str = "nvidia/nemotron-3-ultra-550b-a55b"
    ai_base_url: str = "https://integrate.api.nvidia.com/v1"
    app_origin: str = "https://imicrons-platform.vercel.app"
    app_env: Literal["development", "test", "production"] = "development"

    ai_request_timeout_seconds: float = Field(default=35.0, ge=5.0, le=120.0)
    ai_max_input_chars: int = Field(default=80_000, ge=1_000, le=250_000)
    ai_max_generated_chars: int = Field(default=80_000, ge=1_000, le=200_000)
    ai_max_file_bytes: int = Field(default=10 * 1024 * 1024, ge=1024, le=25 * 1024 * 1024)
    ai_max_files: int = Field(default=5, ge=1, le=10)

    ai_screening_rate_limit: int = Field(default=6, ge=1, le=120)
    ai_assessment_rate_limit: int = Field(default=30, ge=1, le=240)
    ai_design_rate_limit: int = Field(default=12, ge=1, le=120)
    ai_rate_limit_window_seconds: int = Field(default=60, ge=10, le=3600)

    ai_audit_dir: str = ".ai_audit"
    github_api_base_url: str = "https://api.github.com"

    @field_validator("ai_base_url", "app_origin", "github_api_base_url")
    @classmethod
    def validate_urls(cls, value: str) -> str:
        if not value.startswith(("https://", "http://localhost", "http://127.0.0.1")):
            raise ValueError("URL must be HTTPS except for local development")
        return value.rstrip("/")

    @property
    def allowed_origins(self) -> list[str]:
        origins = {
            self.app_origin,
            "http://localhost:5173",
            "http://localhost:4173",
            "http://localhost:3000",
            "http://127.0.0.1:5173",
            "http://127.0.0.1:4173",
            "http://127.0.0.1:3000",
        }
        return sorted(origin for origin in origins if origin)

    @property
    def has_ai_key(self) -> bool:
        return bool(self.nvidia_api_key and self.nvidia_api_key.get_secret_value().strip())


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()

