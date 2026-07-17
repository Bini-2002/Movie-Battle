from functools import lru_cache
from typing import List

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    # TMDB
    tmdb_read_access_token: str = "PLACEHOLDER_TMDB_TOKEN"
    tmdb_base_url: str = "https://api.themoviedb.org/3"

    # Database
    database_url: str = "sqlite:///./movie_battle.db"

    # CORS — comma-separated list of allowed origins
    cors_origins: List[str] = ["http://localhost:5173", "http://localhost:3000"]

    # App
    app_env: str = "development"


@lru_cache
def get_settings() -> Settings:
    return Settings()
