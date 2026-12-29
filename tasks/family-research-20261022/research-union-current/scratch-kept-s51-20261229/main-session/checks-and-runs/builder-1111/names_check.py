"""The compare's NOT MADE, held to members-split.json's w3b_of_the_count. Counts and names only."""
import json, sys
doc = json.load(open(sys.argv[1]))
split = json.load(open(sys.argv[2]))["w3b_of_the_count"]
s = doc["sections"]
calls = s["stack-calls"]["not_made_columns"]
ways = s["stack-closes"]["not_made_ways"]
lines = s["stack-lines"]["not_made_columns"]
print(f"stack-calls not made: {len(calls)} columns; stack-closes not made: {len(ways)} ways; stack-lines not made: {len(lines)} columns "
      f"(split: {len(split)}); in the compare and not in the split: {sorted(set(lines) - set(split))}; in the split and not in "
      f"the compare: {sorted(set(split) - set(lines))}")
print(f"differences: {doc['differences']}; the run stopped: {doc['the_run_stopped']}")
for name, figures in s.items():
    print(name, {k: v for k, v in figures.items() if not k.startswith("not_made") and k != "stored_rows_by_way_and_kind"})
ok = not calls and not ways and len(lines) == len(set(lines)) == len(split) == 250 and set(lines) == set(split)
sys.exit(0 if ok else 1)
