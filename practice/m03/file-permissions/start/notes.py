"""Add one line to the stock notes in /data and count the lines."""
import os

with open("/data/notes.txt", "a+", encoding="utf-8") as notes:
    notes.write("counted BOLT-M8\n")
    notes.seek(0)
    print("user %d, lines: %d" % (os.getuid(), len(notes.readlines())))
