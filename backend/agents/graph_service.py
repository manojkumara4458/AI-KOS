import networkx as nx


graph = nx.Graph()


def build_graph(entities):

    for entity in entities:

        name = entity["name"]
        entity_type = entity["type"]

        graph.add_node(
            name,
            type=entity_type
        )


    return graph



def get_graph():

    nodes = []

    for node, data in graph.nodes(data=True):

        nodes.append({
            "name": node,
            "type": data.get("type")
        })


    return {
        "nodes": nodes,
        "edges": []
    }