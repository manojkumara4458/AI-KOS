import networkx as nx


def build_graph(entities):

    graph = nx.Graph()


    for entity in entities:

        name = entity.get(
            "name"
        )

        graph.add_node(
            name,
            type=entity.get("type")
        )


    nodes = list(graph.nodes)


    for i in range(len(nodes)-1):

        graph.add_edge(
            nodes[i],
            nodes[i+1],
            relation="related_to"
        )


    return {
        "nodes": [
            {
                "id": node,
                **graph.nodes[node]
            }
            for node in graph.nodes
        ],

        "edges":[
            {
                "source":a,
                "target":b,
                "relation":graph.edges[a,b]["relation"]
            }

            for a,b in graph.edges
        ]
    }