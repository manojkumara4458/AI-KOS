from db.chroma_client import get_collection


class DashboardAgent:

    def run(self):

        collection = get_collection()

        result = collection.get(
            include=[
                "documents",
                "metadatas"
            ]
        )

        metadatas = result.get("metadatas", [])
        documents = result.get("documents", [])

        unique_docs = {}
        file_types = {}

        for meta in metadatas:

            doc_id = meta.get("doc_id", "Unknown")

            if doc_id not in unique_docs:
                unique_docs[doc_id] = {
                    "doc_id": doc_id,
                    "filename": meta.get("filename", "Unknown"),
                    "uploaded_at": meta.get("uploaded_at"),
                    "file_type": meta.get("file_type", "Unknown")
                }

            ext = meta.get("file_type", "Unknown")
            file_types[ext] = file_types.get(ext, 0) + 1

        recent_uploads = sorted(
            unique_docs.values(),
            key=lambda x: x.get("uploaded_at") or "1970-01-01T00:00:00",
            reverse=True
        )[:10]

        return {
            "total_documents": len(unique_docs),
            "total_chunks": len(documents),
            "file_types": file_types,
            "recent_uploads": recent_uploads
        }


dashboard_agent = DashboardAgent()