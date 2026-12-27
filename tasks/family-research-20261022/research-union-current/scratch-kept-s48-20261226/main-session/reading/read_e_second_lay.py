"""Reading (e): the second lay (the fitting's page, ninth note), each trade day its own. For each shape of his and each way out: his form of the count, the form
of claim W-4, and over the 204 forms of the count: how many stood above zero and how many made more than his form, on each trade day and on all three; the range
of reading (i) with the mark across the forms (claim W-5). Then E3 (a), and the stacks above zero on all three trade days in both readings (whole, in the lay's
order; FOUND AFTER THEIR SUMS WERE SEEN). Reads the walk's files of the second lay only. Nothing is ranked."""
import json, sys
from pathlib import Path
import pandas as pd, pyarrow.parquet as pq
import walkread as W

OUT = Path("/home/user/out/s48")
D3 = {"2023-10-02": "02", "2023-10-03": "03", "2023-10-17": "17"}
S = {}
for d in W.DAYS:
    n = d.replace("-", "")
    t = pq.read_table(OUT / f"second-lay-{n}" / f"research-fitting-walk-stacks-second-lay-{n}.parquet").to_pandas()
    t["k"] = t["key"].map(lambda s: json.dumps(json.loads(s)))
    S[d] = t.set_index("k", drop=False)
print({d: (len(S[d]), int(S[d].trades.sum())) for d in W.DAYS}, "(stacks walked, trade lines)")
ref = S["2023-10-02"]
HISF, W4 = list(W.HIS), ["line60", "fall_into_the_low_at_0_8", "its last side, kept through zero"]
F60, PUSH9, C14 = "the flips of line60", ["push", "line60", "the_mean_of_the_four", 9], ["flip against", "line60", "the_mean_of_the_four", 9]
SHAPES = [("his flip stack", [F60], [PUSH9], ["b3"]), ("his higher-low stack", ["higher, under the low"], [], ["b2", "b3"]), ("the five kinds", list(W.FIVE), [], [])]
COUNTS = sorted({(r.count_line, r.count_form, r.count_read_as) for r in ref.itertuples() if r.count_line and r.count_line == r.count_line and r.count_form})
COUNTS = [list(c) for c in COUNTS if c[0] in ("line20", "line60")]
print(len(COUNTS), "forms of the count in the lay")
FIG = [("om", "sum_own_with_the_open_mark"), ("oc", "sum_own"), ("am", "sum_across_with_the_open_mark"), ("ac", "sum_across")]


def row(d, starts, count, layers, way):
    k = json.dumps([starts, count, layers, way, False])
    return S[d].loc[k] if k in S[d].index else None


def said(r):
    return "not walked" if r is None else f"tr {r.trades:>5} (i)m {r.sum_own_with_the_open_mark:+6.0f} cl {r.sum_own:+6.0f} (ii)m {r.sum_across_with_the_open_mark:+6.0f} cl {r.sum_across:+6.0f}"


rows = []
for name, starts, layers, bails in SHAPES:
    ways = [["turning"]] + [[b, "turning"] for b in bails] + [[b, "turning", C14] for b in bails] + ([["turning", C14]] if not bails else []) + [[x, "turning"] for x in ("x1", "x2", "x3p", "x3q", "j1", "j2")]
    for way in ways:
        wname = json.dumps(way).replace(json.dumps(C14), "C14")
        print("=" * 175)
        print(f"{name} | way out {wname}")
        his = {d: row(d, starts, HISF, layers, way) for d in W.DAYS}
        w4 = {d: row(d, starts, W4, layers, way) for d in W.DAYS}
        print("   his form of the count:           " + " | ".join(f"{D3[d]}: {said(his[d])}" for d in W.DAYS))
        print("   the count on our low at 0.8:     " + " | ".join(f"{D3[d]}: {said(w4[d])}" for d in W.DAYS))
        so = lambda col: " ".join(f"{D3[d]} {'SO' if w4[d][col] > his[d][col] else 'NOT SO'}" for d in W.DAYS)
        print(f"   W-4 (said of 2023-10-02; the other two beside): with the mark: {so('sum_own_with_the_open_mark')} | closed: {so('sum_own')}")
        tab = []
        for c in COUNTS:
            rr = {d: row(d, starts, c, layers, way) for d in W.DAYS}
            if any(v is None for v in rr.values()):
                continue
            e = {"shape": name, "way": wname, "count": json.dumps(c)}
            for d in W.DAYS:
                e[f"tr_{D3[d]}"] = rr[d].trades
                for short, col in FIG:
                    e[f"{short}_{D3[d]}"] = rr[d][col]
                    e[f"more_{short}_{D3[d]}"] = rr[d][col] > his[d][col]
            tab.append(e)
        t = pd.DataFrame(tab)
        rows.append(t)
        for short, label in (("om", "(i) with the mark"), ("oc", "(i) closed"), ("am", "(ii) with the mark"), ("ac", "(ii) closed")):
            pos = [(t[f"{short}_{x}"] > 0) for x in ("02", "03", "17")]
            more = [t[f"more_{short}_{x}"] for x in ("02", "03", "17")]
            print(f"   of {len(t)} forms, {label:<19}: above zero 02 {int(pos[0].sum()):>3} | 03 {int(pos[1].sum()):>3} | 17 {int(pos[2].sum()):>3} | all three {int((pos[0] & pos[1] & pos[2]).sum()):>3}"
                  f"   ; more than his form 02 {int(more[0].sum()):>3} | 03 {int(more[1].sum()):>3} | 17 {int(more[2].sum()):>3} | all three {int((more[0] & more[1] & more[2]).sum()):>3}"
                  f"   ; lowest to highest 02 {t[f'{short}_02'].min():+.0f} to {t[f'{short}_02'].max():+.0f} | 03 {t[f'{short}_03'].min():+.0f} to {t[f'{short}_03'].max():+.0f} | 17 {t[f'{short}_17'].min():+.0f} to {t[f'{short}_17'].max():+.0f}")
A = pd.concat(rows, ignore_index=True)
A.to_parquet(OUT / "second-lay-table.parquet")

print("=" * 175)
print("W-5: the range of reading (i) with the mark across the forms (highest less lowest), under x1, x3p and j1 against held to the turning alone")
for name, *_ in SHAPES:
    t = A[A["shape"] == name]
    held = t[t.way == json.dumps(["turning"])]
    for x in ("x1", "x3p", "j1"):
        u = t[t.way == json.dumps([x, "turning"])]
        cells = []
        for dd in ("02", "03", "17"):
            a, b = held[f"om_{dd}"].max() - held[f"om_{dd}"].min(), u[f"om_{dd}"].max() - u[f"om_{dd}"].min()
            cells.append(f"{dd}: held {a:.0f}, under {x} {b:.0f} {'SO' if b < a else 'NOT SO'}")
        print(f"   {name:<22} " + " | ".join(cells))

print("=" * 175)
print("E3 (a): THE COUNT ALONE, HELD, ON THE 20-SECOND LINE (102 stacks)")
ta = []
for c in COUNTS:
    if c[0] != "line20":
        continue
    rr = {d: row(d, ["the flips of line20"], c, [["came over"]], ["turning"]) for d in W.DAYS}
    if any(v is None for v in rr.values()):
        continue
    e = {"count": json.dumps(c[1:])}
    for d in W.DAYS:
        e[f"tr_{D3[d]}"] = rr[d].trades
        for short, col in FIG:
            e[f"{short}_{D3[d]}"] = rr[d][col]
    ta.append(e)
ta = pd.DataFrame(ta)
for short, label in (("om", "(i) with the mark"), ("oc", "(i) closed"), ("am", "(ii) with the mark"), ("ac", "(ii) closed")):
    pos = [(ta[f"{short}_{x}"] > 0) for x in ("02", "03", "17")]
    print(f"   of {len(ta)} forms, {label:<19}: above zero 02 {int(pos[0].sum()):>3} | 03 {int(pos[1].sum()):>3} | 17 {int(pos[2].sum()):>3} | all three {int((pos[0] & pos[1] & pos[2]).sum()):>3}"
          f"   ; lowest to highest 02 {ta[f'{short}_02'].min():+.0f} to {ta[f'{short}_02'].max():+.0f} | 03 {ta[f'{short}_03'].min():+.0f} to {ta[f'{short}_03'].max():+.0f} | 17 {ta[f'{short}_17'].min():+.0f} to {ta[f'{short}_17'].max():+.0f}")
show = lambda e: " | ".join(f"{x}: tr {e[f'tr_{x}']:>5} (i)m {e[f'om_{x}']:+5.0f} cl {e[f'oc_{x}']:+5.0f} (ii)m {e[f'am_{x}']:+5.0f} cl {e[f'ac_{x}']:+5.0f}" for x in ("02", "03", "17"))
print("   every form above zero on all three trade days in reading (ii), with the mark and closed:")
for e in ta[(ta.am_02 > 0) & (ta.am_03 > 0) & (ta.am_17 > 0) & (ta.ac_02 > 0) & (ta.ac_03 > 0) & (ta.ac_17 > 0)].to_dict("records"):
    print(f"      {e['count']:<62} {show(e)}")
print("   the 20-second line's form at his setting (the mean of the four at 0.9), both readings of its side:")
for e in ta[ta["count"].str.contains("the_mean_of_the_four_at_0_9")].to_dict("records"):
    print(f"      {e['count']:<62} {show(e)}")

print("=" * 175)
both = A[(A.am_02 > 0) & (A.am_03 > 0) & (A.am_17 > 0) & (A.ac_02 > 0) & (A.ac_03 > 0) & (A.ac_17 > 0)]
print(f"E3 (b): ABOVE ZERO ON ALL THREE TRADE DAYS IN READING (ii), WITH THE MARK AND CLOSED: {len(both)} of {len(A)} stacks (found after their sums were seen). By shape and way out:")
print(both.groupby(["shape", "way"]).size().to_string())
if "--whole" in sys.argv:
    for e in both.to_dict("records"):
        print(f"   {e['shape']:<22} {e['way']:<28} {e['count']:<72} {show(e)}")
