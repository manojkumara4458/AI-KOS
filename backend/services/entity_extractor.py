"""
Extracts key entities/topics from a document via a structured LLM prompt.

This is the "mini GraphRAG" feature — it doesn't build a real graph DB,
but it surfaces the entities/relationships a graph layer would eventually
use, as a flat JSON list. See README "Future Scope" for the real Neo4j
version.

Uses the local LLM via services.llm_client — no API key, no per-call cost.
"""

import json

from services.llm_client import LLMConnectionError, chat_completion

# Cap how much text we send in one call to keep this fast for local models.
MAX_CHUNKS_FOR_EXTRACTION = 8

SYSTEM_PROMPT = """You extract key entities and topics from a document. \
Return ONLY valid JSON, no markdown fences, no preamble, matching exactly \
this shape:
{
  "entities": [
    {"name": "...", "type": "person|organization|location|concept|other", "relevance": "short reason"}
  ],
  "topics": ["topic1", "topic2", ...]
}
Extract at most 12 entities and 8 topics, ranked by importance."""


def extract_keywords(filename: str, chunks: list[str]) -> dict:
    if not chunks:
        return {"entities": [], "topics": []}

    sample_text = "\n\n".join(chunks[:MAX_CHUNKS_FOR_EXTRACTION])

    try:
        raw = chat_completion(
            system_prompt=SYSTEM_PROMPT,
            user_prompt=f"Document '{filename}':\n\n{sample_text}",
            temperature=0.1,
        ).strip()
    except LLMConnectionError as e:
        return {"entities": [], "topics": [], "error": str(e)}

    # Defensive cleanup in case the model wraps the JSON in a code fence anyway
    # (local models are more prone to this than GPT-4o-mini was).
    if raw.startswith("```"):
        raw = raw.strip("`")
        if raw.startswith("json"):
            raw = raw[4:]

    try:
        parsed = json.loads(raw)
    except json.JSONDecodeError:
        parsed = {"entities": [], "topics": [], "_raw": raw}

    return parsed
