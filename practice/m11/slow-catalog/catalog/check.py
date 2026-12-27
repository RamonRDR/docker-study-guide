"""Leave with 0 when the given path answers well, and with 1 when it does not."""
import sys
import urllib.request

try:
    urllib.request.urlopen("http://127.0.0.1:9000" + sys.argv[1], timeout=1)
except OSError as error:
    print(sys.argv[1], error)
    sys.exit(1)
print(sys.argv[1], "is fine")
