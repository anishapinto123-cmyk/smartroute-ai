import random
import pandas as pd


def sample_graph_nodes(graph, n, seed=42):
    random.seed(seed)

    nodes = list(graph.nodes)

    return random.sample(nodes, n)


def generate_warehouses(graph, n=2, seed=42):
    random.seed(seed)

    warehouse_nodes = sample_graph_nodes(graph, n, seed)

    data = []

    for i, node in enumerate(warehouse_nodes):
        data.append({
            "warehouse_id": f"W{i+1}",
            "node": node,
            "inventory": random.randint(80, 200)
        })

    return pd.DataFrame(data)


def generate_orders(graph, n=30, seed=43):
    random.seed(seed)

    order_nodes = sample_graph_nodes(graph, n, seed)

    data = []

    for i, node in enumerate(order_nodes):
        priority = random.choice(["low", "medium", "high"])

        if priority == "high":
          deadline_minutes = random.randint(20, 40)
        elif priority == "medium":
            deadline_minutes = random.randint(40, 90)
        else:
            deadline_minutes = random.randint(90, 180)
        data.append({
            "order_id": f"O{i+1}",
            "node": node,
            "demand": random.randint(1, 10),
            "priority": priority,
            "deadline_minutes": deadline_minutes
        })

    return pd.DataFrame(data)


def generate_vehicles(n=5, seed=44, warehouses_ids=None):
    random.seed(seed)

    data = []

    for i in range(n):
        data.append({
            "vehicle_id": f"V{i+1}",
            "capacity": random.randint(20, 40),
            "cost_per_minute": round(random.uniform(0.5, 1.5), 2),
            "starting_warehouse": random.choice(warehouses_ids)
        })

    return pd.DataFrame(data)