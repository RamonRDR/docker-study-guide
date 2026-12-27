"""One program for three services: each one adds its name and asks the next one."""
import os
import signal
import sys
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        answer = os.environ["ROLE"]
        if "NEXT" in os.environ:
            answer += " > " + urllib.request.urlopen(os.environ["NEXT"], timeout=3).read().decode()
        self.send_response(200)
        self.end_headers()
        self.wfile.write(answer.encode())


signal.signal(signal.SIGTERM, lambda signum, frame: sys.exit(0))
ThreadingHTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
