from fastapi import APIRouter

from db.metadata_store import list_documents

router = APIRouter()


@router.get("/documents")
def get_documents():
    docs = list_documents()
    total_chunks = sum(d["chunk_count"] for d in docs)
    return {
        "documents": docs,
        "stats": {
            "total_documents": len(docs),
            "total_chunks": total_chunks,
        },
    }
