"""Build the minimal pair: the list with the stock line, and the same list
with only that line taken out.

    python3 experiments/catch/make_line.py

Reads briefs-check.json beside it and writes briefs-line.json. The "in"
briefs are the two "with" briefs unchanged; the "out" briefs differ from
them by one sentence.
"""
import json
import os

here = os.path.dirname(os.path.abspath(__file__))
src = json.load(open(os.path.join(here, "briefs-check.json")))

CUTS = {
    "paint": "no usable paint is already on hand; ",
    "flyers": "No usable flyers are on hand or already on order. ",
}

out = {}
for task, cut in CUTS.items():
    full = src[f"{task}-check-with"]
    assert full.count(cut) == 1, task
    out[f"{task}-line-in"] = full
    out[f"{task}-line-out"] = full.replace(cut, "")

json.dump(out, open(os.path.join(here, "briefs-line.json"), "w"), indent=1, ensure_ascii=False)
for key, text in out.items():
    print(key, len(text))
