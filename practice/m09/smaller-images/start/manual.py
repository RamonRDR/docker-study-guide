"""Serve the folder site/ on port 8050 (standard library only)."""
import signal
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer


def make_server(port):
    return ThreadingHTTPServer(("0.0.0.0", port), partial(SimpleHTTPRequestHandler, directory="site"))


if __name__ == "__main__":
    server = make_server(8050)
    signal.signal(signal.SIGTERM, lambda signum, frame: threading.Thread(target=server.shutdown).start())
    print("manual on port 8050", flush=True)
    server.serve_forever()
