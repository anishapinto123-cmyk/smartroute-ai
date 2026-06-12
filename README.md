# SmartRoute-AI

A logistics and delivery optimization simulator built in Python using graph algorithms and routing techniques.

## Project Overview

SmartRoute-AI simulates how a delivery company assigns customer orders to vehicles while considering:

- Order priority
- Vehicle capacity constraints
- Warehouse locations
- Road network travel times
- Shortest path routing

The project is designed as a step-by-step implementation of concepts used in modern logistics systems such as Amazon Logistics, UPS, FedEx, and food delivery platforms.

---

## Features Implemented

### Road Network Generation

- Loads a city road network as a graph
- Nodes represent intersections/locations
- Edges represent roads
- Each edge stores travel time information

### Warehouse Generation

Randomly generates warehouses with:

- Warehouse ID
- Graph node location
- Inventory level

Example:

| warehouse_id | node | inventory |
|-------------|-------------|-------------|
| W1 | 37980381 | 174 |
| W2 | 37960928 | 115 |

---

### Vehicle Generation

Randomly generates vehicles with:

- Vehicle ID
- Capacity
- Cost per minute
- Starting warehouse

Example:

| vehicle_id | capacity | cost_per_minute | starting_warehouse |
|------------|----------|----------------|-------------------|
| V1 | 33 | 1.02 | W1 |
| V2 | 25 | 0.88 | W2 |
| V3 | 20 | 0.72 | W1 |

---

### Order Generation

Randomly generates customer orders with:

- Order ID
- Destination node
- Demand
- Priority level
- Delivery deadline

Example:

| order_id | node | demand | priority |
|-----------|-----------|---------|----------|
| O1 | 37969302 | 6 | medium |
| O2 | 38051095 | 7 | high |

---

### Priority-Based Order Processing

Orders are processed in priority order:

1. High
2. Medium
3. Low

This ensures urgent deliveries are assigned first.

---

### Capacity-Constrained Assignment

Vehicles can only receive an order if:

```python
remaining_capacity >= order_demand
```

Orders that cannot fit into any vehicle are placed in:

```python
UNASSIGNED
```

---

### Travel-Time-Aware Assignment

For every candidate vehicle:

1. Find vehicle's starting warehouse
2. Find warehouse graph node
3. Compute shortest-path travel time to order destination
4. Evaluate assignment score

Score:

```python
score = travel_time + 0.2 * leftover_capacity
```

The vehicle with the lowest score receives the order.

This favors:

- Lower travel times
- Efficient vehicle utilization

---

### Shortest Path Routing

Uses NetworkX shortest path algorithms:

```python
nx.shortest_path_length(
    graph,
    source=warehouse_node,
    target=order_node,
    weight="travel_time"
)
```

Travel time is prioritized over physical distance.

---

## Example Output

```text
Assignments:

V1 -> ['O7', 'O4']

V2 -> ['O6', 'O10', 'O5']

V3 -> ['O2', 'O1', 'O3', 'O8', 'O9']

UNASSIGNED -> []

Remaining Capacity:

{
    'V1': 17,
    'V2': 16,
    'V3': 2
}
```

---

## Tech Stack

- Python
- Pandas
- NetworkX

---

## Project Structure

```text
src/
│
├── algorithms/
│   ├── order_assignment.py
│   └── road_routing.py
│
├── data/
│   └── load_road_network.py
│
├── simulation/
│   └── generate_orders.py
│
└── main.py
```

---

## Current Algorithm

1. Generate warehouses
2. Generate vehicles
3. Generate customer orders
4. Sort orders by priority
5. For each order:
   - Check vehicle capacity
   - Compute shortest travel time
   - Compute assignment score
   - Select best vehicle
6. Update remaining vehicle capacity
7. Store assignments

---

## Planned Enhancements

### Route Optimization

Generate full delivery routes:

```text
W1 → O7 → O4
```

instead of only assigning orders.

### Multi-Vehicle Deliveries

Allow large orders to be served by multiple vehicles.

### Delivery Time Windows

Support constraints such as:

```text
Deliver before 45 minutes
```

### Dynamic Re-Routing

Update routes when traffic conditions change.

### Advanced Vehicle Routing Problem (VRP)

Implement research-grade optimization techniques including:

- Vehicle Routing Problem (VRP)
- Capacitated VRP (CVRP)
- Time Window VRP (VRPTW)
- Metaheuristics
- Mixed Integer Programming

---

## Author

Anisha Pinto

MS Applied Mathematics
University of Illinois Urbana-Champaign

Focus Areas:
- Algorithms
- Optimization
- Logistics Systems
- Operations Research
- Machine Learning
