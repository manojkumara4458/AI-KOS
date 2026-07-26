from agents.rag_agent import rag_agent
from agents.summary_agent import summary_agent
from agents.keyword_agent import keyword_agent
from agents.graph_agent import graph_agent
from agents.analysis_agent import analysis_agent
from agents.compare_agent import compare_agent
from agents.recommendation_agent import recommendation_agent
from agents.search_agent import search_agent
from agents.dashboard_agent import dashboard_agent
from agents.relationship_graph_agent import relationship_graph_agent


class Orchestrator:

    def process(
        self,
        task,
        question=None,
        doc_id=None,
        filename=None,
        chunks=None,
        entities=None,
        doc_id_1=None,
        doc_id_2=None,
        query=None,
        top_k=5
    ):

        if task == "chat":

            return rag_agent.run(
                question,
                doc_id
            )

        elif task == "summary":

            return summary_agent.run(
                filename,
                chunks
            )

        elif task == "keywords":

            return keyword_agent.run(
                filename,
                chunks
            )

        elif task == "graph":

            return graph_agent.run(
                entities
            )

        elif task == "analysis":

            return analysis_agent.run(
                filename,
                chunks
            )

        elif task == "compare":

            return compare_agent.run(
                doc_id_1,
                doc_id_2
            )

        elif task == "recommendations":

            return recommendation_agent.run(
                doc_id,
                top_k
            )

        elif task == "search":

            return search_agent.run(
                query,
                top_k
            )

        elif task == "dashboard":

            return dashboard_agent.run()

        elif task == "relationships":

            return relationship_graph_agent.run(
                doc_id
            )

        else:

            return {
                "error": "Unknown task"
            }


orchestrator = Orchestrator()