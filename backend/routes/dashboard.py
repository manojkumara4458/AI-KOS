from fastapi import APIRouter

from agents.dashboard_agent import dashboard_agent


router = APIRouter()


@router.get("/dashboard")
def dashboard():

    return dashboard_agent.run()