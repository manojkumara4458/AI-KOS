from fastapi import APIRouter

from agents.orchestrator import orchestrator
from db.chroma_client import get_collection


router = APIRouter()


@router.post("/summarize/{doc_id}")
def summarize(doc_id: str):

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


    filename = "Unknown"


    if metadatas:
        filename = metadatas[0].get(
            "filename",
            "Unknown"
        )


    return orchestrator.process(
        task="summary",
        filename=filename,
        chunks=chunks
    )