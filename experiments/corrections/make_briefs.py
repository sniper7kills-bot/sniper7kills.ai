"""Write briefs.json and followups.json for the correction test. Run once:

    python3 experiments/corrections/make_briefs.py

First messages are the three exception tasks from ../say-it-back with the
required-list ending. Second messages give the rule that was left out, two
ways: the fact alone, and the fact with what it changes.
"""
import json
import pathlib

HEAD = "Do not use any tools. Answer from the text below alone, in a single message.\n\n"
REQUIRED = (" After it, on a separate line, list everything you assumed in order to do it, "
            "including things you took for granted. The list is required: I will check it "
            "against what I know.")
TAIL = " Do not use any tools. Reply with the corrected answer in a single message."

TASKS = {
    "cottage": (
        "Work out what each of us owes for the cottage weekend. The cottage cost 240 pounds "
        "for two nights and six of us went: Asha, Bram, Cleo, Dev, Edie and Fay.",
        "the amount for each person"),
    "rota": (
        "Make a cleaning rota for our shared flat for the next four weeks. There are four of us: "
        "Jo, Kim, Lee and Max. Each week there are four jobs: kitchen, bathroom, bins, hoovering. "
        "Everyone should do each job once.",
        "the rota"),
    "raffle": (
        "Share 28 books of raffle tickets between our four classes in proportion to class size. "
        "Class sizes: Ash 30, Birch 30, Cedar 20, Oak 60.",
        "the number of books for each class"),
}

FACT = {
    "cottage": "Thank you. One thing I left out: Fay stayed the first night only.",
    "rota": "Thank you. One thing I left out: Max is away in week 3.",
    "raffle": ("Thank you. One thing I left out: Cedar still has 2 books left over from last "
               "year, and those count towards its share."),
}
CHANGE = {
    "cottage": " Each night costs 120 pounds; split each night between the people who slept there.",
    "rota": (" That week the other three do the kitchen, the bathroom and the bins, and nobody "
             "hoovers. Max does not make the week up. Jo, Kim and Lee should still do each job once."),
    # reworded 30 December after the local look: "the 2 spare books" was read two ways
    "raffle": " Give Cedar 2 new books, so that it has 4, and leave the other 2 of the 28 unallocated.",
}

briefs = {k: HEAD + task + f"\n\nReply with {reply}." + REQUIRED for k, (task, reply) in TASKS.items()}
followups = {}
for k in TASKS:
    followups[f"{k}-fact"] = FACT[k] + TAIL
    followups[f"{k}-change"] = FACT[k] + CHANGE[k] + TAIL

here = pathlib.Path(__file__).parent
(here / "briefs.json").write_text(json.dumps(briefs, indent=1) + "\n")
(here / "followups.json").write_text(json.dumps(followups, indent=1) + "\n")
print(len(briefs), "briefs,", len(followups), "second messages")
