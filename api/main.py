from fastapi import FastAPI
from pydantic import BaseModel

try:
    from api.llm_gateway import infer as run_llm
except ImportError:
    from .llm_client import run_llm

app = FastAPI()

class PromptRequest(BaseModel):
    prompt: str

@app.get("/")
def health():
    return {"status": "AI DevOps Platform running"}

@app.post("/infer")
def infer(request: PromptRequest):
    return {
        "prompt": request.prompt,
        "response": run_llm(request.prompt)
    }