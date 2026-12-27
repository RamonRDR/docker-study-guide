"""Copy /backups/stock.db to the volume in /data, only if that volume has no stock yet."""
import shutil
import sqlite3
from contextlib import closing
from pathlib import Path

SOURCE = Path("/backups/stock.db")
TARGET = Path("/data/stockyard.db")

if TARGET.exists():
    raise SystemExit("refused: this volume already has a stock")
if not SOURCE.exists():
    raise SystemExit("refused: there is no backup")
shutil.copyfile(SOURCE, TARGET)
with closing(sqlite3.connect("file:%s?mode=ro" % TARGET, uri=True)) as connection:
    print("restored %d items" % connection.execute("SELECT COUNT(*) FROM items").fetchone()[0])
