"""Print local answers for reading: python3 show_local.py <model-substring> [key-substring]"""
import json
import pathlib
import sys

rows = json.loads((pathlib.Path(__file__).with_name("local-results.json")).read_text())
want = sys.argv[1]
key = sys.argv[2] if len(sys.argv) > 2 else ""
for r in rows:
    if want in r["model"] and key in r["key"]:
        print(f"=== {r['model']} | {r['key']} | run {r['run']}")
        print(r["answer"].strip())
        print()
