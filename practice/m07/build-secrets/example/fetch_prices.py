"""Stand in for a download from a private price feed. Nothing leaves this machine."""
import os
import sys
from pathlib import Path

if not os.environ.get("FEED_TOKEN", "").startswith("not-a-real-token"):
    sys.exit("the price feed refused the token")
Path("prices.csv").write_text("BOLT-M8,0.40\nNUT-M8,0.10\n", encoding="utf-8")
print("prices received")
