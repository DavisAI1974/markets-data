import sys, subprocess
sys.path.insert(0, "/home/user/wt/b1004")
from tools.kgraph import signal_packet as sp, known_at as ka
day = sys.argv[1]; assert day != "2023-10-18"
src = sp.PlaneSource("/home/user/planes.git")
commit, groups, other = sp.plane_catalog(src, day)
ymd = day.replace("-", "")
def added(p):
    r = subprocess.run(["git", "--git-dir=/home/user/planes.git", "log", "--diff-filter=A", "--format=%h %cI %s", "root-rows-" + ymd, "--", p], capture_output=True, text=True).stdout.strip()
    return r
nonpq = [(k, p) for k, ps in sorted(groups.items()) for p in ps if not p.endswith(".parquet")]
print("DAY", day, commit[:10], "layers", len(groups), "files", sum(map(len, groups.values())), "other(receipts,pictures)", len(other), "non-parquet files", len(nonpq))
for k, p in nonpq:
    print(k, "|", p, "|", added(p))
