"""A claim set that ends in a tenth, one trade day: for each cell and each word of the first member(s), the lines above/below
(what came under one way out) at tenth 0 ... 9 of the last member, on one line. Reads the stored first lays only; nothing ranked.
argv: day table lay members(substring) way read_from(substring) word(substring of the group's words, '' for all)"""
import sys, glob, collections
import pyarrow.parquet as pq, pyarrow as pa
day, table, lay, members, way, read, word = sys.argv[1:8]
d = f"/home/user/out/s46/counts/{day}/"
t = pa.concat_tables([pq.read_table(f, filters=[("lay", "=", lay), ("way_out", "=", way)]) for f in sorted(glob.glob(d + f"research-fitting-counts-{table}-{day}-part*.parquet"))]).to_pandas()
for c in ("cell", "members", "by", "group", "read_from", "side_above", "side_below"):
    t[c] = t[c].astype(str)
t = t[t["members"].str.contains(members, regex=False) & t["read_from"].str.contains(read, regex=False) & t["by"].str.endswith("tenth")]
print(day, table, lay, "| way out:", way, "| read from:", read or "any", "| each tenth: above/below (slid side of above, a=above every slid count, b=below, i=inside), then [distinct closing ticks]")
for m, u in t.groupby("members", sort=False):
    print("\n" + m.replace("line60_", "").replace("_old_stretch", ""))
    rows = collections.defaultdict(dict)
    for _, r in u.iterrows():
        g = r["group"]
        w, tn = (g.rsplit(" & ", 1) if " & " in g else ("", g))
        if word not in w or not tn.startswith("tenth"):
            continue
        rows[(r["cell"], w)][int(tn.split()[1])] = f"{r['n_00']}/{r['n_02']}{r['side_above'][0]}[{r['distinct_closing_ticks']}]"
    for (cell, w), v in sorted(rows.items()):
        print(f"  {cell:36s} {w[:40]:40s} " + "  ".join(v.get(i, "-") for i in range(10)))
