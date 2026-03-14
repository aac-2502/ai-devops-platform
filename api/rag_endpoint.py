from fastapi import APIRouter, HTTPException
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
        raise HTTPException(
            status_code=503,
            detail="RAG feature not available"
        )

    try:
        response = rag(req.prompt)
    except RuntimeError as exc:
        raise HTTPException(
            status_code=503,
            detail=f"RAG backend unavailable: {exc}"
        ) from exc

    return {
        "prompt": req.prompt,
        "response": response
    }