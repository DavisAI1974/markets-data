import sys
sys.path.insert(0, "/home/user/wt/b1004")
from tools.kgraph import signal_packet as sp
for day in sys.argv[1:]:
    assert day != "2023-10-18"
    src = sp.PlaneSource("/home/user/planes.git")
    commit, groups, other = sp.plane_catalog(src, day)
    print("DAY", day, commit, "layers", len(groups))
    for k, ps in sorted(groups.items()):
        exts = sorted({p.rsplit("/", 1)[-1].split(".", 1)[-1] for p in ps})
        nonpq = [p for p in ps if not p.endswith(".parquet")]
        print(k, len(ps), exts, nonpq[:])
    print("OTHER", len(other))
    for p in other:
        print("  ", p)
