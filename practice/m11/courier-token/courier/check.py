"""Ask the courier with the token of the file, or with the first argument."""
import os
import sys
import urllib.request
from pathlib import Path

token = sys.argv[1] if sys.argv[1:] else Path(os.environ["COURIER_TOKEN_FILE"]).read_text(encoding="utf-8").strip()
request = urllib.request.Request("http://127.0.0.1:9000/", headers={"X-Token": token})
print(urllib.request.urlopen(request, timeout=2).read().decode())
