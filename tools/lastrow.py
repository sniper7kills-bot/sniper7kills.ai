"""Print the last row of each picture that differs from its corner colour.

    python3 tools/lastrow.py <png> ...

Used to tell whether a tall capture ends where the page ends or where the
browser stopped drawing (16,384 pixels is a common limit).
"""
import sys
from PIL import Image

for path in sys.argv[1:]:
    im = Image.open(path).convert("RGB")
    w, h = im.size
    px = im.load()
    bg = px[2, 2]
    last = -1
    for y in range(h - 1, -1, -1):
        if any(sum(abs(a - b) for a, b in zip(px[x, y], bg)) > 40 for x in range(0, w, 3)):
            last = y
            break
    print(path.rsplit("/", 1)[-1], f"{w}x{h}", "last drawn row", last)
