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


class CompareAgent:

    def run(
        self,
        doc_id_1: str,
        doc_id_2: str
    ):

        collection = get_collection()

        result1 = collection.get(
            where={
                "doc_id": doc_id_1
            }
        )

        result2 = collection.get(
            where={
                "doc_id": doc_id_2
            }
        )

        chunks1 = result1.get(
            "documents",
            []
        )

        chunks2 = result2.get(
            "documents",
            []
        )

        metadata1 = result1.get(
            "metadatas",
            []
        )

        metadata2 = result2.get(
            "metadatas",
            []
        )

        filename1 = (
            metadata1[0].get("filename")
            if metadata1
            else "Document 1"
        )

        filename2 = (
            metadata2[0].get("filename")
            if metadata2
            else "Document 2"
        )

        text1 = "\n\n".join(chunks1)
        text2 = "\n\n".join(chunks2)

        prompt = f"""
You are an expert document comparison assistant.

Compare these two documents.

Document 1
Filename: {filename1}

{text1}

--------------------------------------

Document 2
Filename: {filename2}

{text2}

Provide:

1. Summary of Document 1

2. Summary of Document 2

3. Similarities

4. Differences

5. Common Topics

6. Which document is more technical and why?

Return the response in JSON format.
"""

        response = client.models.generate_content(
            model=MODEL,
            contents=prompt
        )

        return {
            "document_1": filename1,
            "document_2": filename2,
            "comparison": response.text
        }


compare_agent = CompareAgent()