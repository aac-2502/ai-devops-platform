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
    
def test_metrics_endpoint_returns_metrics():
    response = client.get("/metrics")
    assert response.status_code == 200
    assert "text/plain" in response.headers["content-type"]
    assert "inference_latency_seconds" in response.text
    assert "health_requests_created" in response.text


def test_rag_endpoint(monkeypatch):

    def fake_rag(prompt):
        return "mock response"

    monkeypatch.setattr("api.rag_endpoint.query_rag", fake_rag)

    r = client.post("/rag", json={"prompt": "hello"})

    assert r.status_code == 200


def test_chat_endpoint_rejects_empty_messages():
    r = client.post("/chat", json={"messages": []})
    assert r.status_code == 422


def test_rag_endpoint_returns_503_when_unavailable(monkeypatch):
    def unavailable_rag(_prompt):
        raise RuntimeError("RAG feature not available")

    monkeypatch.setattr("api.rag_endpoint.query_rag", unavailable_rag)

    r = client.post("/rag", json={"prompt": "hello"})

    assert r.status_code == 503
    assert r.json()["detail"] == "RAG feature not available"


def test_rag_endpoint_returns_503_when_backend_fails(monkeypatch):
    def broken_rag(_prompt):
        raise RuntimeError("backend timeout")

    monkeypatch.setattr("api.rag_endpoint.query_rag", broken_rag)

    r = client.post("/rag", json={"prompt": "hello"})

    assert r.status_code == 503
    assert "RAG backend unavailable" in r.json()["detail"]


def test_documents_endpoint_returns_503_when_unavailable(monkeypatch):
    monkeypatch.setattr("api.documents_endpoint.ingest_pdf", None)

    files = {"file": ("sample.txt", b"hello", "text/plain")}
    r = client.post("/documents", files=files)

    assert r.status_code == 503
    assert r.json()["detail"] == "Document ingestion feature not available"


def test_llm_failure(monkeypatch):

    def broken_llm(prompt):
        raise Exception("LLM down")

    monkeypatch.setattr("api.main.run_llm", broken_llm)

    r = client.post("/infer", json={"prompt": "hello"})

    assert r.status_code == 500


def test_llm_gateway_returns_fallback_when_not_strict(monkeypatch):
    from api import llm_gateway

    class Settings:
        llm_url = "http://fake-llm"
        model_name = "llama3"
        request_timeout_seconds = 1.0
        llm_strict = False

    monkeypatch.setattr("api.llm_gateway.get_settings", lambda: Settings())

    def fail_post(*args, **kwargs):
        raise Exception("network down")

    monkeypatch.setattr("api.llm_gateway.requests.post", fail_post)

    result = llm_gateway.infer("hello")

    assert result == "Fallback mock response: hello"


def test_llm_gateway_raises_when_strict(monkeypatch):
    from api import llm_gateway

    class Settings:
        llm_url = "http://fake-llm"
        model_name = "llama3"
        request_timeout_seconds = 1.0
        llm_strict = True

    monkeypatch.setattr("api.llm_gateway.get_settings", lambda: Settings())

    def fail_post(*args, **kwargs):
        raise Exception("network down")

    monkeypatch.setattr("api.llm_gateway.requests.post", fail_post)

    try:
        llm_gateway.infer("hello")
        assert False, "Expected RuntimeError in strict mode"
    except RuntimeError as exc:
        assert "LLM backend error" in str(exc)