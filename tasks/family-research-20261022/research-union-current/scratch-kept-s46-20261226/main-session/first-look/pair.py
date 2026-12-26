"""A SET LAID LATER BY THE COUNTS PROGRAM'S OWN FUNCTION (2026-12-26, on Greg's ask "pair that with the look ahead"): the look-ahead's
size at the best quote at the origin (with / against the trade) beside the count of flips of the 60-second line at the origin in
one form (its sign: with the trade, zero, against), every cell of one trade day, under ways out named. Nothing is ranked.
argv: day form ways(;-separated: x1, x2, ..., TURN, 1st:<way>)"""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, "/home/user/Markets")
from root import fitting_counts as FC, swing_fitting as SF
day, form, ways = sys.argv[1], sys.argv[2], sys.argv[3].split(";")
n = day.replace("-", "")
rows, fit = Path(f"/home/user/out/rows/{n}"), Path(f"/home/user/out/s46/fitting/{n}")
calls = FC.calls_table(fit / f"research-fitting-calls-{n}.parquet")
X = FC.starts_table(SF.placed(rows, n)["join"], fit / f"research-fitting-starts-{n}.parquet", calls["T"])
laid, _ = FC.members_of(X)
G = FC.groups_of(X, laid)
names = ["origin_size_at_the_best_quote", f"origin_line60_flips_with_less_against_{form}"]
by = [laid[m]["how"] for m in names]
print(day, "members:", names, "by", by)
base = {x: FC.base_way(X, x) for x in ("b1", "b2", "x1", "x2", "x3p", "j2")}
turn = FC.turning_way(X, "line60_", X["T"][names[1]], form)
origin = X["T"]["origin_position_on_tape"]
A, U, B, O, NL, NW = FC.ABOVE, FC.UNCHANGED, FC.BELOW, FC.OPEN, FC.NO_LIFE, FC.NOT_WITH
for wn in ways:
    w = turn if wn == "TURN" else FC.first_of(X, base[wn[4:]], turn) if wn.startswith("1st:") else base[wn]
    print(f"\nWAY OUT {w['name']}:  lines | above unchanged below open | not with (apart) | distinct closing ticks | own-quote change min t1 t3 t5 t7 t9 max | above: side beside the slid counts / below: side")
    for cell, idx in X["cells"].items():
        codes, words = FC.codes_of([FC.label(G, m, h, idx) for m, h in zip(names, by)])
        r = FC.lay(idx, codes, len(words), w, True, origin)
        said = [" & ".join(x) for x in words]
        for g in sorted(range(len(said)), key=lambda i: said[i]):
            if "no reading" in said[g] or "empty" in said[g]:
                continue
            c = r["counts"][g]
            s = r["spread_own"][g]
            sp = " ".join(f"{s[i]:.0f}" for i in (0, 1, 3, 5, 7, 9, 10)) if r["spread_own_lines"][g] else "-"
            print(f"  {cell:36s} {said[g]:44s} {r['lines'][g]:5d} | {c[A]:5d} {c[U]:5d} {c[B]:5d} {c[O]:5d} | {c[NW]:5d} | {r['closing_ticks'][g]:5d} | {sp} | {FC.side(c[A], r['slid'][g][:, A], r['slides_made']).split()[0]}/{FC.side(c[B], r['slid'][g][:, B], r['slides_made']).split()[0]}")
