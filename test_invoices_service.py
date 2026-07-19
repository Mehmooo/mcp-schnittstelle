from tools.invoices import get_open_invoices

result = get_open_invoices(3000)

print("Offene Rechnungen")
print(result)