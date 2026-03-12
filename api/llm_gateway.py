import requests

LLM_URL = "http://llm-service:8000/v1/completions"

def infer(prompt: str):

    payload = {
        "model": "llama3",
        "prompt": prompt,
        "max_tokens": 100
    }

    r = requests.post(LLM_URL, json=payload)

    return r.json()