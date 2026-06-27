from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "UK Transport Cause Analysis API"
    app_version: str = "0.1.0"
    environment: str = Field(default="local", alias="ENVIRONMENT")
    log_level: str = Field(default="INFO", alias="LOG_LEVEL")

    database_url: str = Field(
        default="postgresql+psycopg://transport:transport@localhost:5432/transport",
        alias="DATABASE_URL",
    )
    redis_url: str = Field(default="redis://localhost:6379/0", alias="REDIS_URL")
    admin_api_key: str | None = Field(default=None, alias="ADMIN_API_KEY")
    tfl_base_url: str = Field(default="https://api.tfl.gov.uk", alias="TFL_BASE_URL")
    tfl_app_key: str | None = Field(default=None, alias="TFL_APP_KEY")

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        populate_by_name=True,
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
