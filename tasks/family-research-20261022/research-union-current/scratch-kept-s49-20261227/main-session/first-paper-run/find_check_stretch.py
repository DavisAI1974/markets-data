"""RESEARCH SIDE, the main session's own: finds, on trade day 2023-10-02, stretches of at most 50 rows in which stacks of the first
paper run's file TAKE a trade, CLOSE one inside the stretch and LEAVE one open, for the check of the stack trader (builder run 1068
stopped because its own choice, made from stack-lines and stack-closes alone, held no trade: whether a stack's layers hold at a
line cannot be read from those two files). It reads the walk (the whole trade day's tables): the CHOICE of a check's stretch is
research-side work; the trader's check itself is handed only the two times. It prints COUNTS OF LINES AND OF WAYS A TRADE CLOSED,
never a result (no own, gap or across figure, no sum).
argv: the daily files of the trade day, the file of stacks, how many hours from the trade day's first row to look in."""
import collections
import json
import sys
from pathlib import Path

import numpy as np

from root import fitting_walk as FW
from tools.decider import stack_compare as sc
from tools.decider import stack_trader as st

rows, stacks_file, hours = Path(sys.argv[1]), Path(sys.argv[2]), float(sys.argv[3])
D = FW.Day("20231002", rows, rows / "afterwards" / "swing-fitting")
stacks = [s for _, s in st.load_stacks(stacks_file)]
received, position = D.Q["received"], D.Q["position"]
limit = int(received[0] + hours * 3600e9)
starts = collections.Counter()
for s in stacks:                                           # the whole trade day's walk: where short trades begin
    W, count, others = D.walked(s)
    g = W.go(count & others)
    for i in g["t"]:
        o = int(np.searchsorted(position, W.origin[i]))
        if received[o] >= limit or W.cat[i] == FW.OPEN:
            continue
        c = int(np.searchsorted(position, W.close[i]))
        if c - o <= 40:
            starts[max(o - 2, 0)] += 1
print("candidate starts:", len(starts), "(a gated row two before a trade of the whole trade day's walk that closes within 40 rows)")
found = []
for a in sorted(starts):
    if a + 50 >= len(received):
        continue
    from_ns, to_ns = int(received[a]), int(received[a + 50])
    lo, hi = int(np.searchsorted(received, from_ns, "left")), int(np.searchsorted(received, to_ns, "left"))
    if not 0 < hi - lo <= 50:
        continue
    by, taking, n_closed, n_open, prove, while_open = collections.Counter(), 0, 0, 0, 0, 0
    for s in stacks:
        R, passes = sc.restricted(D, s, from_ns, to_ns, st.CUT_STRETCH)
        g = R.go(passes)
        if g["t"].size if hasattr(g["t"], "size") else len(g["t"]):
            taking += 1
        for i in g["t"]:
            if R.cat[i] == FW.OPEN:
                n_open += 1
            else:
                n_closed += 1
                by[FW.CLOSED_BY[int(R.by[i])]] += 1
        prove += int(g["passed_over_by_prove"])
        while_open += int(g["passing_while_a_trade_was_open"])
    if n_closed and n_open:
        found.append(dict(from_ns=from_ns, to_ns=to_ns, rows=hi - lo, first_place=int(position[lo]), last_place=int(position[hi - 1]),
                          stacks_taking=taking, trades_closed_inside=n_closed, trades_open_at_its_end=n_open, ways_closed=dict(by),
                          lines_passed_over_by_prove=prove, lines_passing_while_a_trade_was_open=while_open))
print("stretches with a trade closed inside and a trade left open:", len(found))
found.sort(key=lambda f: (len(f["ways_closed"]), f["lines_passed_over_by_prove"] > 0, f["lines_passing_while_a_trade_was_open"] > 0, f["stacks_taking"], -f["from_ns"]), reverse=True)
for f in found[:8]:
    print(json.dumps(f))
