"""
Tiny JSON-file metadata store for uploaded documents.

This is intentionally NOT a real database — for a 3-day MVP, a JSON file
is enough to track {doc_id, filename, chunk_count, uploaded_at, summary}
without adding Postgres/SQLite setup overhead. Swap for a real DB later
if this goes past demo stage (see README "Future Scope").
"""

import json
import os
import threading
from datetime import datetime, timezone
from typing import Optional

STORE_PATH = os.getenv("METADATA_STORE_PATH", "./documents_metadata.json")
_lock = threading.Lock()


def _load() -> dict:
    if not os.path.exists(STORE_PATH):
        return {}
    with open(STORE_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def _save(data: dict) -> None:
    with open(STORE_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def add_document(doc_id: str, filename: str, chunk_count: int, file_type: str) -> dict:
    with _lock:
        data = _load()
        record = {
            "doc_id": doc_id,
            "filename": filename,
            "chunk_count": chunk_count,
            "file_type": file_type,
            "uploaded_at": datetime.now(timezone.utc).isoformat(),
            "summary": None,
            "keywords": None,
        }
        data[doc_id] = record
        _save(data)
        return record


def list_documents() -> list:
    with _lock:
        data = _load()
        return list(data.values())


def get_document(doc_id: str) -> Optional[dict]:
    with _lock:
        data = _load()
        return data.get(doc_id)


def update_document(doc_id: str, **fields) -> Optional[dict]:
    with _lock:
        data = _load()
        if doc_id not in data:
            return None
        data[doc_id].update(fields)
        _save(data)
        return data[doc_id]
