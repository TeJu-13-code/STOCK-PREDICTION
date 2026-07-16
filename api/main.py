"""FastAPI application entry point."""

from fastapi import FastAPI

app = FastAPI(title="Stock Price Prediction API", version="1.0.0")


@app.get("/")
def read_root() -> dict[str, str]:
    """Health check endpoint."""
    return {"message": "Stock Price Prediction API is running"}


@app.get("/health")
def health() -> dict[str, str]:
    """Simple health check endpoint."""
    return {"status": "ok"}
