import json
from pathlib import Path

def get_customer_by_id(customer_id: int):
    """
    
    """
    file_path = (Path(__file__).parent.parent / "data" / "customers.json")

    with open(file_path, "r", encoding="utf-8") as file:
        customers = json.load(file)
        print(customers)

    customer = [customer for customer, x in customers if customers[x]["id"] == customer_id]

    return customer