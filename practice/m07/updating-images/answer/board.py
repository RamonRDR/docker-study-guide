"""Print the price board and the version of Python that serves it."""
import platform

print(open("board.txt", encoding="utf-8").read(), end="")
print("python", platform.python_version())
