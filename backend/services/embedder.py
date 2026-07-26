"""
Embeds chunks and stores them in Chroma with source metadata.
"""

import uuid

from db.chroma_client import get_collection


def store_chunks(doc_id: str, filename: str, chunks: list[str]) -> int:
    """Embeds and stores chunks in Chroma. Returns the number stored."""
    if not chunks:
        return 0

    collection = get_collection()
    ids = [f"{doc_id}_chunk_{i}" for i in range(len(chunks))]
    metadatas = [
        {"doc_id": doc_id, "filename": filename, "chunk_index": i}
        for i in range(len(chunks))
    ]

    collection.add(ids=ids, documents=chunks, metadatas=metadatas)
    return len(chunks)


def get_chunks_for_doc(doc_id: str) -> list[str]:
    """Fetches all stored chunks for a given document (used by summarize/keywords)."""
    collection = get_collection()
    result = collection.get(where={"doc_id": doc_id})
    return result.get("documents", [])


def new_doc_id() -> str:
    return uuid.uuid4().hex[:12]
