# Telecom RAG – Customer Support Assistant

A Retrieval-Augmented Generation (RAG) application designed to answer telecom customer queries using information retrieved from a domain-specific knowledge base.

## Key Features

- Telecom document ingestion and processing
- Semantic retrieval using ChromaDB
- Web search integration using Tavily
- Context-aware response generation using Groq LLM
- LangGraph-based workflow orchestration
- Persistent conversational memory using SQLite checkpointing
- FastAPI backend with Streamlit frontend

## Tech Stack

| Category | Technologies |
|---|---|
| Language | Python |
| LLM & Frameworks | Groq, LangChain, LangGraph |
| Embeddings | Hugging Face (all-MiniLM-L6-v2) |
| Vector Database | ChromaDB |
| Web Search | Tavily |
| Backend / Frontend | FastAPI, Streamlit |
| Storage & Validation | SQLite, Pydantic |

## System Architecture

1. **Ingestion:** Load, clean and split knowledge-base documents.
2. **Embeddings & Storage:** Generate embeddings and store them in ChromaDB.
3. **Retrieval:** Retrieve relevant context through vector search and Tavily web search.
4. **Response Generation:** Groq LLM generates context-aware responses.
5. **Workflow & Memory:** LangGraph manages the workflow and SQLite checkpointing maintains conversation state.
6. **Application:** FastAPI handles backend requests, while Streamlit provides the user interface.

## Project Structure

```text
RAG_Project/
├── documents/
├── chroma/
├── ingestion.py
├── rag_pipeline.py
├── main.py
├── app.py
├── requirements.txt
├── .env
└── README.md
```

## Installation & Setup

**1. Clone and install dependencies**

```bash
git clone <repository-url>
cd RAG_Project

python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

**2. Configure API keys**

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

**3. Run the application**

Run ingestion during initial setup or when updating documents:

```bash
python ingestion.py
```

Start the backend:

```bash
python -m uvicorn main:app --reload
```

Start the frontend in another terminal:

```bash
streamlit run app.py
```

## Future Improvements

- Retrieval optimization and evaluation
- Improved response relevance
- Additional knowledge-base integrations
- Enhanced agentic workflows
