from fastapi.testclient import TestClient
from service.main import app, tasks

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_task():
    tasks.clear()
    response = client.post(
        "/tasks",
        json={"title": "Learn GitLab CI"}
    )
    assert response.status_code == 201
    assert response.json()["title"] == "Learn GitLab CI"


def test_missing_task():
    response = client.get("/tasks/99999")
    assert response.status_code == 404
