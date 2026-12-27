"""Save one photo at the start and wait for the next one."""
import os
import signal
import sys

os.umask(0o027)
with open("/photos/harbor.txt", "w", encoding="utf-8") as file:
    file.write("harbor at noon")
print("photo saved", flush=True)
signal.signal(signal.SIGTERM, lambda signum, frame: sys.exit(0))
while True:
    signal.pause()
