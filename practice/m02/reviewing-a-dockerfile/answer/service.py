"""Answer on port 9000 with the number of suppliers."""
import signal
import sqlite3
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        with sqlite3.connect("file:suppliers.db?mode=ro", uri=True) as connection:
            total = connection.execute("SELECT COUNT(*) FROM suppliers").fetchone()[0]
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"%d suppliers\n" % total)

    def log_message(self, format, *args):
        pass


server = HTTPServer(("0.0.0.0", 9000), Handler)
signal.signal(signal.SIGTERM, lambda signum, frame: threading.Thread(target=server.shutdown).start())
server.serve_forever()
