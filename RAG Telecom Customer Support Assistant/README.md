# Telecom RAG – Customer Support Assistant

A Retrieval-Augmented Generation (RAG) application designed to answer telecom customer queries using information retrieved from a domain-specific knowledge base.

## Key Features

- Telecom document ingestion and processing
- Text chunking and embedding generation
- Semantic search using ChromaDB
- Context-aware response generation using an LLM
- LangGraph-based workflow orchestration
- Conversational memory using checkpointing
- FastAPI integration for API-based interaction

## Tech Stack

Python · LangChain · LangGraph · Hugging Face · ChromaDB · Groq API · FastAPI

## Project Structure

- `rag_pipeline.py` – RAG pipeline and LangGraph workflow
- `ingestion.py` – Document loading, chunking and vector storage
- `documents/` – Telecom customer-support knowledge base
- `requirements.txt` – Project dependencies

## How to Run

**1. Install dependencies**

```bash
pip install -r requirements.txt
```

**2. Configure environment variables**

Add your Groq API key and other required configurations to the `.env` file.

**3. Run document ingestion (once)**

```bash
python ingestion.py
```

This processes the knowledge base documents, generates embeddings and stores them in ChromaDB.

**4. Start the FastAPI application**

```bash
uvicorn main:app --reload
```

**5. Access the API documentation**

Open `http://127.0.0.1:8000/docs` in your browser.



