import json
from pathlib import Path

def get_customer_by_id(customer_id: int):
    """
    
    """
    file_path = (Path(__file__).parent.parent / "data" / "customers.json")

    with open(file_path, "r", encoding="utf-8") as file:
        customers = json.load(file)

    customer = []
    for i in range(0, len(customers), 1):
        if (customers[i]['id'] == customer_id):
            customer.append(customers[i])

    return customer