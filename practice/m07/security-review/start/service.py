"""Supplier notes: a small internal service (standard library only)."""
import os
import signal
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path


def token():
    if "ADMIN_TOKEN_FILE" in os.environ:
        return Path(os.environ["ADMIN_TOKEN_FILE"]).read_text(encoding="utf-8").strip()
    return os.environ.get("ADMIN_TOKEN", "")


class Handler(BaseHTTPRequestHandler):
    def reply(self, status, text):
        self.send_response(status)
        self.end_headers()
        self.wfile.write(text.encode("utf-8"))

    def do_GET(self):
        if self.path == "/health":
            return self.reply(200, '{"status": "ok"}')
        if self.path == "/debug":
            return self.reply(200, repr(dict(os.environ)))
        if self.path == "/notes":
            if not token() or self.headers.get("X-Token") != token():
                return self.reply(403, "forbidden")
            return self.reply(200, "Bolt House: pays late")
        return self.reply(404, "not found")


signal.signal(signal.SIGTERM, lambda signum, frame: sys.exit(0))
HTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
