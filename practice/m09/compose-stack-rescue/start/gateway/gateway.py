"""The only door of the stack: it passes each request to the API (standard library only)."""
import json
import os
import signal
import threading
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

UPSTREAM = os.environ.get("UPSTREAM", "http://api:8080")


class Handler(BaseHTTPRequestHandler):
    def reply(self, status, body):
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def forward(self, body=None):
        if self.path == "/gateway":
            # About the gateway only: a problem in the API must not restart this container.
            return self.reply(200, b'{"gateway": "up"}')
        request = urllib.request.Request(UPSTREAM + self.path, body, {"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(request, timeout=5) as answer:
                return self.reply(answer.status, answer.read())
        except urllib.error.HTTPError as error:
            return self.reply(error.code, error.read())
        except OSError as error:
            print("cannot reach the API: %s" % error, flush=True)
            return self.reply(502, json.dumps({"error": "bad gateway"}).encode("utf-8"))

    def do_GET(self):
        self.forward()

    def do_POST(self):
        self.forward(self.rfile.read(min(int(self.headers.get("Content-Length", "0")), 4096)))

    def log_message(self, format, *args):
        pass


server = ThreadingHTTPServer(("0.0.0.0", 8090), Handler)
signal.signal(signal.SIGTERM, lambda signum, frame: threading.Thread(target=server.shutdown).start())
print("gateway sends requests to %s" % UPSTREAM, flush=True)
server.serve_forever()
