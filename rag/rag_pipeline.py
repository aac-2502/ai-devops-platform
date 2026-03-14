from rag.vector_store import search
import os
import requests

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434/api/generate")
MODEL = os.getenv("OLLAMA_MODEL", "llama3")
REQUEST_TIMEOUT_SECONDS = float(os.getenv("OLLAMA_TIMEOUT_SECONDS", "10"))


def _is_openai_compatible_url(url: str) -> bool:
    return "/v1/completions" in url


def _build_payload(augmented_prompt: str) -> dict:
    if _is_openai_compatible_url(OLLAMA_URL):
        return {
            "model": MODEL,
            "prompt": augmented_prompt,
            "max_tokens": 256,
        }

    return {
        "model": MODEL,
        "prompt": augmented_prompt,
        "stream": False,
    }


def _extract_response(payload: dict) -> str:
    result = payload.get("response")
    if isinstance(result, str) and result:
        return result

    choices = payload.get("choices")
    if isinstance(choices, list) and choices:
        first = choices[0]
        if isinstance(first, dict):
            text = first.get("text")
            if isinstance(text, str) and text.strip():
                return text.strip()

            message = first.get("message")
            if isinstance(message, dict):
                content = message.get("content")
                if isinstance(content, str) and content.strip():
                    return content.strip()

    raise RuntimeError(
        "RAG backend response missing 'response' or OpenAI-compatible 'choices' field"
    )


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
            json=_build_payload(augmented_prompt),
            timeout=REQUEST_TIMEOUT_SECONDS,
        )
        response.raise_for_status()
        payload = response.json()
    except requests.RequestException as exc:
        raise RuntimeError(f"RAG backend request failed: {exc}") from exc
    except ValueError as exc:
        raise RuntimeError("RAG backend returned invalid JSON") from exc

    return _extract_response(payload)