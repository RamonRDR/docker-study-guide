"""Count the visitors of a museum: "add" records one, and no argument waits for them."""
import os
import signal
import sys
from pathlib import Path

path = Path(os.environ["COUNTER_FILE"])
if sys.argv[1:] == ["add"]:
    total = int(path.read_text()) + 1 if path.exists() else 1
    path.write_text(str(total))
    print("visits:", total)
else:
    signal.signal(signal.SIGTERM, lambda signum, frame: sys.exit(0))
    print("counting in", path, flush=True)
    while True:
        signal.pause()
