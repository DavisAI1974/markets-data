"""Read only: every real plan, the program's two git lines and exit code, for the ones that do not say 'unchanged since it was added'."""
import io, sys, glob, re, contextlib
sys.path.insert(0, "/home/user/wt/b1004")
from tools.kgraph import run_plan
DATA = "/home/user/markets-data"
P = DATA + "/tasks/family-research-20261022/research-union-current/paper-trading-20261123/run-plans"
files = sorted(glob.glob(P + "/run-*.json"))
print("plans", len(files), flush=True)
for f in files:
    n = int(re.search(r"run-0*(\d+)\.json$", f).group(1))
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        try:
            rc = run_plan.main(["check", "--run", str(n), "--data", DATA])
        except SystemExit as e:
            rc = e.code
    o = out.getvalue()
    if "unchanged since it was added" not in o:
        print(n, "rc", rc, " || ".join(l for l in o.splitlines() if l.startswith(("plan in git", "git order"))) or o.strip().splitlines()[-1], flush=True)
