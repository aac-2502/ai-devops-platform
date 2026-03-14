from fastapi import APIRouter
from pydantic import BaseModel

try:
    from rag.rag_pipeline import rag
except Exception:
    rag = None

router = APIRouter()

class RagRequest(BaseModel):
    prompt: str


@router.post("/rag")
def rag_query(req: RagRequest):

    if rag is None:
        return {"error": "RAG not available"}
    
    response = rag(req.prompt)

    return {
        "prompt": req.prompt,
        "response": response
    }