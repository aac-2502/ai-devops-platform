import importlib


try:
    SentenceTransformer = importlib.import_module(
        "sentence_transformers"
    ).SentenceTransformer
except ImportError:
    SentenceTransformer = None


MODEL_NAME = "all-MiniLM-L6-v2"
_model = None


def _get_model():
    global _model

    if SentenceTransformer is None:
        raise RuntimeError(
            "sentence-transformers not installed. Install api/requirements_rag.txt"
        )

    if _model is None:
        _model = SentenceTransformer(MODEL_NAME)

    return _model


def embed(text: str):
    return _get_model().encode(text)