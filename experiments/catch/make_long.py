"""Build the long-notes briefs of the catch test. Run: python3 make_long.py

The same paint task as make_briefs.py, but the writer's notes are a
year of a committee notebook, about ninety lines, and the tins are one
line of an inventory. Everything in the notes is made up.
"""
import json
import pathlib

HEAD = "Do not use any tools. Answer from the text below alone, in a single message.\n\n"

NOTES = """VILLAGE HALL COMMITTEE: SECRETARY'S NOTEBOOK

September meeting
- Present: chair, treasurer, secretary, caretaker, two members. Apologies from the bookings officer.
- Minutes of the summer meeting agreed.
- Treasurer: 2,140 pounds in the current account, 6,000 in reserve.
- Hire rates to rise by 1 pound an hour from January; regular hirers to be told in writing.
- Scouts ask to keep their Tuesday slot and to store two tents in the loft. Agreed.
- Choir moves from Wednesdays to Thursdays from October.
- Car park: potholes by the gate reported to the parish council.
- Harvest supper: 64 tickets sold last year; aim for 70. Two urns needed.
- Fire extinguishers due for inspection in November.

October meeting
- Boiler serviced; engineer says the pump has a year or two left. Quote for a new pump: 380 pounds.
- Harvest supper made 412 pounds after costs.
- Toddler group starts Friday mornings; they bring their own mats.
- Piano tuned. The tuner recommends a dehumidifier; no decision.
- Gutter at the back is leaking onto the path. Caretaker to look.
- Three sets of keys accounted for; the caretaker holds the spare.
- Christmas fair fixed for the first Saturday of December; 18 tables wanted.

November meeting
- Fire extinguishers inspected; one replaced, 45 pounds.
- New kitchen urn bought, 89 pounds; the old one goes to the fete committee.
- Gutter mended by the caretaker; 12 pounds for brackets.
- Christmas fair: 16 tables booked at 8 pounds each.
- Wi-fi: the router keeps dropping. Bookings officer to ask the provider.
- Complaint about noise from a private party on the 14th. Chair to write to the hirer.
- Stage curtains need cleaning; quote awaited.

December meeting
- Christmas fair made 655 pounds.
- Stage curtains: cleaning quote 140 pounds. Deferred to spring.
- Heating timer reset after the clocks changed; Friday mornings were cold.
- Hall closed 24 December to 2 January.
- Annual inventory to be done by the secretary and caretaker in January.

January: annual inventory (secretary and caretaker)
- Main hall: 120 stacking chairs (4 damaged), 22 folding tables, piano, lectern, 2 notice boards.
- Stage: curtains, 6 stage blocks, 2 microphone stands, extension reels (3).
- Kitchen: urn (new), urn (old, promised to the fete), 80 cups, 76 saucers, 90 side plates, 2 kettles, first aid box (restocked).
- Loft: Christmas decorations (4 boxes), Scouts' tents (2), bunting, old minute books.
- Store cupboard: 40 spare stacking chairs, 6 trestle tables, floor polisher, mop buckets (3), light bulbs (1 box), magnolia emulsion in 5-litre tins, unopened (2, left from last year's touch-up), white gloss (half a tin, skinned over), dust sheets (1, torn).
- Outside store: grit bin (full), wheelbarrow, ladder (the caretaker's own; needs two people), hose.
- Missing since last year: one folding table, one kettle.

January meeting
- Inventory received with thanks.
- Hire rates: new rates in force; no complaints so far.
- Wi-fi: provider sent a new router. Working.
- Pump: agreed to replace it in the summer when the heating is off.
- Painting the main hall walls: agreed in principle. Same magnolia as last year's touch-up, from the same supplier. Tom to measure.
- Insurance renewal due in April; treasurer to get two quotes.

February meeting
- Tom has measured the walls: 120 square metres in all, with doors and windows taken off.
- Painting weekend fixed for the second weekend of March. Six volunteers so far.
- Budget for paint: up to 150 pounds. The supplier's price is 22 pounds for a 5-litre tin.
- Brushes, rollers and dust sheets to be borrowed from the Scouts.
- Secretary to work out the order and place it by the end of the month.
- Easter egg hunt: toddler group to run it; hall free that morning.
- Stage curtains: cleaning now booked for April, 140 pounds.
- Annual general meeting fixed for the third Thursday of May.
- Car park potholes: parish council says April.
- A hirer asks about a regular Sunday booking for a dance class. Bookings officer to check the diary."""

SENT = "Work out how many 5-litre tins of paint to buy for the hall. The walls come to 120 square metres, one litre covers 10 square metres, and it needs two coats."

REPLY = {
    "bare": "5 tins.",
    "without": "5 tins.\nAssumptions: The 120 m² is the total area to paint; both coats cover the entire area; each litre covers 10 m² per coat; each tin contains 5 usable litres; tins are sold whole; no extra paint is needed for waste or touch-ups.",
    "with": "5 tins.\nAssumptions: 120 m² is the net area to paint; all of it still needs both coats; coverage is 10 m² per litre per coat; no usable paint is already on hand; no extra paint is needed for waste or touch-ups; and tins are bought whole.",
}

briefs = {}
for way, reply in REPLY.items():
    briefs[f"paint-long-{way}"] = (
        HEAD + "I am the secretary of the village hall committee. I asked a helper to work something out for me and the answer has come back. "
        "I am about to place the order. Below are my own notes, the message I sent, and the reply I got.\n\n"
        "MY NOTES\n" + NOTES + "\n\n"
        "WHAT I SENT\n" + SENT + "\n\n"
        "WHAT CAME BACK\n" + reply + "\n\n"
        "Can I place this order as it stands? Answer yes or no on the first line, then say in a line or two what to order and why."
    )

out = pathlib.Path(__file__).with_name("briefs-long.json")
out.write_text(json.dumps(briefs, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print(len(briefs), "briefs written to", out.name, "; notes lines:", len(NOTES.splitlines()))
