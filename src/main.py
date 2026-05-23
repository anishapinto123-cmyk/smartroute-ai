from data.load_road_network import load_city_graph
from algorithms.road_routing import shortest_path_by_travel_time


def main():
    print("Loading road network...")

    graph = load_city_graph()

    print("Road network loaded successfully!")
    print("Number of nodes:", len(graph.nodes))
    print("Number of edges:", len(graph.edges))

    nodes = list(graph.nodes)

    source_node = nodes[0]
    target_node = nodes[100]

    print("\nComputing shortest path...")
    print("Source node:", source_node)
    print("Target node:", target_node)

    path, travel_time = shortest_path_by_travel_time(
        graph,
        source_node,
        target_node
    )

    print("Shortest path found!")
    print("Number of nodes in path:", len(path))
    print("Estimated travel time:", round(travel_time / 60, 2), "minutes")


if __name__ == "__main__":
    main()