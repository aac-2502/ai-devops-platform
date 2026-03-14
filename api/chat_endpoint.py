from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from services.chat_service import generate_chat_completion

router = APIRouter()

class Message(BaseModel):
    role: str
    content: str

class ChatRequest(BaseModel):
    messages: list[Message] = Field(min_length=1)

@router.post("/chat")
def chat(req: ChatRequest):
    try:
        return generate_chat_completion(req.messages)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc