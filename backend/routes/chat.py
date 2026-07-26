from fastapi import APIRouter
from pydantic import BaseModel

from agents.orchestrator import orchestrator


router = APIRouter()


class ChatRequest(BaseModel):

    question: str
    doc_id: str | None = None



@router.post("/chat")
def chat(request: ChatRequest):

    return orchestrator.process(
        task="chat",
        question=request.question,
        doc_id=request.doc_id
    )