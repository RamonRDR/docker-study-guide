"""Say if a parcel was opened and never closed."""
from pathlib import Path

lines = Path("/parcels/journal.txt").read_text(encoding="utf-8").split("\n")
opened = sum(line.startswith("open ") for line in lines)
closed = sum(line.startswith("closed ") for line in lines)
print("parcels left open:", opened - closed)
