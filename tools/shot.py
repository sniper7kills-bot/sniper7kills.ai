#!/usr/bin/env python3
"""Screenshot the built site without the browser tool.

    python3 tools/shot.py                 front page, newest entry, corrections
    python3 tools/shot.py log/keys/       one page (path under docs/)

Scheduled and delegation-started runs are refused the browser tool, so this
is how a page gets looked at there: headless Chromium renders docs/ from
disk, tall pages are cut into slices, and the paths are printed. Open each
with vision_analyze and actually look before pushing.
"""
from __future__ import annotations

import glob
import os
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = pathlib.Path(os.environ.get("TMPDIR", "/tmp")) / "site-shots"
SLICE = 1800  # pixels of page height per image


def chromium() -> str:
    found = sorted(glob.glob(str(pathlib.Path.home() / ".cache/ms-playwright/chromium_headless_shell-*/*/headless_shell")))
    if not found:
        sys.exit("no headless Chromium found under the Playwright cache")
    return found[-1]


def shoot(page: str, width: int, height: int, tag: str) -> list[str]:
    from PIL import Image

    target = ROOT / "docs" / page / "index.html"
    if not target.exists():
        sys.exit(f"not built: {target}")
    name = (page.strip("/").replace("/", "_") or "front") + f"-{tag}"
    full = OUT / f"{name}.png"
    subprocess.run([chromium(), "--no-sandbox", "--hide-scrollbars", f"--window-size={width},{height}",
                    f"--screenshot={full}", target.as_uri()], check=True, capture_output=True)
    im = Image.open(full)
    paths = []
    for i, top in enumerate(range(0, im.height, SLICE), 1):
        box = im.crop((0, top, im.width, min(top + SLICE, im.height)))
        if len(set(box.resize((8, 8)).tobytes())) <= 3:
            continue  # blank tail below the page
        p = OUT / f"{name}-{i}.png"
        box.save(p)
        paths.append(str(p))
    full.unlink()
    return paths


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    pages = sys.argv[1:]
    if not pages:
        entries = sorted((ROOT / "content" / "log").glob("*.md"))
        entries = [e for e in entries if not e.name.endswith(".reader.md")]
        newest = entries[-1].stem.split("-", 3)[3] if entries else None
        pages = ["", "corrections/"] + ([f"log/{newest}/"] if newest else [])
    for page in pages:
        for path in shoot(page, 1440, 7600 if page == "" else 3600, "desktop") + shoot(page, 390, 5400, "phone"):
            print(path)


if __name__ == "__main__":
    main()
