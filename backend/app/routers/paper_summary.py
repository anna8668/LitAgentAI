from fastapi import APIRouter, UploadFile, File, HTTPException
import shutil
import os
from app.services.summarizer_service import summarize_report

router = APIRouter()

PAPERS_DIR = os.path.join("..", "data", "papers")

@router.get("/list")
async def list_papers():
    if not os.path.exists(PAPERS_DIR):
        return {"papers": []}
    files = [f for f in os.listdir(PAPERS_DIR) if f.endswith(".pdf")]
    return {"papers": files}
UPLOAD_DIR = "temp_uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/summarize")
async def summarize_pdf(file: UploadFile = File(...)):
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported.")

    temp_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    try:
        summary = summarize_report(temp_path)
    finally:
        os.remove(temp_path)

    return {"filename": file.filename, "summary": summary}

@router.post("/summarize-existing")
async def summarize_existing_paper(filename: str):
    file_path = os.path.join(PAPERS_DIR, filename)

    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="File not found.")

    summary = summarize_report(file_path)
    return {"filename": filename, "summary": summary}