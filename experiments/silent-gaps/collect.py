"""Collect subagent answers from delegation transcripts into a markdown section.

    python3 collect.py <briefs.json> <transcript-dir> <batch> [<batch> ...]

Prints one table per brief: reader, the answer as given (line breaks shown
as " / "), and the number of tool calls found in the reader's transcript.
"""
import json
import pathlib
import re
import sys

briefs = json.load(open(sys.argv[1]))
live = pathlib.Path(sys.argv[2])
norm = lambda s: re.sub(r"\s+", " ", s).strip()
rows = []
for batch in sys.argv[3:]:
    man = json.load(open(live / batch / "manifest.json"))
    for task in man["tasks"]:
        goal = norm(task["goal"]).rstrip("…")
        keys = [k for k, b in briefs.items() if norm(b).startswith(goal[:len(goal) - 3])]
        log = (live / batch / f"task-{task['index']}.log").read_text()
        m = re.search(r"final\s+\| status=\w+ .*?summary: (.*?)(?=\n\d\d:\d\d:\d\d |\Z)", log, flags=re.S)
        rows.append({"model": task.get("model") or man.get("model"),
                     "key": keys[0] if len(keys) == 1 else "unmatched",
                     "answer": m.group(1).strip() if m else "(no answer)",
                     "tools": len(re.findall(r"\n\d\d:\d\d:\d\d tool\s+\|", log))})
order = list(briefs) + ["unmatched"]
current = None
for r in sorted(rows, key=lambda r: (order.index(r["key"]), r["model"])):
    if r["key"] != current:
        current = r["key"]
        print(f"\n## {current}\n\n| reader | answer | tool calls |\n|---|---|---|")
    answer = re.sub(r"\s*\n\s*", " / ", r["answer"]).replace("|", "\\|")
    print(f"| {r['model']} | {answer} | {r['tools']} |")
print(f"\n{len(rows)} answers.")
