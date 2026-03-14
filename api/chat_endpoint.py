from fastapi import APIRouter
from pydantic import BaseModel, Field
from api.llm_gateway import infer

router = APIRouter()

class Message(BaseModel):
    role: str
    content: str

class ChatRequest(BaseModel):
    messages: list[Message] = Field(min_length=1)

@router.post("/chat")
def chat(req: ChatRequest):

    last_message = req.messages[-1].content

    response = infer(last_message)

    return {
        "choices": [
            {
                "message": {
                    "role": "assistant",
                    "content": response
                }
            }
        ]
    }