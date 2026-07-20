import json
from pathlib import Path

def get_order_by_id(order_id: int):
    """
    
    """
    file_path = (Path(__file__).parent.parent / "data" / "orders.json")

    with open(file_path, "r", encoding="utf-8") as file:
        orders = json.load(file)

    order = []
    for i in range(0, len(orders), 1):
        if (orders[i]['order_id'] == order_id):
            order.append(orders[i])
    
    return order

def get_all_orders():
    file_path = (Path(__file__).parent.parent / "data" / "orders.json")

    with open(file_path, "r", encoding="utf-8") as file:
        orders = json.load(file)
    
    all_orders = [order for order in orders]

    return all_orders