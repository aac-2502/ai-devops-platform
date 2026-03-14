from fastapi import APIRouter, UploadFile
try:
    from rag.ingest import ingest_pdf
except Exception:
    ingest_pdf = None

router = APIRouter()

@router.post("/documents")
async def upload_document(file: UploadFile):

    path = f"/tmp/{file.filename}"

    with open(path, "wb") as f:
        f.write(await file.read())

    if ingest_pdf is None:
        return {"error": "PDF ingestion not available"}

    ingest_pdf(path)

    return {"status": "document indexed"}