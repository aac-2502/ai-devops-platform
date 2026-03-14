import importlib


try:
    pdfplumber = importlib.import_module("pdfplumber")
except ImportError:
    pdfplumber = None

from rag.vector_store import add_documents


def ingest_pdf(path):

    if pdfplumber is None:
        raise RuntimeError("pdfplumber not installed. Install api/requirements_rag.txt")

    text = ""

    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text() or ""
            text += page_text

    chunks = [chunk.strip() for chunk in text.split("\n\n") if chunk.strip()]

    if not chunks:
        return 0

    return add_documents(chunks)