"""Application settings, read from environment variables or the .env file."""

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    database_url: str
    llm_api_key: SecretStr = SecretStr("")  # unused until app/llm.py is written


settings = Settings()
