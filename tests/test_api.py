from fastapi.testclient import TestClient

from api.main import app


client = TestClient(app)


def test_health_endpoint_returns_status() -> None:
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "AI DevOps Platform running"


def test_infer_endpoint_returns_prompt_and_response() -> None:
    payload = {"prompt": "Explain DevOps in one sentence"}
    response = client.post("/infer", json=payload)

    assert response.status_code == 200
    body = response.json()
    assert body["prompt"] == payload["prompt"]
    assert isinstance(body["response"], str)
    assert body["response"]

from fastapi.testclient import TestClient
from api.main import app

client = TestClient(app)


def test_infer_endpoint_returns_prompt_and_response(monkeypatch):

    def fake_llm(prompt):
        return {"text": "mock response"}

    # reemplaza run_llm durante el test
    monkeypatch.setattr("api.main.run_llm", fake_llm)

    response = client.post(
        "/infer",
        json={"prompt": "hello"}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["prompt"] == "hello"
    assert "response" in data
