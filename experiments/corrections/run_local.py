#!/usr/bin/env python3
"""The correction test with a local model: first message, its answer, then a
second message in the same conversation.

    OLLAMA_HOST=http://<host>:<port> RUNS=3 python3 run_local.py model [model ...]

Conversations are written unedited to local-results.json beside this file.
Run 0 is at temperature 0; later runs are at temperature 0.7 with the run
number as seed. Each model is unloaded when its runs are done.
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
followups = json.loads((HERE / "followups.json").read_text())


def post(path: str, payload: dict) -> dict:
    req = urllib.request.Request(HOST + path, json.dumps(payload).encode(),
                                 {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=600) as r:
        return json.loads(r.read())


def chat(model: str, messages: list, run: int) -> str:
    options = {"temperature": 0.0 if run == 0 else 0.7, "seed": run, "num_predict": 700, "num_ctx": 4096}
    out = post("/api/chat", {"model": model, "stream": False, "think": False, "options": options,
                             "messages": messages})
    return out["message"]["content"]


def main() -> None:
    path = HERE / "local-results.json"
    results = json.loads(path.read_text()) if path.exists() else []
    done = {(r["model"], r["key"], r["run"]) for r in results}
    for model in sys.argv[1:]:
        for key, second in followups.items():
            task = key.split("-")[0]
            for run in range(RUNS):
                if (model, key, run) in done:
                    continue
                t = time.time()
                messages = [{"role": "user", "content": briefs[task]}]
                try:
                    first = chat(model, messages, run)
                    messages += [{"role": "assistant", "content": first}, {"role": "user", "content": second}]
                    answer = chat(model, messages, run)
                except Exception as exc:  # recorded, not hidden
                    first, answer = locals().get("first", ""), f"(error: {exc})"
                results.append({"model": model, "key": key, "run": run, "first": first, "second": answer})
                path.write_text(json.dumps(results, indent=1) + "\n")
                print(model, key, run, f"{time.time() - t:.0f}s", len(first), len(answer), flush=True)
        post("/api/generate", {"model": model, "keep_alive": 0})


if __name__ == "__main__":
    main()
