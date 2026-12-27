"""A tiny price service: GET /price and GET /health on port 9100."""
import os
import signal
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

ANSWERS = {"/health": b"ok\n", "/price": b"BOLT-M8 0.35\n"}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = ANSWERS.get(self.path)
        self.send_response(200 if body else 404)
        self.end_headers()
        self.wfile.write(body or b"not found\n")

    def log_message(self, format, *args):
        pass


host = os.environ.get("LISTEN_HOST", "127.0.0.1")
server = HTTPServer((host, 9100), Handler)
signal.signal(signal.SIGTERM, lambda signum, frame: threading.Thread(target=server.shutdown).start())
print("prices listening on %s:9100" % host, flush=True)
server.serve_forever()
