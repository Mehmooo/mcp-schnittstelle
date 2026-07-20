from mcp.server.fastmcp import FastMCP

from tools.invoices import get_open_invoices
from tools.customers import get_customer
from tools.orders import get_order, get_orders

mcp = FastMCP("Company Agent")

@mcp.tool()
def get_open_invoices(min_amount: float=0) -> list[dict]:
    """
    Holt offene oder überfällige Rechnungen ab einem Mindestbetrag

    Nutze dieses Tool, wenn der Nutzer nach offenen,
    unbezahlten oder überfälligen Rechnungen fragt.

    Der Parameter min_amount legt fest, wie hoch der offene
    Rechnungsbetrag mindestens sein muss.
    """

    return get_open_invoices(min_amount)

@mcp.tool()
def customer_lookup(customer_id: int):
    """
    Sucht einen Kunden anhand seiner Kunden Id

    Nutze dieses Tool, wenn der Nutzer Informationen zu einen
    bestimmten Kunden anfordert.
    """
    return get_customer(customer_id)

@mcp.tool()
def order_lookup(order_id: int):
    """
    Sucht eine Bestellung anhand der Bestellungs ID.

    Nutze dieses Tool, wenn Nutzer Informationen über eine bestimme
    Bestellung haben möchte
    """

    return get_order(order_id)

@mcp.tool
def orders_lookup():
    """
    Gibt alle Bestellungen aus, die vorhanden sind.

    Nutze dieses Tool, wenn der Nutzer nach allen Bestellungen und
    Informationen angefragt hat.
    """
    get_orders()


if __name__ == "__main__":
    mcp.run()