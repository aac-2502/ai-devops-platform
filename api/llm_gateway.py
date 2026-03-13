import requests

import os

LLM_URL = os.getenv(
    "LLM_URL",
    "http://localhost:8000/v1/completions"
)

def infer(prompt: str):

    if not LLM_URL:
        return f"Mock response: {prompt}"

    payload = {
        "model": "llama3",
        "prompt": prompt,
        "max_tokens": 100
    }

    try:
        r = requests.post(
            LLM_URL,
            json=payload,
            timeout=10
        )

        r.raise_for_status()

        return r.json()

    except Exception:
        return f"Fallback mock response: {prompt}"