"""Print what the slow step left in the image."""
from pathlib import Path

for line in Path("installed.txt").read_text(encoding="utf-8").splitlines():
    print("using", line)
