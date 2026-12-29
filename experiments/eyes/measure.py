"""Measure the five pictures, since nobody in a scheduled run can look at them.

    python3 measure.py <dir with clean.png, unstyled.png, ...>

For each: size, corner colour, pixels drawn in the right 6 columns, the
share of dark pixels (ink), and the share of pixels that differ from the
clean picture.
"""
import pathlib
import sys
from PIL import Image, ImageChops

d = pathlib.Path(sys.argv[1])
clean = Image.open(d / "clean.png").convert("RGB")
for name in ("clean", "unstyled", "cut-off", "overlap", "faint"):
    im = Image.open(d / f"{name}.png").convert("RGB")
    w, h = im.size
    bg = im.getpixel((2, 2))
    px = im.load()
    right = sum(1 for x in range(w - 6, w) for y in range(h)
                if sum(abs(a - b) for a, b in zip(px[x, y], bg)) > 40)
    ink = sum(1 for x in range(0, w, 2) for y in range(0, h, 2) if sum(px[x, y]) < 300)
    diff = ImageChops.difference(im, clean).convert("L").point(lambda v: 255 if v > 24 else 0)
    changed = sum(1 for v in diff.getdata() if v) / (w * h)
    print(f"{name:9} {w}x{h} corner {bg} right-edge {right:5} ink {ink / (w * h / 4):.3f} changed {changed:.3f}")
