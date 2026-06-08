def assign_orders_to_vehicles(orders, vehicles):
    priority_rank = {
        "high": 0,
        "medium": 1,
        "low": 2
    }

    sorted_orders = orders.sort_values(
        by="priority",
        key=lambda column: column.map(priority_rank)
    )

    remaining_capacity = {
        vehicle["vehicle_id"]: vehicle["capacity"]
        for _, vehicle in vehicles.iterrows()
    }

    assignments = {
        vehicle["vehicle_id"]: []
        for _, vehicle in vehicles.iterrows()
    }

    assignments["UNASSIGNED"] = []

    for _, order in sorted_orders.iterrows():
        assigned = False

        print(f"Order {order['order_id']} "f"demand={order['demand']}")

        best_vehicle = None
        best_leftover = float("inf")

        for vehicle_id in remaining_capacity:
            leftover = remaining_capacity[vehicle_id] - order["demand"]

            if leftover >= 0 and leftover < best_leftover:
               best_vehicle = vehicle_id
               best_leftover = leftover

        if best_vehicle is not None:
              assignments[best_vehicle].append(order["order_id"])
              remaining_capacity[best_vehicle] -= order["demand"]
              print(f"Assigned to {best_vehicle}")
        else:
              assignments["UNASSIGNED"].append(order["order_id"])
        
 

    return assignments, remaining_capacity