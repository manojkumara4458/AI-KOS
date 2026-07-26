import os

from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer

from db.chroma_client import get_collection

load_dotenv()

EMBEDDING_MODEL = os.getenv(
    "EMBEDDING_MODEL",
    "all-MiniLM-L6-v2"
)

embedding_model = SentenceTransformer(
    EMBEDDING_MODEL
)


class SearchAgent:

    def run(
        self,
        query: str,
        top_k: int = 5
    ):

        collection = get_collection()

        embedding = embedding_model.encode(
            query
        ).tolist()

        results = collection.query(
            query_embeddings=[embedding],
            n_results=top_k,
            include=[
                "documents",
                "metadatas",
                "distances"
            ]
        )

        documents = results.get(
            "documents",
            [[]]
        )[0]

        metadatas = results.get(
            "metadatas",
            [[]]
        )[0]

        distances = results.get(
            "distances",
            [[]]
        )[0]

        response = []

        for doc, meta, distance in zip(
            documents,
            metadatas,
            distances
        ):

            score = round(
                1 - distance,
                3
            )

            response.append(
                {
                    "filename": meta.get("filename"),
                    "doc_id": meta.get("doc_id"),
                    "chunk": doc,
                    "score": score
                }
            )

        return {
            "query": query,
            "results": response
        }


search_agent = SearchAgent()