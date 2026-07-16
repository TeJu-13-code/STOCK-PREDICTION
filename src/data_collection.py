"""Utilities for downloading historical stock data."""

from __future__ import annotations

import logging
from pathlib import Path
from typing import Optional

import pandas as pd
import yfinance as yf

logger = logging.getLogger(__name__)


def download_stock_data(ticker: str, start_date: str, end_date: str, save_path: Optional[Path] = None) -> Path:
    """Download stock history for a ticker and save it to CSV."""
    data = yf.download(ticker, start=start_date, end=end_date, progress=False, auto_adjust=False)
    if data.empty:
        raise ValueError(f"No data returned for ticker {ticker}")

    if save_path is None:
        save_path = Path("data/raw") / f"{ticker}.csv"

    save_path.parent.mkdir(parents=True, exist_ok=True)
    data.to_csv(save_path)
    logger.info("Saved %s", save_path)
    return save_path
