"""Environment-driven configuration."""
from __future__ import annotations

import os
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=str(BASE_DIR / ".env"), env_file_encoding="utf-8", extra="ignore"
    )

    app_name: str = "Evals & RL Engineering University"
    environment: str = "development"
    database_url: str = f"sqlite:///{BASE_DIR / 'data' / 'university.db'}"
    cors_origins: str = "http://localhost:3000,http://127.0.0.1:3000"
    token_ttl_hours: int = 24 * 14
    worker_mode: str = "local"  # local | celery
    celery_broker: str = "redis://localhost:6379/0"
    sandbox_timeout_seconds: int = 8
    sandbox_memory_mb: int = 1024
    log_level: str = "INFO"

    @property
    def origins(self) -> list[str]:
        return [o.strip() for o in self.cors_origins.split(",") if o.strip()]


settings = Settings()
