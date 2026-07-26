class GraphAgent:


    def run(self, entities):

        nodes = []

        for entity in entities:

            nodes.append(
                {
                    "name": entity["name"],
                    "type": entity["type"]
                }
            )


        return {

            "graph": nodes,

            "node_count": len(nodes)

        }



graph_agent = GraphAgent()