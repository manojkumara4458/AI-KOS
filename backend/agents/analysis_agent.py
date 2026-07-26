from agents.summary_agent import summary_agent
from agents.keyword_agent import keyword_agent
from agents.graph_agent import graph_agent


class AnalysisAgent:

    def run(self, filename, chunks):

        summary = summary_agent.run(
            filename,
            chunks
        )

        keywords = keyword_agent.run(
            filename,
            chunks
        )

        graph = graph_agent.run(
            keywords["entities"]
        )

        return {
            "summary": summary,
            "keywords": keywords,
            "graph": graph
        }


analysis_agent = AnalysisAgent()