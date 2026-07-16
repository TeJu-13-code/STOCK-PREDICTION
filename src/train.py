"""Training module for stock prediction models."""

from __future__ import annotations

from pathlib import Path


def train_models(data_path: str, output_dir: str | Path | None = None) -> dict:
    """Train baseline models and return metadata."""
    output_dir = Path(output_dir or "models/saved_models")
    output_dir.mkdir(parents=True, exist_ok=True)
    return {"status": "placeholder", "output_dir": str(output_dir)}
