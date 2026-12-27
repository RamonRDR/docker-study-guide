"""Search a saved image for a text, in its settings, its history and every layer.

    python practice/m07/build-secrets/search.py image.tar text
"""
import gzip
import sys
import tarfile

found = 0
with tarfile.open(sys.argv[1]) as image:
    for member in image:
        if not member.isfile():
            continue
        content = image.extractfile(member).read()
        if content[:2] == b"\x1f\x8b":
            content = gzip.decompress(content)
        if sys.argv[2].encode() in content:
            found += 1
            print("found in a %s" % ("settings file" if content[:1] == b"{" else "layer"))
print("places with the text: %d" % found)
