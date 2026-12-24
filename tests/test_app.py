import pytest

from app.main import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as test_client:
        yield test_client


def test_home(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.get_json()["application"] == "MaterialTrack"


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json()["status"] == "healthy"


def test_dashboard(client):
    response = client.get("/dashboard")
    assert response.status_code == 200
    assert b"MaterialTrack" in response.data


def test_sample(client):
    response = client.get("/sample")
    assert response.status_code == 200
    assert len(response.get_json()) == 5


def test_valid_inventory(client):
    response = client.post("/validate", json=[{
        "id": "MAT001",
        "material": "Cement",
        "quantity": 100,
        "minimum_stock": 50,
    }])
    assert response.status_code == 200
    assert response.get_json()["summary"]["sufficient_stock"] == 1


@pytest.mark.parametrize("payload", [{"id": "MAT001"}, [123], "invalid"])
def test_invalid_json_structure(client, payload):
    assert client.post("/validate", json=payload).status_code == 400


def test_version(client, monkeypatch):
    monkeypatch.setenv("APP_VERSION", "test-commit")
    monkeypatch.setenv("APP_BUILD", "test-build")
    response = client.get("/version")
    assert response.status_code == 200
    assert response.get_json() == {"commit": "test-commit", "build": "test-build"}
