"""Application configuration loaded from environment and local .env."""

from dataclasses import dataclass
import os
from pathlib import Path

from dotenv import load_dotenv


PROJECT_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(PROJECT_ROOT / ".env")


@dataclass(frozen=True)
class Settings:
    """Settings needed by the current starter application."""

    gemini_api_key: str | None
    gemini_model: str


def get_settings() -> Settings:
    """Return settings without logging or exposing secret values."""

    key = os.getenv("GEMINI_API_KEY", "").strip()
    return Settings(
        gemini_api_key=key or None,
        gemini_model=os.getenv("GEMINI_MODEL", "gemini-3.8-flash").strip(),
    )
