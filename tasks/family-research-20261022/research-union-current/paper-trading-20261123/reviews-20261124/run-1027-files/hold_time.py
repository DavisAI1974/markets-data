"""Reviewer 1027: how build_packet and the asks on every earlier row grow with the journal rows kept, on the kept journal of run 9c738b13 (stored rows, no run)."""
import sys, json, gzip, subprocess, time, collections
sys.path.insert(0, "/home/user/out/r1027/src")
from tools.decider import feed_rows as fr
fr.load_engine("/home/user/wt/p1019")
from tools.decider import row_deciders as rd, closing_options as co
from tools.kgraph import signal_packet as sp
raw = subprocess.run(["git", "-C", "/home/user/markets-data", "show", "05085359:tasks/family-research-20261022/research-union-current/paper-trading-20261123/trials-20261129/30-minute-test-from-the-sheet-9c738b138d67400ab24718466c34041f/events.jsonl.gz"], capture_output=True, check=True).stdout
rows = [json.loads(l) for l in gzip.decompress(raw).decode().splitlines()]
print("kinds", collections.Counter(r["kind"] for r in rows))
kept = [r for r in rows if r["kind"] in sp.ROW_FIELDS]
print("rows kept in memory (signal, paper order, fill)", len(kept))
print("time span of the journal s", (rows[-1]["recorded_ns"] - rows[0]["recorded_ns"]) / 1e9)
class T: pass
t = T(); t.received_ns = 10**19; t.position = 1; t.per_tick = {rd.RESEARCH: [dict(exhaustion_20s=0.2, dipole_60s=0.1)]}; t.facts = []
last = kept[-1]
t.row = dict(best_bid=last.get("bid"), best_ask=last.get("ask"), price=last.get("bid"), action="A", side="B", best_bid_size=1, best_ask_size=1, best_bid_orders=1, best_ask_orders=1)
b = T(); b.__dict__.update(t.__dict__)
sig = next(r for r in reversed(kept) if r["kind"] == "signal" and r["action"] == "open" and r["rule"] == "CL06")
for n in (50, 200, 400, len(kept)):
    part = kept[:n]
    s = dict(sig, sequence=10**9)
    a = time.perf_counter()
    for _ in range(20): p = rd.build_packet(s, part, "x", t, b)
    c = time.perf_counter()
    st = co.AtTick(question=dict(rule="CL06", trade_id="z", side="long" if s["side"] == "buy" else "short", best_bid=t.row["best_bid"], best_offer=t.row["best_ask"]), tick=t, before_tick=b, lines=p["lines"], rule_spec=None, stretch_end_ns=10**30)
    for _ in range(20): co._g1(st); co._g2(st); co.compare_with_whole(st, [])
    e = time.perf_counter()
    print(n, "rows: build_packet ms", round((c - a) / 20 * 1e3, 3), "| grounds 1 and 2 and the whole ms", round((e - c) / 20 * 1e3, 3))
