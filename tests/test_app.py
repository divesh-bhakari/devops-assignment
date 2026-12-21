from app.main import app

def test_home():
    client = app.test_client()
    response = client.get("/")

    assert response.status_code == 200
    assert "message" in response.get_json()

def test_health():
    client = app.test_client()
    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json() == {"status": "healthy"}

def test_environment_variable(monkeypatch):
    monkeypatch.setenv("APP_MESSAGE", "Hello DevOps")

    client = app.test_client()
    response = client.get("/")

    assert response.get_json()["message"] == "Hello DevOps"