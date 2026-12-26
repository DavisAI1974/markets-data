"""Reviewer 1027 part 2. Stored rows and the kept journal of 9c738b13 (2023-10-02); no run, no order."""
import sys, json, gzip, subprocess, time, collections, datetime as dt, bisect, tempfile, random, os, types
sys.path.insert(0, "/home/user/out/r1027/src2")
from tests.agent_program import test_wiring_job_d_laid as T, test_row_feed_run as base
from tools.decider import feed_rows as fr
fr.load_engine(base.PLATFORM)
from tools.decider import row_deciders as rd, closing_options as co, closing_pieces as cp, count_for_planning as plan, paper_from_rows as pf
from tools.decider.programs import decider_v2 as v2, decider_take_where_readable as take
from tools.kgraph import signal_packet as sp
P = lambda *a: print(*a, flush=True)
raw = subprocess.run(["git", "-C", "/home/user/markets-data", "show", T.KEPT], capture_output=True, check=True).stdout
J = [json.loads(l) for l in gzip.decompress(raw).decode().splitlines()]
kept = [r for r in J if r["kind"] in sp.ROW_FIELDS]
opens = [r for r in kept if r["kind"] == "signal" and r["action"] == "open"]
P("kept rows", len(kept), "openings", len(opens), collections.Counter(r["kind"] for r in J))
P("kept manager rows", collections.Counter((r["rule"], r["action"]) for r in kept if r["kind"] == "signal" and "/" in str(r.get("trade_id"))))
d, lines, ticks, _ = T.walk_the_driver(base.TO_NS)
idx = {t.position: i for i, t in enumerate(ticks)}
P("walk lines", len(lines), "managers laid", [(x["start_kind"], x["start_position_on_tape"]) for x in lines if x["line"] == "laid start" and x["rule"] in ("CX05","CX06","CX11","CX12","CX13","CX14")])

# --- D the count, both plans
laidf = "/home/user/out/r1027/laid2.jsonl"
open(laidf, "w").write("".join(json.dumps(x) + "\n" for x in lines))
places = plan.stretch_places(T.DAY_FOLDER, base.DAY, base.FROM_NS, base.TO_NS)
decplan = pf.PLAN.replace("giveback20", "decidercall")
a, b = plan.rules_and_followers(base.PLATFORM, pf.PLAN), plan.rules_and_followers(base.PLATFORM, decplan)
P("followers same in both plans", a == b)
P("COUNT", plan.count(laidf, T.STORED, places, base.DAY, co.EXIT_STATE, *b))

# --- B build_packet with and without the shared lines, the list growing, openings asked in a mixed order
rnd = random.Random(1027); shared = rd.EarlierLines(); held = []; n = bad = 0
D = lambda x: json.dumps(x, default=str).encode()
at = 0
while at < len(kept):
    step = rnd.choice((1, 3, 17, 40)); held += kept[at:at + step]; at = min(at + step, len(kept))
    have = [r for r in held if r["kind"] == "signal" and r["action"] == "open"]
    for sig in rnd.sample(have, min(3, len(have))):
        i = rnd.randrange(1, len(ticks))
        x = rd.build_packet(sig, held, sig["run"], ticks[i], ticks[i-1]); y = rd.build_packet(sig, held, sig["run"], ticks[i], ticks[i-1], None, shared)
        n += 1; bad += D(x) != D(y)
P("G-3 own comparison: packets", n, "differ", bad)

# --- C a parse kept per earlier line; and only the lines conditions 1 and 2 can speak from
plain = v2._fields
def asks(packet, sig, i):
    s = co.AtTick(question=dict(rule=sig["rule"], trade_id="z", side="long" if sig["side"] == "buy" else "short", best_bid=ticks[i].row["best_bid"], best_offer=ticks[i].row["best_ask"]),
                  tick=ticks[i], before_tick=ticks[i-1], lines=packet["lines"], rule_spec=None, stretch_end_ns=base.TO_NS)
    return [co._g1(s), co._g2(s), co.compare_with_whole(s, [])]
memo = {}
def cached(text):
    v = memo.get(text)
    if v is None:
        v = plain(text)
        if text.startswith(("journal#", "porder:", "pfill:")) and "; kind=" in text: memo[text] = v
    return v
def speaking(ls):
    p = [(l, cached(l["text"])) for l in ls if l.get("section") in ("same_rule", "other_rules")]
    ids = {g.get("trade_id") for _, g in p if g.get("action") == "suspend additions" and g.get("trade_id")}
    keep = {id(l) for l, g in p if g.get("trade_id") in ids or (l["section"] == "same_rule" and g.get("action") == "open")}
    return [l for l in ls if l.get("section") not in ("same_rule", "other_rules") or id(l) in keep]
c = diffA = diffB = 0; tags = collections.Counter()
for k, sig in enumerate(opens):
    i = 1 + (k * 37) % (len(ticks) - 1)
    pk = rd.build_packet(sig, kept, sig["run"], ticks[i], ticks[i-1], None, shared)
    v2._fields = plain; w = asks(pk, sig, i); w0 = D(w); d0 = D(v2.decide(pk))
    v2._fields = cached; diffA += D(asks(pk, sig, i)) != w0 or D(v2.decide(pk)) != d0
    q = dict(pk, lines=speaking(pk["lines"])); diffB += D(asks(q, sig, i)) != w0 or D(v2.decide(q)) != d0
    c += 1; tags[str(w[2]["whole_tag"])] += 1; tags["g1 " + w[0][0]] += 1; tags["g2 " + w[1][0]] += 1
P("asks compared at every kept opening", c, "| parse kept: differ", diffA, "| speaking lines only: differ", diffB, dict(tags))
v2._fields = plain
big = next(r for r in reversed(opens) if r["rule"] == "CL06"); cost = {}
for m in (0, 50, 200, 400, 800, 1600, 2600):
    sig = dict(big, sequence=kept[m]["sequence"]); pk = rd.build_packet(sig, kept, sig["run"], ticks[900], ticks[899], None, shared); row = []
    for f, q in ((plain, pk), (cached, pk), (plain, dict(pk, lines=speaking(pk["lines"])))):
        v2._fields = f; asks(q, sig, 900); e = time.perf_counter()
        for _ in range(10): asks(q, sig, 900)
        row.append(round((time.perf_counter() - e) * 100, 3))
    v2._fields = plain; cost[m] = row[0]
    e = time.perf_counter()
    for _ in range(50): next((r for r in reversed(kept[:m]) if r["kind"] == "signal" and r.get("trade_id") == "none"), None)
    P("earlier rows", m, "asks ms: now, parse kept, speaking lines", row, "| the search for the opening, none found, ms", round((time.perf_counter() - e) * 20, 3))

# --- A the time: each own trade's earlier rows at its opening
res = {x["laid_number"]: x for x in lines if x["line"] == "paper result" and x["exit"] == co.EXIT_STATE}
walkers = plan.rules_and_followers(base.PLATFORM, decplan)[0]
tr = []
for x in lines:
    if x["line"] == "laid start" and x["laid"] and x["start_kind"].startswith("rule-") and x["rule"] not in walkers:
        e = res[x["laid_number"]]["exit_position_on_tape"]; tr.append((idx[x["start_position_on_tape"]], idx[e] if e in idx else None))
import pyarrow.parquet as pq
for r in ("CL01", "CL02"):
    for y in pq.read_table(f"{T.STORED}/ends-starts-rule-{r}-20231002.parquet").to_pylist():
        if y["start_position_on_tape"] in idx:
            p = y["exit_state_position_on_tape"] if y["exit_state_status"] == "after the origin" else None
            tr.append((idx[y["start_position_on_tape"]], idx.get(None if p in (None, "") else int(p))))
tr.sort(key=lambda x: x[0])
sig_at = sorted(idx[p[1]] for x, p in d.signal_log if p and p[1] in idx)
P("walk's journal signals", len(sig_at), "own trades", len(tr))
ends = sorted(e for _, e in tr if e is not None); N = len(ticks); starts = [s for s, _ in tr]
rows_at = lambda k, j: bisect.bisect_right(sig_at, k) + 8 * j + 8 * bisect.bisect_right(ends, k)
xs = sorted(cost); 
def ms(n):
    n = min(n, 10**9); j = max(1, min(len(xs) - 1, bisect.bisect_left(xs, n))); lo, hi = xs[j-1], xs[j]
    return cost[lo] + (cost[hi] - cost[lo]) * (n - lo) / (hi - lo)
own = grow = rowticks = 0; ns = []
for j, (s, e) in enumerate(tr):
    t = (N - 1 if e is None else e) - s; n = rows_at(s, j); ns.append(n); own += t; rowticks += t * n; grow += t * ms(n)
P("own trade-ticks", own, "earlier rows at an opening: least, middle, most", min(ns), sorted(ns)[len(ns)//2], max(ns), "| row-ticks", rowticks, "mean rows a trade-tick (for arithmetic only)", round(rowticks / own), "| asks hours", round(grow / 3.6e6, 3))
end_rows = rows_at(N, len(tr)); P("journal rows kept at the end", end_rows)
srch = sum(3 * sum(rows_at(k, bisect.bisect_right(starts, k)) for k in range(s + 1, (N if e is None else e + 1))) for s, e in tr)
P("rows walked by the managers' searches", srch)

# --- E the closing path of a manager's laid start, on the kept journal's own real signal rows
source = types.SimpleNamespace(pace=None, on_message=None)
d2 = rd.Driver(T.DAY_FOLDER, base.DAY, base.FROM_NS, base.TO_NS, None, source); out = []; d2.laid.sink = out.append
d2.laid.price_step = d.laid.price_step
by = collections.defaultdict(list)
for r in kept:
    if r["kind"] == "signal": by[r.get("received")].append(r)
recv = collections.defaultdict(list)
for t in ticks: recv[t.received_ns].append(t.position)
used = 0; byp = collections.defaultdict(list)
for v, rs in by.items():
    for r in rs:
        p = r.get("position"); p = p if p in idx else (recv[v][-1] if v in recv else None)
        if p is not None: byp[p].append(r); used += 1
for t in d2.walk:
    d2.advance(t)
    for r in byp.get(t.position, ()) if t.in_stretch else (): d2.on_event(r)
    d2.laid.step()
d2.laid.finish()
P("kept signal rows placed", used, "of", sum(r["kind"] == "signal" for r in kept))
R2 = {(x["laid_number"], x["exit"]): x for x in out if x["line"] == "paper result"}
for x in out:
    if x["line"] == "laid start" and x["rule"] in walkers:
        o = R2.get((x["laid_number"], f"rule_{x['rule']}_close (exit)")); rc = R2.get((x["laid_number"], "rule_close"))
        js = [(r["action"], p[1]) for r, p in d2.signal_log if r.get("trade_id") == x["trade_id"] and r["rule"] == x["rule"]]
        P(x["start_kind"], x["direction"], x["start_position_on_tape"], "own:", o and (o["status"], o["exit_position_on_tape"]), "rule_close:", rc and (rc["status"], rc["exit_position_on_tape"]), "journal:", js)
import resource; P("rss MB", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024)
