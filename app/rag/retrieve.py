"""Retrieval: find the policy chunks most relevant to a question."""
import logging
import os

from sqlalchemy import create_engine, text as sql
from app.rag.ingest import TENANT_ID, embed_texts


log = logging.getLogger("uvicorn.error")   # server ke logger se messages likhta hai.
MIN_SCORE = float(os.getenv("MIN_SCORE", "0.5"))
engine = create_engine(os.environ["DATABASE_URL"])



def retrieve(query: str, top_k: int = 5) -> list[dict]:
    """Return the top_k chunks closest in meaning to query, best match first.

    Each result has "source" (file name), "text" (the chunk) and "score".
    """
    """Return the top_k chunks closest in meaning to query, best match first.

    Each result has "source" (file name), "text" (the chunk) and "score".
    """
    if not query.strip():
        return []

    vector = embed_texts([f"task: search result | query: {query}"])[0]

    with engine.connect() as conn:
        rows = conn.execute(sql("""
            SELECT id, source, content,
                   embedding <=> CAST(:vector AS vector) AS distance
            FROM chunks
            WHERE tenant_id = :tenant
            ORDER BY distance
            LIMIT :top_k
        """), {"vector": str(list(vector)), "tenant": TENANT_ID, "top_k": top_k}).all()

    log.info("query=%r results=%s", query,
             [(r.id, round(r.distance, 3)) for r in rows])

    return [
        {"source": r.source, "text": r.content, "score": 1 - r.distance}
        for r in rows
        if 1 - r.distance >= MIN_SCORE
    ]


logging.basicConfig(level=logging.INFO)
if __name__ == "__main__":
    for result in retrieve(input("Question: ")):
        print(f"{result['score']:.3f}  {result['source']}  {result['text'][:80]}")


