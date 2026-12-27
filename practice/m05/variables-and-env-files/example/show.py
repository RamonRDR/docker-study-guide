"""Print the settings that the container received, without the value of the private one."""
import os

for name in ("WAREHOUSE", "LOW_STOCK", "LABEL_COLOR"):
    print("%s=%s" % (name, os.environ.get(name, "(missing)")))
print("SUPPLIER_TOKEN: %d characters" % len(os.environ.get("SUPPLIER_TOKEN", "")))
