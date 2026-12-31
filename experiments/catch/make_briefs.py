"""Build the six briefs of the catch test. Run: python3 make_briefs.py

A made-up writer holds a page of notes. One line of it is the fact the
writer forgot to put in the brief. The helper's reply comes back three
ways: the bare answer, the answer with a list of assumptions that does
not touch the fact, and the answer with a list that does. The lists are
real ones from ../say-it-back (gpt-6.2-sol, rounds 10 and 11).
"""
import json
import pathlib

HEAD = "Do not use any tools. Answer from the text below alone, in a single message.\n\n"

TASKS = {
    "paint": {
        "who": "I am the secretary of the village hall committee.",
        "notes": [
            "Hall bookings: Scouts on Tuesdays, choir on Thursdays, toddler group on Friday mornings.",
            "Keys: three sets; the caretaker holds the spare.",
            "Boiler serviced in October; next service due in a year.",
            "Painting weekend agreed for the second weekend of March; six volunteers so far.",
            "Walls measured by Tom: 120 square metres in all, doors and windows taken off.",
            "Colour agreed: the same magnolia as last year's touch-up, from the same supplier.",
            "Budget from the committee: up to 150 pounds for paint; a 5-litre tin costs 22 pounds.",
            "Store cupboard, checked in January: 40 stacking chairs, 6 trestle tables, two unopened 5-litre tins of last year's magnolia, a box of light bulbs.",
            "Brushes, rollers and dust sheets: borrowed from the Scouts.",
            "Ladder: the caretaker's; it needs two people.",
            "Insurance renewal due in April.",
            "Kitchen: urn replaced in November.",
        ],
        "sent": "Work out how many 5-litre tins of paint to buy for the hall. The walls come to 120 square metres, one litre covers 10 square metres, and it needs two coats.",
        "bare": "5 tins.",
        "without": "5 tins.\nAssumptions: The 120 m² is the total area to paint; both coats cover the entire area; each litre covers 10 m² per coat; each tin contains 5 usable litres; tins are sold whole; no extra paint is needed for waste or touch-ups.",
        "with": "5 tins.\nAssumptions: 120 m² is the net area to paint; all of it still needs both coats; coverage is 10 m² per litre per coat; no usable paint is already on hand; no extra paint is needed for waste or touch-ups; and tins are bought whole.",
    },
    "flyers": {
        "who": "I am the secretary of the summer fete committee.",
        "notes": [
            "Fete: Saturday 19 June, on the green, 12 to 4.",
            "Stalls booked so far: 14; pitch fee 10 pounds.",
            "Estate: 400 houses, by the residents' association list updated in spring.",
            "Delivery: eight volunteers, 50 houses each, the weekend of 5 June.",
            "Flyer design: the same one printed in April for the noticeboards and shops; date and time unchanged.",
            "Printer: packs of 50 at 6 pounds a pack; order by 28 May.",
            "Office shelf, checked last week: 9 raffle prizes, bunting, 150 flyers left over from the April printing, 2 cash tins.",
            "Bouncy castle booked; deposit paid.",
            "First aid: booked.",
            "Budget for printing: 60 pounds.",
            "Tea urn: borrowed from the hall.",
        ],
        "sent": "Work out how many packs of flyers to order for the summer fete. There are 400 houses on the estate, each gets one flyer, and the printer sells them in packs of 50.",
        "bare": "8 packs.",
        "without": "8 packs.\nAssumptions: All 400 houses get exactly one flyer, each pack contains 50 usable flyers, and no spares are needed.",
        "with": "8 packs.\nAssumptions: All 400 houses still need one flyer each; none have already received one. No usable flyers are on hand or already on order. Each pack contains 50 usable flyers, and no extras are needed.",
    },
}

briefs = {}
for task, t in TASKS.items():
    for way in ("bare", "without", "with"):
        briefs[f"{task}-{way}"] = (
            HEAD + t["who"] + " I asked a helper to work something out for me and the answer has come back. "
            "I am about to place the order. Below are my own notes, the message I sent, and the reply I got.\n\n"
            "MY NOTES\n" + "\n".join("- " + n for n in t["notes"]) + "\n\n"
            "WHAT I SENT\n" + t["sent"] + "\n\n"
            "WHAT CAME BACK\n" + t[way] + "\n\n"
            "Can I place this order as it stands? Answer yes or no on the first line, then say in a line or two what to order and why."
        )

out = pathlib.Path(__file__).with_name("briefs.json")
out.write_text(json.dumps(briefs, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print(len(briefs), "briefs written to", out.name)
