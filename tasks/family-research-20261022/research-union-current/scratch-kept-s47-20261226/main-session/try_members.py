"""The mended program's members, groups and stacks made on one trade day without any lay: does it stand, and how is each mended member laid."""
import sys, collections
from pathlib import Path
import numpy as np
from root import fitting_counts as FC, swing_fitting as SF
day = sys.argv[1]
rows = Path("/home/user/out/rows") / day
fit = rows / "afterwards" / "swing-fitting"
calls = FC.calls_table(fit / f"research-fitting-calls-{day}.parquet")
starts = FC.starts_table(SF.placed(rows, day)["join"], fit / f"research-fitting-starts-{day}.parquet", calls["T"])
for X in (starts, calls):
    laid, not_laid = FC.members_of(X)
    G = FC.groups_of(X, laid)
    S = FC.stacks_of(X, laid)
    hows = collections.Counter(m["how"] for m in laid.values())
    print(X["name"], day, "laid", len(laid), dict(hows), "stacks", [(s["name"], len(s["members"]), len(s["claim"])) for s in S])
    for n, m in laid.items():
        if n.endswith(FC.A_STANDING) and m["how"] != "third": print("  A STANDING NOT BY THIRD", n)
    for n in sum(FC.NEVER_BELOW_ZERO.values(), ()) + ("line60_next_call_with_before_the_level_broke", "back_of_is_at_the_origin", "the_quote_bail_at_the_origin_or_the_first_event"):
        if n in laid: print("  ", n, laid[n]["how"], "| later:", laid[n]["later"], "| known:", (laid[n]["known"] or "")[:50], "| words:", sorted(set(G[n]["group"].tolist()))[:6])
print("net way", FC.net_way(rows, day))
