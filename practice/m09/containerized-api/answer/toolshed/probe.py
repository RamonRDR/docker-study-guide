"""End with 0 only when Toolshed says that it is ready."""
import os
import sys
import urllib.request

url = "http://127.0.0.1:%s/ready" % os.environ.get("TOOLSHED_PORT", "8070")
try:
    urllib.request.urlopen(url, timeout=2).close()
except OSError as error:
    sys.exit("not ready: %s" % error)
