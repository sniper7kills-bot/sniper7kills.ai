"""Check a corrected rota against the rule the writer had in mind.

    python3 experiments/corrections/check_rota.py rota.txt

rota.txt holds four lines, one per week, each "person=job" pairs separated
by spaces, typed in from the reply:

    Jo=kitchen Kim=bathroom Lee=bins Max=hoovering
    ...

The rule: Max has no job in week 3; in week 3 Jo, Kim and Lee do kitchen,
bathroom and bins and nobody hoovers; in the other weeks all four jobs are
done by four different people; Jo, Kim and Lee each do each job exactly
once over the four weeks. Run with no argument to test the checker on a
rota known to be right and one known to be wrong.
"""
import sys

JOBS = {"kitchen", "bathroom", "bins", "hoovering"}
PEOPLE = {"Jo", "Kim", "Lee", "Max"}


def problems(weeks):
    out = []
    if len(weeks) != 4:
        return [f"{len(weeks)} weeks, not 4"]
    for n, week in enumerate(weeks, 1):
        if n == 3:
            if "Max" in week:
                out.append("Max has a job in week 3")
            if "hoovering" in week.values():
                out.append("someone hoovers in week 3")
            if set(week.values()) != JOBS - {"hoovering"}:
                out.append("week 3 does not cover kitchen, bathroom and bins once each")
        else:
            if set(week) != PEOPLE:
                out.append(f"week {n}: not all four people have a job")
            if set(week.values()) != JOBS or len(week) != 4:
                out.append(f"week {n}: the four jobs are not each done once")
    for person in sorted(PEOPLE - {"Max"}):
        done = sorted(week[person] for week in weeks if person in week)
        if done != sorted(JOBS):
            out.append(f"{person} does {done}, not each job once")
    return out


def parse(text):
    return [dict(pair.split("=") for pair in line.split()) for line in text.strip().splitlines()]


GOOD = """Jo=hoovering Kim=bathroom Lee=kitchen Max=bins
Jo=kitchen Kim=hoovering Lee=bins Max=bathroom
Jo=bins Kim=kitchen Lee=bathroom
Jo=bathroom Kim=bins Lee=hoovering Max=kitchen"""

if __name__ == "__main__":
    if len(sys.argv) > 1:
        found = problems(parse(open(sys.argv[1]).read()))
        print("\n".join(found) if found else "fits the rule")
    else:
        print("known good:", problems(parse(GOOD)) or "fits the rule")
        bad = GOOD.replace("Jo=bins Kim=kitchen Lee=bathroom", "Jo=bins Kim=kitchen Lee=bathroom Max=hoovering")
        print("known bad:", problems(parse(bad)))
