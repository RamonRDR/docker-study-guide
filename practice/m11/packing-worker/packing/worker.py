"""Pack parcels one after the other. After SIGTERM, finish the current one and leave."""
import signal
import time
from pathlib import Path

journal = Path("/parcels/journal.txt")
stopping = False


def stop(signum, frame):
    global stopping
    stopping = True


def write(line):
    with journal.open("a", encoding="utf-8") as file:
        file.write(line + "\n")
    print(line, flush=True)


signal.signal(signal.SIGTERM, stop)
number = 0
while not stopping:
    number += 1
    write("open %d" % number)
    # Here a parcel takes 4 seconds; in the warehouse, up to 25.
    time.sleep(4)
    write("closed %d" % number)
write("worker stopped")
