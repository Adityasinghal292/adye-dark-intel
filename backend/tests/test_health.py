from fastapi.testclient import TestClient
from app.main import app


def test_health():
    client = TestClient(app)
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_root():
    client = TestClient(app)
    r = client.get("/")
    assert r.status_code == 200
    assert "ADYE" in r.json()["name"]
