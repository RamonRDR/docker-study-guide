"""Call the API again and again, and print a line only when the result changes."""
import signal
import sys
import time
import urllib.request

signal.signal(signal.SIGTERM, lambda signum, frame: sys.exit(0))
answering, since = None, time.monotonic()
while True:
    try:
        with urllib.request.urlopen("http://api:8080/health", timeout=1) as reply:
            now = reply.status == 200
    except OSError:
        now = False
    if now != answering:
        print("%s, %.1f seconds after the last line" % ("answer" if now else "no answer", time.monotonic() - since),
              flush=True)
        answering, since = now, time.monotonic()
    time.sleep(0.2)
