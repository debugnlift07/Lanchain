# AI Customer Support Assistant – LangChain RAG

A lightweight AI-powered customer support assistant built using **Python, LangChain, Azure OpenAI, ChromaDB, FastAPI, and LangSmith**.

The system answers natural-language questions using company policy documents (TXT/PDF), retrieves relevant information through semantic search, maintains conversation context, and provides observability through LangSmith.

## Architecture Overview

```text
User Request
     |
     v
FastAPI HTTP Endpoint
     |
     v
LangChain RAG Pipeline
     |
     +---------------------------+
     |                           |
     v                           v
Conversation Memory         Retriever
     |                           |
     v                           v
Chat History              ChromaDB Vector Store
                                 |
                                 v
                         Azure OpenAI Embeddings
                                 |
                                 v
                         Relevant Document Chunks
                                 |
                                 v
                         Prompt Template
                                 |
                                 v
                         Azure OpenAI GPT
                                 |
                                 v
                           AI Response

          LangSmith – Tracing & Observability
```

## Components

- **FastAPI:** HTTP endpoints for receiving customer questions.
- **LangChain:** Orchestrates prompts, LLM calls, retrieval and conversation history.
- **Azure OpenAI:** Generates contextual AI responses.
- **Azure OpenAI Embeddings:** Converts document chunks and queries into numerical vectors.
- **ChromaDB:** Stores document embeddings and metadata for semantic search.
- **Document Loader:** Loads TXT and PDF company documents.
- **Text Splitter:** Splits large documents into smaller chunks.
- **Retriever:** Finds relevant document chunks based on query similarity.
- **Conversation Memory:** Maintains chat history using `RunnableWithMessageHistory` and `InMemoryChatMessageHistory`.
- **LangSmith:** Monitors LLM calls, traces, execution time and errors.

## How to Run

### 1. Clone Repository

```bash
git clone <repo-url>
cd langchain-customer-support
```

### 2. Create Virtual Environment

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```powershell
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create `.env` in the project root.

```env
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_API_KEY=your-api-key
AZURE_OPENAI_API_VERSION=your-api-version
AZURE_OPENAI_DEPLOYMENT_NAME=your-chat-deployment
AZURE_OPENAI_EMBEDDING_DEPLOYMENT=your-embedding-deployment

LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=your-langsmith-api-key
LANGCHAIN_PROJECT=customer-support-rag
```

### 5. Build Vector Database

```powershell
python -m app.store_vectors
```

### 6. Run Application

```powershell
uvicorn app.api:app --reload
```

### 7. Test API

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

Endpoint:

```http
POST /chat
```

Request:

```json
{
  "question": "Can I get my money back?"
}
```

Example response:

```json
{
  "question": "Can I get my money back?",
  "answer": "You can request a refund within 7 days of delivery."
}
```

## RAG Pipeline

```text
Company Documents (PDF / TXT)
          |
          v
     Document Loader
          |
          v
      Text Splitter
          |
          v
    Document Chunks
          |
          v
 Azure OpenAI Embeddings
          |
          v
       ChromaDB
          |
          v
       Retriever
          |
          v
     Relevant Context
          |
          v
    Prompt Template
          |
          v
     Azure OpenAI GPT
          |
          v
       AI Response
```

## Caching Strategy

The current implementation uses ChromaDB for vector persistence and retrieval.

A future enhancement can introduce Redis-based response caching:

```text
User Question
     |
     v
Redis Cache Check
     |
     +---- Cache HIT ----> Return Cached Answer
     |
     +---- Cache MISS
                |
                v
           RAG Pipeline
                |
                v
           Azure OpenAI
                |
                v
          Save to Redis
                |
                v
          Return Answer
```

## Hallucination Reduction

- Answers are grounded in retrieved company documents.
- Prompt instructs the LLM to answer using provided context.
- If information is unavailable, the assistant is instructed to abstain.
- Semantic search retrieves relevant chunks rather than relying only on exact keywords.
- LangSmith helps inspect retrieval and LLM execution.

## Conversation Memory

Conversation history is maintained using:

- `RunnableWithMessageHistory`
- `InMemoryChatMessageHistory`
- `session_id`

Example:

```text
Q: What is the refund policy?

A: Customers can request a refund within 7 days.

Q: What about packaging?

A: Products must be unused and in original packaging.
```

Note: Current in-memory conversation history is temporary and resets when the application restarts.

## LangSmith Observability

LangSmith provides:

- LLM request and response tracing.
- Prompt inspection.
- Execution latency.
- Token usage (when available).
- Error tracking.
- Chain execution monitoring.

Dashboard:

https://smith.langchain.com/

**
##Demo Video**

https://github.com/user-attachments/assets/80fdf07a-0f7e-422d-9ab0-cc8ea71bb8ce



## Example Interactions

```text
Q: Can I get my money back?

A: You can request a refund within 7 days of delivery.

Q: What about packaging?

A: Returned products must be unused and in original packaging.

Q: How long does shipping take?

A: Standard delivery takes 3-5 business days.

Q: Can I get a refund after 30 days?

A: I don't have this information in company policy.
```

## Project Structure

```text
langchain-customer-support/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── api.py
│   ├── config.py
│   ├── load_documents.py
│   ├── split_documents.py
│   ├── create_embeddings.py
│   ├── store_vectors.py
│   ├── search_vectors.py
│   ├── rag_chain.py
│   │
│   └── chains/
│       ├── basic_chain.py
│       └── memory_chain.py
│
├── documents/
│   └── company_policy.txt
│
├── chroma_db/
├── venv/
├── .env
├── .gitignore
└── requirements.txt
```

## Technologies Used

- Python 3.12
- LangChain
- LangChain Expression Language (LCEL)
- Azure OpenAI
- Azure OpenAI Embeddings
- ChromaDB
- FastAPI
- Uvicorn
- LangSmith
- Python Dotenv

## Future Enhancements

- Redis-based conversation persistence and response caching.
- PDF and DOCX document ingestion.
- Incremental document indexing.
- Hybrid search and reranking.
- Advanced RAG evaluation.
- Multi-agent workflows using LangGraph.
- Docker and Azure deployment.
