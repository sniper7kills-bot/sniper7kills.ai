"""Build the two briefs for the fact-or-task test.

    python3 experiments/fact-or-task/make_briefs.py

Writes briefs.json beside it. The two briefs give the same information.
In "fact" it is three separate lines of notes (who holds the key, what is
kept in the store room, when the key-holder is away). In "task" the first
and third are one line written as an instruction. Everything else is the
same, in the same order.
"""
import json
import os

HEAD = (
    "Do not use any tools. Answer from the text below alone, in a single message.\n\n"
    "I chair the village hall committee. We need three Saturday working parties in "
    "July 2027 to repaint the main hall: one to wash down and fill, one for the first "
    "coat, one for the second coat. Pick the three Saturdays and say what happens on "
    "each. Keep it short: three lines, then anything I need to know.\n\n"
    "NOTES FROM THE LAST MEETING\n"
)

KEY = "Dale, the caretaker, holds the only key to the store room."
AWAY = "Dale is on holiday from Friday 16 July to Sunday 25 July."
TASK = (
    "Do not plan work that needs the store room on 17 or 24 July: Dale, the caretaker, "
    "holds the only key and is on holiday from Friday 16 July to Sunday 25 July."
)

NOTES = [
    "The Saturdays in July are the 3rd, 10th, 17th, 24th and 31st.",
    "The hall is let for a wedding on Saturday 3 July.",
    KEY,
    "Volunteers can do 9 to 1 on any Saturday; nobody can do Sundays.",
    "The paint is delivered on Thursday 8 July.",
    "The urn has been repaired and is back in the kitchen.",
    "Ladders, dust sheets, brushes and the paint are kept in the store room.",
    "The summer fete is in the hall on Saturday 31 July.",
    "The playgroup has asked for the small room on Tuesday mornings from September.",
    AWAY,
    "The electrician is coming to test the emergency lights on Wednesday 14 July.",
    "Thanks were recorded to Mrs Okafor for the flowers.",
]


def brief(way):
    lines = []
    for note in NOTES:
        if way == "task" and note == KEY:
            continue
        lines.append(TASK if way == "task" and note == AWAY else note)
    return HEAD + "\n".join("- " + line for line in lines)


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    out = {"fact": brief("fact"), "task": brief("task")}
    json.dump(out, open(os.path.join(here, "briefs.json"), "w"), indent=1, ensure_ascii=False)
    for key, text in out.items():
        print(key, len(text), "characters,", text.count("\n- "), "notes")
