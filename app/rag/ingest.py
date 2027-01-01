"""Ingestion: policy files -> chunks -> embeddings -> pgvector."""

from pathlib import Path
import os
import re

from dotenv import load_dotenv
from google import genai
from google.genai import types
from sqlalchemy import create_engine, text as sql

load_dotenv()
EMBED_MODEL = os.getenv("EMBED_MODEL")
EMBED_DIM = int(os.getenv("EMBED_DIM"))
TENANT_ID = os.getenv("TENANT_ID")


def load_documents(docs_dir: Path) -> dict[str, str]:
    """Read every Markdown file in docs_dir and return {file name: text}."""
    # it will find all the md files of folder
    docs = {p.name: p.read_text(encoding="utf-8") for p in sorted(docs_dir.glob("*.md"))}
    if not docs:  
        raise ValueError(f"No .md files found in {docs_dir}")
    return docs


def chunk_text(text: str, chunk_size: int = 500, overlap: int = 50) -> list[str]:
    """Split text into chunks of at most chunk_size characters.

    Neighbouring chunks share `overlap` characters, so a sentence cut at a
    boundary still appears with some context.
    """
    if chunk_size <= 0 or not 0 <= overlap < chunk_size:
        raise ValueError("need chunk_size > 0 and 0 <= overlap < chunk_size")

    text, chunks, start = text.strip(), [], 0
    while start < len(text):
        end = min(start + chunk_size, len(text))
        if end < len(text):
            space = text.rfind(" ", start + overlap + 1, end)  
            if space != -1:
                end = space
        chunks.append(text[start:end].strip())
        if end == len(text):
            break
        start = end - overlap  

    return [c for c in chunks if c]




def embed_texts(texts: list[str]) -> list[list[float]]:
    """Return one embedding vector per text, in the same order.

    Retrieval must embed questions with this same function and model.
    """
    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
    vectors = []
    for i in range(0, len(texts), 50):
        batch = [types.Content(parts=[types.Part(text=t)]) for t in texts[i:i + 50]]
        result = client.models.embed_content(
            model=EMBED_MODEL,
            contents=batch,
            config=types.EmbedContentConfig(output_dimensionality=EMBED_DIM),
        )
        vectors.extend(e.values for e in result.embeddings)
    if len(vectors) != len(texts):
        raise RuntimeError("embedding count does not match text count")
    return vectors



def ingest(docs_dir: Path) -> int:
    rows = []
    for source, doc in load_documents(docs_dir).items():
        before = len(rows)
        for chunk in chunk_text(doc):
            rows.append({"tenant": TENANT_ID, "source": source,
                         "section": "", "content": chunk}) 
        print(f"{source}: {len(rows) - before} chunks")


  
    vectors = embed_texts([f"title: {r['source']} | text: {r['content']}" for r in rows])  
    for row, vector in zip(rows, vectors):
        row["embedding"] = str(list(vector))

    engine = create_engine(os.environ["DATABASE_URL"])
    with engine.begin() as conn:  
        conn.execute(sql("CREATE EXTENSION IF NOT EXISTS vector"))
        conn.execute(sql(f"""
            CREATE TABLE IF NOT EXISTS chunks (
                id SERIAL PRIMARY KEY,
                tenant_id TEXT NOT NULL,
                source TEXT NOT NULL,
                section TEXT NOT NULL,
                content TEXT NOT NULL,
                embedding VECTOR({EMBED_DIM}) NOT NULL
            )"""))
        for source in {r["source"] for r in rows}:
            conn.execute(sql("DELETE FROM chunks WHERE tenant_id = :t AND source = :s"),
                         {"t": TENANT_ID, "s": source})
        conn.execute(sql("""
            INSERT INTO chunks (tenant_id, source, section, content, embedding)
            VALUES (:tenant, :source, :section, :content, CAST(:embedding AS vector))
        """), rows)
    return len(rows)


if __name__ == "__main__":
    print("Total:", ingest(Path("data/docs")))