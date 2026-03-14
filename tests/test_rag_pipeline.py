import sys
from pathlib import Path

import pytest
import requests

sys.path.append(str(Path(__file__).resolve().parents[1]))

from rag import rag_pipeline


class FakeResponse:
    def __init__(self, payload):
        self._payload = payload

    def raise_for_status(self):
        return None

    def json(self):
        return self._payload


def test_rag_pipeline_returns_response_and_uses_timeout(monkeypatch):
    called = {}

    monkeypatch.setattr("rag.rag_pipeline.search", lambda prompt: ["context"])

    def fake_post(url, json, timeout):
        called["url"] = url
        called["json"] = json
        called["timeout"] = timeout
        return FakeResponse({"response": "mock rag response"})

    monkeypatch.setattr("rag.rag_pipeline.requests.post", fake_post)

    result = rag_pipeline.rag("hello")

    assert result == "mock rag response"
    assert called["url"] == rag_pipeline.OLLAMA_URL
    assert called["json"]["model"] == rag_pipeline.MODEL
    assert called["timeout"] == rag_pipeline.REQUEST_TIMEOUT_SECONDS


def test_rag_pipeline_supports_openai_compatible_choices(monkeypatch):
    monkeypatch.setattr("rag.rag_pipeline.search", lambda prompt: ["context"])
    monkeypatch.setattr(
        "rag.rag_pipeline.OLLAMA_URL",
        "http://llm-service:8000/v1/completions",
    )

    def fake_post(url, json, timeout):
        assert json["model"] == rag_pipeline.MODEL
        assert "max_tokens" in json
        assert "stream" not in json
        return FakeResponse({"choices": [{"text": "from vllm"}]})

    monkeypatch.setattr("rag.rag_pipeline.requests.post", fake_post)

    result = rag_pipeline.rag("hello")

    assert result == "from vllm"


def test_rag_pipeline_raises_runtime_error_on_http_failure(monkeypatch):
    monkeypatch.setattr("rag.rag_pipeline.search", lambda prompt: ["context"])

    def fake_post(url, json, timeout):
        raise requests.Timeout("backend timeout")

    monkeypatch.setattr("rag.rag_pipeline.requests.post", fake_post)

    with pytest.raises(RuntimeError, match="RAG backend request failed"):
        rag_pipeline.rag("hello")


def test_rag_pipeline_raises_runtime_error_on_missing_response_field(monkeypatch):
    monkeypatch.setattr("rag.rag_pipeline.search", lambda prompt: ["context"])
    monkeypatch.setattr(
        "rag.rag_pipeline.requests.post",
        lambda url, json, timeout: FakeResponse({}),
    )

    with pytest.raises(RuntimeError, match="missing 'response' or OpenAI-compatible 'choices'"):
        rag_pipeline.rag("hello")
