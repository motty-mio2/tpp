from pathlib import Path
from typing import Optional

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", extra="ignore"
    )

    GMAIL_CREDENTIALS: str = "credentials.json"
    GEMINI_API_KEY: Optional[str] = None
    NOTION_API_KEY: Optional[str] = None
    NOTION_DATABASE_ID: Optional[str] = None
    GMAIL_API_SECRET: Optional[str] = None
    GCLOUD_CLIENT_ID: Optional[str] = None
    root_dir: Path = Path(__file__).parents[2]


settings = Settings()
