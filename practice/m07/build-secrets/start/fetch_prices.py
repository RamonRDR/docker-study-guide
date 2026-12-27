"""Stand in for a download from a private price feed. Nothing leaves this machine."""
import sys
from pathlib import Path

token = Path(sys.argv[1]).read_text(encoding="utf-8").strip() if len(sys.argv) > 1 else ""
if not token.startswith("not-a-real-token"):
    sys.exit("the price feed refused the token")
Path("prices.csv").write_text("BOLT-M8,0.40\nNUT-M8,0.10\n", encoding="utf-8")
print("prices received")
