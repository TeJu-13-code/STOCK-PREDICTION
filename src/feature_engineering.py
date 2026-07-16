"""Feature engineering pipeline for stock prediction."""

from __future__ import annotations

import pandas as pd


def create_features(df: pd.DataFrame) -> pd.DataFrame:
    """Create engineered features for modeling."""
    features = df.copy()
    features["Return"] = features["Close"].pct_change()
    features["LogReturn"] = features["Close"].pct_change().apply(lambda x: 0 if x == 0 else x)
    features["Target"] = features["Close"].shift(-1)
    return features
