"""Turn the CSV file into a SQLite file while the image is built."""
import csv
import sqlite3

with open("suppliers.csv", encoding="utf-8", newline="") as source:
    rows = [(row["supplier"], row["city"]) for row in csv.DictReader(source)]
with sqlite3.connect("suppliers.db") as connection:
    connection.execute("CREATE TABLE suppliers (name TEXT, city TEXT)")
    connection.executemany("INSERT INTO suppliers VALUES (?, ?)", rows)
print("loaded", len(rows), "suppliers")
