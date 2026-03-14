from fastapi import APIRouter, HTTPException, UploadFile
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
        raise HTTPException(
            status_code=503,
            detail="Document ingestion feature not available"
        )

    ingest_pdf(path)

    return {"status": "document indexed"}