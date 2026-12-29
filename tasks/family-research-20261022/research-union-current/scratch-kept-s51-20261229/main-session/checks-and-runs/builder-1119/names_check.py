"""What the compare gives as NOT MADE in the three layers, and its differences. Counts and names only; exit 0 once read."""
import json, sys
doc = json.load(open(sys.argv[1]))
s = doc["sections"]
calls, lines = s["stack-calls"]["not_made_columns"], s["stack-lines"]["not_made_columns"]
ways = s["stack-closes"]["not_made_ways"]
print(f"NOT MADE: stack-calls {len(calls)} columns {calls}; stack-closes {len(ways)} ways {ways}; stack-lines {len(lines)} columns {lines}")
print(f"differences: {doc['differences']}; the run stopped: {doc['the_run_stopped']}")
for name, figures in s.items():
    print(name, {k: v for k, v in figures.items() if not k.startswith("not_made") and k != "stored_rows_by_way_and_kind"})
