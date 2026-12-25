"""builder run 1010, a DIAGNOSTIC, not a check and not committed: why test_live_platform's last check fails on the packet's
budget, and whether anything else in that check fails once the budget is out of the way. It calls the check's own function with
sp.build handed a large budget, then measures the packet's text."""
import sys

sys.path.insert(0, "/home/user/wt/b1010")
sys.path.insert(0, "/home/user/wt/b1010/tests/agent_program")

import test_live_platform as t                          # noqa: E402
from tools.kgraph import signal_packet as sp            # noqa: E402

got = {}
orig = sp.build


def big(rows, seq, budget, **kw):
    got["asked"] = budget
    got["pk"] = orig(rows, seq, 100000, **kw)
    return got["pk"]


sp.build = big
try:
    t.test_every_column_of_the_2023_10_02_daily_sheets_is_placed_in_one_of_three_places()
    print("THE CHECK'S OTHER ASSERTIONS, at budget 100000: all pass")
except AssertionError as e:
    print("AN ASSERTION FAILS at budget 100000:", str(e)[:4000])
    raise
pk = got["pk"]
print("budget the check asks:", got["asked"])
print("packet keys:", sorted(pk))
text = pk.get("text") or pk.get("packet") or ""
print("chars of the packet text at budget 100000:", len(text))
layers = pk["plane_source"]["layers"]
print("plane layers placed:", len(layers))
new = ("calc-rules_say", "research-steps", "research-cases")
lines = text.split("\n")
pl = [x for x in lines if x.startswith("plane:")]
print("plane lines:", len(pl), "chars", sum(len(x) + 1 for x in pl))
for x in pl:
    if any(n in x.split(" | ")[0] for n in new):
        print("  new in-packet plane line", x.split(" | ")[0], len(x))
i = next((k for k, x in enumerate(lines) if x == "NOT IN THIS PACKET:"), None)
foot = lines[i:] if i is not None else []
print("foot chars:", sum(len(x) + 1 for x in foot))
for x in foot:
    if len(x) > 1500:
        print("  long foot line:", len(x), "chars | begins:", x[:220])
