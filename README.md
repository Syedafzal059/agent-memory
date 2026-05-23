# Agent Memory

A Python memory layer for AI agents that combines structured storage with semantic search. Memories are stored in SQLite and indexed with FAISS for fast similarity retrieval.

## Features

- **SQLite storage** — persist memories with metadata (type, summary, importance, timestamps)
- **Semantic embeddings** — `BAAI/bge-small-en` via Sentence Transformers (384-dim vectors)
- **FAISS vector index** — L2 similarity search over memory embeddings
- **Modular layout** — separate modules for extraction, retrieval, scoring, and LLM integration (in progress)

## Project Structure

```
memory_agent/
├── app/
│   ├── agents/          # Conversation agent
│   ├── config/          # Settings and constants
│   ├── database/        # SQLite manager and schema
│   ├── embeddings/      # Embedding generation
│   ├── memory/          # Memory extract, retrieve, score, format
│   ├── pipelines/       # End-to-end memory pipeline
│   ├── services/        # LLM and prompt services
│   ├── utils/           # Helpers, logging, time utils
│   └── vector_store/    # FAISS index and ID mapping
├── run.py
└── requirements.txt
```

## Setup

```bash
git clone https://github.com/Syedafzal059/agent-memory.git
cd agent-memory

python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS / Linux

pip install -r requirements.txt
```

Copy `.env.example` to `.env` and add your API keys when LLM integration is wired up.

## Usage

Run modules from the project root (`memory_agent/`):

**Initialize database and insert a memory:**

```bash
python -m app.database.sqlite_manager
```

**Generate an embedding:**

```bash
python -m app.embeddings.embedding_service
```

**Add an embedding to a FAISS index:**

```bash
python -m app.vector_store.faiss_manager
```

## Memory Schema

| Column        | Type      | Description                    |
|---------------|-----------|--------------------------------|
| id            | TEXT      | UUID primary key               |
| user_id       | TEXT      | Owner of the memory            |
| memory_type   | TEXT      | e.g. preference, fact, event   |
| content       | TEXT      | Full memory text               |
| summary       | TEXT      | Short summary                  |
| importance    | REAL      | Score 0.0–1.0                  |
| vector_id     | INTEGER   | FAISS index position           |
| created_at    | TIMESTAMP | Creation time                  |
| last_accessed | TIMESTAMP | Last retrieval time            |

## Tech Stack

- Python 3.11+
- SQLite
- [FAISS](https://github.com/facebookresearch/faiss)
- [Sentence Transformers](https://www.sbert.net/)
- PyTorch

## Author

[S M Afzal Hashmi](https://github.com/Syedafzal059)

## License

MIT
