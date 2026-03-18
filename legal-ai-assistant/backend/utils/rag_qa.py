import re
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

_model = None


def _get_model():
    global _model
    if _model is None:
        # Lazy-load: avoids blocking app import / server startup.
        _model = SentenceTransformer("all-MiniLM-L6-v2")
    return _model

def chunk_text(text, chunk_size=500):
    words = text.split()
    return [" ".join(words[i:i + chunk_size]) for i in range(0, len(words), chunk_size)]

def extract_amount(text):
    match = re.search(r"(₹|Rs\.?)\s?\d{1,3}(?:,\d{2,3})+", text)
    return match.group() if match else None

def extract_parties(text):
    match = re.search(r"between\s+(.*?)\s+and\s+(.*?)[,\.]", text, re.IGNORECASE)
    if match:
        return [match.group(1).strip(), match.group(2).strip()]
    return None

def extract_dates(text):
    return re.findall(r"\d{1,2}\s+\w+\s+\d{4}", text)

def extract_duration(text):
    match = re.search(r"\b\d+\s+(years?|months?)\b", text, re.IGNORECASE)
    return match.group() if match else None

def extract_governing_law(text):
    match = re.search(r"governed by.*?laws of\s+([A-Za-z\s]+)", text, re.IGNORECASE)
    return match.group(1).strip() if match else None

def extract_termination_notice(text):
    match = re.search(r"notice.*?\b(\d+\s+days?)\b", text, re.IGNORECASE)
    return match.group(1) if match else None

def answer_question(document_text: str, question: str):
    model = _get_model()
    chunks = chunk_text(document_text)
    chunk_embeddings = model.encode(chunks)
    question_embedding = model.encode([question])

    similarities = cosine_similarity(question_embedding, chunk_embeddings)[0]
    best_index = int(np.argmax(similarities))
    best_chunk = chunks[best_index]
    confidence = float(similarities[best_index])

    q = question.lower()

    if "payment" in q or "amount" in q:
        value = extract_amount(best_chunk)
        if value:
            return {"answer": value, "confidence": confidence}

    if "party" in q:
        value = extract_parties(best_chunk)
        if value:
            return {"answer": value, "confidence": confidence}

    if "date" in q:
        value = extract_dates(best_chunk)
        if value:
            return {"answer": value, "confidence": confidence}

    if "duration" in q or "term" in q or "period" in q:
        value = extract_duration(best_chunk)
        if value:
            return {"answer": value, "confidence": confidence}

    if "governing law" in q or "jurisdiction" in q:
        value = extract_governing_law(best_chunk)
        if value:
            return {"answer": value, "confidence": confidence}

    if "termination" in q or "notice" in q:
        value = extract_termination_notice(best_chunk)
        if value:
            return {"answer": value, "confidence": confidence}

    # fallback: return best clause
    return {
        "answer": best_chunk,
        "confidence": confidence
    }
