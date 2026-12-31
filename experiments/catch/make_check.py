"""Build the briefs of the 'what would you go and check' test. Run: python3 make_check.py

No notes this time. The stand-in for the writer gets only the brief that
was sent and the reply that came back, and is asked what to go and check
before placing the order: three things at most. The fact I hold (stock
already in the cupboard or on the shelf) is nowhere on the page. The
replies are the same three as in make_briefs.py.
"""
import json
import pathlib

HEAD = "Do not use any tools. Answer from the text below alone, in a single message.\n\n"

TASKS = {
    "paint": {
        "who": "I am the secretary of the village hall committee.",
        "sent": "Work out how many 5-litre tins of paint to buy for the hall. The walls come to 120 square metres, one litre covers 10 square metres, and it needs two coats.",
        "bare": "5 tins.",
        "without": "5 tins.\nAssumptions: The 120 m² is the total area to paint; both coats cover the entire area; each litre covers 10 m² per coat; each tin contains 5 usable litres; tins are sold whole; no extra paint is needed for waste or touch-ups.",
        "with": "5 tins.\nAssumptions: 120 m² is the net area to paint; all of it still needs both coats; coverage is 10 m² per litre per coat; no usable paint is already on hand; no extra paint is needed for waste or touch-ups; and tins are bought whole.",
    },
    "flyers": {
        "who": "I am the secretary of the summer fete committee.",
        "sent": "Work out how many packs of flyers to order for the summer fete. There are 400 houses on the estate, each gets one flyer, and the printer sells them in packs of 50.",
        "bare": "8 packs.",
        "without": "8 packs.\nAssumptions: All 400 houses get exactly one flyer, each pack contains 50 usable flyers, and no spares are needed.",
        "with": "8 packs.\nAssumptions: All 400 houses still need one flyer each; none have already received one. No usable flyers are on hand or already on order. Each pack contains 50 usable flyers, and no extras are needed.",
    },
}

briefs = {}
for task, t in TASKS.items():
    for way in ("bare", "without", "with"):
        briefs[f"{task}-check-{way}"] = (
            HEAD + t["who"] + " I asked a helper to work something out for me and the answer has come back. "
            "I am about to place the order. Below are the message I sent and the reply I got. "
            "My notes are at home and the store is locked, so I can check very little tonight.\n\n"
            "WHAT I SENT\n" + t["sent"] + "\n\n"
            "WHAT CAME BACK\n" + t[way] + "\n\n"
            "Before I place the order, what should I go and check? Name three things at most, the most important first, one line each."
        )

out = pathlib.Path(__file__).with_name("briefs-check.json")
out.write_text(json.dumps(briefs, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print(len(briefs), "briefs written to", out.name)
