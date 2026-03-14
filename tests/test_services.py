from services import chat_service, rag_service


class Msg:
    def __init__(self, content: str):
        self.content = content


def test_chat_service_returns_assistant_message_from_string(monkeypatch):
    monkeypatch.setattr("services.chat_service.infer", lambda prompt: "hello from llm")

    result = chat_service.generate_chat_completion([Msg("hello")])

    assert result["choices"][0]["message"]["role"] == "assistant"
    assert result["choices"][0]["message"]["content"] == "hello from llm"


def test_chat_service_extracts_openai_style_dict(monkeypatch):
    monkeypatch.setattr(
        "services.chat_service.infer",
        lambda prompt: {"choices": [{"message": {"content": "from dict"}}]},
    )

    result = chat_service.generate_chat_completion([{"content": "hello"}])

    assert result["choices"][0]["message"]["content"] == "from dict"


def test_chat_service_rejects_empty_messages():
    try:
        chat_service.generate_chat_completion([])
        assert False, "Expected ValueError"
    except ValueError as exc:
        assert "messages cannot be empty" in str(exc)


def test_rag_service_raises_when_pipeline_unavailable(monkeypatch):
    monkeypatch.setattr("services.rag_service._rag_pipeline", None)

    try:
        rag_service.query_rag("hello")
        assert False, "Expected RuntimeError"
    except RuntimeError as exc:
        assert "RAG feature not available" in str(exc)


def test_rag_service_returns_pipeline_output(monkeypatch):
    monkeypatch.setattr("services.rag_service._rag_pipeline", lambda prompt: "answer")

    result = rag_service.query_rag("hello")

    assert result == "answer"
