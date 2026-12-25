"""Read only: the trigger's loop on the check's own graph (GRAPH_COMMIT, extracted into a scratch folder), its figures per pass."""
import sys, json
sys.path.insert(0, "/home/user/wt/b1004")
from pathlib import Path
from tools.kgraph import context
from tools.kgraph.store import GraphStore
from tests.agent_program.realrecords import data_root, graph_at_commit
from tools.token_test import trigger as T
dest = Path(sys.argv[1])
g = graph_at_commit(data_root(), dest)
store = GraphStore(dest, graph_dir=g)
real_build = context.build
def counted(store, asked, budget, *a, **k):
    c = real_build(store, asked, budget, *a, **k)
    print("context.build budget", budget, "-> claims", len(c["included"]), "context estimated tokens", context.estimate_tokens(c["text"]), flush=True)
    return c
context.build = counted
real_est = context.estimate_tokens
budget = json.loads(__import__("subprocess").run(["git", "-C", "/home/user/markets-data", "show",
    "HEAD:tasks/family-research-20261022/research-union-current/paper-trading-20261123/run-plans/run-0468.json"], capture_output=True, text=True).stdout)
budget = {k: budget[k] for k in T.BUDGET_KEYS}
try:
    T.build_task("event", "dipole:dip-19632-1696206142", store=store, budget=budget, context_tokens=3000, graph_commit="a0609d36")
    print("built")
except T.TriggerRefused as e:
    print("refused:", e)
