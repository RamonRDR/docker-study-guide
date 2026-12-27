"""Read the products once, at the start, and show them until the container stops."""
import signal
import sys
import urllib.request
from pathlib import Path

signal.signal(signal.SIGTERM, lambda signum, frame: sys.exit(0))
products = urllib.request.urlopen("http://catalog:9000/products", timeout=3).read().decode().split()
Path("/tmp/screen.txt").write_text("%d products" % len(products))
print("kiosk ready", flush=True)
while True:
    signal.pause()
