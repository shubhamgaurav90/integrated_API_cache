from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200


def test_health():
    response = client.get("/health")
    assert response.status_code == 200


def test_todo():
    response = client.get("/todo")
    assert response.status_code == 200

    data = response.json()

    assert "response_time" in data