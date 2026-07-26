from fastapi import APIRouter, Query

from agents.search_agent import search_agent

router = APIRouter()


@router.get("/search")
def semantic_search(
    q: str = Query(..., description="Search query"),
    top_k: int = Query(
        default=5,
        ge=1,
        le=20,
        description="Number of results"
    )
):
    return search_agent.run(
        query=q,
        top_k=top_k
    )