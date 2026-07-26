"""
AI-KOS Lite — FastAPI entrypoint.

Run locally:
    uvicorn main:app --reload --port 8000

Run via Docker:
    docker compose up
"""

import logging
import os

from dotenv import load_dotenv

# Load environment variables before importing routes/services
load_dotenv()

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Import all routes
from routes import (
    upload,
    documents,
    chat,
    summarize,
    keywords,
    graph,
    analysis,
    search,
    compare,
    recommendations,
    search,
    dashboard,
    relationships,
)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("ai-kos-lite")

app = FastAPI(
    title="AI-KOS Lite API",
    description="Mini Enterprise Knowledge Assistant — RAG over uploaded documents.",
    version="1.0.0",
)


@app.on_event("startup")
def check_api_key():

    if not os.getenv("GEMINI_API_KEY"):

        logger.warning(
            "OPENAI_API_KEY is not set — AI features may fail."
        )

    else:

        logger.info(
            f"AI model configured: "
            f"{os.getenv('CHAT_MODEL', 'gpt-4.1-mini')}"
        )


# -----------------------------
# CORS
# -----------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# -----------------------------
# Register Routes
# -----------------------------

app.include_router(
    upload.router,
    tags=["Upload"]
)

app.include_router(
    documents.router,
    tags=["Documents"]
)

app.include_router(
    chat.router,
    tags=["Chat"]
)

app.include_router(
    summarize.router,
    tags=["Summary"]
)

app.include_router(
    keywords.router,
    tags=["Keywords"]
)

app.include_router(
    graph.router,
    tags=["Graph"]
)

app.include_router(
    analysis.router,
    tags=["Analysis"]
)

app.include_router(
    compare.router,
    tags=["Compare"]
)

app.include_router(
    recommendations.router,
    tags=["Recommendations"]
)

app.include_router(
    search.router,
    tags=["Semantic Search"]
)

app.include_router(
    dashboard.router,
    tags=["Dashboard"]
)

app.include_router(
    relationships.router,
    tags=["Knowledge Graph"]
)


# -----------------------------
# Default APIs
# -----------------------------

@app.get("/")
def root():

    return {
        "message": "AI-KOS Lite API is running.",
        "version": "1.0.0",
        "docs": "/docs",
        "features": [
            "Upload",
            "Documents",
            "Chat (RAG)",
            "Summary",
            "Keywords",
            "Graph",
            "Analysis",
            "Semantic Search",
            "Compare Documents",
            "Recommendations",
            "Dashboard",
            "Knowledge Graph Relationships"
        ]
    }


@app.get("/health")
def health_check():

    return {
        "status": "ok",
        "service": "ai-kos-lite-backend",
        "version": "1.0.0"
    }