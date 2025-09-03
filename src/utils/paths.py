import os
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


def get_today_str() -> str:
    return datetime.now().strftime('%Y-%m-%d')


def get_data_dir(date_str: str | None = None) -> Path:
    day = date_str or get_today_str()
    # Go up from src/utils to the root directory
    root_dir = BASE_DIR.parent.parent
    data_dir = root_dir / 'data' / day
    data_dir.mkdir(parents=True, exist_ok=True)
    return data_dir


def get_logs_dir() -> Path:
    # Go up from src/utils to the root directory
    root_dir = BASE_DIR.parent.parent
    logs_dir = root_dir / 'logs'
    logs_dir.mkdir(parents=True, exist_ok=True)
    return logs_dir


def resolve_output_path(filename: str, date_str: str | None = None) -> Path:
    return get_data_dir(date_str) / filename

