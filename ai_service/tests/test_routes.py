from fastapi.testclient import TestClient

from ai_service.main import app


def test_health_route_does_not_expose_secrets() -> None:
    client = TestClient(app)
    response = client.get("/api/ai/health")
    assert response.status_code == 200
    text = response.text.lower()
    assert "nvapi" not in text
    assert "configured" in response.json()

