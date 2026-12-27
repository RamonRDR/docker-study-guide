"""End with 0 only when the board answers on its port."""
import sys
import urllib.request

try:
    urllib.request.urlopen("http://127.0.0.1:8060/up", timeout=2).close()
except OSError as error:
    sys.exit("no answer: %s" % error)
