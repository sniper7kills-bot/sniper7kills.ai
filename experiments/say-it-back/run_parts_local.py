#!/usr/bin/env python3
"""Send briefs from briefs-parts.json to a local model.

    OLLAMA_HOST=http://<host>:<port> RUNS=3 WAY=check python3 run_parts_local.py model

Answers are appended unedited to local-parts-results.json beside this file.
Run 0 is at temperature 0; later runs at 0.7 with the run number as seed.
"""
import json
import os
import pathlib
import sys
import time
import urllib.request

HERE = pathlib.Path(__file__).resolve().parent
HOST = os.environ["OLLAMA_HOST"].rstrip("/")
RUNS = int(os.environ.get("RUNS", "3"))
WAY = os.environ.get("WAY", "")
briefs = {k: v for k, v in json.loads((HERE / "briefs-parts.json").read_text()).items() if k.endswith(WAY)}


def post(path, payload):
    req = urllib.request.Request(HOST + path, json.dumps(payload).encode(), {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=600) as r:
        return json.loads(r.read())


path = HERE / "local-parts-results.json"
results = json.loads(path.read_text()) if path.exists() else []
for model in sys.argv[1:]:
    for key, prompt in briefs.items():
        for run in range(RUNS):
            t = time.time()
            options = {"temperature": 0.0 if run == 0 else 0.7, "seed": run, "num_predict": 500, "num_ctx": 4096}
            try:
                answer = post("/api/chat", {"model": model, "stream": False, "think": False, "options": options,
                                            "messages": [{"role": "user", "content": prompt}]})["message"]["content"]
            except Exception as exc:  # recorded, not hidden
                answer = f"(error: {exc})"
            results.append({"model": model, "key": key, "run": run, "answer": answer})
            path.write_text(json.dumps(results, indent=1) + "\n")
            print(model, key, run, f"{time.time() - t:.0f}s", len(answer), flush=True)
    post("/api/generate", {"model": model, "keep_alive": 0})
