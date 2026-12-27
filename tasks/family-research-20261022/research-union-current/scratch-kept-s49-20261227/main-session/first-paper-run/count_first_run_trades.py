"""HOW MANY TRADES THE STACKS OF THE FIRST PAPER RUN TOOK IN THE WALK, each trade day its own: read from the walk's placed files
(the column `trades` of the stacks tables of the three lays; no sum, no result). A stack found in no placed lay is said so.
The count on a trade day is how many lines of stack trades a paper run of that whole trade day makes IF the runner's stack
trades equal the walk's (the check the run is made to hold)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "reading"))
import walkread as W

said = json.loads((Path(__file__).resolve().parent / "first-paper-run-stacks-said.json").read_text())
LAYS = ("first-lays", "second-lay", "third-lay")
TAB = {(d, lay): W.stacks(d, lay).set_index("key", drop=False)["trades"] for d in W.DAYS for lay in LAYS}
total, missing, by_part = {d: 0 for d in W.DAYS}, [], {}
for o in said:
    found = [lay for lay in LAYS if all(o["key"] in TAB[(d, lay)].index for d in W.DAYS)]
    if not found:
        missing.append(o)
        continue
    counts = [int(TAB[(d, found[0])].loc[o["key"]]) for d in W.DAYS]
    for lay in found[1:]:
        assert counts == [int(TAB[(d, lay)].loc[o["key"]]) for d in W.DAYS], ("two lays differ", o["said_as"])
    for d, n in zip(W.DAYS, counts):
        total[d] += n
        by_part.setdefault(o["part"], {x: 0 for x in W.DAYS})[d] += n
    print(f"{' | '.join(f'{n:>5}' for n in counts)}   [{', '.join(found)}]  {o['said_as']}")
print()
print("trades in the walk, by the list's part (" + " | ".join(W.DAYS) + "):")
for part, t in by_part.items():
    print("   " + " | ".join(f"{t[d]:>6}" for d in W.DAYS) + "   " + part)
print("   " + " | ".join(f"{total[d]:>6}" for d in W.DAYS) + "   ALL THE STACKS FOUND IN A PLACED LAY")
print(f"stacks of the list: {len(said)}; found in a placed lay: {len(said) - len(missing)}; found in none: {len(missing)}")
for o in missing:
    print("   in no placed lay: " + o["said_as"])
