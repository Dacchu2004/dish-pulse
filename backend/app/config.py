from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Strongly-typed application settings, loaded once from the .env file.

    Field names match the .env keys exactly (MONGO_URI, DB_NAME, CORS_ORIGIN),
    which is how pydantic-settings knows what to bind without extra config.
    """

    MONGO_URI: str
    DB_NAME: str
    CORS_ORIGIN: str

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()


# Single shared instance imported everywhere else in the app.
settings = get_settings()
