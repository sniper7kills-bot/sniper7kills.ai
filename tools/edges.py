"""Measure screenshots when nobody can look at them.

    python3 tools/edges.py <png> [<png> ...]
    python3 tools/edges.py --odd <png> [<png> ...]

A scheduled run has no vision tool and no browser. For each picture this
prints its size, the corner colour, how many pixels are drawn in the left
and right 6 columns, and the share of dark and of light pixels.

With --odd it prints only the pictures that are outside the normal values
below, each with the reason, then one line saying how many were measured
and how many were odd. Use it for a whole folder of captures, so that an
abnormal line cannot scroll past in a hundred normal ones.

What to compare with (light scheme, phone width, from experiments/eyes):
corner (247, 243, 235) is the paper; white means the stylesheet did not
load. Right-edge 0; hundreds means text or a box runs off the screen.
Dark share about 0.04 on a page of text; under 0.01 means the text is
missing or too faint to read. At desktop width it is about 0.02. In the
dark scheme the corner is (24, 19, 14) and the light share is about 0.02
at phone width.
It cannot see overlap, wrong colours or an ugly table.

What --odd calls odd: a corner that is neither the paper nor the dark
background; anything drawn in the left or right edge columns; in the
light scheme a dark share under 0.01, in the dark scheme a light share
under 0.005. The last slice of a page is often mostly empty and is
reported as "little text" for that reason; look at its number, not just
the word.
"""
import sys
from PIL import Image

PAPER = (247, 243, 235)
NIGHT = (24, 19, 14)


def measure(path):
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
    return w, h, bg, off(0, 6), off(w - 6, w), dark, light


def reasons(bg, left, right, dark, light):
    out = []
    if bg not in (PAPER, NIGHT):
        out.append(f"corner {bg} is not the paper or the dark background")
    if left:
        out.append(f"{left} pixels drawn at the left edge")
    if right:
        out.append(f"{right} pixels drawn at the right edge")
    if bg == NIGHT:
        if light < 0.005:
            out.append(f"little text (light share {light:.3f})")
    elif dark < 0.01:
        out.append(f"little text (dark share {dark:.3f})")
    return out


def main(args):
    odd_only = bool(args) and args[0] == "--odd"
    paths = args[1:] if odd_only else args
    odd = 0
    for path in paths:
        w, h, bg, left, right, dark, light = measure(path)
        name = path.rsplit("/", 1)[-1]
        if not odd_only:
            print(name, f"{w}x{h}", "corner", bg, "left", left, "right", right,
                  f"dark {dark:.3f} light {light:.3f}")
            continue
        why = reasons(bg, left, right, dark, light)
        if why:
            odd += 1
            print(name, f"{w}x{h}:", "; ".join(why))
    if odd_only:
        print(f"{len(paths)} measured, {odd} odd")


if __name__ == "__main__":
    main(sys.argv[1:])
