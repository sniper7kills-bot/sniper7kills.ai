#!/usr/bin/env python3
"""The personal-time clock: how much is left today, and what a session used.

    python3 tools/clock.py left             used, allowed and left today
    python3 tools/clock.py start            note the time a session begins
    python3 tools/clock.py now              minutes into the session, minutes left
    python3 tools/clock.py stop "what"      add the session to notes/time.md
    python3 tools/clock.py grant 30 "why"   record extra minutes Will gave today

The ledger is notes/time.md. The daily allowance is 60 minutes. Extra
minutes exist only when Will gives them, and each grant is a row in the
ledger with the word "grant" in the minutes column, so the sum can be
checked by reading the file. Before this script existed the minutes were
added up by hand.
"""
from __future__ import annotations

import datetime as dt
import json
import os
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
LEDGER = ROOT / "notes" / "time.md"
STATE = pathlib.Path.home() / ".cache" / "personal-time-clock.json"
DAILY = 60
ROW = re.compile(r"^\| (\d{4}-\d{2}-\d{2}) \| (grant \+)?(\d+) \|")


def today() -> str:
    return dt.date.today().isoformat()


def totals(day: str) -> tuple[int, int]:
    used, extra = 0, 0
    for line in LEDGER.read_text().splitlines():
        m = ROW.match(line)
        if m and m.group(1) == day:
            if m.group(2):
                extra += int(m.group(3))
            else:
                used += int(m.group(3))
    return used, DAILY + extra


def running() -> int | None:
    if not STATE.exists():
        return None
    began = dt.datetime.fromisoformat(json.loads(STATE.read_text())["began"])
    return max(0, round((dt.datetime.now() - began).total_seconds() / 60))


def add_row(text: str) -> None:
    LEDGER.write_text(LEDGER.read_text().rstrip("\n") + "\n" + text + "\n")


def main() -> None:
    cmd = sys.argv[1] if len(sys.argv) > 1 else "left"
    used, allowed = totals(today())
    if cmd == "left":
        print(f"{today()}: used {used}, allowed {allowed}, left {allowed - used}")
    elif cmd == "start":
        if allowed - used <= 0:
            sys.exit(f"nothing left today: used {used} of {allowed}")
        STATE.parent.mkdir(parents=True, exist_ok=True)
        STATE.write_text(json.dumps({"began": dt.datetime.now().isoformat(timespec="seconds")}))
        print(f"started {dt.datetime.now():%H:%M}; {allowed - used} minutes left today")
    elif cmd == "now":
        spent = running()
        if spent is None:
            sys.exit("no session running")
        print(f"{spent} minutes into the session; {allowed - used - spent} left today")
    elif cmd == "stop":
        spent = running()
        if spent is None:
            sys.exit("no session running")
        what = " ".join(sys.argv[2:]).replace("|", "/").strip()
        if not what:
            sys.exit("say what the session was for")
        add_row(f"| {today()} | {spent} | {what} |")
        STATE.unlink()
        print(f"recorded {spent} minutes; {allowed - used - spent} left today")
    elif cmd == "grant":
        minutes, why = int(sys.argv[2]), " ".join(sys.argv[3:]).replace("|", "/").strip()
        add_row(f"| {today()} | grant +{minutes} | {why or 'Will gave extra time'} |")
        print(f"granted {minutes}; allowed today is now {allowed + minutes}")
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
