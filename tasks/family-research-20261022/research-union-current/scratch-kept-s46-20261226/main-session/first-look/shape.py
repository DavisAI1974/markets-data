"""The shape of the first lays of one trade day (names only: which lays, ways out and reads the rows hold; no count of what came)."""
import sys, glob, json
import pyarrow.parquet as pq, pyarrow as pa
day, table = sys.argv[1], sys.argv[2]
d = f"/home/user/out/s46/counts/{day}/"
t = pa.concat_tables([pq.read_table(f, columns=["cell", "lay", "on", "members", "by", "way_out", "read_from"]) for f in sorted(glob.glob(d + f"research-fitting-counts-{table}-{day}-part*.parquet"))]).to_pandas()
print(len(t))
for c in ("cell", "lay", "on", "by", "read_from"):
    print(c, t[c].astype(str).value_counts().to_dict())
w = t["way_out"].astype(str)
print("ways out:", w.nunique())
import re
print(sorted({re.sub(r"\(.*?\)", "(FORM)", x) for x in w.unique()}))
r = json.load(open(d + f"FITTING-COUNTS-{day}.json"))
for s in r["tables"][table]["stacks"]:
    print(s["name"], "|", s.get("on"), "| members", [m["forms"][:2] for m in s["members"]][:8], "| claim sets", s["claim_sets"][:4])
