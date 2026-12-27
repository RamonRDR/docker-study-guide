"""Courier board: counts the deliveries of each zone (standard library only)."""
import argparse
import json
import signal
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

ZONES = Path("zones.json")
STATE = Path("/state/deliveries.json")


class Handler(BaseHTTPRequestHandler):
    zones = {}

    def reply(self, status, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/up":
            return self.reply(200, {"up": True})
        return self.reply(200, json.loads(STATE.read_text(encoding="utf-8")))

    def do_POST(self):
        # POST /5021 counts one delivery in the zone of that postal code.
        zone = self.zones.get(self.path[1:])
        if zone is None:
            return self.reply(404, {"error": "unknown postal code"})
        totals = json.loads(STATE.read_text(encoding="utf-8"))
        totals[zone] = totals.get(zone, 0) + 1
        STATE.write_text(json.dumps(totals), encoding="utf-8")
        return self.reply(201, totals)

    def log_message(self, format, *args):
        print(format % args, flush=True)


parser = argparse.ArgumentParser()
parser.add_argument("--port", type=int, default=8000)
options = parser.parse_args()
Handler.zones = json.loads(ZONES.read_text(encoding="utf-8"))
if not STATE.exists():
    STATE.write_text("{}", encoding="utf-8")
server = HTTPServer(("0.0.0.0", options.port), Handler)
signal.signal(signal.SIGTERM, lambda signum, frame: threading.Thread(target=server.shutdown).start())
print("board listens on port %d" % options.port, flush=True)
server.serve_forever()
print("board closed", flush=True)
