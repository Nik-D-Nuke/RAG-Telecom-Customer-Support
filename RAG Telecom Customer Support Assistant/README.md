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

```bash
pip install -r requirements.txt
```

Configure the required API keys and start the FastAPI application using Uvicorn.

