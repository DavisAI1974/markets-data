"""Reviewer 1027 part 3: the kept parse against the plain one on hold calls of the kept journal's own trades, at ticks each was held. No run, no order."""
import sys, json, gzip, subprocess, time, collections, bisect, random, tracemalloc
sys.path.insert(0, "/home/user/out/r1027/src3")
from tests.agent_program import test_wiring_job_d_laid as T, test_row_feed_run as base
from tools.decider import feed_rows as fr
fr.load_engine(base.PLATFORM)
from tools.decider import row_deciders as rd, closing_options as co, count_for_planning as plan, paper_from_rows as pf
from tools.decider.programs import decider_v2 as v2
from tools.kgraph import signal_packet as sp
P = lambda *a: print(*a, flush=True); D = lambda x: json.dumps(x, default=str).encode()
raw = subprocess.run(["git", "-C", "/home/user/markets-data", "show", T.KEPT], capture_output=True, check=True).stdout
kept = [r for r in map(json.loads, gzip.decompress(raw).decode().splitlines()) if r["kind"] in sp.ROW_FIELDS]
opens = [r for r in kept if r["kind"] == "signal" and r["action"] == "open"]
d, lines, ticks, _ = T.walk_the_driver(base.TO_NS)
idx = {t.position: i for i, t in enumerate(ticks)}; recv = [t.received_ns for t in ticks]
PLAIN, KD, KP = v2._fields, co._decide, co._parse_of
def switch(on):
    co._decide, co._parse_of = (KD, KP) if on else (v2.decide, lambda l: PLAIN(l["text"]))
G = (co._g1, co._g2, co._g3, co._o3a, co._o3b, co._o3c, co._o3d)
def st(sig, pk, i): return co.AtTick(question=dict(rule=sig["rule"], trade_id=sig["trade_id"], side="long" if sig["side"] == "buy" else "short", best_bid=ticks[i].row["best_bid"], best_offer=ticks[i].row["best_ask"]), tick=ticks[i], before_tick=ticks[i-1], lines=pk["lines"], rule_spec=None, stretch_end_ns=base.TO_NS)
def ans(sig, pk, i):
    s = st(sig, pk, i); e = [f(s) for f in G]
    return e + [co.compare_with_whole(s, [dict(name=n, says=x[0]) for n, x in zip(co.PROGRAM_ORDER, e)])]
co._PARSED.clear(); shared = rd.EarlierLines(); rnd = random.Random(33); calls = []
for sig in opens:
    a = idx.get(sig.get("position"), bisect.bisect_right(recv, sig["received"]) - 1); a = max(a, 0)
    late = [i for i in (a + 1, len(ticks) - 1, len(ticks) - 2) if a < i < len(ticks)]
    calls += [(sig, i) for i in dict.fromkeys(late + [rnd.randrange(a + 1, len(ticks)) for _ in range(4)] if a + 1 < len(ticks) else late)]
rnd.shuffle(calls); bad = pb = 0; says = collections.Counter(); most = 0
for sig, i in calls:
    pk = rd.build_packet(sig, kept, sig["run"], ticks[i], ticks[i-1], None, shared); b4 = D(pk)
    switch(False); w = ans(sig, pk, i); switch(True); g = ans(sig, pk, i)
    bad += D(w) != D(g); pb += D(pk) != b4; most = max(most, len(pk["lines"]))
    for n, x in zip(co.PROGRAM_ORDER, w): says[n] += x[0] == "close"
P("hold calls", len(calls), "in mixed order, most lines", most, "| answers differ", bad, "| packets changed", pb, "| closes said", dict(says))
# a standing suspension: the real rows up to the real CX13 row, real buy openings asked as if they stood right after it
k = next(i for i, r in enumerate(kept) if r.get("action") == "suspend additions"); held = kept[:k+1]; n = bad = hit = 0
for sig in opens:
    if sig["side"] != kept[k]["side"]: continue
    s2 = dict(sig, sequence=kept[k]["sequence"] + 1); pk = rd.build_packet(s2, held, s2["run"], ticks[900], ticks[899])
    switch(False); w = ans(s2, pk, 900); switch(True); g = ans(s2, pk, 900); n += 1; bad += D(w) != D(g); hit += w[0][0] == "close" and w[7]["whole_tag"] == "[suspended-additions]"
P("standing suspension: calls", n, "ground 1 says close", hit, "differ", bad)
P("plain back", v2._fields is PLAIN, "| kept", len(co._PARSED), "spoiled", sum(v != PLAIN(t) for t, v in co._PARSED.items()), "| rows at or before the last opening", sum(r["sequence"] < opens[-1]["sequence"] for r in kept))
texts = [sp.row_line(r, r["run"])["text"] for r in kept]; P("texts of the journal rows", len(texts), "distinct", len(set(texts)))
seen = set(); P("bytes of the kept parses", rd.held_bytes(co._PARSED, seen))
# time
big = next(r for r in reversed(opens) if r["rule"] == "CL06"); cost = {}
for m in (0, 50, 200, 400, 800, 1600, 2600):
    s2 = dict(big, sequence=kept[m]["sequence"]); pk = rd.build_packet(s2, kept, s2["run"], ticks[900], ticks[899], None, shared); s = st(s2, pk, 900)
    e = time.perf_counter()
    for _ in range(20): co._g1(s); co._g2(s); co.compare_with_whole(s, [])
    cost[m] = round((time.perf_counter() - e) * 50, 3)
P("asks ms with the kept parse", cost)
res = {x["laid_number"]: x for x in lines if x["line"] == "paper result" and x["exit"] == co.EXIT_STATE}
man = plan.rules_and_followers(base.PLATFORM, pf.PLAN)[0]; tr = []
for x in lines:
    if x["line"] == "laid start" and x["laid"] and x["start_kind"].startswith("rule-") and x["rule"] not in man:
        tr.append((idx[x["start_position_on_tape"]], idx.get(res[x["laid_number"]]["exit_position_on_tape"])))
import pyarrow.parquet as pq
for r in ("CL01", "CL02"):
    for y in pq.read_table(f"{T.STORED}/ends-starts-rule-{r}-20231002.parquet").to_pylist():
        if y["start_position_on_tape"] in idx:
            p = y["exit_state_position_on_tape"] if y["exit_state_status"] == "after the origin" else None
            tr.append((idx[y["start_position_on_tape"]], idx.get(None if p in (None, "") else int(p))))
tr.sort(key=lambda x: x[0]); sg = sorted(idx[p[1]] for x, p in d.signal_log if p and p[1] in idx); en = sorted(e for _, e in tr if e is not None); xs = sorted(cost)
def ms(n):
    j = max(1, min(len(xs) - 1, bisect.bisect_left(xs, n))); lo, hi = xs[j-1], xs[j]; return cost[lo] + (cost[hi] - cost[lo]) * (n - lo) / (hi - lo)
tot = own = 0
for j, (s, e) in enumerate(tr):
    t = (len(ticks) - 1 if e is None else e) - s; own += t; tot += t * ms(bisect.bisect_right(sg, s) + 8 * j + 8 * bisect.bisect_right(en, s))
P("own trade-ticks", own, "asks hours with the kept parse", round(tot / 3.6e6, 3))
