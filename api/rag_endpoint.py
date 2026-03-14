from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from services.rag_service import query_rag

router = APIRouter()


class RagRequest(BaseModel):
    prompt: str


@router.post("/rag")
def rag_query(req: RagRequest):
    try:
        response = query_rag(req.prompt)
    except RuntimeError as exc:
        error_text = str(exc)
        detail = (
            "RAG feature not available"
            if error_text == "RAG feature not available"
            else f"RAG backend unavailable: {error_text}"
        )

        raise HTTPException(
            status_code=503,
            detail=detail
        ) from exc

    return {
        "prompt": req.prompt,
        "response": response
    }