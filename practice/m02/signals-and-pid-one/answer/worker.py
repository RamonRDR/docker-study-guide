"""Count stock until someone asks it to stop."""
import signal
import threading

stopping = threading.Event()
signal.signal(signal.SIGTERM, lambda signum, frame: stopping.set())

print("worker started", flush=True)
while not stopping.wait(timeout=1):
    pass
print("worker saved its work and stopped", flush=True)
