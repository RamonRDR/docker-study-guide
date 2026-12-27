"""A tiny service: it answers "ok" on port 9000."""
import signal
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200 if self.path == "/health" else 404)
        self.end_headers()
        self.wfile.write(b"ok\n" if self.path == "/health" else b"not found\n")

    def log_message(self, format, *args):
        pass


server = HTTPServer(("0.0.0.0", 9000), Handler)
signal.signal(signal.SIGTERM, lambda signum, frame: threading.Thread(target=server.shutdown).start())
server.serve_forever()
