from rag.vector_store import add_document
import os

DOC_PATH = "data/docs"

def load_docs():

    for file in os.listdir(DOC_PATH):

        path = os.path.join(DOC_PATH, file)

        with open(path) as f:

            text = f.read()

        add_document(file, text)


if __name__ == "__main__":
    load_docs()
