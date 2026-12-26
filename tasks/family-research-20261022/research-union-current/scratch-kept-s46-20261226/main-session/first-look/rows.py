"""Rows of the stored first lays of one trade day, picked by lay, members and way out, printed one line a group: the lines by what
came. Reads only; nothing is ranked. argv: day table lay members(substring or exact with '=') way read_from(substring) [cells substring]"""
import sys, glob
import pyarrow.parquet as pq, pyarrow as pa
day, table, lay, members, way, read = sys.argv[1:7]
only = sys.argv[7] if len(sys.argv) > 7 else ""
d = f"/home/user/out/s46/counts/{day}/"
parts = [pq.read_table(f, filters=[("lay", "=", lay), ("way_out", "=", way)]) for f in sorted(glob.glob(d + f"research-fitting-counts-{table}-{day}-part*.parquet"))]
t = pa.concat_tables(parts).to_pandas()
for c in ("cell", "members", "by", "group", "read_from", "side_above", "side_below"):
    t[c] = t[c].astype(str)
t = t[(t["members"] == members[1:]) if members.startswith("=") else t["members"].str.contains(members, regex=False)]
t = t[t["read_from"].str.contains(read, regex=False) & t["cell"].str.contains(only, regex=False)]
print(day, table, lay, "| way out:", way, "| rows", len(t))
for (m, by, rf), u in t.groupby(["members", "by", "read_from"], sort=False):
    print(f"\nMEMBERS {m}  BY {by}  READ FROM {rf}")
    print("  cell | group :  lines | above unch below open | noq atOrigin noLife | apart: noStart notWith closedBefore never | >gap ticks origins runs | own min t1 t3 t5 t7 t9 max | slid above/below")
    for cell, v in u.groupby("cell", sort=True):
        for _, r in v.sort_values("group").iterrows():
            s = r["spread_own"]
            sp = " ".join(f"{s[i]:.0f}" for i in (0, 1, 3, 5, 7, 9, 10)) if r["spread_own_lines"] > 0 else "-"
            print(f"  {cell} | {r['group'][:70]:70s}: {r['lines']:5d} | {r['n_00']:5d} {r['n_01']:5d} {r['n_02']:5d} {r['n_03']:4d} | {r['n_04']:3d} {r['n_05']:4d} {r['n_06']:4d} | {r['n_07']:4d} {r['n_08']:4d} {r['n_09']:4d} {r['n_10']:4d} | {r['above_by_more_than_the_gap']:4d} {r['distinct_closing_ticks']:4d} {r['distinct_origins']:4d} {r['runs']:4d} | {sp} | {r['side_above'].split()[0]}/{r['side_below'].split()[0]}")
