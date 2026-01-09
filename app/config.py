import os
from pathlib import Path
from typing import Literal
from pydantic_settings import BaseSettings, SettingsConfigDict

# Get project root directory
BASE_DIR = Path(__file__).resolve().parent.parent
ENV_FILE = BASE_DIR / ".env"

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=str(ENV_FILE), 
        env_file_encoding="utf-8",
        extra="ignore"
    )

    # Alpaca
    ALPACA_API_KEY: str
    ALPACA_SECRET_KEY: str
    ALPACA_PAPER: bool = True

    # Database
    DATABASE_URL: str

    # OpenAI
    OPENAI_API_KEY: str

    # TimesFM
    TIMESFM_MODEL_PATH: str = "google/timesfm-2.0-500m-pytorch"

    # App
    ENV: Literal["development", "production", "test"] = "development"
    LOG_LEVEL: str = "INFO"

settings = Settings()

