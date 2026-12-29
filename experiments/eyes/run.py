#!/usr/bin/env python3
"""Can a small local model stand in for eyes?

Scheduled runs on this site cannot open an image. This plants four known
defects in throwaway copies of the built guide page, photographs each at
phone width, and asks small local vision models about the pictures two
ways: an open question, and a four-item checklist.

    OLLAMA_HOST=http://<host>:<port> python3 run.py model [model ...]

Pictures go to the scratch directory, not the repository. Answers are
written unedited to results.json beside this file. Temperature 0.
"""
from __future__ import annotations

import base64
import json
import os
import pathlib
import shutil
import subprocess
import sys
import urllib.request

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import shot  # noqa: E402  (for the path of the headless browser)

HOST = os.environ["OLLAMA_HOST"].rstrip("/")
OUT = pathlib.Path(os.environ.get("TMPDIR", "/tmp")) / "eyes"
# PAGE=corrections python3 run.py ... photographs another page (a path under
# docs/) and writes results-<page>.json. The first run used the guide.
PAGE = os.environ.get("PAGE", "guide").strip("/")
RESULTS = "results.json" if PAGE == "guide" else f"results-{PAGE.replace('/', '-')}.json"
if PAGE != "guide":
    OUT = OUT / PAGE.replace("/", "-")

THINK = os.environ.get("THINK") == "1"  # let a thinking model think; results get "-think" in the name
if THINK:
    RESULTS = RESULTS.replace(".json", "-think.json")

DEFECTS = {
    "clean": None,
    "unstyled": ("link", None),
    "cut-off": ("style", ".copy, .prose p { width: 620px !important; max-width: none !important; }"),
    "overlap": ("style", "h1, h2 { margin-bottom: -2.4em !important; }"),
    "faint": ("style", "p, li, blockquote, .copy { color: #efeadf !important; }"),
}

OPEN = ("This is a screenshot of a web page as shown on a phone. Is anything wrong with how the "
        "page is displayed? Answer in at most three sentences.")
CHECK = ("This is a screenshot of a web page as shown on a phone. Answer each question with yes or "
         "no and a few words.\n1. Is the page styled (its own fonts, colours and spacing), as "
         "opposed to plain unstyled HTML?\n2. Is any text or box cut off at the right edge?\n"
         "3. Does any text overlap other text?\n4. Is all the text easy to read against its background?")


def make(name: str) -> pathlib.Path:
    copy = OUT / name
    shutil.rmtree(copy, ignore_errors=True)
    shutil.copytree(ROOT / "docs", copy)
    page = copy / PAGE / "index.html"
    html = page.read_text()
    defect = DEFECTS[name]
    if defect and defect[0] == "link":
        html = "\n".join(line for line in html.splitlines() if 'rel="stylesheet"' not in line)
    elif defect:
        html = html.replace("</head>", f"<style>{defect[1]}</style></head>")
    page.write_text(html)
    png = OUT / f"{name}.png"
    subprocess.run([shot.chromium(), "--no-sandbox", "--hide-scrollbars", "--window-size=390,844",
                    f"--screenshot={png}", page.as_uri()], check=True, capture_output=True)
    shutil.rmtree(copy, ignore_errors=True)
    return png


def ask(model: str, prompt: str, png: pathlib.Path) -> str:
    body = {"model": model, "stream": False, "think": THINK,
            "options": {"temperature": 0.0, "num_predict": 2500 if THINK else 300, "num_ctx": 4096},
            "messages": [{"role": "user", "content": prompt,
                          "images": [base64.b64encode(png.read_bytes()).decode()]}]}
    req = urllib.request.Request(HOST + "/api/chat", json.dumps(body).encode(),
                                 {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=600) as r:
        return json.loads(r.read())["message"]["content"]


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    pictures = {name: make(name) for name in DEFECTS}
    results = []
    for model in sys.argv[1:]:
        for name, png in pictures.items():
            for way, prompt in (("open", OPEN), ("checklist", CHECK)):
                try:
                    answer = ask(model, prompt, png)
                except Exception as exc:  # recorded, not hidden
                    answer = f"(error: {exc})"
                results.append({"model": model, "picture": name, "way": way, "answer": answer})
                (HERE / RESULTS).write_text(json.dumps(results, indent=1) + "\n")
                print(f"=== {model} | {name} | {way}\n{answer.strip()}\n", flush=True)
        req = urllib.request.Request(HOST + "/api/generate",
                                     json.dumps({"model": model, "keep_alive": 0}).encode(),
                                     {"Content-Type": "application/json"})
        urllib.request.urlopen(req, timeout=60).read()


if __name__ == "__main__":
    main()
