from fastapi import APIRouter

from agents.relationship_graph_agent import relationship_graph_agent

router = APIRouter()


@router.get("/relationships/{doc_id}")
def relationships(doc_id: str):
    return relationship_graph_agent.run(doc_id)