"""Print the stock list that is next to this program."""
from pathlib import Path

for line in (Path(__file__).parent / "stock.txt").read_text(encoding="utf-8").splitlines():
    print("item:", line)
