"""Copy the stock to /backups while the API works, and check the copy."""
import os
import sqlite3
from contextlib import closing

SOURCE = "/data/stockyard.db"
TARGET = "/backups/stock.db"

# mode=ro does not create an empty database when the volume is the wrong one.
with closing(sqlite3.connect("file:%s?mode=ro" % SOURCE, uri=True)) as source, \
        closing(sqlite3.connect(TARGET + ".part")) as target:
    source.backup(target)
    state = target.execute("PRAGMA integrity_check").fetchone()[0]
    total = target.execute("SELECT COUNT(*) FROM items").fetchone()[0]
if state != "ok":
    raise SystemExit("the copy is damaged: " + state)
# The previous backup is replaced only by a complete one.
os.replace(TARGET + ".part", TARGET)
print("saved %d items" % total)
