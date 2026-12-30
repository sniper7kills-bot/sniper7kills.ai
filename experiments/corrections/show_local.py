"""Print local correction conversations: python3 show_local.py [key-substring]"""
import json
import pathlib
import sys

rows = json.loads((pathlib.Path(__file__).with_name("local-results.json")).read_text())
key = sys.argv[1] if len(sys.argv) > 1 else ""
for r in rows:
    if key in r["key"]:
        print(f"=== {r['model']} | {r['key']} | run {r['run']}")
        print("--- first reply")
        print(r["first"].strip())
        print("--- second reply")
        print(r["second"].strip())
        print()
