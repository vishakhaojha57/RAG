"""Ingestion: policy files -> chunks -> embeddings -> pgvector."""

from pathlib import Path


def load_documents(docs_dir: Path) -> dict[str, str]:
    """Read every Markdown file in docs_dir and return {file name: text}."""
    # TODO: find the *.md files and read them as UTF-8.
    raise NotImplementedError


def chunk_text(text: str, chunk_size: int = 500, overlap: int = 50) -> list[str]:
    """Split text into chunks of at most chunk_size characters.

    Neighbouring chunks share `overlap` characters, so a sentence cut at a
    boundary still appears with some context.
    """
    # TODO: start with fixed-size chunks, then try splitting on headings or paragraphs.
    # TODO: decide what happens when overlap >= chunk_size.
    raise NotImplementedError


def embed_texts(texts: list[str]) -> list[list[float]]:
    """Return one embedding vector per text, in the same order.

    Retrieval must embed questions with this same function and model.
    """
    # TODO: choose an embedding model and note its vector dimension.
    # TODO: embed in batches.
    raise NotImplementedError


def ingest(docs_dir: Path) -> int:
    """Load, chunk, embed and store all documents; return the number of chunks stored."""
    # TODO: enable pgvector: CREATE EXTENSION IF NOT EXISTS vector.
    # TODO: add a chunks table (source, text, embedding) with the model's dimension.
    # TODO: make re-runs replace old chunks instead of duplicating them.
    raise NotImplementedError
