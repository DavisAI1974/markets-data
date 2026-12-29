"""Fifty-first session, for the three questions of work 1. Reads, each build day its own: the calls made at the tick by builder run 1113's whole-day run
(real-time-stack-calls) and the received time of every stored row. Counts, for every call: how many rows of the tape are received within N seconds after
the call's own tick, and how long until the next call. Counts in bands; nothing averaged, nothing pooled over the two trade days. No price, no result."""
import glob, json, sys
import numpy as np, pyarrow.parquet as pq
K = "/home/user/markets-data/tasks/family-research-20261022/research-union-current/scratch-kept-s51-20261229/main-session/checks-and-runs/builder-1113"
out = {}
for d in ("20231003", "20231017"):
    t = np.sort(np.concatenate([pq.read_table(f, columns=["received_time_ns"]).column(0).to_numpy()
                                for f in sorted(glob.glob(f"/home/user/out/rows/{d}/rows-{d}-part*.parquet"))]))
    c = pq.read_table(f"{K}/facts-{d}/real-time-stack-calls-{d}.parquet", columns=["tick_received_ns", "tick_position_on_tape"])
    at = np.unique(c.column("tick_received_ns").to_numpy())   # a tick at which one call or more is made is one question
    r = dict(rows_of_the_tape=int(t.size), call_rows=int(c.num_rows), ticks_with_a_call=int(at.size))
    for s in (1, 3, 10, 30):
        n = np.searchsorted(t, at + s * 10**9, side="right") - np.searchsorted(t, at, side="right")
        bands = [("none", n == 0), ("1 to 10", (n >= 1) & (n <= 10)), ("11 to 100", (n >= 11) & (n <= 100)), ("101 to 1,000", (n >= 101) & (n <= 1000)), ("over 1,000", n > 1000)]
        r[f"rows received within {s} s after a call's tick"] = {k: int(m.sum()) for k, m in bands} | {"the most": int(n.max())}
    gap = np.diff(at) / 1e9
    gb = [("under 1 s", gap < 1), ("1 to 3 s", (gap >= 1) & (gap < 3)), ("3 to 10 s", (gap >= 3) & (gap < 10)), ("10 to 30 s", (gap >= 10) & (gap < 30)), ("30 s to 5 min", (gap >= 30) & (gap < 300)), ("5 min and over", gap >= 300)]
    r["time from a tick with a call to the next tick with a call"] = {k: int(m.sum()) for k, m in gb}
    out[d] = r
json.dump(out, sys.stdout, indent=1); print()
