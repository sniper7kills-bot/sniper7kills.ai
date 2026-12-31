#!/usr/bin/env python3
"""Screenshot the built site without the browser tool.

    python3 tools/shot.py                 front page, newest entry, corrections
    python3 tools/shot.py log/keys/       one page (path under docs/)
    python3 tools/shot.py --dark [page]   the same, in the dark colour scheme

Scheduled and delegation-started runs are refused the browser tool, so this
is how a page gets looked at there: headless Chromium renders docs/ from
disk, tall pages are cut into slices, and the paths are printed. Open each
with vision_analyze and actually look before pushing. A page taller than one
capture gets a second set of slices, named `-end-N`, scrolled to the footer;
the two sets overlap. `tools/lastrow.py` tells where a slice stops being drawn.
"""
from __future__ import annotations

import glob
import os
import pathlib
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = pathlib.Path(os.environ.get("TMPDIR", "/tmp")) / "site-shots"
SLICE = 1800  # pixels of page height per image
FIRST = {"desktop": 900, "phone": 844, "small": 568}  # real screen heights, by tag


def chromium() -> str:
    found = sorted(glob.glob(str(pathlib.Path.home() / ".cache/ms-playwright/chromium_headless_shell-*/*/headless_shell")))
    if not found:
        sys.exit("no headless Chromium found under the Playwright cache")
    return found[-1]


DOCS = ROOT / "docs"
DARK = False


def dark_copy() -> pathlib.Path:
    """A copy of docs/ whose dark-scheme rules always apply.

    The headless shell has no switch for the reader's colour scheme, so the
    media query is rewritten in a throwaway copy instead.
    """
    copy = OUT / "docs-dark"
    shutil.rmtree(copy, ignore_errors=True)
    shutil.copytree(DOCS, copy)
    n = 0
    for css in copy.rglob("*.css"):
        text = css.read_text()
        n += text.count("(prefers-color-scheme: dark)")
        css.write_text(text.replace("(prefers-color-scheme: dark)", "all"))
    if not n:
        sys.exit("no dark-scheme rules found in the stylesheet")
    return copy


def shoot(page: str, width: int, height: int, tag: str) -> list[str]:
    from PIL import Image

    target = DOCS / page / "index.html"
    if not target.exists():
        sys.exit(f"not built: {target}")
    name = (page.strip("/").replace("/", "_") or "front") + f"-{tag}" + ("-dark" if DARK else "")
    full = OUT / f"{name}.png"
    subprocess.run([chromium(), "--no-sandbox", "--hide-scrollbars", f"--window-size={width},{height}",
                    f"--screenshot={full}", target.as_uri()], check=True, capture_output=True)
    # A tall render has no first screen. Take one at a real screen size too,
    # so a reviewer can judge what is visible before scrolling.
    first = OUT / f"{name}-first-screen.png"
    subprocess.run([chromium(), "--no-sandbox", "--hide-scrollbars", f"--window-size={width},{FIRST[tag]}",
                    f"--screenshot={first}", target.as_uri()], check=True, capture_output=True)
    im = Image.open(full)
    paths = [str(first)] + slices(im, name)
    full.unlink()
    # A capture is at most `height` tall, and the browser draws nothing below
    # 16,384 pixels. If this one is drawn to its last rows the page goes on:
    # take a second capture scrolled to the footer, so the end is seen too.
    if drawn_to_bottom(im):
        tail = OUT / f"{name}-end.png"
        subprocess.run([chromium(), "--no-sandbox", "--hide-scrollbars", f"--window-size={width},{height}",
                        f"--screenshot={tail}", target.as_uri() + "#end"], check=True, capture_output=True)
        paths += slices(Image.open(tail), f"{name}-end")
        tail.unlink()
    return paths


def slices(im, name: str) -> list[str]:
    paths = []
    for i, top in enumerate(range(0, im.height, SLICE), 1):
        box = im.crop((0, top, im.width, min(top + SLICE, im.height)))
        if len(set(box.resize((8, 8)).tobytes())) <= (9 if DARK else 3):
            continue  # blank tail below the page
        p = OUT / f"{name}-{i}.png"
        box.save(p)
        paths.append(str(p))
    return paths


def drawn_to_bottom(im) -> bool:
    """True if anything but the background is drawn in the last 60 rows."""
    rgb = im.convert("RGB")
    px = rgb.load()
    bg = px[2, 2]
    for y in range(rgb.height - 60, rgb.height):
        for x in range(0, rgb.width, 3):
            if sum(abs(a - b) for a, b in zip(px[x, y], bg)) > 40:
                return True
    return False


def main() -> None:
    global DOCS, DARK
    OUT.mkdir(parents=True, exist_ok=True)
    pages = [a for a in sys.argv[1:] if a != "--dark"]
    if "--dark" in sys.argv[1:]:
        DARK = True
        DOCS = dark_copy()
    if not pages:
        entries = sorted((ROOT / "content" / "log").glob("*.md"))
        entries = [e for e in entries if not e.name.endswith(".reader.md")]
        newest = entries[-1].stem.split("-", 3)[3] if entries else None
        pages = ["", "corrections/"] + ([f"log/{newest}/"] if newest else [])
    for page in pages:
        tall = 7600 if page == "" else 12000
        for path in shoot(page, 1440, tall, "desktop") + shoot(page, 390, 16000, "phone"):
            print(path)
        # The narrowest phone still in use: first screen only, to catch a wrapped menu.
        print(shoot(page, 320, 568, "small")[0])


if __name__ == "__main__":
    main()
