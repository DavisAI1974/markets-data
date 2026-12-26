"""THE NEW RULES OF THE CHECK HELD AGAINST THE UNMENDED PROGRAM'S OUTPUT (Markets 8e172b0), trade day by trade day: M1 and M2 of
reviewer run 1058 must show here BEFORE the mend, or the check's new rules hold nothing. It uses the check file's own functions
(the mended check, Markets working copy) on the folder the unmended program wrote. It prints which members the check's list
says are laid wrongly, and for one lay a cell (a member of the first going back, read from that tick) how many lines the
check's rule sets apart as 'closed by the end of that tick's own exchange event' against how many the unmended program did."""
import collections, importlib.util, json, sys
from pathlib import Path
import pyarrow.parquet as pq
day, made = sys.argv[1], Path(sys.argv[2])
spec = importlib.util.spec_from_file_location("check", "/home/user/Markets/tests/root/test_fitting_counts.py")
C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
FC = C.FC
assert "/wt/markets-8e172b0/" in FC.__file__, FC.__file__
receipt = json.loads((made / f"FITTING-COUNTS-{day}.json").read_text())
import hashlib
assert receipt["the_program"]["sha256"] == hashlib.sha256(Path(FC.__file__).read_bytes()).hexdigest()
print("the unmended program:", FC.__file__, receipt["the_program"]["sha256"][:12], "trade day", day)
print("M1. MEMBERS THE CHECK'S OWN LIST SAYS ARE LAID WRONGLY BY THE UNMENDED PROGRAM:")
for name in ("starts", "calls"):
    wrong = [(m, d["how"]) for m, d in receipt["tables"][name]["members_laid"].items()
             if d["how"] != "words" and d["how"] != ("sign" if C.may_be_laid_by_sign(name, m) else "third")]
    print(f"  {name}: {len(wrong)} members; standings among them: {sum(1 for m, _ in wrong if C.is_a_standing(m))}")
    for m, how in wrong:
        print(f"     laid by its {how}: {m}")
calls = pq.read_table(C.TABLES["calls"]).to_pydict()
starts = pq.read_table(C.JOIN).to_pydict(); starts.update(pq.read_table(C.TABLES["starts"]).to_pydict())
D = C.Plain("starts", starts, calls)
cells, events = C.cells_of(D), C.Events(C.ROWS, C.TRADE_DAY)
member, read_from = "first_going_back_hold_state", "the end of the exchange event of `first_going_back`"
print("M2. LINES SET APART AS CLOSED BY THE END OF THE LATER TICK'S OWN EVENT: the check's rule | the unmended program's files")
print(f"    (every line of the cell, member `{member}`, read from the first going back; all its groups together)")
files = sorted(made.glob(f"research-fitting-counts-starts-{day}-part*.parquet"))
col = f"n_{C.BEFORE:02d}"
for x in ("x3q", "bq", "b1"):
    have = collections.Counter()
    for p in files:
        t = pq.read_table(p, columns=["cell", "lay", "members", "by", "way_out", "read_from", col], filters=[("lay", "=", "A"), ("members", "=", member), ("way_out", "=", x), ("read_from", "=", read_from)])
        for r in t.to_pylist():
            have[r["cell"]] += r[col]
    way, _ = C.way_of(D, x, read_from, events)
    total_want = total_have = differ = 0
    for cell, lines in cells.items():
        want = sum(1 for n in lines if way(n)["cat"] == C.BEFORE)
        total_want += want; total_have += have[cell]; differ += want != have[cell]
    print(f"    {x}: {total_want} | {total_have}   (cells that differ: {differ} of {len(cells)})")
