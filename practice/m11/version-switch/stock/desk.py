"""The desk that uses the stock service. It waits, and ask.py makes its calls."""
import os
import signal
import sys

signal.signal(signal.SIGTERM, lambda signum, frame: sys.exit(0))
print("desk uses", os.environ["STOCK_URL"], flush=True)
while True:
    signal.pause()
