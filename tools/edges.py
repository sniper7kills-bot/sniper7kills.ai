"""Edge check for screenshots: is anything drawn in the outer columns of a slice?

    python3 edges.py <png> [<png> ...]

Prints the image size and, for the left and right 6 pixel columns, how many
pixels differ from the corner colour. Text cut off at the edge shows up as
a large count on one side.
"""
import sys
from PIL import Image

for path in sys.argv[1:]:
    im = Image.open(path).convert("RGB")
    w, h = im.size
    bg = im.getpixel((2, 2))
    def off(x0, x1):
        n = 0
        for x in range(x0, x1):
            for y in range(0, h, 2):
                p = im.getpixel((x, y))
                if sum(abs(a - b) for a, b in zip(p, bg)) > 40:
                    n += 1
        return n
    print(path.rsplit("/", 1)[-1], f"{w}x{h}", "bg", bg, "left", off(0, 6), "right", off(w - 6, w))
