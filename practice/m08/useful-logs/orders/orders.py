"""Record one order per second: on the standard output, or in the file named by LOG_FILE."""
import logging
import os
import signal
import sys
import time


def stop(signum, frame):
    logging.info("orders stopped")
    sys.exit(0)


path = os.environ.get("LOG_FILE")
handler = logging.FileHandler(path) if path else logging.StreamHandler(sys.stdout)
logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s", handlers=[handler])
signal.signal(signal.SIGTERM, stop)

order = 0
while True:
    order += 1
    if order % 5 == 0:
        logging.warning("order %d waits: BOLT-M8 is out of stock", order)
    else:
        logging.info("order %d stored", order)
    time.sleep(1)
