"""A catalog that answers at once on /alive, but needs 5 seconds to load its products."""
import signal
import sys
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

STARTED = time.monotonic()
PRODUCTS = ["lamp", "chair", "table"]


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        loaded = time.monotonic() - STARTED > 5
        status = 200 if self.path == "/alive" or loaded else 503
        self.send_response(status)
        self.end_headers()
        self.wfile.write(" ".join(PRODUCTS).encode() if loaded else b"loading")


signal.signal(signal.SIGTERM, lambda signum, frame: sys.exit(0))
print("catalog started", flush=True)
ThreadingHTTPServer(("0.0.0.0", 9000), Handler).serve_forever()
