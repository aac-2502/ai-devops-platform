from rag.vector_store import search
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3"


def rag(prompt: str):

    context = search(prompt)

    augmented_prompt = f"""
    Use the following context to answer the question.

    Context:
    {context}

    Question:
    {prompt}
    """

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": augmented_prompt,
            "stream": False
        }
    )

    return response.json()["response"]