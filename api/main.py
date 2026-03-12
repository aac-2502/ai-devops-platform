from fastapi import FastAPI
from pydantic import BaseModel
import random

app = FastAPI()

class PromptRequest(BaseModel):
    prompt: str

@app.get("/")
def health():
    return {"status": "AI DevOps Platform running"}

@app.post("/infer")
def infer(request: PromptRequest):

    fake_responses = [
        "DevOps combines software development and IT operations.",
        "DevOps enables faster software delivery through automation.",
        "DevOps improves collaboration between development and operations teams."
    ]

    return {
        "prompt": request.prompt,
        "response": random.choice(fake_responses)
    }