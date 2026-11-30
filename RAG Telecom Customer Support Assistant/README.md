# Agentic RAG-Based Customer Support Assistant

## Project Overview

An AI-powered customer support assistant built using Retrieval-Augmented Generation (RAG) and LangGraph. The system retrieves relevant information from a knowledge base and generates context-aware responses using a Large Language Model (LLM).

It features conversational memory with persistent checkpointing, enabling users to maintain context across multiple interactions and application restarts.

## Key Features

- **Document Ingestion:** Load, process and split knowledge-base documents into manageable chunks.
- **Semantic Search:** Generate embeddings and store document representations in ChromaDB for efficient similarity-based retrieval.
- **Context-Aware Responses:** Retrieve relevant information and generate grounded responses using an LLM.
- **LangGraph Workflow:** Orchestrate the retrieval and response-generation pipeline using a state-based graph architecture.
- **Persistent Conversation Memory:** Maintain conversation history using LangGraph checkpointing and SQLite.
- **REST API:** Expose the RAG pipeline through FastAPI endpoints.
- **Interactive Interface:** Provide a user-friendly chat interface using Streamlit.

## Tech Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| LLM Framework | LangChain |
| Workflow Orchestration | LangGraph |
| LLM Provider | Groq API |
| Embeddings | Hugging Face |
| Embedding Model | all-MiniLM-L6-v2 |
| Vector Database | ChromaDB |
| Backend | FastAPI |
| Frontend | Streamlit |
| Persistent Storage | SQLite |
| Data Validation | Pydantic |

## System Architecture

1. **Document Ingestion:** Documents are loaded, cleaned and divided into chunks.
2. **Embedding Generation:** Hugging Face embedding models convert document chunks into vector representations.
3. **Vector Storage:** Embeddings are stored in ChromaDB.
4. **Retrieval:** Relevant document chunks are retrieved based on semantic similarity.
5. **Response Generation:** Groq-hosted LLM generates responses using retrieved context and conversation history.
6. **Memory Management:** LangGraph checkpointing with SQLite maintains persistent conversation state.
7. **Application Layer:** FastAPI handles backend requests, while Streamlit provides the interactive frontend.

## Project Structure

```text
RAG_Project/
│
├── documents/
├── chroma/
│
├── ingestion.py
├── rag_pipeline.py
├── main.py
├── app.py
│
├── requirements.txt
├── .env
└── README.md
```

## Installation & Setup

**1. Clone the repository**

```bash
git clone <repository-url>
cd RAG_Project
```

**2. Create and activate a virtual environment**

```bash
python -m venv venv
venv\Scripts\activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Configure environment variables**

Create a `.env` file and add your Groq API key:

```env
GROQ_API_KEY=your_api_key_here
```

**5. Run the application**

Start the FastAPI backend:

```bash
python -m uvicorn main:app --reload
```

Start the Streamlit frontend in another terminal:

```bash
streamlit run app.py
```

## Future Improvements

- Enhanced retrieval strategies and evaluation.
- Improved response quality and relevance.
- Additional knowledge-base integrations.
- Advanced agentic workflows.

