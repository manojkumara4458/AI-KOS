from fastapi import APIRouter

from agents.orchestrator import orchestrator
from db.chroma_client import get_collection
from services.entity_extractor import extract_keywords


router = APIRouter()


@router.get("/graph/{doc_id}")
def graph(doc_id: str):

    collection = get_collection()


    # Get document chunks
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


    # Extract entities first
    keyword_result = extract_keywords(
        filename,
        chunks
    )


    entities = keyword_result.get(
        "entities",
        []
    )


    # Send entities to Graph Agent
    return orchestrator.process(
        task="graph",
        entities=entities
    )