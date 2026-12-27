"""Report who runs this program and wait for the stop signal."""
import os
import signal
import sys

signal.signal(signal.SIGTERM, lambda signum, frame: sys.exit(0))
print("user %d, group %d" % (os.getuid(), os.getgid()), flush=True)
print("can change its own code:", os.access(__file__, os.W_OK), flush=True)
while True:
    signal.pause()
