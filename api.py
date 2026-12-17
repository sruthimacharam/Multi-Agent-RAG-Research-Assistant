
from fastapi import FastAPI, HTTPException, UploadFile, File
from pydantic import BaseModel
from retrieval import analyze_question, compare_papers, detect_research_gaps
from upload import process_pdf
import os
import shutil
import uuid


app = FastAPI(
    title="Research Paper Analysis API",
    description="AI-powered Multi-Agent RAG System",
    version="1.0.0"
)


# Request models
class QuestionRequest(BaseModel):
    question: str
    paper_id: str


class CompareRequest(BaseModel):
    paper_id_1: str
    paper_id_2: str


# Home endpoint
@app.get("/")
def home():
    return {
        "status": "success",
        "message": "Research Paper Analysis API is running!"
    }


# Health check
@app.get("/health")
def health_check():
    return {"status": "healthy"}


# Ask questions about a research paper
@app.post("/ask")
def ask_question(request: QuestionRequest):
    try:
        return analyze_question(
            request.question,
            request.paper_id
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


# Upload a research paper
@app.post("/upload-pdf")
def upload_pdf(file: UploadFile = File(...)):

    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )

    paper_id = str(uuid.uuid4())

    upload_directory = "uploaded_papers"
    os.makedirs(upload_directory, exist_ok=True)

    file_path = os.path.join(
        upload_directory,
        f"{paper_id}.pdf"
    )

    try:
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        result = process_pdf(file_path, paper_id)

        return result

    except Exception as e:

        if os.path.exists(file_path):
            os.remove(file_path)

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

    finally:
        file.file.close()


# Compare two research papers
@app.post("/compare-papers")
def compare_research_papers(request: CompareRequest):

    if request.paper_id_1 == request.paper_id_2:
        raise HTTPException(
            status_code=400,
            detail="Please provide two different paper IDs."
        )

    try:
        return compare_papers(
            request.paper_id_1,
            request.paper_id_2
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
@app.post("/research-gaps")
def research_gap_analysis(request: CompareRequest):

    if request.paper_id_1 == request.paper_id_2:
        raise HTTPException(
            status_code=400,
            detail="Please provide two different paper IDs."
        )

    try:
        return detect_research_gaps(
            request.paper_id_1,
            request.paper_id_2
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )