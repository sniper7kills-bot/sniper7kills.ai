"""Build answers.md from the delegation transcripts. Run from the repository root:

    python3 experiments/say-it-back/build_answers.py
"""
import pathlib
import subprocess
import sys

here = pathlib.Path(__file__).parent
live = pathlib.Path.home() / ".hermes/cache/delegation/live"
collect = here.parent / "silent-gaps" / "collect.py"

FIRST = ["deleg_d880aaec", "deleg_3e7cf3bb", "deleg_4bb1bdd6", "deleg_9e78c6ee"]
SECOND = ["deleg_69a37ecd", "deleg_06003325", "deleg_e6844809", "deleg_53f6f35d",
          "deleg_49350999", "deleg_e810c572", "deleg_f215f0ba", "deleg_34bb5f6f",
          "deleg_4fab4fef", "deleg_9667613f", "deleg_1757d7c5", "deleg_33a34750",
          "deleg_ce807b5f", "deleg_080076dd", "deleg_d8fc3177"]


def run(briefs, batches):
    return subprocess.run([sys.executable, str(collect), str(here / briefs), str(live), *batches],
                          capture_output=True, text=True, check=True).stdout


out = ["# Say it back: every answer, 29 December 2026\n",
       "Built by `build_answers.py` from the delegation transcripts. Line breaks are shown as \" / \".",
       "Rows ending in \"(+N chars)\" were cut by the harness; those replies are in full in",
       "`back-in-full.md`. The briefs are in `briefs.json`, the second messages in `followups.json`.\n",
       "# First message\n", run("briefs.json", FIRST),
       "\n# Second message, sent to the same reader in the same conversation\n",
       run("followups.json", SECOND)]
(here / "answers.md").write_text("\n".join(out))
print("written")
