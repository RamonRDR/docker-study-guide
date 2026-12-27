"""Call an address several times and count the answers: ask.py TIMES [URL]."""
import collections
import os
import sys
import urllib.request

times = int(sys.argv[1])
url = sys.argv[2] if sys.argv[2:] else os.environ["STOCK_URL"]
answers = collections.Counter(urllib.request.urlopen(url, timeout=2).read().decode() for _ in range(times))
for version, count in sorted(answers.items()):
    print(version, count)
