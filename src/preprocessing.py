"""Data cleaning and preprocessing utilities."""

from __future__ import annotations

import pandas as pd


def load_and_clean_data(csv_path: str) -> pd.DataFrame:
    """Load stock data and perform basic cleaning."""
    df = pd.read_csv(csv_path, parse_dates=["Date"] if "Date" in pd.read_csv(csv_path, nrows=0).columns else [])
    if "Date" in df.columns:
        df = df.sort_values("Date").reset_index(drop=True)
    return df
