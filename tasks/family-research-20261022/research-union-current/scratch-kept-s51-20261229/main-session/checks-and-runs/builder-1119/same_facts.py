"""Step M-c: the facts written against builder run 1113's, file by file (same columns, same rows, value for value), and the
compare's figures of then against now. Counts and names only. Exit 1 where one differs."""
import json, sys
from pathlib import Path
import pyarrow.parquet as pq

n = sys.argv[1]
old, new = Path(f"/home/user/out/r1113/outputs/facts-{n}"), Path(f"/home/user/out/r1119/outputs/facts-{n}")
bad = 0
for name in sorted(p.name for p in old.glob("*.parquet")):
    if not (new / name).exists():
        print(f"{name}: MISSING"); bad += 1; continue
    a, b = pq.read_table(old / name), pq.read_table(new / name)
    columns = a.schema.names == b.schema.names
    types = a.schema.types == b.schema.types
    same = columns and types and a.num_rows == b.num_rows and a.equals(b)
    print(f"{name}: then {a.num_rows} rows x {a.num_columns} columns, now {b.num_rows} x {b.num_columns}; same columns {columns}, "
          f"same types {types}; the same table {same}")
    bad += not same
    del a, b
print("files that are new:", sorted({p.name for p in new.glob("*.parquet")} - {p.name for p in old.glob("*.parquet")}))
then = json.loads(Path(f"/home/user/out/r1113/outputs/compare-{n}/compare.json").read_text())
now = json.loads(Path(f"/home/user/out/r1119/outputs/compare-{n}/compare.json").read_text())
changed = [(s, k) for s, figures in then["sections"].items() for k, v in figures.items() if now["sections"].get(s, {}).get(k) != v]
print(f"the compare's figures of then that differ now: {changed}; differences then {then['differences']}, now {now['differences']}")
print("new sections:", {s: now["sections"][s] for s in now["sections"] if s not in then["sections"]})
print("new figures:", {s: {k: v for k, v in f.items() if k not in then["sections"][s]} for s, f in now["sections"].items() if s in then["sections"]})
print("not compared:", now["not_compared"], "; first difference:", now["first_difference"])
heads = [json.loads(Path(f"/home/user/out/{r}/outputs/facts-{n}/real-time-header.json").read_text()) for r in ("r1113", "r1119")]
for key in ("given", "counts", "rows_walked_of_the_trade_day", "rows_walked_outside_it", "whole_run", "go"):
    x, y = heads[0].get(key), heads[1].get(key)
    print(f"header {key}: {'the same' if x == y else f'DIFFERS: then {x}, now {y}'}")
print(f"header memory_at_most_mb then {heads[0]['memory_at_most_mb']}, now {heads[1]['memory_at_most_mb']}; seconds then {heads[0]['seconds']}, now {heads[1]['seconds']}")
bad += bool(changed) or now["differences"] != 0
raise SystemExit(1 if bad else 0)
