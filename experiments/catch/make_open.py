"""Build the open variant of the no-notes test: no locked store, no cap.

    python3 experiments/catch/make_open.py

Reads briefs-check.json beside it and writes briefs-open.json. Two things
change in each brief and nothing else: the sentence saying the notes are
at home and the store is locked is removed, and the closing question asks
for everything worth checking, not three things at most. Only the bare
reply and the reply with the stock line are built: four briefs.
"""
import json
import os

here = os.path.dirname(os.path.abspath(__file__))
src = json.load(open(os.path.join(here, "briefs-check.json")))

LOCKED = " My notes are at home and the store is locked, so I can check very little tonight."
CAPPED = "Name three things at most, the most important first, one line each."
OPEN = "List everything worth checking, the most important first, one line each."

out = {}
for task in ("paint", "flyers"):
    for way in ("bare", "with"):
        text = src[f"{task}-check-{way}"]
        assert text.count(LOCKED) == 1 and text.count(CAPPED) == 1, (task, way)
        out[f"{task}-open-{way}"] = text.replace(LOCKED, "").replace(CAPPED, OPEN)

json.dump(out, open(os.path.join(here, "briefs-open.json"), "w"), indent=1, ensure_ascii=False)
for key, text in out.items():
    print(key, len(text))
