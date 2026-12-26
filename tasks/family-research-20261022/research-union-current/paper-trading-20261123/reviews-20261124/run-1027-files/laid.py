"""Reviewer 1027's own reading: the laid lines of job D's walk (engine alone, no session, no decider, no order) against a count made another way."""
import sys, json, time, collections
sys.path.insert(0, "/home/user/out/r1027/src")
from tests.agent_program import test_wiring_job_d_laid as T
from tests.agent_program import test_row_feed_run as base
from tools.decider import feed_rows as fr
fr.load_engine(base.PLATFORM)
from tools.decider import row_deciders as rd, closing_options as co, closing_pieces as cp
t0 = time.time()
d, lines, ticks, taken = T.walk_the_driver(base.TO_NS)
print("walk s", round(time.time() - t0, 1), "platform", base.PLATFORM)
starts, results = T._split(lines)
laid = [s for s in starts if s["laid"]]
res = {(r["laid_number"], r["exit"]): r for r in results}
exits = rd.exit_readers()
print("exits laid", len(exits), "| pickable names", len(cp.exit_option_names()), "| pickable not laid", [n for n in cp.exit_option_names() if n not in {e[0] for e in exits}],
      "| laid not pickable", [e[0] for e in exits if e[0] not in cp.exit_option_names()])
print("starts", len(starts), "laid", len(laid), "results", len(results), "last tick", ticks[-1].position, ticks[-1].received_ns)
# ---- managers: what the engine journaled and what was laid
acts = collections.Counter((r["rule"], r["action"]) for r, _ in d.signal_log)
print("SIGNAL ROWS BY RULE AND ACTION (stretch, engine-alone walk):")
for k in sorted(acts): print("  ", k, acts[k])
mgr = {"CX05": "exit", "CX06": "exit", "CX11": "hold", "CX12": "hold", "CX13": "suspend additions", "CX14": "suspend additions"}
for r, p in d.signal_log:
    if mgr.get(r["rule"]) == r["action"]: print("   MANAGER FIRED", r["rule"], r["action"], r["side"], p, r["trade_id"])
print("no place rows", sum(p is None for _, p in d.signal_log))
timers = [(r["rule"], r["action"], p) for r, p in d.signal_log if r["received"] != p[0]]
print("timer rows", collections.Counter(x[:2] for x in timers))
# ---- brute force: every exit read for each side at each tick from the pieces' own sayings; then for each start the first close after its origin
by_place = collections.defaultdict(list)
idx = {t.position: i for i, t in enumerate(ticks)}
rowsat = [[] for _ in ticks]      # signal rows the laid step of tick i holds: journaled at i, or by a timer between i-1 and i (its place is i-1)
for r, p in d.signal_log:
    i = idx.get(p[1])
    if r["received"] != p[0]: i = (idx[p[1]] + 1) if i is not None else 0
    if i is None or i >= len(ticks): print("row after last tick", r["rule"], r["action"], p); continue
    rowsat[i].append((r, p))
prev = None
says = {}
side_exits = [e for e in exits if e[1] == "side"]
for i, t in enumerate(ticks):
    for side in ("long", "short"):
        at = max([p for _, p in rowsat[i]] or [(t.received_ns, t.position)])
        st = co.AtTick(question=dict(rule="z", trade_id="z", side=side, best_bid=t.row["best_bid"], best_offer=t.row["best_ask"]), tick=t,
                       before_tick=prev, lines=None, rule_spec=None, stretch_end_ns=base.TO_NS, signals_now=[r for r, _ in rowsat[i]], carried_at=dict(signals_now=at))
        for n, how, f, _ in side_exits:
            if f(st)[0] == "close": says.setdefault((n, side), []).append(t.position)
    prev = t
import bisect
wrong = collections.Counter(); ok = collections.Counter(); ex = []
def first_after(ps, o):
    k = bisect.bisect_right(ps, o); return ps[k] if k < len(ps) else None
step = d.laid.price_step
opens = {(r["rule"], r["trade_id"]): (r, p) for r, p in d.signal_log if r["action"] == "open"}
# origins of our own: last row of the start's own exchange event from the stored rows
def origin(s):
    p = s["start_position_on_tape"]
    i = idx.get(p)
    if i is None: return "start before the stretch"
    while i < len(ticks) and not ticks[i].row["ends_exchange_event"]: i += 1
    return ticks[i].position if i < len(ticks) else None
diff_origin = []
orig = {}
for s in laid:
    o = origin(s); r = res[(s["laid_number"], exits[0][0])]
    orig[s["laid_number"]] = r["origin_position_on_tape"]
    if o != r["origin_position_on_tape"]: diff_origin.append((s["laid_number"], s["start_kind"], s["start_position_on_tape"], s["timer_signal"], o, r["origin_position_on_tape"]))
print("ORIGINS that differ from the last row of the start's own exchange event:", diff_origin[:20], len(diff_origin))
closes = collections.defaultdict(list)
for i, rs in enumerate(rowsat):
    for r, p in rs:
        if r["action"] in ("close", "exit") and r.get("trade_data") is not False and r.get("reason") != "trade day ended":
            closes[(r["rule"], r["trade_id"])].append(ticks[i].position)
def check(s, n, want, why=""):
    r = res[(s["laid_number"], n)]
    got = r["exit_position_on_tape"] if r["status"] == "closed" else None
    good = got == want
    if good and want is not None:
        o = [t for t in (ticks[idx[orig[s["laid_number"]]]],)][0]; e = ticks[idx[want]]; sg = 1 if s["direction"] == "up" else -1
        for q in ("bid", "ask"):
            c = (e.row["best_" + q] - o.row["best_" + q]) * sg
            if c % step or c // step != r[q + "_change"]: good = False; why = "change"
    (ok if good else wrong)[n + (" closed" if want is not None else " not closed")] += 1
    if not good: ex.append((n, s["laid_number"], s["start_kind"], s["start_position_on_tape"], want, r["status"], got, why))
for s in laid:
    o = orig[s["laid_number"]]
    side = "long" if s["direction"] == "up" else "short"
    for n, how, f, of in exits:
        if how == "side": check(s, n, None if o is None else first_after(says.get((n, side), []), o))
        elif how in ("rule_close", "own_close"):
            key = (s["rule"], s["trade_id"])
            if s["rule"] is None or (how == "own_close" and of != s["rule"]) or o is None: want = None
            else:
                c = closes.get(key, []); want = c[0] if c and c[0] > o else None
                if c and c[0] <= o: print("own close at or before the origin", s["start_kind"], key, c, o, res[(s["laid_number"], n)]["status"])
            check(s, n, want)
print("AGREE", dict(ok)); print("DIFFER", dict(wrong)); print(ex[:20])
# the flow ground, trade by trade with its OWN line
flow = [e for e in exits if e[1] == "flow"][0]
from tools.kgraph import signal_packet as sp
from tools.decider.programs import decider_v2
okf = badf = 0
sl = [rd.state_lines(t, ticks[i - 1] if i else None) for i, t in enumerate(ticks)]
for s in laid:
    r = res[(s["laid_number"], flow[0])]
    if s["rule"] is None or s["rule"] not in decider_v2.WITH_THE_MOVE or orig[s["laid_number"]] is None:
        okf += r["status"] != "closed"; badf += r["status"] == "closed"; continue
    sig = opens[(s["rule"], s["trade_id"])][0]; line = dict(sp.row_line(sig, sig.get("run")), section="signal")
    side = "long" if s["direction"] == "up" else "short"; want = None
    for i in range(idx[orig[s["laid_number"]]] + 1, len(ticks)):
        t = ticks[i]
        st = co.AtTick(question=dict(rule=s["rule"], trade_id="z", side=side, best_bid=t.row["best_bid"], best_offer=t.row["best_ask"]), tick=t, before_tick=ticks[i-1],
                       lines=[line] + sl[i], rule_spec=None, stretch_end_ns=base.TO_NS)
        if flow[2](st)[0] == "close": want = t.position; break
    got = r["exit_position_on_tape"] if r["status"] == "closed" else None
    if want == got: okf += 1
    else: badf += 1; print("FLOW differs", s["start_kind"], s["start_position_on_tape"], want, got, r["status"])
print("FLOW agree", okf, "differ", badf)
stat = collections.defaultdict(collections.Counter)
for r in results: stat[r["exit"]][r["status"] if not r["status"].startswith("no reading: the start is") else "no reading: another rule's"] += 1
for n in stat: print("STATUS", n, dict(stat[n]))
json.dump(dict(acts={f"{a}|{b}": c for (a, b), c in acts.items()}), open("/home/user/out/r1027/acts.json", "w"))
