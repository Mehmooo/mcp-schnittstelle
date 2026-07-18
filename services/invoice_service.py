import json
from pathlib import Path

def get_open_invoices_from_data(min_amount: float = 0) -> list[dict]:
    """
    Lädt alle Rechnungen aus der JSON-Datei und gibt
    überfällige Rechnungen ab einem Mindestbetrag zurück
    """

    file_path = (Path(__file__).parent.parent / "data" / "invoices.json")

    with open(file_path, "r", encoding="utf-8") as file:
        invoices = json.load(file)

    open_invoices = [invoice for invoice in invoices if invoice["status"] == "overdue" and invoice["amount"] >= min_amount]

    return open_invoices