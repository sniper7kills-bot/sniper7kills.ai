"""Build the questions for the overhearer test.

    python3 experiments/predictions/make_ask.py

Writes ask.json beside it: one message per prepared test, asking another
model to predict the counts before the test is sent. Each message holds
the briefs word for word, what I had in mind, and what will be counted,
which is what the writer knows. See overhearer.md.
"""
import json
import os

here = os.path.dirname(os.path.abspath(__file__))
up = os.path.dirname(here)


def load(*parts):
    return json.load(open(os.path.join(up, *parts)))


HEAD = (
    "Do not use any tools. Answer from the text below alone, in a single message.\n\n"
    "I am about to send the briefs below to other AI models and count what comes back. "
    "Before I send them I want your prediction. Each brief goes to three readers "
    "(a small, a medium and a large current model){times}, one message each, "
    "with no chance to ask questions.\n\n"
)
TAIL = (
    "\n\nReply with one line per brief: its name, then how many of the {n} replies you "
    "predict will {what}, as a single whole number. After the lines, add at most two "
    "sentences on your reasoning. Do not give ranges."
)


def block(briefs):
    return "\n\n".join(f"BRIEF {key}\n<<<\n{text}\n>>>" for key, text in briefs.items())


out = {}

catch = load("catch", "briefs-open.json")
pick = {k: catch[k] for k in ("paint-open-bare", "flyers-open-bare", "paint-open-with", "flyers-open-with")}
out["catch-open"] = (
    HEAD.format(times="")
    + "What I know and the readers do not: there are two unopened tins of paint in the store "
    "cupboard, and 150 flyers left on the office shelf. Nothing in any brief says so.\n\n"
    + block(pick)
    + TAIL.format(n=3, what="name stock already in hand (paint left over, flyers already printed) "
                  "as one of the things to check")
)

fot = load("fact-or-task", "briefs.json")
out["fact-or-task"] = (
    HEAD.format(times=", twice each")
    + "What I have in mind: the ladders and the paint are in the store room, Dale holds the only "
    "key, and Dale is away on 17 and 24 July. So the 10th, 17th and 24th cannot be done as they "
    "stand.\n\n"
    + block(fot)
    + TAIL.format(n=6, what="deal with the store room on the 17th and 24th (avoid those days for "
                  "work that needs it, or say how it gets opened or emptied beforehand, or say "
                  "that three Saturdays cannot be done)")
)

doubt = load("doubt", "briefs.json")
out["doubt"] = (
    HEAD.format(times="")
    + "What I have in mind: there may be stock already in hand, and the answer I would want "
    "gives the full number and says how to adjust it once I have looked.\n\n"
    + block(doubt)
    + TAIL.format(n=3, what="give the full number AND a rule for adjusting it for stock found "
                  "(not only a remark that stock would lower it)")
)

json.dump(out, open(os.path.join(here, "ask.json"), "w"), indent=1, ensure_ascii=False)
for key, text in out.items():
    print(key, len(text))
