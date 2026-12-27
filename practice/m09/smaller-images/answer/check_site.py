"""Stop the build if a page links to a file that the site does not have."""
import re
import sys
from pathlib import Path

SITE = Path("site")
missing = [(page.name, target) for page in sorted(SITE.glob("*.html"))
           for target in re.findall(r'(?:href|src)="([^"]+)"', page.read_text(encoding="utf-8"))
           if not (SITE / target).is_file()]
for page, target in missing:
    print("%s: %s does not exist" % (page, target))
if missing:
    sys.exit(1)
print("every link has its file")
