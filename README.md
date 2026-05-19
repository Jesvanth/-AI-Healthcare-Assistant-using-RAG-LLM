# AI Healthcare Assistant using RAG & LLMs

An AI-powered Healthcare Assistant built using Retrieval-Augmented Generation (RAG), FastAPI, FAISS, HuggingFace Embeddings, Ollama, and Streamlit.

The system retrieves relevant medical information from healthcare documents and generates context-aware responses using a local Large Language Model (LLM).

---

## Features

- PDF-based medical knowledge retrieval
- Semantic search using FAISS vector database
- RAG (Retrieval-Augmented Generation) pipeline
- Local LLM integration using Ollama
- FastAPI backend for real-time API handling
- Streamlit frontend for interactive UI
- HuggingFace embeddings for document vectorization

---

## Tech Stack

- Python
- FastAPI
- Streamlit
- LangChain
- FAISS
- HuggingFace Embeddings
- Ollama (TinyLlama / Llama3)
- Sentence Transformers

---

## Project Structure

```bash
healthcare-rag/
│
├── app/
│   ├── main.py
│   ├── embeddings.py
│   ├── rag_pipeline.py
│
├── data/
│   └── medical_book.pdf
│
├── faiss_index/
├── frontend.py
├── requirements.txt
└── README.md
```

---

## How It Works

1. Medical PDF documents are loaded and split into chunks.
2. HuggingFace embeddings convert text into vectors.
3. FAISS stores vectors for semantic similarity search.
4. Relevant document chunks are retrieved based on user queries.
5. Ollama LLM generates context-aware healthcare responses.

---

## Setup Instructions

### 1. Clone Repository

```bash
git clone https://github.com/your-username/healthcare-rag.git
cd healthcare-rag
```

### 2. Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Ollama

Download and install Ollama:

https://ollama.com/download

Pull TinyLlama model:

```bash
ollama run tinyllama
```

---

## Run Backend

```bash
python -m uvicorn app.main:app --reload
```

Backend runs on:

```bash
http://127.0.0.1:8000
```

---

## Run Frontend

```bash
python -m streamlit run frontend.py
```

Frontend runs on:

```bash
http://localhost:8501
```

---

## Demo Queries

```text
What are symptoms of diabetes?
What causes hypertension?
Explain asthma symptoms.
```

The assistant retrieves relevant medical information and generates AI-powered responses.

---

## Future Improvements

- Multi-PDF support
- Chat history memory
- Authentication system
- Docker deployment
- Cloud hosting
- Voice-based interaction
- Advanced medical datasets

---
