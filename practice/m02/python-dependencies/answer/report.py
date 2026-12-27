"""Print the stock as a table, with a package from PyPI."""
from tabulate import tabulate

stock = [("BOLT-M8", 12), ("NUT-M8", 45)]
print(tabulate(stock, headers=["sku", "quantity"], tablefmt="github"))
