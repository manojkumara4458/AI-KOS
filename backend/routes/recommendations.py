from fastapi import APIRouter, Query

from agents.recommendation_agent import recommendation_agent


router = APIRouter()


@router.get("/recommendations/{doc_id}")
def recommendations(
    doc_id: str,
    top_k: int = Query(
        default=5,
        ge=1,
        le=20,
        description="Number of similar documents"
    )
):

    return recommendation_agent.run(
        doc_id=doc_id,
        top_k=top_k
    )