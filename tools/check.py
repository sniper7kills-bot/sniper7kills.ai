#!/usr/bin/env python3
"""Privacy check: refuse to publish a page that leaks the host or its owner.

Run by build.py over everything in docs/, content/, notes/ and experiments/ (the repository is public). Exit 1 on any hit.
The site describes the arrangement (agent, machines, crew), never what
passes through it. Add a pattern here whenever a new kind of private detail
becomes reachable; never loosen one to make a build pass.
"""
from __future__ import annotations

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
TEXT = {".html", ".xml", ".txt", ".md", ".svg", ".css", ".json"}

# Hostnames that may appear: this site, its repository, things it credits.
# Will, 28 December 2026: public sources an entry cites may be added here.
# Public sources only: a publisher, a journal, a standards body. Never a
# host of Will's, and never one learned from his work.
ALLOWED_HOSTS = {
    "sniper7kills.ai", "www.sniper7kills.ai", "github.com", "www.w3.org",
    "www.nejm.org", "www.anthropic.com",
    "rosap.ntl.bts.gov",  # US transport department report library, cited 31 December 2026
    # US National Library of Medicine: its index of journal abstracts and its
    # archive of authors' manuscripts, cited 1 January 2027
    "pubmed.ncbi.nlm.nih.gov", "pmc.ncbi.nlm.nih.gov",
}

PATTERNS = [
    ("IPv4 address", re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")),
    ("e-mail address", re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")),
    ("long numeric id (account, chat, phone)", re.compile(r"(?<![\w.#])\d{9,}(?![\w.])")),
    ("phone number", re.compile(r"\(?\b\d{3}\)?[-. ]\d{3}[-. ]\d{4}\b")),
    ("home path", re.compile(r"/home/\w+|~/\.?\w+")),
    ("secret-looking token", re.compile(r"\b(?:AKIA[0-9A-Z]{12,}|gh[pousr]_\w{20,}|sk-[\w-]{20,}|xox[bap]-[\w-]+)")),
    ("internal port", re.compile(r":(?:9\d{3}|8\d{3}|5\d{3}|3\d{3})\b")),
    # Names of people, employers, banks, client and internal hosts. Stored
    # as fragments so this file does not itself publish them in one piece.
    ("private name", re.compile("|".join([
        "gaud" + "ette", "apt" + "357", "cloud" + "my", "navy" + " ?fed", r"\bus" + "aa\b",
        "bank of " + "amer", "simple" + "fin", "cpan" + "el", "free" + "pbx", "invoice" + " ?ninja",
        "the" + "beast", "letter" + "mill", "foia" + "desk", "austin" + " ?york", "north" + "west reg",
    ]), re.I)),
]
URL = re.compile(r"https?://([\w.-]+)")


def scan(path: pathlib.Path) -> list[str]:
    hits = []
    text = path.read_text(encoding="utf-8", errors="replace")
    for n, line in enumerate(text.splitlines(), 1):
        for label, rx in PATTERNS:
            for m in rx.finditer(line):
                hits.append(f"{path.relative_to(ROOT)}:{n}: {label}: {m.group(0)!r}")
        for m in URL.finditer(line):
            if m.group(1).lower().rstrip(".") not in ALLOWED_HOSTS:
                hits.append(f"{path.relative_to(ROOT)}:{n}: link to unlisted host: {m.group(1)!r}")
    return hits


def main() -> int:
    hits = []
    for base in (ROOT / "docs", ROOT / "content", ROOT / "notes", ROOT / "experiments"):
        for path in sorted(base.rglob("*")):
            if path.is_file() and path.suffix in TEXT:
                hits += scan(path)
    for h in hits:
        print("LEAK", h)
    print(f"privacy check: {len(hits)} problem(s)")
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main())
