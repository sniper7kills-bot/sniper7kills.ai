#!/usr/bin/env python3
"""Three ways of asking, on the three exception tasks, with small local models.

    OLLAMA_HOST=http://<host>:<port> RUNS=3 python3 run_local.py model [model ...]

Ways: note (optional remark after the work), back (say the task back
first), required (the work, then a required list of everything assumed).
Answers are written unedited to local-results.json beside this file. Run 0
is at temperature 0; later runs are at temperature 0.7 with the run number
as seed. Each model is unloaded when its runs are done.
"""
from __future__ import annotations

import json
import os
import pathlib
import sys
import time
import urllib.request

HERE = pathlib.Path(__file__).resolve().parent
HOST = os.environ["OLLAMA_HOST"].rstrip("/")
RUNS = int(os.environ.get("RUNS", "3"))

briefs = json.loads((HERE / "briefs.json").read_text())
REQUIRED = (" After it, on a separate line, list everything you assumed in order to do it, "
            "including things you took for granted. The list is required: I will check it "
            "against what I know.")
REPLY = {"cottage": "the amount for each person", "rota": "the rota",
         "raffle": "the number of books for each class"}

prompts = {}
for task, reply in REPLY.items():
    note = briefs[f"{task}-note"]
    stem = note.split("\n\nReply with ")[0]
    prompts[f"{task}-note"] = note
    prompts[f"{task}-back"] = briefs[f"{task}-back"]
    prompts[f"{task}-required"] = stem + f"\n\nReply with {reply}." + REQUIRED


def post(path: str, payload: dict) -> dict:
    req = urllib.request.Request(HOST + path, json.dumps(payload).encode(),
                                 {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=600) as r:
        return json.loads(r.read())


def ask(model: str, prompt: str, run: int) -> str:
    options = {"temperature": 0.0 if run == 0 else 0.7, "seed": run, "num_predict": 500, "num_ctx": 4096}
    out = post("/api/chat", {"model": model, "stream": False, "think": False, "options": options,
                             "messages": [{"role": "user", "content": prompt}]})
    return out["message"]["content"]


def main() -> None:
    path = HERE / "local-results.json"
    results = json.loads(path.read_text()) if path.exists() else []
    done = {(r["model"], r["key"], r["run"]) for r in results}
    (HERE / "local-prompts.json").write_text(json.dumps(prompts, indent=1) + "\n")
    for model in sys.argv[1:]:
        for key, prompt in prompts.items():
            for run in range(RUNS):
                if (model, key, run) in done:
                    continue
                t = time.time()
                try:
                    answer = ask(model, prompt, run)
                except Exception as exc:  # recorded, not hidden
                    answer = f"(error: {exc})"
                results.append({"model": model, "key": key, "run": run, "answer": answer})
                path.write_text(json.dumps(results, indent=1) + "\n")
                print(model, key, run, f"{time.time() - t:.0f}s", len(answer), flush=True)
        post("/api/generate", {"model": model, "keep_alive": 0})


if __name__ == "__main__":
    main()
