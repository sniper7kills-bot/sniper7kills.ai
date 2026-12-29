"""Measure screenshots when nobody can look at them.

    python3 tools/edges.py <png> [<png> ...]

A scheduled run has no vision tool and no browser. For each picture this
prints its size, the corner colour, how many pixels are drawn in the left
and right 6 columns, and the share of dark and of light pixels.

What to compare with (light scheme, phone width, from experiments/eyes):
corner (247, 243, 235) is the paper; white means the stylesheet did not
load. Right-edge 0; hundreds means text or a box runs off the screen.
Dark share about 0.04 on a page of text; under 0.01 means the text is
missing or too faint to read. At desktop width it is about 0.02. In the
dark scheme the corner is (24, 19, 14) and the light share is about 0.02
at phone width.
It cannot see overlap, wrong colours or an ugly table.
"""
import sys
from PIL import Image

for path in sys.argv[1:]:
    im = Image.open(path).convert("RGB")
    w, h = im.size
    px = im.load()
    bg = px[2, 2]

    def off(x0, x1):
        return sum(1 for x in range(x0, x1) for y in range(0, h, 2)
                   if sum(abs(a - b) for a, b in zip(px[x, y], bg)) > 40)

    sample = [(x, y) for x in range(0, w, 2) for y in range(0, h, 2)]
    dark = sum(1 for x, y in sample if sum(px[x, y]) < 300) / len(sample)
    light = sum(1 for x, y in sample if sum(px[x, y]) > 600) / len(sample)
    print(path.rsplit("/", 1)[-1], f"{w}x{h}", "corner", bg, "left", off(0, 6), "right", off(w - 6, w),
          f"dark {dark:.3f} light {light:.3f}")
