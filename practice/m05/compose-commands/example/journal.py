"""Write one line in the journal at each start, then wait for the stop signal."""
import signal
from pathlib import Path

JOURNAL = Path("/data/journal.txt")


def stop(signum, frame):
    raise SystemExit(0)


signal.signal(signal.SIGTERM, stop)
with JOURNAL.open("a", encoding="utf-8") as file:
    file.write("start\n")
print("start", len(JOURNAL.read_text(encoding="utf-8").splitlines()), flush=True)
signal.pause()
