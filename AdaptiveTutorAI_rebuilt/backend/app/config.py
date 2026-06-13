from __future__ import annotations

from pathlib import Path
from pydantic import BaseModel

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
STATE_FILE = DATA_DIR / "state.json"

class Settings(BaseModel):
    app_name: str = "AdaptiveTutor AI"
    api_prefix: str = "/api"
    ollama_base_url: str = "http://localhost:11434"
    ollama_model: str = "gemma2:2b"
    request_timeout_seconds: float = 12.0
    duplicate_similarity_threshold: float = 0.88
    min_mastery_to_advance: float = 72.0

settings = Settings()
