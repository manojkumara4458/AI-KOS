"""
Summarizes a document from its stored chunks.

Single-pass for short docs (fits comfortably in one prompt).
Map-reduce for longer docs: summarize each chunk (or small batch of
chunks) individually, then summarize the summaries.

Uses the local LLM via services.llm_client — no API key, no per-call cost.
"""

from services.llm_client import LLMConnectionError, chat_completion

# If the doc has more chunks than this, use map-reduce instead of single-pass.
MAP_REDUCE_THRESHOLD = 6
BATCH_SIZE = 4  # chunks per map-step batch


def summarize_document(filename: str, chunks: list[str]) -> str:
    if not chunks:
        return "No content available to summarize."

    try:
        if len(chunks) <= MAP_REDUCE_THRESHOLD:
            full_text = "\n\n".join(chunks)
            return chat_completion(
                system_prompt="You write concise, accurate summaries of documents in 3-6 sentences.",
                user_prompt=f"Summarize the following document ('{filename}'):\n\n{full_text}",
                temperature=0.3,
            )

        # Map step: summarize batches of chunks
        batch_summaries = []
        for i in range(0, len(chunks), BATCH_SIZE):
            batch = chunks[i : i + BATCH_SIZE]
            batch_text = "\n\n".join(batch)
            batch_summary = chat_completion(
                system_prompt="Summarize this excerpt of a larger document in 2-4 sentences, "
                "preserving key facts and figures.",
                user_prompt=batch_text,
                temperature=0.3,
            )
            batch_summaries.append(batch_summary)

        # Reduce step: summarize the summaries
        combined = "\n\n".join(batch_summaries)
        return chat_completion(
            system_prompt="You combine partial summaries into one coherent 4-7 sentence "
            "summary of the full document, removing redundancy.",
            user_prompt=f"Partial summaries of '{filename}':\n\n{combined}",
            temperature=0.3,
        )
    except LLMConnectionError as e:
        return f"Summary unavailable: {e}"
