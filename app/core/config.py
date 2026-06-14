from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    github_api_base_url: str = "https://api.github.com"
    github_pat: str = ""           # Personal Access Token (optional default)
    app_env: str = "development"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


@lru_cache()
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
