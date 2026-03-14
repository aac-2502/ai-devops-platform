try:
    from rag.rag_pipeline import rag as _rag_pipeline
except Exception:
    _rag_pipeline = None


def query_rag(prompt: str) -> str:
    if _rag_pipeline is None:
        raise RuntimeError("RAG feature not available")

    return _rag_pipeline(prompt)
