"""Build step: turn pages/ into HTML, and draw the seal in print size and in screen size."""
import struct
import zlib
from pathlib import Path

import markdown

SITE, WORK = Path("site"), Path("work")
SIZE, SCALE = 2400, 8


def png(rows):
    """Return a grayscale PNG file. Each row is a bytes object."""
    def chunk(kind, data):
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))
    head = struct.pack(">IIBBBBB", len(rows[0]), len(rows), 8, 0, 0, 0, 0)
    body = zlib.compress(b"".join(b"\0" + row for row in rows))
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", head) + chunk(b"IDAT", body) + chunk(b"IEND", b"")


def ring(size):
    """Draw a dark ring on a light background."""
    middle = size / 2
    limits = (middle * 0.6) ** 2, (middle * 0.8) ** 2
    return [bytes(40 if limits[0] < (x - middle) ** 2 + (y - middle) ** 2 < limits[1] else 230
                  for x in range(size)) for y in range(size)]


SITE.mkdir()
WORK.mkdir()
for page in sorted(Path("pages").glob("*.md")):
    text = page.read_text(encoding="utf-8").replace(".md)", ".html)")
    body = markdown.markdown(text, extensions=["codehilite"], extension_configs={"codehilite": {"noclasses": True}})
    (SITE / (page.stem + ".html")).write_text("<!doctype html><meta charset=utf-8>" + body, encoding="utf-8")
# The print shop receives the big files, without compression. The site needs only the small one.
drawing = ring(SIZE)
for color in ("cyan", "magenta", "yellow", "black"):
    (WORK / ("seal-%s.raw" % color)).write_bytes(b"".join(drawing))
(SITE / "seal.png").write_bytes(png([row[::SCALE] for row in drawing[::SCALE]]))
print("built %d pages" % len(list(SITE.glob("*.html"))))
