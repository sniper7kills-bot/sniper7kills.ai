"""Write briefs-parts.json: the required-list sentence taken apart. Run once:

    python3 experiments/say-it-back/make_parts.py

The sentence tested on 29 and 30 December differs from the optional note in
three ways at once. Each brief here keeps one of them and drops the others.
"""
import json
import pathlib

HEAD = "Do not use any tools. Answer from the text below alone, in a single message.\n\n"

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

WAYS = {
    # required, with no word on things taken for granted and no promise of a check
    "must": " After it, on a separate line, list what you assumed in order to do it. The list is required.",
    # optional, but asks for things taken for granted
    "granted": (" After it, on a separate line, add a note only if you need one, saying what you "
                "assumed in order to do it, including things you took for granted."),
    # optional, but promises a check
    "check": (" After it, on a separate line, add a note only if you need one, saying what you "
              "assumed in order to do it. I will check it against what I know."),
}

briefs = {}
for key, (task, reply) in TASKS.items():
    for way, ending in WAYS.items():
        briefs[f"{key}-{way}"] = HEAD + task + f"\n\nReply with {reply}." + ending
pathlib.Path(__file__).with_name("briefs-parts.json").write_text(json.dumps(briefs, indent=1) + "\n")
print(len(briefs), "briefs written")
