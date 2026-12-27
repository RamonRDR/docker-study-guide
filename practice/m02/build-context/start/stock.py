"""List every file that reached the image next to this program."""
from pathlib import Path

folder = Path(__file__).parent
for path in sorted(folder.rglob("*")):
    if path.is_file():
        print(path.relative_to(folder).as_posix())
