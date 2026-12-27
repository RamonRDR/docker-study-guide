"""Give the state of a parcel to whoever has the token (standard library only)."""
import argparse
import os
import signal
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("--token", default=os.environ.get("COURIER_TOKEN", ""))
token = parser.parse_args().token
if "COURIER_TOKEN_FILE" in os.environ:
    token = Path(os.environ["COURIER_TOKEN_FILE"]).read_text(encoding="utf-8").strip()
if not token:
    sys.exit("no token: set COURIER_TOKEN_FILE")


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        allowed = self.headers.get("X-Token") == token
        self.send_response(200 if allowed else 403)
        self.end_headers()
        self.wfile.write(b"parcel 7: on its way" if allowed else b"forbidden")


signal.signal(signal.SIGTERM, lambda signum, frame: sys.exit(0))
ThreadingHTTPServer(("0.0.0.0", 9000), Handler).serve_forever()
