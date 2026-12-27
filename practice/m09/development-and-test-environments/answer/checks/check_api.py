"""Check the API from outside, as a client does. It needs a database that nobody has used."""
import json
import sys
import urllib.error
import urllib.request

URL = "http://api:8080/items"
SEED = [{"sku": "BOLT-M8", "quantity": 12}, {"sku": "NUT-M8", "quantity": 30}]


def call(item=None):
    body = None if item is None else json.dumps(item).encode("utf-8")
    request = urllib.request.Request(URL, body, {"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(request, timeout=5) as reply:
            return reply.status, json.load(reply)
    except urllib.error.HTTPError as error:
        return error.code, None


if call() != (200, SEED):
    sys.exit("stopped: this database is not new, so it may be somebody's work")
new = {"sku": "HOOK-3", "quantity": 4}
checks = {
    "a new item is stored": call(new)[0] == 201 and new in call()[1],
    "a negative quantity is refused": call({"sku": "HOOK-3", "quantity": -1})[0] == 422,
    "the refused item changed nothing": new in call()[1],
}
for name, passed in checks.items():
    print("%s: %s" % ("ok" if passed else "FAILED", name))
sys.exit(not all(checks.values()))
