try:
    import faiss
except ImportError:
    faiss = None

import numpy as np
from rag.embeddings import embed

documents = [
    "Terraform is used for infrastructure as code",
    "Kubernetes manages container orchestration",
    "GitHub Actions enables CI/CD automation",
]

vectors = np.array([embed(doc) for doc in documents]).astype("float32")

index = faiss.IndexFlatL2(vectors.shape[1])
index.add(vectors)


def search(query: str, k=2):
    if faiss is None:
        raise RuntimeError("FAISS not installed. Install with: pip install faiss-cpu")

    q = np.array([embed(query)]).astype("float32")
    distances, indices = index.search(q, k)

    return [documents[i] for i in indices[0]]