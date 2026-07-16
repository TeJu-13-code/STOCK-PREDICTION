"""Basic test suite for the project scaffold."""

from api.main import app


def test_health_endpoint() -> None:
    """The health endpoint should respond successfully."""
    from fastapi.testclient import TestClient

    client = TestClient(app)
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
