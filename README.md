# Store Support Chatbot

A learning project: a customer support chatbot for a small online store. It will
use RAG to answer policy questions and tool calling to look up live orders.

**Current state:** skeleton. `/chat` returns a fixed reply. The LLM, RAG and order
tool files contain only function signatures and TODOs.

## Setup

You need [uv](https://docs.astral.sh/uv/) and Docker. Run everything from the project root.

```bash
uv venv --python 3.12
source .venv/bin/activate
uv pip install -r requirements.txt
cp .env.example .env
```

## Run

```bash
docker compose up -d --wait      # start PostgreSQL on port 5434
python -m scripts.seed           # create the orders table and 10 fake orders
uvicorn app.main:app --reload    # start the app
```

Open <http://localhost:8000> for the chat page or <http://localhost:8000/docs> for the API docs.

## Test

```bash
python -m pytest
```

The tests don't need the database.

## Stop

```bash
docker compose down       # keeps the data
docker compose down -v    # also deletes the data
```

## Suggested build order

1. `app/llm.py`: get a real reply from a model, then call it from `/chat`.
2. `app/rag/ingest.py`: chunk, embed and store the files in `data/docs/`.
3. `app/rag/retrieve.py`: find relevant chunks and add them to the prompt.
4. `app/tools/orders.py`: let the model look up orders. Check who is asking before showing order details.
