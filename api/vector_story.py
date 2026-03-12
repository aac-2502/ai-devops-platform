import chromadb

client = chromadb.Client()

collection = client.create_collection("documents")

def add_document(text):
    collection.add(
        documents=[text],
        ids=[str(hash(text))]
    )

def query(text):
    return collection.query(
        query_texts=[text],
        n_results=2
    )