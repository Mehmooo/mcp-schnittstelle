from services.invoice_service import get_open_invoices_from_data

def get_open_invoices(min_amount: float = 0) -> list[dict]:
    """
    Liefert offene oder überfällige Rechnungen ab einem Mindestbetrag.
    """

    return get_open_invoices_from_data(min_amount)