# SmartRoute AI

SmartRoute AI is a logistics optimization system that assigns delivery orders to vehicles while respecting capacity constraints, order priorities, warehouse locations, and routing efficiency.

## Current Features

- Priority-based order assignment (High, Medium, Low)
- Vehicle capacity management
- Warehouse-based dispatching
- Shortest-path routing using real road networks
- Order deadline support
- Unassigned-order tracking when capacity is insufficient
- Best-fit assignment strategy to maximize vehicle utilization

## Technologies

- Python
- Pandas
- NetworkX
- OSMnx

## Example Output

```text
Assignments:

V1 -> ['O7', 'O4']
V2 -> ['O6', 'O10', 'O5']
V3 -> ['O2', 'O1', 'O3', 'O8', 'O9']

UNASSIGNED -> []

Remaining Capacity:

V1: 17
V2: 16
V3: 2
```

## Project Structure

```text
smartroute-ai/
│
├── src/
│   ├── algorithms/
│   │   └── order_assignment.py
│   │
│   └── main.py
│
├── data/
│   ├── orders.csv
│   ├── vehicles.csv
│   └── warehouses.csv
│
├── README.md
└── requirements.txt
```

## How It Works

1. Generate warehouses, vehicles, and delivery orders.
2. Sort orders by priority and delivery deadlines.
3. Assign orders to vehicles using a best-fit capacity strategy.
4. Track unassigned orders when capacity limits are reached.
5. Calculate routes using shortest-path algorithms on real road networks.
6. Report assignments and remaining vehicle capacity.

## Future Enhancements

- Vehicle Routing Problem (VRP) optimization
- Multi-stop route optimization
- Travel-time prediction
- Demand forecasting
- Dynamic rerouting based on traffic conditions
- FastAPI backend for real-time dispatching
- React dashboard for logistics visualization
- Cost optimization and fuel-efficiency analysis

## Skills Demonstrated

- Algorithms and Data Structures
- Graph Theory
- Shortest-Path Routing
- Optimization Techniques
- Backend Software Development
- Data Processing and Analysis
- Logistics and Operations Research
