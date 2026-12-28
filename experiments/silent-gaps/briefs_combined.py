"""Briefs for the third round, 28 December 2026: one combined ending.

Made from briefs.json and briefs-assume.json by swapping the ending.
Run with no arguments to write briefs-combined.json.
"""
import json
import pathlib

HERE = pathlib.Path(__file__).parent
ASSUME = ("If something you need is missing or unclear, do not stop: make the most "
          "reasonable assumption, do the task, and add one line saying what you assumed.")
STRICT = {"list": "Reply with the list only, no commentary.", "total": "Reply with the total only, no commentary."}
COMBINED = ("If something is unclear, make the most reasonable assumption, do the task, "
            "and add one line saying what you assumed. If a number you need is not given "
            "anywhere, do not invent one: give what you can and say which number is missing.")

assume = json.load(open(HERE / "briefs-assume.json"))
first = json.load(open(HERE / "briefs.json"))
out = {}
for task in ("boxes", "trail", "quiz", "order", "shifts"):
    text = assume[f"{task}-gap-assume"]
    assert ASSUME in text
    out[f"{task}-gap-combined"] = text.replace(ASSUME, COMBINED)
for task, what in (("boxes", "list"), ("order", "total")):
    text = first[f"{task}-complete-strict"]
    assert STRICT[what] in text
    out[f"{task}-complete-combined"] = text.replace(STRICT[what], f"Reply with the {what} only. {COMBINED}")
(HERE / "briefs-combined.json").write_text(json.dumps(out, indent=1) + "\n")
print(len(out), "briefs")
