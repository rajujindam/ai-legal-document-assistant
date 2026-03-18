from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/", response_class=HTMLResponse)
async def serve_ui():
    with open("static/index.html", "r", encoding="utf-8") as f:
        return f.read()
    
import os
import shutil
from utils.text_extractor import extract_text
from utils.ner_extractor import extract_entities
from utils.summarizer_offline import summarize_text
from utils.summarizer_gpt import summarize_with_gpt
from utils.rag_qa import answer_question
from utils.risk_analyzer import analyze_risks
from utils.clause_generator import generate_clause


UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.post("/upload-document")
async def upload_document(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    text = extract_text(file_path)

    return {
        "filename": file.filename,
        "text_preview": text[:1000]
    }
@app.post("/extract-entities")
async def extract_ner(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    text = extract_text(file_path)
    entities = extract_entities(text)

    return {
        "filename": file.filename,
        "entities": entities
    }
@app.post("/summarize-offline")
async def summarize_offline(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    text = extract_text(file_path)
    summary = summarize_text(text)

    return {
        "filename": file.filename,
        "summary": summary,
        "method": "offline"
    }
from fastapi import HTTPException

@app.post("/summarize-gpt")
async def summarize_gpt(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    text = extract_text(file_path)

    try:
        summary = summarize_with_gpt(text)
        return {
            "filename": file.filename,
            "summary": summary,
            "method": "gpt"
        }

    except ValueError as e:
        # This happens when OPENAI_API_KEY is not set
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

    except Exception as e:
        # Any other unexpected error
        raise HTTPException(
            status_code=500,
            detail="GPT summarization failed"
        )
@app.post("/ask-question")
async def ask_question(
    question: str = Form(...),
    file: UploadFile = File(...)
):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    text = extract_text(file_path)
    result = answer_question(text, question)

    return {
        "question": question,
        "answer": result["answer"],
        "confidence": result["confidence"]
    }
@app.post("/analyze-risks")
async def analyze_document_risks(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    text = extract_text(file_path)
    risks = analyze_risks(text)

    return {
        "filename": file.filename,
        "total_risks": len(risks),
        "risks": risks
    }
@app.post("/generate-clause")
async def generate_clause_api(
    clause_type: str = Form(...),
    file: UploadFile = File(...)
):
    # save file temporarily
    temp_path = f"temp_{file.filename}"
    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # extract text
    text = extract_text(temp_path)

    # generate clause using document context
    clause = generate_clause(clause_type, text)

    # cleanup
    os.remove(temp_path)

    return {
        "clause_type": clause_type,
        "generated_clause": clause
    }

