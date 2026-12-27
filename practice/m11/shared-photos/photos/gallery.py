"""Show the photos of the shared folder."""
import signal
import sys
from pathlib import Path

for path in sorted(Path("/photos").iterdir()):
    print("%s: %s" % (path.name, path.read_text(encoding="utf-8")), flush=True)
signal.signal(signal.SIGTERM, lambda signum, frame: sys.exit(0))
while True:
    signal.pause()
