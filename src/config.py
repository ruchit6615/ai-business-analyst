import os
from pathlib import Path

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"

load_dotenv(PROJECT_ROOT / ".env")


def get_setting(name):
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"{name} is not set, check your .env file")
    return value
