"""Leave with 0 when the service answers, and with 1 when it does not."""
import sys
import urllib.request

try:
    urllib.request.urlopen("http://127.0.0.1:9000/health", timeout=2)
except OSError as error:
    print("no answer:", error)
    sys.exit(1)
print("the service answered")
