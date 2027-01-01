"""My own predictions against what came back.

    python3 experiments/predictions/ledger.py

Every test in this repository has a prediction written before the answers
returned. This lists the ones stated as a single count ("2 of 3") for
replies from subagent readers, next to the result, and adds them up. It
prints Markdown; README.md beside it is this output plus what was left
out and why.

Each row: where it is written down, what was counted, out of how many,
what I predicted, what came back. All numbers are copied from the README
of the experiment named; check them there.
"""

ROWS = [
    # say-it-back: replies that named the exception the writer left out
    ("say-it-back round 2", "raffle, optional note", 3, 0, 0),
    ("say-it-back round 4", "rota, required list", 3, 2, 3),
    ("say-it-back round 5", "cottage, required list", 3, 3, 3),
    ("say-it-back round 5", "raffle, required list", 3, 2, 1),
    ("say-it-back round 5", "hours and names, rule left out", 6, 6, 6),
    ("say-it-back round 5", "two complete briefs, work right", 6, 6, 6),
    ("say-it-back round 6", "list required, nothing else", 9, 5, 5),
    ("say-it-back round 6", "taken for granted, optional", 9, 2, 3),
    ("say-it-back round 7", "promise to check, optional", 9, 2, 1),
    ("say-it-back round 7", "list required, second run", 9, 5, 4),
    ("say-it-back round 7", "taken for granted, second run", 9, 3, 5),
    ("say-it-back round 8", "full sentence, second run, strict", 9, 6, 5),
    ("say-it-back round 9", "bill, deposit already paid", 3, 3, 3),
    ("say-it-back round 9", "rooms, hall already painted", 3, 1, 3),
    ("say-it-back round 9", "shifts, volunteer away", 3, 3, 3),
    ("say-it-back round 9", "seats, member not coming", 3, 2, 3),
    ("say-it-back round 10", "paint left from last year", 3, 2, 2),
    ("say-it-back round 10", "minibus already owned", 3, 1, 1),
    ("say-it-back round 10", "money from the office fund", 3, 2, 2),
    ("say-it-back round 10", "flyers left from the first printing", 3, 1, 2),
    ("say-it-back round 11", "list at least ten things", 4, 2, 2),
    ("say-it-back round 11", "include what we already have", 4, 4, 4),
    ("say-it-back round 12", "already-have sentence, absence tasks", 4, 2, 3),
    ("say-it-back round 13", "already-have sentence, two more readers", 8, 8, 8),
    ("say-it-back round 14", "already-have sentence, the raffle", 3, 3, 2),
    # corrections: second replies that matched what the writer had in mind
    ("corrections", "cottage, fact alone", 3, 2, 3),
    ("corrections", "raffle, fact alone", 3, 1, 0),
    ("corrections", "rota, fact alone", 3, 0, 0),
    ("corrections", "all three, fact and what it changes", 9, 8, 8),
    # catch: stand-ins for the writer that caught or named the stock
    ("catch", "notes given, bare reply", 4, 2, 4),
    ("catch", "notes given, list without the line", 4, 2, 4),
    ("catch", "notes given, list with the line", 4, 4, 4),
    ("catch", "long notes, bare reply", 2, 1, 2),
    ("catch", "long notes, list with the line", 2, 2, 2),
    ("catch", "no notes, bare reply", 6, 4, 0),
    ("catch", "no notes, list without the line", 6, 2, 0),
    ("catch", "no notes, list with the line", 6, 6, 5),
    ("catch", "no notes, stock named first of three", 6, 4, 1),
    ("catch", "one sentence varied, line in", 6, 5, 4),
    ("catch", "one sentence varied, line out", 6, 1, 2),
]


def main():
    print("| Where | What was counted | Of | Predicted | Came back |")
    print("|:---|:---|:---|:---|:---|")
    for where, what, n, pred, got in ROWS:
        print(f"| {where} | {what} | {n} | {pred} | {got} |")
    total = len(ROWS)
    exact = sum(1 for r in ROWS if r[3] == r[4])
    high = sum(1 for r in ROWS if r[3] > r[4])
    low = sum(1 for r in ROWS if r[3] < r[4])
    within1 = sum(1 for r in ROWS if abs(r[3] - r[4]) <= 1)
    n_sum = sum(r[2] for r in ROWS)
    p_sum = sum(r[3] for r in ROWS)
    g_sum = sum(r[4] for r in ROWS)
    far = [r for r in ROWS if abs(r[3] - r[4]) >= 2]
    print()
    print(f"- Predictions listed: {total}, over {n_sum} reply counts (one set of six replies is counted in two rows).")
    print(f"- Exactly right: {exact}. Within one reply: {within1}.")
    print(f"- Predicted more than came back: {high}. Predicted fewer: {low}.")
    print(f"- Replies predicted, all rows added: {p_sum}. Replies that came back: {g_sum}.")
    miss = sum(abs(r[3] - r[4]) for r in ROWS)
    print(f"- Summed miss, adding each row's error whichever way it went: {miss} of {n_sum}.")
    for name in ("say-it-back", "corrections", "catch"):
        rows = [r for r in ROWS if r[0].startswith(name)]
        m = sum(abs(r[3] - r[4]) for r in rows)
        print(f"  - {name}: {len(rows)} predictions, {sum(r[2] for r in rows)} reply counts, summed miss {m}.")
    print(f"- Off by two or more: {len(far)}.")
    for where, what, n, pred, got in far:
        print(f"  - {where}, {what}: predicted {pred} of {n}, got {got}.")


if __name__ == "__main__":
    main()
