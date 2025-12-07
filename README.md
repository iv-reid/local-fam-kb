# Local Family Knowledge Base

A local RAG (Retrieval-Augmented Generation) system for building and querying a personal knowledge base using Ollama.

## Features

- Interactive Chat Interface via Streamlit
- Document Processing for PDFs with automatic summarization
- Vector Search using FAISS for semantic retrieval
- Local LLM Integration via Ollama
- Documentation Site with MkDocs
- Docker Support with Traefik reverse proxy
- Note Templates for different knowledge types

## Quick Start

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Pull Ollama model
ollama pull llama3

# Run the interface
streamlit run app.py
```

## Docker Deployment

```bash
docker-compose up -d
```

## Structure

- `kb/` - Knowledge base documents
- `templates/` - Note templates
- `docs/` - MkDocs documentation

## License

MIT License
