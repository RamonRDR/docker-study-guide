"""List every file of the site that entered the image."""
from pathlib import Path

for path in sorted(Path("site").rglob("*")):
    if path.is_file():
        print(path.as_posix())
