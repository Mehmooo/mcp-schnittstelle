import json
from pathlib import Path

def get_customer_by_id(customer_id: int):
    """
    
    """
    file_path = (Path(__file__).parent.parent / "data" / "customers.json")

    with open(file_path, "r", encoding="utf-8") as file:
        customers = json.load(file)

    customer = [customer for customer in customers if customers['id'] == customer_id]

    return customer