"""Configuration helpers for the stock prediction project."""

from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
MODELS_DIR = BASE_DIR / "models" / "saved_models"
LOGS_DIR = BASE_DIR / "logs"

DEFAULT_TICKER = os.getenv("DEFAULT_TICKER", "AAPL")
DEFAULT_START_DATE = os.getenv("DEFAULT_START_DATE", "2015-01-01")
DEFAULT_END_DATE = os.getenv("DEFAULT_END_DATE", "2025-01-01")
