from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}

def test_time():
    r = client.get("/time")
    assert r.status_code == 200
    data = r.json()
    assert "utc" in data
    assert isinstance(data["utc"], str)

def test_version():
    r = client.get("/version")
    assert r.status_code == 200
    data = r.json()
    assert "version" in data
    assert "name" in data
    assert "author" in data

def test_echo():
    payload = {"message": "Siema", "meta": {"source": "test"}}
    r = client.post("/echo", json=payload)
    assert r.status_code == 200
    assert r.json() == payload

def test_echo_validation_error():
    r = client.post("/echo", json={"message": 123})
    assert r.status_code == 422
