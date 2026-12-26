"""S10 in every form of the count, one trade day: the starts whose count of flips of the 60-second line is with the trade at the
origin (group 'above zero'), a row for each cell, form and way out, written whole to a csv; a line a form is printed for the
cells and ways named. Nothing is ranked; no form is set over another."""
import sys, glob, re
import pyarrow.parquet as pq, pyarrow as pa, pyarrow.compute as pc, pandas as pd
day = sys.argv[1]
cells = sys.argv[2].split(";")
ways = sys.argv[3].split(";")
d = f"/home/user/out/s46/counts/{day}/"
P = "origin_line60_flips_with_less_against_"
parts = []
for f in sorted(glob.glob(d + f"research-fitting-counts-starts-{day}-part*.parquet")):
    t = pq.read_table(f, filters=[("lay", "=", "A"), ("by", "=", "sign"), ("group", "=", "above zero")])
    m = pc.starts_with(pc.cast(t["members"], pa.string()), P)
    parts.append(t.filter(m))
t = pa.concat_tables(parts).to_pandas()
for c in ("cell", "members", "way_out", "side_above", "side_below"):
    t[c] = t[c].astype(str)
t["form"] = t["members"].str[len(P):]
t["way"] = [re.sub(r" \(line60_.*?\)", "", w).replace("the count turning", "TURN").replace("the first of ", "1st ").replace(" and TURN", "+TURN").replace("bail 2, the way back in, then TURN", "b2>back in>TURN") for w in t["way_out"]]
t = t[~t["way"].str.contains("less x1|what came")]
for i, n in ((0, "min"), (1, "t1"), (3, "t3"), (5, "t5"), (7, "t7"), (9, "t9"), (10, "max")):
    t["own_" + n] = [s[i] if k > 0 else None for s, k in zip(t["spread_own"], t["spread_own_lines"])]
keep = ["cell", "form", "way", "lines", "lines_of_the_cell_laid", "n_00", "n_01", "n_02", "n_03", "n_04", "n_05", "n_06", "n_07", "n_08", "above_by_more_than_the_gap", "distinct_closing_ticks", "distinct_origins", "runs",
        "own_min", "own_t1", "own_t3", "own_t5", "own_t7", "own_t9", "own_max", "spread_seconds", "side_above", "side_below"]
out = t[keep].rename(columns=dict(n_00="above", n_01="unchanged", n_02="below", n_03="open", n_04="no_own_quote", n_05="closed_at_origin", n_06="no_life", n_07="no_start", n_08="count_not_with"))
out["seconds_t5"] = [s[5] for s in out["spread_seconds"]]; out["seconds_t9"] = [s[9] for s in out["spread_seconds"]]; out["seconds_max"] = [s[10] for s in out["spread_seconds"]]
out = out.drop(columns=["spread_seconds"])
out.to_csv(f"/home/user/out/s46/reading/s10-all-forms-{day}.csv", index=False)
print(day, "rows written", len(out), "forms", out["form"].nunique(), "cells", out["cell"].nunique())
def order(f):
    m = re.match(r"(.*)_at_(\d)_(\d)$", f)
    return (m.group(1), int(m.group(2)) * 10 + int(m.group(3))) if m else ("", 0) if f == "every_flip" else (f.replace("_weighted", ""), 99)
for cell in cells:
    print(f"\n{cell}   (for each way: above/unchanged/below/open  [distinct closing ticks]  own-quote change min..t5..max)")
    u = out[out["cell"] == cell]
    for form in sorted(u["form"].unique(), key=order):
        v = u[u["form"] == form].set_index("way")
        if not len(v):
            continue
        line = f"  {form:38s} n={int(v['lines'].iloc[0]):5d}"
        for w in ways:
            if w in v.index:
                r = v.loc[w]
                sp = f"{r['own_min']:.0f}..{r['own_t5']:.0f}..{r['own_max']:.0f}" if pd.notna(r["own_min"]) else "-"
                line += f" | {w}: {r['above']}/{r['unchanged']}/{r['below']}/{r['open']} [{r['distinct_closing_ticks']}] {sp}"
        print(line)
