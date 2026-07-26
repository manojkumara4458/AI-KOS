from fastapi import APIRouter

from agents.orchestrator import orchestrator
from db.chroma_client import get_collection


router = APIRouter()


@router.get("/analysis/{doc_id}")
def analysis(doc_id: str):

    collection = get_collection()

    result = collection.get(
        where={
            "doc_id": doc_id
        }
    )

    chunks = result.get(
        "documents",
        []
    )

    metadatas = result.get(
        "metadatas",
        []
    )

    filename = (
        metadatas[0]["filename"]
        if metadatas
        else "Unknown"
    )

    return orchestrator.process(
        task="analysis",
        filename=filename,
        chunks=chunks
    )