from rag.vector_store import search
import os
import requests

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434/api/generate")
MODEL = os.getenv("OLLAMA_MODEL", "llama3")
REQUEST_TIMEOUT_SECONDS = float(os.getenv("OLLAMA_TIMEOUT_SECONDS", "10"))


def rag(prompt: str):

    context = search(prompt)

    augmented_prompt = f"""
    Use the following context to answer the question.

    Context:
    {context}

    Question:
    {prompt}
    """

    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL,
                "prompt": augmented_prompt,
                "stream": False
            },
            timeout=REQUEST_TIMEOUT_SECONDS,
        )
        response.raise_for_status()
        payload = response.json()
    except requests.RequestException as exc:
        raise RuntimeError(f"RAG backend request failed: {exc}") from exc
    except ValueError as exc:
        raise RuntimeError("RAG backend returned invalid JSON") from exc

    result = payload.get("response")

    if not isinstance(result, str) or not result:
        raise RuntimeError("RAG backend response missing 'response' field")

    return result