"""Ask the API for the stock every few seconds and print the number of items."""
import json
import os
import signal
import time
import urllib.request

URL = os.environ.get("REPORT_URL", "http://api:8080/items")


def stop(signum, frame):
    raise SystemExit(0)


signal.signal(signal.SIGTERM, stop)
while True:
    try:
        with urllib.request.urlopen(URL, timeout=3) as reply:
            print("items: %d" % len(json.load(reply)), flush=True)
    except OSError as error:
        print("no answer: %s" % error, flush=True)
    time.sleep(3)
