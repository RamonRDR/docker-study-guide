"""Pretend that a supplier sent a large file, and keep only a short list from it."""
import os

with open("supplier.bin", "wb") as raw:
    raw.write(os.urandom(50_000_000))
with open("stock.txt", "w") as stock:
    stock.write("BOLT-M8 12\nNUT-M8 30\n")
