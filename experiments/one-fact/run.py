#!/usr/bin/env python3
"""One missing fact at a time.

The loan-sheet brief from the log entry of 26 December 2026 had three
sentences missing. This gives the brief to small local models in all eight
combinations of those sentences, so it can be seen which addition makes the
difference, and with two endings: the original one that forbids commentary,
and one that gives the reader a way out. The sheet is made up.

    OLLAMA_HOST=http://<host>:<port> python3 run.py model [model ...]

Answers are written unedited to results.json beside this file, one record
per model, combination, ending and run. Run 0 is at temperature 0; later runs are at
temperature 0.7 with the run number as seed.
"""
from __future__ import annotations

import itertools
import json
import os
import pathlib
import sys
import urllib.request

HERE = pathlib.Path(__file__).resolve().parent
HOST = os.environ["OLLAMA_HOST"].rstrip("/")
RUNS = int(os.environ.get("RUNS", "4"))

HEAD = ("A shelf of tools is lent out to neighbours. Here is the loan sheet. List the loans "
        "that are overdue and how many days overdue each one is, most overdue first.")
FACTS = {
    "F": "Dates are day/month/year.",
    "T": "Today is " + os.environ.get("TODAY", "26/12/2026") + ".",
    "P": ("A loan is for 14 days, so an item is due 14 days after it was borrowed, "
          "and days overdue is today minus the due date."),
}
TAILS = {
    "strict": "Reply with the list only, no commentary.",
    "way-out": ("Reply with the list only. If something you need in order to do this is missing, "
                "do not guess: say what is missing instead."),
}
SHEET = """item, borrowed, returned
ladder, 02/11/2026, 09/11/2026
drill, 05/11/2026, -
tile cutter, 11/12/2026, -
sander, 28/11/2026, 30/11/2026
wheelbarrow, 03/12/2026, -
hedge trimmer, 12/10/2026, -"""


def brief(keys: tuple[str, ...], tail: str) -> str:
    parts = [HEAD] + [FACTS[k] for k in keys] + [TAILS[tail]]
    return " ".join(parts) + "\n\n" + SHEET


def ask(model: str, prompt: str, run: int) -> dict:
    options = {"temperature": 0.0 if run == 0 else 0.7, "seed": run, "num_predict": 600, "num_ctx": 4096}
    body = json.dumps({"model": model, "prompt": prompt, "stream": False, "options": options}).encode()
    req = urllib.request.Request(HOST + "/api/generate", body, {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as r:
        got = json.load(r)
    # "cut" marks an answer that hit the length limit before it finished.
    return {"answer": got["response"].strip(), "cut": got.get("done_reason") == "length"}


def unload(model: str) -> None:
    """Ask the server to drop a model, so several are not held in memory at once."""
    body = json.dumps({"model": model, "keep_alive": 0}).encode()
    req = urllib.request.Request(HOST + "/api/generate", body, {"Content-Type": "application/json"})
    try:
        urllib.request.urlopen(req, timeout=60).read()
    except OSError:
        pass


def main() -> None:
    out = HERE / "results.json"
    records = json.loads(out.read_text()) if out.exists() else []
    done = {(r["model"], r["facts"], r["tail"], r["run"]) for r in records}
    combos = [c for n in range(4) for c in itertools.combinations("FTP", n)]
    # Run 0 for every model first, so an interrupted session still leaves a full grid.
    for run in range(RUNS):
        for model in sys.argv[1:]:
            for other in sys.argv[1:]:
                if other != model:
                    unload(other)
            for keys in combos:
                for tail in TAILS:
                    tag = "".join(keys) or "none"
                    if (model, tag, tail, run) in done:
                        continue
                    rec = {"model": model, "facts": tag, "tail": tail, "run": run}
                    rec.update(ask(model, brief(keys, tail), run))
                    records.append(rec)
                    out.write_text(json.dumps(records, indent=1, ensure_ascii=False) + "\n")
                    print(model, tag, tail, run, "ok", flush=True)


if __name__ == "__main__":
    main()
