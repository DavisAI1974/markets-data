"""Read only: what the stage-8 trigger's context is for the check's first event, at two budgets (nothing is written)."""
import sys
sys.path.insert(0, "/home/user/wt/b1004")
from pathlib import Path
from tools.kgraph import context
from tools.kgraph.store import GraphStore
root = Path("/home/user/markets-data")
store = GraphStore(root)
ref = sys.argv[1]
day = store.node(ref)["attrs"]["trade_day"]
asked = (f"Frankie's own state posted a event: {ref}, trade day {day}. Say what the event is and what a decider "
         f"should look at, from the record and the subgraph below, and nothing known only afterwards.")
for budget in (2500, 100):
    c = context.build(store, asked, budget)
    print("budget", budget, "included claims", len(c["included"]), "text characters", len(c["text"]), "estimated tokens", context.estimate_tokens(c["text"]))
