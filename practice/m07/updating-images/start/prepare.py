"""Prepare the price board during the build."""
with open("board.txt", "w", encoding="utf-8") as board:
    board.write("BOLT-M8 0.40\nNUT-M8 0.10\n")
