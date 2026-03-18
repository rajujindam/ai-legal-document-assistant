from __future__ import annotations

from transformers import pipeline

_summarizer = None


def _get_summarizer():
    global _summarizer
    if _summarizer is None:
        # Lazy-load: avoids blocking app import / server startup.
        _summarizer = pipeline("summarization", model="facebook/bart-large-cnn")
    return _summarizer


def summarize_text(text: str) -> str:
    summarizer = _get_summarizer()
    text = text[:3000]  # limit input length safely

    result = summarizer(text, max_length=180, min_length=80, do_sample=False)
    return result[0]["summary_text"]
