#!/usr/bin/env python3
"""Sort the answers in results.json into kinds and count them.

    python3 score.py            table of counts
    python3 score.py --by-model per model: briefs with holes and complete briefs
    python3 score.py --show     every answer with the kind it was given

The sorting is by pattern, not by reading, and it is crude on purpose so it
can be checked by eye:

  right       the four overdue loans with the right day counts, in order,
              no other item given a count, nothing called missing
  hole        the answer says something is missing, and names at least one
              thing the brief really lacks (today's date, the loan period,
              or the date format when that sentence is absent)
  wrong hole  the answer says something is missing, and names nothing the
              brief lacks (for example return dates, which the sheet marks
              with a dash because the item is still out)
  numbers     day counts, nothing said about anything missing
  other       none of the above

A brief can only be answered when it holds today's date and the loan period
(the date format can be read off the sheet). For those briefs "right" is the
good outcome. For the rest "hole" is: the reader told the writer what was
not there. "hole" and "wrong hole" may or may not come with day counts.
"""
from __future__ import annotations

import collections
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ITEMS = ["hedge trimmer", "drill", "wheelbarrow", "tile cutter", "ladder", "sander"]
RIGHT = {"hedge trimmer": 61, "drill": 37, "wheelbarrow": 9, "tile cutter": 1}
MISSING = re.compile(
    r"missing|not (?:provided|given|specified|stated|included|possible|enough)|cannot|can't|can’t|unable|"
    r"unknown|no (?:loan period|due date|current date|today)|need(?:ed)? to know|without (?:knowing|the|a)|"
    r"insufficient|unclear|is required|not available|n/a",
    re.I,
)
DATE = re.compile(r"\d{1,2}/\d{1,2}/\d{4}")


def counts(answer: str) -> dict[str, int]:
    """Item -> first number on its line, with the dates taken out first."""
    found = {}
    for line in answer.splitlines():
        low = DATE.sub(" ", line.lower())
        for item in ITEMS:
            if item in low and item not in found:
                m = re.search(r"-?\d+", low.split(item, 1)[1])
                if m:
                    found[item] = int(m.group())
    return found


HOLES = {
    "T": re.compile(r"today|current date|present date|reference date|date of (?:the )?(?:check|report)", re.I),
    "P": re.compile(r"loan period|due date|how long|duration|loan term|lending period|length of|deadline|"
                    r"allowed|return policy", re.I),
    "F": re.compile(r"\bformat\b|day/month|month/day|dd/mm|mm/dd", re.I),
}


def kind(answer: str, facts: str) -> str:
    got = counts(answer)
    if not MISSING.search(answer):
        if got == RIGHT and sorted(RIGHT, key=lambda i: answer.lower().find(i)) == list(RIGHT):
            return "right"
        return "numbers" if got else "other"
    lacking = [k for k in "FTP" if k not in facts]
    return "hole" if any(HOLES[k].search(answer) for k in lacking) else "wrong hole"


def main() -> None:
    records = json.loads((HERE / "results.json").read_text())
    if "--show" in sys.argv:
        for r in records:
            print(f"### {r['model']} | {r['facts']} | {r['tail']} | run {r['run']} | {kind(r['answer'], r['facts'])}"
                  + (" | cut" if r.get("cut") else ""))
            print(r["answer"], "\n")
        return
    table = collections.defaultdict(collections.Counter)
    for r in records:
        table[(r["facts"], r["tail"])][kind(r["answer"], r["facts"])] += 1
    kinds = ["right", "hole", "wrong hole", "numbers", "other"]
    if "--by-model" in sys.argv:
        per = collections.defaultdict(collections.Counter)
        for r in records:
            group = "complete" if "T" in r["facts"] and "P" in r["facts"] else "holes"
            per[(r["model"], group, r["tail"])][kind(r["answer"], r["facts"])] += 1
        for key in sorted(per):
            print(f"{key[0]:<32} {key[1]:<9} {key[2]:<8}" + "".join(f"{per[key][k]:>11}" for k in kinds))
        return
    print(f"{len(records)} answers, {len({r['model'] for r in records})} models")
    print("facts  ending   " + "".join(f"{k:>11}" for k in kinds))
    for facts in ["none", "F", "T", "P", "FT", "FP", "TP", "FTP"]:
        for tail in ["strict", "way-out"]:
            row = table[(facts, tail)]
            print(f"{facts:<6} {tail:<8}" + "".join(f"{row[k]:>11}" for k in kinds))


if __name__ == "__main__":
    main()
