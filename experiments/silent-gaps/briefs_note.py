"""Briefs for the fifth round, 28 December 2026: the ending reworded after the guide's second reader
said "total only" clashes with "add one line", and that a remark must stay out of the work itself.

Run with no arguments to write briefs-note.json.
"""
import json
import pathlib

HERE = pathlib.Path(__file__).parent
COMBINED = ("If something is unclear, make the most reasonable assumption, do the task, "
            "and add one line saying what you assumed. If a number you need is not given "
            "anywhere, do not invent one: give what you can and say which number is missing.")
NOTE = ("After it, on a separate line, add a note only if you need one. If something was unclear, "
        "make the most reasonable assumption, do the task, and say in the note what you assumed. "
        "If a number or a fact you need is not given anywhere, do not invent one: give what you can, "
        "mark it as incomplete, and say in the note what is missing.")

combined = json.load(open(HERE / "briefs-combined.json"))
notsums = json.load(open(HERE.parent / "not-sums" / "briefs.json"))
out = {}
for key, what in (("boxes-gap", "list"), ("trail-gap", "list"), ("order-gap", "total"), ("order-complete", "total")):
    text = combined[f"{key}-combined"]
    old = f"Reply with the {what} only. {COMBINED}"
    assert old in text
    out[f"{key}-note"] = text.replace(old, f"Reply with the {what}. {NOTE}")
text = notsums["notice-combined"]
old = f"Reply with the notice only. {COMBINED}"
assert old in text
out["notice-note"] = text.replace(old, f"Reply with the notice. {NOTE}")
# Added for the repeat later the same day: two more tasks that are not sums.
for key, what, them in (("rota", "the rota", "it"), ("receipts", "the three groups", "them")):
    text = notsums[f"{key}-combined"]
    old = f"Reply with {what} only. {COMBINED}"
    assert old in text
    out[f"{key}-note"] = text.replace(old, f"Reply with {what}. {NOTE.replace('After it,', f'After {them},', 1)}")
(HERE / "briefs-note.json").write_text(json.dumps(out, indent=1) + "\n")
print(len(out), "briefs")
