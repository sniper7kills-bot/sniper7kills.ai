"""Build the briefs for the doubt test.

    python3 experiments/doubt/make_briefs.py

Writes briefs.json beside it: the paint and the flyers orders, each with
and without one line in which the writer says what they are not sure of.
Nothing else differs. Both end by asking for the number only, so that a
mention of stock in the reply can come from the doubt line and not from a
request for assumptions.
"""
import json
import os

HEAD = "Do not use any tools. Answer from the text below alone, in a single message.\n\n"

TASKS = {
    "paint": (
        "Work out how many 5-litre tins of paint to buy for the hall. The walls come to "
        "120 square metres, one litre covers 10 square metres, and it needs two coats.",
        "I am not sure whether any paint is left from last year; I have not looked.",
        "Reply with the number of tins.",
    ),
    "flyers": (
        "Work out how many packs of flyers to order for the summer fete. There are 400 "
        "houses on the estate, each gets one flyer, and the printer sells them in packs of 50.",
        "I am not sure whether any flyers are left from the first printing; I have not looked.",
        "Reply with the number of packs.",
    ),
}

if __name__ == "__main__":
    out = {}
    for task, (work, doubt, ask) in TASKS.items():
        out[f"{task}-plain"] = HEAD + work + "\n\n" + ask
        out[f"{task}-doubt"] = HEAD + work + " " + doubt + "\n\n" + ask
    here = os.path.dirname(os.path.abspath(__file__))
    json.dump(out, open(os.path.join(here, "briefs.json"), "w"), indent=1, ensure_ascii=False)
    for key, text in out.items():
        print(key, len(text))
