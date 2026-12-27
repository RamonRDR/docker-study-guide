"""Print a shelf label for each SKU given as an argument."""
import sys

for sku in sys.argv[1:]:
    print("[ %s ]" % sku)
