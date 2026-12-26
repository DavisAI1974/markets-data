"""S10 read from the stored first lays of one trade day: the starts whose count of flips of the 60-second line is with the trade at
the origin (the member's group 'above zero'), in one form, under the count turning, each of the ten ways out, the first of each and
the count turning, and bail 2 then the way back in then the count turning. One line a cell and way out. Nothing is ranked."""
import sys, glob
import pyarrow.parquet as pq, pyarrow as pa, pyarrow.compute as pc
day, form = sys.argv[1], sys.argv[2]
d = f"/home/user/out/s46/counts/{day}/"
member = f"origin_line60_flips_with_less_against_{form}"
parts = []
for f in sorted(glob.glob(d + f"research-fitting-counts-starts-{day}-part*.parquet")):
    t = pq.read_table(f, filters=[("lay", "=", "A"), ("members", "=", member), ("by", "=", "sign")])
    parts.append(t)
t = pa.concat_tables(parts).to_pandas()
for c in ("cell", "group", "way_out", "read_from", "side_above", "side_below", "side_unchanged"):
    t[c] = t[c].astype(str)
print(day, member, "rows", len(t), "groups", t["group"].value_counts().to_dict())
order = (["the count turning"] + ["b1", "bq", "b2", "b3", "x1", "x2", "x3p", "x3q", "j1", "j2"])
def key(w):
    base = w.split(" (")[0]
    if base.startswith("the first of "):
        return 100 + order.index(base[len("the first of "):].split(" and ")[0])
    if base.startswith("bail 2"):
        return 300
    return order.index(base) if base in order else 400
short = dict(above="ab", below="be", inside="in")
for cell in sorted(t["cell"].unique()):
    for g in ("above zero", "below zero", "zero"):
        u = t[(t["cell"] == cell) & (t["group"] == g)]
        if not len(u):
            continue
        print(f"\n{cell} | count {g} | lines {int(u['lines'].iloc[0])} of {int(u['lines_of_the_cell_laid'].iloc[0])}")
        print("  way out                                 above unch below  open noq atOr noLf notW | >gap ticks orig runs | own: min t1 t3 t5 t7 t9 max | slid: above/below")
        for _, r in u.sort_values("way_out", key=lambda s: s.map(key)).iterrows():
            if key(r["way_out"]) >= 400:
                continue
            w = r["way_out"].replace(f" (line60_{form})", "").replace("the count turning", "TURN").replace("the first of ", "1st ").replace(" and TURN", "+TURN").replace("bail 2, the way back in, then TURN", "b2>back in>TURN")
            s = r["spread_own"]
            sp = "  ".join(f"{s[i]:.0f}" for i in (0, 1, 3, 5, 7, 9, 10)) if r["spread_own_lines"] > 0 else "-"
            print(f"  {w:38s} {r['n_00']:6d} {r['n_01']:4d} {r['n_02']:5d} {r['n_03']:5d} {r['n_04']:3d} {r['n_05']:4d} {r['n_06']:4d} {r['n_08']:4d} | {r['above_by_more_than_the_gap']:4d} {r['distinct_closing_ticks']:5d} {r['distinct_origins']:4d} {r['runs']:4d} | {sp} | {r['side_above'].split()[0]}/{r['side_below'].split()[0]}")
