import pdfplumber
from rag.embeddings import embed
from rag.vector_store import index
import numpy as np


def ingest_pdf(path):

    text = ""

    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            text += page.extract_text()

    chunks = text.split("\n\n")

    vectors = np.array([embed(chunk) for chunk in chunks]).astype("float32")

    index.add(vectors)