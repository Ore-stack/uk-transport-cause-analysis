from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_analytics_summary() -> None:
    response = client.get("/analytics/summary")

    assert response.status_code == 200
    assert response.json()["total_incidents"] == 2
