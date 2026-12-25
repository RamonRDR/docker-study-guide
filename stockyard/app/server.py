"""Stockyard 0.1.0: a tiny inventory API for learning containers (standard library only)."""
import json
import os
import signal
import sqlite3
import threading
from contextlib import closing
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

MAX_BODY = 4096


def connect(path):
    connection = sqlite3.connect(path, timeout=5)
    connection.execute("CREATE TABLE IF NOT EXISTS items ("
                       "sku TEXT PRIMARY KEY, quantity INTEGER NOT NULL CHECK (quantity >= 0))")
    return connection


def parse_item(body):
    """Return (sku, quantity) or raise ValueError with a message for the client."""
    try:
        data = json.loads(body)
    except ValueError:
        raise ValueError("body must be JSON") from None
    if not isinstance(data, dict) or set(data) != {"sku", "quantity"}:
        raise ValueError("send exactly sku and quantity")
    sku, quantity = data["sku"], data["quantity"]
    if not isinstance(sku, str) or not 1 <= len(sku) <= 40 or not sku.isascii() or not sku.isprintable():
        raise ValueError("sku must be 1 to 40 printable ASCII characters")
    if type(quantity) is not int or not 0 <= quantity <= 1_000_000:
        raise ValueError("quantity must be an integer from 0 to 1000000")
    return sku, quantity


class Handler(BaseHTTPRequestHandler):
    database = "stockyard.db"

    def reply(self, status, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path not in ("/health", "/items"):
            return self.reply(404, {"error": "not found"})
        with closing(connect(self.database)) as connection:
            rows = connection.execute("SELECT sku, quantity FROM items ORDER BY sku").fetchall()
        if self.path == "/health":
            return self.reply(200, {"status": "ok"})
        return self.reply(200, [{"sku": sku, "quantity": quantity} for sku, quantity in rows])

    def do_POST(self):
        length = self.headers.get("Content-Length", "")
        # Read a bounded body before any reply: closing with unread data can reset the connection.
        if not (length.isascii() and length.isdigit()) or int(length) > MAX_BODY:
            self.close_connection = True
            return self.reply(413, {"error": "send Content-Length up to %d" % MAX_BODY})
        body = self.rfile.read(int(length))
        if self.path != "/items":
            return self.reply(404, {"error": "not found"})
        try:
            sku, quantity = parse_item(body)
        except ValueError as error:
            return self.reply(422, {"error": str(error)})
        with closing(connect(self.database)) as connection, connection:
            connection.execute("INSERT INTO items VALUES (?, ?) "
                               "ON CONFLICT (sku) DO UPDATE SET quantity = excluded.quantity",
                               (sku, quantity))
        return self.reply(201, {"sku": sku, "quantity": quantity})

    def log_message(self, format, *args):
        # Containers log to the standard output; `docker compose logs` reads it.
        print("%s %s" % (self.address_string(), format % args), flush=True)


def make_server(host, port, database):
    handler = type("StockyardHandler", (Handler,), {"database": database})
    return ThreadingHTTPServer((host, port), handler)


def main():
    host = os.environ.get("STOCKYARD_HOST", "127.0.0.1")
    port = int(os.environ.get("STOCKYARD_PORT", "8080"))
    server = make_server(host, port, os.environ.get("STOCKYARD_DB", "stockyard.db"))

    def stop(signum, frame):
        # shutdown() waits for the serving loop, so it cannot run in this same thread.
        threading.Thread(target=server.shutdown).start()

    # As PID 1 in a container, the process ignores SIGTERM unless it installs a handler.
    signal.signal(signal.SIGTERM, stop)
    signal.signal(signal.SIGINT, stop)
    print("stockyard listening on %s:%d" % (host, port), flush=True)
    server.serve_forever()
    server.server_close()
    print("stockyard stopped", flush=True)


if __name__ == "__main__":
    main()
