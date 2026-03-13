import requests

import os

LLM_URL = os.getenv(
    "LLM_URL",
    "http://llm-service:8000/v1/completions"
)

def infer(prompt: str):

    payload = {
        "model": "llama3",
        "prompt": prompt,
        "max_tokens": 100
    }

    r = requests.post(
        LLM_URL,
        json=payload,
        timeout=60
    )

    r.raise_for_status()

    return r.json()