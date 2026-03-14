import requests
from core.config import get_settings

def infer(prompt: str):
    settings = get_settings()
    llm_url = settings.llm_url

    if not llm_url:
        return f"Mock response: {prompt}"

    payload = {
        "model": settings.model_name,
        "prompt": prompt,
        "max_tokens": 100
    }

    try:
        r = requests.post(
            llm_url,
            json=payload,
            timeout=settings.request_timeout_seconds
        )

        r.raise_for_status()

        return r.json()

    except Exception as exc:
        if settings.llm_strict:
            raise RuntimeError(f"LLM backend error: {exc}") from exc
        return f"Fallback mock response: {prompt}"