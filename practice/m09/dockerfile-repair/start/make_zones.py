"""Build step: turn zones.txt into the JSON file that the board reads."""
import json
from pathlib import Path

lines = Path("zones.txt").read_text(encoding="utf-8").splitlines()
codes = dict(reversed(line.split()) for line in lines if line.strip())
Path("zones.json").write_text(json.dumps(codes), encoding="utf-8")
print("prepared %d postal codes" % len(codes))
