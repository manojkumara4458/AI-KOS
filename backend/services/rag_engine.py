"""
Core RAG Engine

Flow:
PDF Document
    |
Text Chunking
    |
SentenceTransformer Embeddings
    |
ChromaDB Retrieval
    |
Gemini LLM Generation
    |
Final Answer

Uses:
- ChromaDB for vector search
- SentenceTransformer embeddings
- Gemini through services.llm_client
"""

import os

from db.chroma_client import get_collection
from services.llm_client import (
    LLMConnectionError,
    chat_completion
)


TOP_K = int(os.getenv("RAG_TOP_K", "5"))


SYSTEM_PROMPT = """
You are AI-KOS Lite, an Enterprise Knowledge Assistant.

Rules:

1. Answer ONLY using the supplied document context.
2. Never invent facts.
3. If the answer is not available in the documents, reply exactly:

"I couldn't find that information in the uploaded documents."

4. Always mention the source document used.
"""



def answer_question(
    question: str,
    doc_id: str | None = None
) -> dict:


    collection = get_collection()


    # Retrieve relevant chunks
    query_kwargs = {
        "query_texts": [question],
        "n_results": TOP_K
    }


    if doc_id:

        query_kwargs["where"] = {
            "doc_id": doc_id
        }


    results = collection.query(
        **query_kwargs
    )


    documents = results.get(
        "documents",
        [[]]
    )[0]


    metadatas = results.get(
        "metadatas",
        [[]]
    )[0]


    if not documents:

        return {
            "answer": 
            "I couldn't find any relevant content in the uploaded documents.",
            "sources": []
        }



    # Prepare context

    context_blocks = []

    sources = []


    for doc_text, meta in zip(
        documents,
        metadatas
    ):


        filename = meta.get(
            "filename",
            "Unknown"
        )


        document_id = meta.get(
            "doc_id",
            ""
        )


        context_blocks.append(
            f"""
[Source Document: {filename}]

{doc_text}
"""
        )


        sources.append(
            {
                "filename": filename,
                "doc_id": document_id
            }
        )



    context = "\n\n---\n\n".join(
        context_blocks
    )


    user_prompt = f"""
Context:

{context}


Question:

{question}
"""



    # Gemini generation

    try:

        answer_text = chat_completion(
            SYSTEM_PROMPT,
            user_prompt,
            temperature=0.2
        )


    except LLMConnectionError as e:

        return {
            "answer": str(e),
            "sources": [],
            "error": True
        }



    # Remove duplicate sources

    seen = set()

    unique_sources = []


    for source in sources:


        if source["doc_id"] not in seen:

            seen.add(
                source["doc_id"]
            )

            unique_sources.append(
                source
            )


    return {

        "answer": answer_text,

        "sources": unique_sources

    }