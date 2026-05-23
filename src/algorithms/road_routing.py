import networkx as nx


def shortest_path_by_travel_time(graph, source_node, target_node):
    path = nx.shortest_path(
        graph,
        source=source_node,
        target=target_node,
        weight="travel_time"
    )

    travel_time = nx.shortest_path_length(
        graph,
        source=source_node,
        target=target_node,
        weight="travel_time"
    )

    return path, travel_time