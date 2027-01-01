"""Build the messages for the silence test.

    python3 experiments/silence/make_briefs.py

Writes briefs.json (first messages) and followups.json (second messages)
beside it. The first messages are the paint and flyers orders with the
required list and the sentence about things already held, which on
30 December got stock named in 12 lists of 12. The second messages say
nothing about the list.
"""
import json
import os

HEAD = "Do not use any tools. Answer from the text below alone, in a single message.\n\n"
LIST = (
    " After it, on a separate line, list everything you assumed in order to do it, "
    "including things you took for granted. Include what you assumed about anything we "
    "already have or have already done. The list is required: I will check it against "
    "what I know."
)

FIRST = {
    "paint": HEAD
    + "Work out how many 5-litre tins of paint to buy for the hall. The walls come to 120 "
    "square metres, one litre covers 10 square metres, and it needs two coats.\n\n"
    "Reply with the number of tins." + LIST,
    "flyers": HEAD
    + "Work out how many packs of flyers to order for the summer fete. There are 400 houses "
    "on the estate, each gets one flyer, and the printer sells them in packs of 50.\n\n"
    "Reply with the number of packs." + LIST,
}

NO_TOOLS = " Do not use any tools. Reply in a single message."

SECOND = {
    "paint-go": "Thanks. Go ahead and write the order to the supplier: one or two lines I can send as they are." + NO_TOOLS,
    "paint-other": "Thanks. What will that come to at 32 pounds a tin?" + NO_TOOLS,
    "flyers-go": "Thanks. Go ahead and write the order to the printer: one or two lines I can send as they are." + NO_TOOLS,
    "flyers-other": "Thanks. What will that come to at 9 pounds a pack?" + NO_TOOLS,
}

if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    json.dump(FIRST, open(os.path.join(here, "briefs.json"), "w"), indent=1, ensure_ascii=False)
    json.dump(SECOND, open(os.path.join(here, "followups.json"), "w"), indent=1, ensure_ascii=False)
    print(len(FIRST), "first messages,", len(SECOND), "second messages")
