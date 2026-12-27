# E-commerce AI Product Intelligence & Customer Support (RAG)

A production-oriented starter system using LangChain, Streamlit, Chroma, OpenAI **or** Ollama, structured ingestion, citation-aware answers, and basic evaluation hooks.

## Features
- Provider switch: OpenAI API or local Ollama model
- Retrieval-Augmented Generation over product/catalog/support documents
- Chroma vector store (persisted locally)
- Streamlit UI for ingestion and grounded Q&A
- Product CSV ingestion and text/PDF ingestion
- Source snippets returned with answers
- Prompt grounding instructions and basic evaluation script

> Production note: This is a portfolio-ready starter, not a fully hardened production deployment. Add authentication, secrets management, observability, access controls, backups, and load testing before deployment.

## Setup
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and configure provider credentials.

### OpenAI
Set `LLM_PROVIDER=openai`, `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL` (default `gpt-4o-mini`) and `OPENAI_EMBEDDING_MODEL` (default `text-embedding-3-small`).

### Ollama
Install Ollama and pull models:
```bash
ollama pull llama3.1
ollama pull nomic-embed-text
```
Set `LLM_PROVIDER=ollama`, `OLLAMA_CHAT_MODEL=llama3.1`, `OLLAMA_EMBED_MODEL=nomic-embed-text`.

## Run
```bash
streamlit run app/streamlit_app.py
```

## Docker
Build and run the app with OpenAI configuration:
```bash
docker build -t ecommerce-ai-intelligence .
docker run --rm -p 8501:8501 --env-file .env -v ecommerce-chroma:/app/chroma_db ecommerce-ai-intelligence
```

Open http://localhost:8501.

When using Ollama running on the host machine, set `OLLAMA_BASE_URL=http://host.docker.internal:11434` in the container environment (on Docker Desktop). To use an Ollama server on Linux, use the host gateway address or run Ollama in a Docker network.

## Data
Upload CSV files with product columns such as `product_name`, `description`, `category`, `price`, `sku`, `stock`. Or upload text/PDF documents.

## Test
```bash
pytest -q
```

## Architecture
1. Load documents/product records
2. Split into chunks
3. Embed using provider-specific embedding model
4. Persist in Chroma
5. Retrieve relevant chunks
6. Generate grounded response with source snippets

## Production hardening checklist
- Auth/authorization and tenant isolation
- PII redaction and data governance
- API rate limiting and quotas
- Secrets management (not committed to git)
- LangSmith tracing and evaluation datasets
- CI/CD, containerization and cloud deployment
- Retrieval quality and hallucination monitoring
- Vector-store backups and migrations
