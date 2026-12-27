"""Toolshed: the tools that a neighborhood lends to its members (standard library only)."""
import csv
import json
import os
import signal
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

CATALOG = Path(__file__).with_name("catalog.csv")


def read_catalog(path=CATALOG):
    with path.open(encoding="utf-8", newline="") as file:
        return {row["tool"]: int(row["copies"]) for row in csv.DictReader(file)}


class Handler(BaseHTTPRequestHandler):
    free = {}
    lock = threading.Lock()

    def reply(self, status, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/ready":
            return self.reply(200 if self.free else 503, {"tools": len(self.free)})
        if self.path == "/tools":
            return self.reply(200, self.free)
        return self.reply(404, {"error": "not found"})

    def do_POST(self):
        # POST /loans/drill lends one copy. The loans live in memory, only for this study.
        prefix, _, tool = self.path.rpartition("/")
        with self.lock:
            if prefix != "/loans" or tool not in self.free:
                return self.reply(404, {"error": "not found"})
            if not self.free[tool]:
                return self.reply(409, {"error": "no copy left"})
            self.free[tool] -= 1
            return self.reply(201, {"tool": tool, "left": self.free[tool]})

    def log_message(self, format, *args):
        print(format % args, flush=True)


def main():
    host = os.environ.get("TOOLSHED_HOST", "127.0.0.1")
    port = int(os.environ.get("TOOLSHED_PORT", "8070"))
    Handler.free = read_catalog()
    server = ThreadingHTTPServer((host, port), Handler)
    # shutdown() waits for the serving loop, so it cannot run in this same thread.
    signal.signal(signal.SIGTERM, lambda signum, frame: threading.Thread(target=server.shutdown).start())
    print("toolshed listens on %s:%d" % (host, port), flush=True)
    server.serve_forever()
    server.server_close()
    print("toolshed closed", flush=True)


if __name__ == "__main__":
    main()
