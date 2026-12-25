"""Every layer and column of one research trade day's daily files, and which of them no known-at entry names."""
import sys, io, gzip, json, csv
sys.path.insert(0, "/home/user/wt/b1004")
import pyarrow.parquet as pq
from tools.kgraph import signal_packet as sp, known_at as ka
out = {}
src = sp.PlaneSource("/home/user/planes.git")
for day in ("2023-10-02", "2023-10-03", "2023-10-17"):
    commit, groups, other = sp.plane_catalog(src, day)
    layers = {}
    for key, paths in sorted(groups.items()):
        cols, per = [], {}
        for p in paths:
            if p.endswith(".parquet"):
                c = pq.ParquetFile(io.BytesIO(src.blob(commit, p))).schema_arrow.names
            elif p.endswith((".csv", ".csv.gz")):
                raw = io.BytesIO(src.blob(commit, p))
                c = next(csv.reader(io.TextIOWrapper(gzip.GzipFile(fileobj=raw) if p.endswith(".gz") else raw, encoding="utf-8", newline="")), [])
            elif p.endswith(".jsonl.gz"):
                c = sorted({k for l in gzip.decompress(src.blob(commit, p)).decode().splitlines() for k in json.loads(l)})
            elif p.endswith(".json.gz"):
                c = sorted(json.loads(gzip.decompress(src.blob(commit, p))))
            elif p.endswith((".txt", ".sh")):
                c = []
            else:
                raise SystemExit("unknown kind " + p)
            per[p] = c
            cols += [x for x in c if x not in cols]
        es = ka.entries_of(key)
        unnamed = cols if not es else [c for c in cols if sum(ka.names(e, c) for e in es) != 1]
        layers[key] = {"paths": paths, "columns": cols, "has_entry": bool(es), "unnamed": unnamed,
                       "parts_differ": len({tuple(v) for v in per.values()}) > 1}
    out[day] = {"commit": commit, "layers": layers}
json.dump(out, open("/home/user/out/b1004/layers-3days.json", "w"))
for day, d in out.items():
    ls = d["layers"]
    missing = {k: v for k, v in ls.items() if not v["has_entry"] or v["unnamed"]}
    aft = [k for k, v in missing.items() if all(p.startswith("afterwards/") for p in v["paths"])]
    mixed = [k for k, v in missing.items() if any(p.startswith("afterwards/") for p in v["paths"]) and k not in aft]
    print(day, d["commit"][:10], "layers", len(ls), "with no entry/unnamed cols", len(missing), "columns unnamed", sum(len(v["unnamed"]) for v in missing.values()),
          "afterwards/", len(aft), "mixed", len(mixed), "beside", len(missing) - len(aft) - len(mixed), "parts differ", [k for k, v in ls.items() if v["parts_differ"]])
    for k, v in missing.items():
        if k not in aft:
            print("   BESIDE", k, len(v["unnamed"]), v["has_entry"], v["paths"][:3], v["unnamed"][:80])
