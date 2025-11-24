from fastapi.testclient import TestClient
from main import create_application


def test_health_endpoint():
    app = create_application()
    client = TestClient(app)

    response = client.get("/api/health")

    assert response.status_code == 200
    data = response.json()
    assert "status" in data
    assert "components" in data
    assert "response_time" in data
