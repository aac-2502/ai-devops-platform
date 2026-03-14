from fastapi import APIRouter
from pydantic import BaseModel
from rag.rag_pipeline import rag

router = APIRouter()

class RagRequest(BaseModel):
    prompt: str


@router.post("/rag")
def rag_query(req: RagRequest):

    response = rag(req.prompt)

    return {
        "prompt": req.prompt,
        "response": response
    }