# Legal AI Assistant

A powerful, AI-driven legal assistant built with FastAPI and a modern web frontend. This project allows users to upload legal documents and leverage advanced natural language processing features such as Named Entity Recognition, NLP summarization (using local offline models), Document Q&A (RAG), Legal Risk Analysis, and Clause Generation.

## Features

- **📄 Document Text Extraction:** Upload files (like PDFs and Word documents) and securely extract their text content.
- **🔍 Named Entity Recognition (NER):** Identify and extract legal entities (dates, organizations, persons, specific terms) from your documents.
- **📝 Intelligent Summarization:** Local, secure summarization without needing external APIs.
- **💬 Document Q&A (RAG):** Ask specific questions about your uploaded document's content and get confident context-aware answers.
- **⚠️ Risk Analysis:** Automatically scan legal text and analyze potential compliance risks or dangerous clauses.
- **✍️ Clause Generation:** Generate custom legal clauses seamlessly depending on the uploaded document's context and specific requirements.

## Tech Stack

### Backend
- **Framework:** FastAPI
- **File Handling:** `python-multipart`, `pdfplumber` (PDFs), `python-docx` (Word Documents)
- **AI/NLP Layers:** 
  - `spacy` 
  - `transformers` & `sentence-transformers` (HuggingFace)
  - `torch`, `sentencepiece`, `scikit-learn` for embeddings and local model operations.

### Frontend
- HTML5, CSS3, and Vanilla JavaScript.
- Fully integrated with the backend static file server for instant loading logic.

## Prerequisites

- Python 3.8 or higher
- Git

## Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd legal-ai-assistant/backend
   ```

2. **Create a virtual environment (optional but recommended):**
   ```bash
   python -m venv venv
   # On Windows
   venv\Scripts\activate
   # On Linux/MacOS
   source venv/bin/activate
   ```

3. **Install the dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
   *Note: Depending on your `spacy` logic, you may need to download a language model, e.g., `python -m spacy download en_core_web_sm`.*


## Running the Application

1. Check that you are in the `backend` directory.
2. Start the FastAPI application via Uvicorn:
   ```bash
   uvicorn main:app --reload
   ```
3. Open a web browser and navigate to: [http://localhost:8000](http://localhost:8000)

Enjoy your AI-powered legal assistant!

## Project Structure

```
legal-ai-assistant/
│
└── backend/
    ├── main.py                 # FastAPI Application entry point and router
    ├── requirements.txt        # Python dependencies
    ├── test_endpoints.py       # API tests
    ├── utils/                  # Utility functions for NLP models & processing
    │   ├── text_extractor.py
    │   ├── ner_extractor.py
    │   ├── summarizer_offline.py
    │   ├── rag_qa.py
    │   ├── risk_analyzer.py
    │   └── clause_generator.py
    ├── static/                 # Frontend UI components
    │   ├── index.html
    │   ├── script.js
    │   └── style.css
    └── uploads/                # Temporary directory for uploaded files
```

## Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the issues page.

## License

This project is licensed under the MIT License.
