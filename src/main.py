from data.load_road_network import load_city_graph
from simulation.generate_orders import generate_warehouses, generate_orders, generate_vehicles


def main():
    print("Loading road network...")

    graph = load_city_graph()

    print("Road network loaded successfully!")
    print("Number of nodes:", len(graph.nodes))
    print("Number of edges:", len(graph.edges))

    warehouses = generate_warehouses(graph, n=2)
    orders = generate_orders(graph, n=10)
    vehicles = generate_vehicles(n=3)

    print("\nWarehouses:")
    print(warehouses)

    print("\nOrders:")
    print(orders)

    print("\nVehicles:")
    print(vehicles)


if __name__ == "__main__":
    main()