# Inventory of every stored file of the three research trade days: names, columns, types, rows.
# Reads parquet footers and the first line of csv/tsv files only (no row of any table is loaded).
import sys, os, re, json, csv, gzip
import pyarrow.parquet as pq
ROOT = "/home/user/out/rows"
DAYS = ["20231002", "20231003", "20231017"]
out = {}
def key(rel, day):
    k = rel.replace(day, "DAY").replace(day[:4]+"-"+day[4:6]+"-"+day[6:], "DAY")
    k = re.sub(r"-part\d+", "-partN", k)
    k = re.sub(r"part\d+", "partN", k)
    return k
for day in DAYS:
    base = os.path.join(ROOT, day)
    for dp, dn, fn in os.walk(base):
        for f in sorted(fn):
            p = os.path.join(dp, f); rel = os.path.relpath(p, base); k = key(rel, day)
            e = out.setdefault(k, {"days": {}, "kind": None, "columns": None})
            d = e["days"].setdefault(day, {"files": 0, "bytes": 0, "rows": 0})
            d["files"] += 1; d["bytes"] += os.path.getsize(p)
            try:
                if f.endswith(".parquet"):
                    m = pq.ParquetFile(p); d["rows"] += m.metadata.num_rows
                    cols = [(fl.name, str(fl.type)) for fl in m.schema_arrow]
                    e["kind"] = "parquet"
                    if e["columns"] is None: e["columns"] = cols
                    elif e["columns"] != cols:
                        e.setdefault("columns_differ", {})[day] = cols
                elif f.endswith((".csv", ".tsv", ".csv.gz")):
                    op = gzip.open if f.endswith(".gz") else open
                    with op(p, "rt", newline="") as fh:
                        head = fh.readline().rstrip("\n")
                    n = sum(1 for _ in op(p, "rt")) - 1
                    d["rows"] += n
                    sep = "\t" if f.endswith(".tsv") else ","
                    cols = [(c, "") for c in next(csv.reader([head], delimiter=sep))]
                    e["kind"] = "csv"
                    if e["columns"] is None: e["columns"] = cols
                    elif e["columns"] != cols:
                        e.setdefault("columns_differ", {})[day] = cols
                else:
                    e["kind"] = e["kind"] or os.path.splitext(f)[1].lstrip(".") or "none"
            except Exception as ex:
                e.setdefault("errors", []).append(f"{day}/{rel}: {ex!r}")
json.dump(out, open("inventory_schemas.json", "w"), indent=1)
print("file groups", len(out))
kinds = {}
for k, e in out.items(): kinds[e["kind"]] = kinds.get(e["kind"], 0) + 1
print(kinds)
print("errors", sum(len(e.get("errors", [])) for e in out.values()))
