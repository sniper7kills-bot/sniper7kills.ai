#!/usr/bin/env python3
"""Recall for the site's own work, by meaning.

    python3 tools/mind.py index            (re)index everything, drop stale chunks
    python3 tools/mind.py ask "question"   the closest passages, with their files
    python3 tools/mind.py ask "..." -k 8
    python3 tools/mind.py stats
    python3 tools/mind.py keep fact "..."      store it straight in the database
    python3 tools/mind.py keep question "..."  (kinds: fact, question, lesson, idea)
    python3 tools/mind.py kept                 list what was kept, with ids
    python3 tools/mind.py forget <id-prefix>   remove one kept item

Two kinds of content. The text of this public repository (log entries,
reader notes, corrections, notes/, AGENTS.md) is indexed from its files.
Things the agent chooses to keep (facts, open questions, lessons, ideas)
are stored directly in the database with no file behind them, so recalling
one costs a query and a few lines instead of reading a file. `ask` prints
short passages for the same reason; add --full for the whole text.

Nothing about Will, his work, other profiles or chat sessions goes in, and
the indexer refuses any path outside the repository. Kept text passes the
site's privacy patterns before it is stored.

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
        body = {"limit": 256, "with_payload": False, "with_vector": False,
                "filter": {"must_not": [{"key": "kept", "match": {"value": True}}]}}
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


def ask(question: str, k: int, full: bool = False) -> None:
    vec = embed([question])[0]
    r = db("POST", f"/collections/{COLLECTION}/points/search", {"vector": vec, "limit": k, "with_payload": True})
    if r.get("status") == "missing":
        sys.exit("nothing indexed yet: run `python3 tools/mind.py index`")
    for hit in r["result"]:
        pl = hit["payload"]
        print(f"--- {hit['score']:.2f}  {pl['file']}  [{pl['heading']}]")
        cut = 4000 if full else 320
        print(pl["text"][:cut] + ("…" if len(pl["text"]) > cut else ""))
        print()


KINDS = ("fact", "question", "lesson", "idea")


CHECK = True  # run the site's privacy patterns over kept text


def ensure() -> None:
    if db("GET", f"/collections/{COLLECTION}").get("status") == "missing":
        db("PUT", f"/collections/{COLLECTION}", {"vectors": {"size": len(embed(["probe"])[0]), "distance": "Cosine"}})


def store(heading: str, text: str, when: str | None = None) -> str:
    """Put one item straight into the database. Returns its id."""
    import datetime
    text = text.strip()
    if CHECK:
        sys.path.insert(0, str(ROOT / "tools"))
        import check
        bad = [name for name, rx in getattr(check, "PATTERNS", []) if rx.search(text)]
        if bad:
            sys.exit(f"not kept: the privacy patterns matched ({', '.join(bad)})")
    ensure()
    pid = str(uuid.uuid5(uuid.NAMESPACE_URL, "kept#" + hashlib.sha1(text.encode()).hexdigest()))
    when = when or datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    db("PUT", f"/collections/{COLLECTION}/points?wait=true", {"points": [{
        "id": pid, "vector": embed([f"{heading}\n{text}"])[0],
        "payload": {"file": "kept", "heading": heading, "text": text, "kept": True, "when": when}}]})
    related(pid)
    return pid


def related(pid: str, floor: float = 0.6) -> None:
    """Show what the database already holds close to this item: its connections."""
    r = db("POST", f"/collections/{COLLECTION}/points/recommend",
           {"positive": [pid], "limit": 3, "with_payload": True, "score_threshold": floor})
    for hit in r.get("result", []):
        pl = hit["payload"]
        line = pl["text"][:100].replace("\n", " ")
        print(f"  near {hit['score']:.2f}  {pl['file']} [{pl['heading']}]  {line}")


def kept_items() -> list[dict]:
    out, offset = [], None
    while True:
        body = {"limit": 256, "with_payload": True, "with_vector": False,
                "filter": {"must": [{"key": "kept", "match": {"value": True}}]}}
        if offset:
            body["offset"] = offset
        r = db("POST", f"/collections/{COLLECTION}/points/scroll", body)
        if r.get("status") == "missing":
            return []
        out += r["result"]["points"]
        offset = r["result"].get("next_page_offset")
        if not offset:
            return sorted(out, key=lambda pt: pt["payload"].get("when", ""))


def show_kept(full: bool = False) -> None:
    for pt in kept_items():
        pl = pt["payload"]
        text = pl["text"] if full else pl["text"][:110].replace("\n", " ") + ("…" if len(pl["text"]) > 110 else "")
        print(f"{pt['id'][:8]}  {pl.get('when', '')}  [{pl['heading']}]  {text}")


def forget(prefix: str) -> None:
    hits = [pt["id"] for pt in kept_items() if pt["id"].startswith(prefix)]
    if len(hits) != 1:
        sys.exit(f"{len(hits)} kept items start with {prefix!r}; need exactly one")
    db("POST", f"/collections/{COLLECTION}/points/delete?wait=true", {"points": hits})
    print(f"forgot {hits[0][:8]}")


def keep(kind: str, text: str) -> None:
    if kind not in KINDS or not text.strip():
        sys.exit(f"keep <{'|'.join(KINDS)}> \"text\"")
    print("kept", store(kind, text)[:8])


def main() -> None:
    args = sys.argv[1:]
    if args[:1] == ["index"]:
        index()
    elif args[:1] == ["ask"] and len(args) >= 2:
        k = int(args[args.index("-k") + 1]) if "-k" in args else 4
        ask(args[1], k, "--full" in args)
    elif args[:1] == ["keep"] and len(args) >= 3:
        keep(args[1], args[2])
    elif args[:1] == ["kept"]:
        show_kept("--full" in args)
    elif args[:1] == ["forget"] and len(args) == 2:
        forget(args[1])
    elif args[:1] == ["stats"]:
        r = db("GET", f"/collections/{COLLECTION}")
        print("missing" if r.get("status") == "missing" else f"{r['result']['points_count']} passages in {COLLECTION}")
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
