"""Reviewer 1027: the trade-ticks of the half hour, each start's own trade and the managers' trades the execution plan opens beside it. Laid and stored lines; no run."""
import sys, json, collections
sys.path.insert(0, "/home/user/out/r1027/src")
from tests.agent_program import test_wiring_job_d_laid as T
from tests.agent_program import test_row_feed_run as base
from tools.decider import feed_rows as fr
fr.load_engine(base.PLATFORM)
from paper_platform.rulebook import catalogue
rules = catalogue()
plan = json.load(open(str(base.PLATFORM) + "/paper_platform/execution_plans/ngx3-12be6ea6e40347def5f574b1c2f36093bba99200-decidercall.json"))["rules"]
followers = collections.defaultdict(list)
for m, p in plan.items():
    for parent in p.get("entry_rules", []): followers[parent].append(m)
fol = lambda rule, direction: [m for m in followers[rule] if rules[m]["direction"] == ("buy" if direction == "up" else "sell")]
print("followers a start, by rule: up, down", {r: (fol(r, "up"), fol(r, "down")) for r in sorted(plan) if rules[r]["role"] != "manager"})
d, lines, ticks, taken = T.walk_the_driver(base.TO_NS)
idx = {t.position: i for i, t in enumerate(ticks)}
X = "line_against_the_trade_once_the_dipole_is_with (exit)"
iv = []
for r in lines:
    if r["line"] == "paper result" and r["exit"] == X and r["start_kind"].startswith("rule-"):
        a = idx[r["start_position_on_tape"]] if r["start_position_on_tape"] in idx else 0
        iv.append((r["rule"], r["direction"], a, idx[r["exit_position_on_tape"]] if r["status"] == "closed" else len(ticks) - 1, r["status"] == "closed"))
st = T._stored(ticks[0].position, ticks[-1].position); extra = []
for (k, pos, direction), held in st.items():
    if k in ("rule-CL01", "rule-CL02"):
        for row in held:
            e = row["exit_state_position_on_tape"]; cl = row["exit_state_status"] == "after the origin" and int(e) <= ticks[-1].position
            extra.append((k[5:], direction, idx[pos], idx[int(e)] if cl else len(ticks) - 1, cl))
def say(name, v):
    own = sum(b - a for _, _, a, b, _ in v); w = sum((b - a) * (1 + len(fol(r, dd))) for r, dd, a, b, _ in v)
    at = [0] * (len(ticks) + 1)
    for r, dd, a, b, _ in v:
        at[a] += 1 + len(fol(r, dd)); at[b] -= 1 + len(fol(r, dd))
    m = c = 0
    for x in at: c += x; m = max(m, c)
    print(name, "starts", len(v), "| own trades' trade-ticks", own, "| with the managers' trades: trades", sum(1 + len(fol(r, dd)) for r, dd, *_ in v), "trade-ticks", w, "most open at once", m, "| starts open at the end", sum(not x[4] for x in v))
say("walk", iv); say("CL01 CL02 stored", extra); say("both", iv + extra)
