"""Briefs for the test of "say which guesses are not allowed", 28 December 2026.

The guide's ending, plus one sentence that forbids a named guess. Run to write briefs-forbid.json.
"""
import json
import pathlib

HERE = pathlib.Path(__file__).parent
note = json.load(open(HERE / "briefs-note.json"))
out = {}
for key, before, add in (
    ("trail", "Reply with the list.",
     "The totals go into a grant report, so they must be right. Do not assume what the time notation means; if it is not stated, ask me. "),
    ("rota", "Reply with the rota.",
     "The rota goes straight to the volunteers. Do not assume how many people must be in the shop at once; if it is not stated, ask me. "),
    ("receipts", "\n\ntrain ticket",
     " Do not assume which group a receipt belongs to when it could go in two; list those separately and ask me."),
):
    text = note[f"{key}-gap-note" if key == "trail" else f"{key}-note"]
    assert text.count(before) == 1, key
    out[f"{key}-forbid"] = text.replace(before, add + before)
    if key != "receipts":  # follow-up the same day: ask for the work under each reading
        out[f"{key}-each-reading"] = text.replace(before, add.replace(
            "; if it is not stated, ask me. ",
            ". If it is not stated, give the answer under each likely reading and ask me which is right. ") + before)
(HERE / "briefs-forbid.json").write_text(json.dumps(out, indent=1) + "\n")
print(len(out), "briefs")
