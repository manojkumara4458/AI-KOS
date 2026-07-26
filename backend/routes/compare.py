from fastapi import APIRouter
from pydantic import BaseModel

from agents.orchestrator import orchestrator


router = APIRouter()


class CompareRequest(BaseModel):

    doc_id_1: str
    doc_id_2: str


@router.post("/compare")
def compare(request: CompareRequest):

    return orchestrator.process(
        task="compare",
        doc_id_1=request.doc_id_1,
        doc_id_2=request.doc_id_2
    )
from fastapi import APIRouter
from pydantic import BaseModel

from agents.compare_agent import compare_agent


router = APIRouter()


class CompareRequest(BaseModel):

    doc_id_1: str
    doc_id_2: str


@router.post("/compare")
def compare(request: CompareRequest):

    return compare_agent.run(
        request.doc_id_1,
        request.doc_id_2
    )