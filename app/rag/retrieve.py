"""Retrieval: find the policy chunks most relevant to a question."""


def retrieve(query: str, top_k: int = 5) -> list[dict]:
    """Return the top_k chunks closest in meaning to query, best match first.

    Each result has "source" (file name), "text" (the chunk) and "score".
    """
    # TODO: embed the query with app.rag.ingest.embed_texts.
    # TODO: order chunks by pgvector distance (<=> is cosine distance) and limit to top_k.
    # TODO: decide on a cut-off, so unrelated questions return nothing.
    raise NotImplementedError
