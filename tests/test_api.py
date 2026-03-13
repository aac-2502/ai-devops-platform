import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

from fastapi.testclient import TestClient
from api.main import app

client = TestClient(app)


def test_health_endpoint_returns_status():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "AI DevOps Platform running"


def test_infer_endpoint_returns_prompt_and_response(monkeypatch):

    def fake_llm(prompt):
        return "mock response"

    monkeypatch.setattr("api.main.run_llm", fake_llm)

    payload = {"prompt": "Explain DevOps in one sentence"}

    response = client.post("/infer", json=payload)

    assert response.status_code == 200

    body = response.json()

    assert body["prompt"] == payload["prompt"]
    assert isinstance(body["response"], str)