"""Print one line at each start, then wait for the stop signal."""
import os
import signal

VERSION = 1


def stop(signum, frame):
    raise SystemExit(0)


signal.signal(signal.SIGTERM, stop)
print("version %d, limit %s, shelf %s" % (VERSION, os.environ["LIMIT"], os.environ["SHELF"]), flush=True)
signal.pause()
