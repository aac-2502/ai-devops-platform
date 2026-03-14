import os

from rag.vector_store import add_documents

DOC_PATH = "data/docs"

def load_docs() -> int:
    if not os.path.isdir(DOC_PATH):
        return 0

    texts: list[str] = []

    for file in os.listdir(DOC_PATH):
        path = os.path.join(DOC_PATH, file)

        if not os.path.isfile(path):
            continue

        with open(path, encoding="utf-8") as f:
            text = f.read().strip()

        if text:
            texts.append(text)

    return add_documents(texts)


if __name__ == "__main__":
    loaded = load_docs()
    print(f"Loaded {loaded} documents")
