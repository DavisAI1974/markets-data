import sys, io, gzip, json, csv
sys.path.insert(0, "/home/user/wt/b1004")
import pyarrow.parquet as pq
from tools.kgraph import signal_packet as sp
day = sys.argv[1]; assert day != "2023-10-18"
src = sp.PlaneSource("/home/user/planes.git")
commit, groups, other = sp.plane_catalog(src, day)
seen = {}
for key, paths in sorted(groups.items()):
    per = []
    for p in paths:
        if p.endswith(".parquet"):
            continue
        raw = src.blob(commit, p)
        if p.endswith((".csv", ".csv.gz")):
            f = io.TextIOWrapper(gzip.GzipFile(fileobj=io.BytesIO(raw)) if p.endswith(".gz") else io.BytesIO(raw), encoding="utf-8", newline="")
            head = next(csv.reader(f), [])
            per.append((p, len(head), "csv header=%s" % head))
            continue
        if p.endswith(".gz"): raw = gzip.decompress(raw)
        t = raw.decode()
        if p.endswith(".jsonl.gz"):
            per.append((p, len(sorted({k for l in t.splitlines() for k in json.loads(l)})), "jsonl"))
        elif p.endswith(".json.gz"):
            d = json.loads(t)
            per.append((p, len(d), "json %s keys=%s" % (type(d).__name__, list(d)[:50] if isinstance(d, dict) else "")))
        else:
            per.append((p, 0, "text first=%r lines=%d" % (t.splitlines()[:2], len(t.splitlines()))))
    if len(paths) > 1 and per:
        heads = {x[2].split("header=")[-1] for x in per}
        print("MULTI", key, len(paths), "distinct headers", len(heads))
    for x in per:
        print(key, "|", x[0], "|", x[1], "|", x[2])
