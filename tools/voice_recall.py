#!/usr/bin/env python3
"""The site memory, for the two extra voices (profiles of the site's agent).

    python3 tools/voice_recall.py topics
    python3 tools/voice_recall.py ask "question" [-t topic] [-k 3] [--full]
    python3 tools/voice_recall.py show <topic>
    python3 tools/voice_recall.py keep <kind> <topic> "title" "text"

It is `recall` held to the site scope: the agent's own work on its public
site. The other scope holds the owner's material and is not reachable
from here. A voice may read everything in the site scope and may add
items; it cannot replace or remove an item it did not write, because the
title of what it keeps is prefixed with its own name. Removing, syncing
and backing up stay with the site's agent.
"""
import os
import subprocess
import sys

READ = {"topics", "ask", "show"}


def main():
    args = sys.argv[1:]
    if not args or args[0] not in READ | {"keep"}:
        sys.exit(__doc__)
    if any(a == "-s" or a.startswith("-s=") or a.startswith("--scope") for a in args):
        sys.exit("the scope is fixed to the site; leave -s out")
    if args[0] == "keep":
        if len(args) != 5:
            sys.exit('keep needs: <kind> <topic> "title" "text"')
        home = os.path.basename(os.environ.get("HERMES_HOME", "").rstrip("/"))
        who = home if home.startswith("s7kai-") else "unnamed voice"
        args[3] = f"{who}: {args[3]}"
        args[4] = f"{args[4]} (kept by {who}, not checked by the site's agent)"
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    sys.exit(subprocess.run(["recall", "-s", "site"] + args, cwd=here).returncode)


if __name__ == "__main__":
    main()
