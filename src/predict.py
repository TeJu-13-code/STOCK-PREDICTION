"""Prediction helpers for the trained stock model."""

from __future__ import annotations


def predict_next_close(model, features: list[float]) -> float:
    """Predict the next closing price for a feature vector."""
    return float(model.predict([features])[0])
