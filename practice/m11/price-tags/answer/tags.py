"""Print one shelf tag for each product of a small bakery."""
import csv
from pathlib import Path

layout = Path("layouts/shelf.txt").read_text(encoding="utf-8").strip()
with open("prices.csv", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        print(layout.format(**row))
