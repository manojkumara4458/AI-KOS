import os

from dotenv import load_dotenv
from google import genai
from db.chroma_client import get_collection

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

MODEL = os.getenv(
    "GEMINI_MODEL",
    "gemini-2.5-flash"
)





class RecommendationAgent:

    def run(
        self,
        doc_id: str,
        top_k: int = 5
    ):

        collection = get_collection()

        result = collection.get(
            where={
                "doc_id": doc_id
            },
            include=[
                "documents",
                "metadatas",
                "embeddings"
            ]
        )

        if not result["documents"]:

            return {
                "recommendations": []
            }

        embedding = result["embeddings"][0]

        similar = collection.query(
            query_embeddings=[embedding],
            n_results=top_k + 1,
            include=[
                "metadatas",
                "distances"
            ]
        )

        recommendations = []

        for meta, distance in zip(
            similar["metadatas"][0],
            similar["distances"][0]
        ):

            if meta["doc_id"] == doc_id:
                continue

            recommendations.append(
                {
                    "doc_id": meta["doc_id"],
                    "filename": meta["filename"],
                    "score": round(1 - distance, 3)
                }
            )

        return {
            "recommendations": recommendations
        }


recommendation_agent = RecommendationAgent()