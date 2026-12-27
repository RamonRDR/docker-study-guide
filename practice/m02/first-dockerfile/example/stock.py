"""Print a small stock report."""
stock = {"BOLT-M8": 12, "NUT-M8": 45}

for sku, quantity in stock.items():
    print(sku, quantity)
print("total", sum(stock.values()))
