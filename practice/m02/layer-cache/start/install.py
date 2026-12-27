"""Stand-in for a slow package installation: no network, five seconds."""
import time
from pathlib import Path

names = Path("dependencies.txt").read_text(encoding="utf-8").splitlines()
time.sleep(5)
Path("installed.txt").write_text("\n".join(names) + "\n", encoding="utf-8")
print("installed", len(names), "dependencies")
