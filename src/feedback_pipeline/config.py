"""Pipeline configuration — model settings and paths."""

import os
from pathlib import Path

MODEL = "gpt-4o-mini"
TEMPERATURE = 0.0
MAX_TOKENS = 256

PROJECT_DIR = Path(__file__).parent.parent.parent
DATA_DIR = PROJECT_DIR / "data"
DB_PATH = PROJECT_DIR / "data" / "feedback.db"
CSV_PATH = DATA_DIR / "feedback.csv"


def get_api_key() -> str:
    """Retrieve the OpenAI API key from the environment."""
    key = os.environ.get("OPENAI_API_KEY")
    if not key:
        raise ValueError(
            "OPENAI_API_KEY environment variable is not set. "
            "Set it with: export OPENAI_API_KEY='your-key-here'"
        )
    return key
