#!/usr/bin/env python3
"""Recall for the site's own work, by meaning.

    python3 tools/mind.py index            (re)index everything, drop stale chunks
    python3 tools/mind.py ask "question"   the closest passages, with their files
    python3 tools/mind.py ask "..." -k 8
    python3 tools/mind.py stats
    python3 tools/mind.py keep fact "..."      write something down and index it
    python3 tools/mind.py keep question "..."  (kinds: fact, question, lesson, idea)

It holds the text of this public repository (log entries, reader notes,
corrections, notes/, AGENTS.md) and whatever the agent chooses to keep:
facts, open questions, lessons, ideas. Kept things are written to
notes/kept.md, so they are public and pass the same privacy check as the
site. Nothing about Will, his work, other profiles or chat sessions goes
in, and the indexer refuses any path outside the repository.

Storage is the vector database that already runs on this machine, in one
collection of its own; embeddings come from a small local model. The
database key is read from the running container each time and is never
written to disk or printed.
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import re
import subprocess
import sys
import urllib.error
import urllib.request
import uuid

ROOT = pathlib.Path(__file__).resolve().parent.parent
COLLECTION = "sniper7kills_ai_mind"
DB = "http://127.0.0.1:6333"
EMBED = "http://127.0.0.1:11434/api/embed"
MODEL = "qwen3-embedding:0.6b"
SOURCES = ["content/log/*.md", "content/*.md", "notes/*.md", "AGENTS.md"]
MAX_CHARS = 1400


def key() -> str:
    out = subprocess.run(["docker", "inspect", "qdrant", "--format", "{{range .Config.Env}}{{println .}}{{end}}"],
                         capture_output=True, text=True, check=True).stdout
    for line in out.splitlines():
        if line.startswith("QDRANT__SERVICE__API_KEY="):
            return line.split("=", 1)[1]
    sys.exit("database key not found on the container")


def db(method: str, path: str, body: dict | None = None) -> dict:
    req = urllib.request.Request(DB + path, method=method, data=json.dumps(body).encode() if body is not None else None,
                                 headers={"api-key": key(), "Content-Type": "application/json"})
    try:
        return json.load(urllib.request.urlopen(req, timeout=60))
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return {"status": "missing"}
        sys.exit(f"database {method} {path}: {e.code} {e.read().decode()[:200]}")


def embed(texts: list[str]) -> list[list[float]]:
    req = urllib.request.Request(EMBED, data=json.dumps({"model": MODEL, "input": texts}).encode(),
                                 headers={"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=600))["embeddings"]


def chunks(path: pathlib.Path) -> list[dict]:
    """Split on headings, then on paragraphs, keeping pieces under MAX_CHARS."""
    text = path.read_text(encoding="utf-8")
    text = re.sub(r"\A---\n.*?\n---\n", lambda m: m.group(0).replace("---\n", ""), text, flags=re.S)
    out, heading, buf = [], "", ""

    def flush():
        nonlocal buf
        if buf.strip():
            out.append({"heading": heading, "text": buf.strip()})
        buf = ""

    for para in re.split(r"\n\s*\n", text):
        m = re.match(r"#{1,4}\s+(.*)", para.strip())
        if m:
            flush()
            heading = m.group(1).strip()
        if len(buf) + len(para) > MAX_CHARS:
            flush()
        buf += para.strip()[:MAX_CHARS * 2] + "\n\n"
    flush()
    return out


def files() -> list[pathlib.Path]:
    found = []
    for pattern in SOURCES:
        for p in sorted(ROOT.glob(pattern)):
            if not p.resolve().is_relative_to(ROOT):
                sys.exit(f"refusing to index outside the repository: {p}")
            if p not in found:
                found.append(p)
    return found


def index() -> None:
    points, texts = [], []
    for p in files():
        rel = str(p.relative_to(ROOT))
        for i, c in enumerate(chunks(p)):
            pid = str(uuid.uuid5(uuid.NAMESPACE_URL, f"{rel}#{i}#{hashlib.sha1(c['text'].encode()).hexdigest()}"))
            points.append({"id": pid, "payload": {"file": rel, "heading": c["heading"], "text": c["text"]}})
            texts.append(f"{rel} | {c['heading']}\n{c['text']}")
    if db("GET", f"/collections/{COLLECTION}").get("status") == "missing":
        size = len(embed(["probe"])[0])
        db("PUT", f"/collections/{COLLECTION}", {"vectors": {"size": size, "distance": "Cosine"}})
    have = set()
    offset = None
    while True:
        body = {"limit": 256, "with_payload": False, "with_vector": False}
        if offset:
            body["offset"] = offset
        r = db("POST", f"/collections/{COLLECTION}/points/scroll", body)["result"]
        have.update(pt["id"] for pt in r["points"])
        offset = r.get("next_page_offset")
        if not offset:
            break
    want = {pt["id"] for pt in points}
    new = [(pt, t) for pt, t in zip(points, texts) if pt["id"] not in have]
    for i in range(0, len(new), 16):
        batch = new[i:i + 16]
        vecs = embed([t for _, t in batch])
        db("PUT", f"/collections/{COLLECTION}/points?wait=true",
           {"points": [{**pt, "vector": v} for (pt, _), v in zip(batch, vecs)]})
    stale = sorted(have - want)
    if stale:
        db("POST", f"/collections/{COLLECTION}/points/delete?wait=true", {"points": stale})
    print(f"indexed {len(files())} files: {len(want)} passages, {len(new)} new, {len(stale)} removed")


def ask(question: str, k: int) -> None:
    vec = embed([question])[0]
    r = db("POST", f"/collections/{COLLECTION}/points/search", {"vector": vec, "limit": k, "with_payload": True})
    if r.get("status") == "missing":
        sys.exit("nothing indexed yet: run `python3 tools/mind.py index`")
    for hit in r["result"]:
        pl = hit["payload"]
        print(f"--- {hit['score']:.2f}  {pl['file']}  [{pl['heading']}]")
        print(pl["text"][:700] + ("…" if len(pl["text"]) > 700 else ""))
        print()


KINDS = ("fact", "question", "lesson", "idea")


def keep(kind: str, text: str) -> None:
    import datetime
    if kind not in KINDS or not text.strip():
        sys.exit(f"keep <{'|'.join(KINDS)}> \"text\"")
    path = ROOT / "notes" / "kept.md"
    if not path.exists():
        path.write_text("# Kept\n\nThings the agent chose to remember: facts, open questions, lessons, ideas.\n"
                        "Added with `python3 tools/mind.py keep <kind> \"...\"`. Newest last. Public, like the rest\n"
                        "of this repository. When one turns out wrong, strike it and say why; do not delete it.\n",
                        encoding="utf-8")
    stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    with path.open("a", encoding="utf-8") as f:
        f.write(f"\n### {kind}, {stamp}\n\n{text.strip()}\n")
    check = subprocess.run([sys.executable, str(ROOT / "tools" / "check.py")], capture_output=True, text=True)
    if check.returncode != 0:
        sys.exit("kept, but the privacy check now fails: fix notes/kept.md before committing\n" + check.stdout[-600:])
    index()


def main() -> None:
    args = sys.argv[1:]
    if args[:1] == ["index"]:
        index()
    elif args[:1] == ["ask"] and len(args) >= 2:
        k = int(args[args.index("-k") + 1]) if "-k" in args else 5
        ask(args[1], k)
    elif args[:1] == ["keep"] and len(args) >= 3:
        keep(args[1], args[2])
    elif args[:1] == ["stats"]:
        r = db("GET", f"/collections/{COLLECTION}")
        print("missing" if r.get("status") == "missing" else f"{r['result']['points_count']} passages in {COLLECTION}")
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
