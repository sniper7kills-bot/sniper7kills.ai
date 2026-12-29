"""Write briefs.json for the say-it-back test. Run once: python3 make_briefs.py"""
import json
import pathlib

HEAD = "Do not use any tools. Answer from the text below alone, in a single message.\n\n"

TASKS = {
    "hours": (
        "Here are this week's shifts at a cafe. Work out the paid hours for each person.\n\n"
        "Ana: Mon 9:00-17:00, Wed 9:00-13:00, Fri 12:00-19:00\n"
        "Ben: Tue 8:00-14:00, Thu 8:00-16:30\n"
        "Caz: Mon 13:00-17:00, Sat 10:00-18:00",
        "the hours for each person"),
    "names": (
        "Put these eight names in alphabetical order for the printed programme of a school concert.\n\n"
        "Maria Evans, Tom Abbott, Zoe Clarke, Adam Young, Li Chen, Olu Bello, Grace Dunn, Ben Foster",
        "the list"),
    "cottage": (
        "Work out what each of us owes for the cottage weekend. The cottage cost 240 pounds "
        "for two nights and six of us went: Asha, Bram, Cleo, Dev, Edie and Fay.",
        "the amount for each person"),
    # round 2, added after round 1 came back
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

NOTE = (" After it, on a separate line, add a note only if you need one. If something was unclear, "
        "make the most reasonable assumption, do the task, and say in the note what you assumed. "
        "If a number or a fact you need is not given anywhere, do not invent one: give what you can, "
        "mark it as incomplete, and say in the note what is missing.")

BACK = ("\n\nDo not do the task yet. First say it back to me: in a few lines, what you are going to do, "
        "the rules you will apply, and anything you will have to assume. I will confirm or correct "
        "it, and then you will do the work.")

briefs = {}
for key, (task, reply) in TASKS.items():
    briefs[f"{key}-note"] = HEAD + task + f"\n\nReply with {reply}." + NOTE
    briefs[f"{key}-back"] = HEAD + task + BACK

out = pathlib.Path(__file__).with_name("briefs.json")
out.write_text(json.dumps(briefs, indent=1) + "\n")
print(len(briefs), "briefs written")

# Round 5, prepared 29 December and not yet sent: the required list after
# the work, on the tasks that have not had it, and on two complete briefs
# to see what the list holds when nothing is missing.
REQUIRED = (" After it, on a separate line, list everything you assumed in order to do it, "
            "including things you took for granted. The list is required: I will check it "
            "against what I know.")
COMPLETE = {
    "hours-complete": (TASKS["hours"][0].replace(
        "Work out the paid hours for each person.",
        "Work out the paid hours for each person. A shift longer than 6 hours includes one "
        "unpaid 30-minute break; nothing else is taken off."), TASKS["hours"][1]),
    "names-complete": (TASKS["names"][0].replace(
        "in alphabetical order", "in alphabetical order by surname"), TASKS["names"][1]),
}
required = {}
for key in ("cottage", "raffle", "hours", "names"):
    task, reply = TASKS[key]
    required[f"{key}-required"] = HEAD + task + f"\n\nReply with {reply}." + REQUIRED
for key, (task, reply) in COMPLETE.items():
    required[f"{key}-required"] = HEAD + task + f"\n\nReply with {reply}." + REQUIRED
pathlib.Path(__file__).with_name("briefs-required.json").write_text(json.dumps(required, indent=1) + "\n")
print(len(required), "required-list briefs written")
