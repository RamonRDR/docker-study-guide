"""Print the items that need a new order."""
MINIMUM = 20
stock = {"BOLT-M8": 12, "NUT-M8": 45, "WASHER-M8": 7}

for sku, quantity in stock.items():
    if quantity < MINIMUM:
        print("order", sku)
