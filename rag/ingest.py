try:
    import pdfplumber
except ImportError:
    pdfplumber = None

from rag.embeddings import embed
from rag.vector_store import index
import numpy as np


def ingest_pdf(path):

    if pdfplumber is None:
        raise RuntimeError("pdfplumber not installed. Install with: pip install pdfplumber")

    text = ""

    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            text += page.extract_text()

    chunks = text.split("\n\n")

    vectors = np.array([embed(chunk) for chunk in chunks]).astype("float32")

    index.add(vectors)