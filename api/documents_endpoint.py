from fastapi import APIRouter, UploadFile
from rag.ingest import ingest_pdf

router = APIRouter()

@router.post("/documents")
async def upload_document(file: UploadFile):

    path = f"/tmp/{file.filename}"

    with open(path, "wb") as f:
        f.write(await file.read())

    ingest_pdf(path)

    return {"status": "document indexed"}