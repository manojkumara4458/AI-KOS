from services.rag_engine import answer_question


class RAGAgent:

    def run(
        self,
        question,
        doc_id=None
    ):

        return answer_question(
            question,
            doc_id
        )


rag_agent = RAGAgent()