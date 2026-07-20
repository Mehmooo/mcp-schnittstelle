from services.order_service import get_order_by_id, get_all_orders 

def get_order(order_id: int):
    """
    
    """
    return get_order_by_id(order_id)

def get_orders():
    """
    """
    return get_all_orders()
