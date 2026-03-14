import importlib


try:
    faiss = importlib.import_module("faiss")
except ImportError:
    faiss = None

try:
    import numpy as np
except ImportError:
    np = None

from rag.embeddings import embed

documents = [
    "Terraform is used for infrastructure as code",
    "Kubernetes manages container orchestration",
    "GitHub Actions enables CI/CD automation",
]

index = None


def _ensure_dependencies():
    if faiss is None:
        raise RuntimeError("FAISS not installed. Install api/requirements_rag.txt")

    if np is None:
        raise RuntimeError("numpy not installed. Install api/requirements_rag.txt")


def _build_vectors(texts: list[str]):
    return np.array([embed(text) for text in texts]).astype("float32")


def get_or_create_index():
    global index

    _ensure_dependencies()

    if index is None:
        vectors = _build_vectors(documents)
        index = faiss.IndexFlatL2(vectors.shape[1])
        index.add(vectors)

    return index


def add_documents(texts: list[str]):
    if not texts:
        return 0

    current_index = get_or_create_index()
    vectors = _build_vectors(texts)
    current_index.add(vectors)
    documents.extend(texts)

    return len(texts)


def search(query: str, k=2):
    current_index = get_or_create_index()

    q = np.array([embed(query)]).astype("float32")
    distances, indices = current_index.search(q, k)

    return [documents[i] for i in indices[0]]