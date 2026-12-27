"""Reading (f): what each of the two readings shows, over every stack walked on all three trade days (a stack is its key). Counts only, then the stacks that
stood above zero on all three trade days in reading (ii), written whole (they were FOUND AFTER THEIR SUMS WERE SEEN: said so wherever they are used)."""
import json
import pandas as pd
import walkread as W

S = {d: W.stacks(d) for d in W.DAYS}
keys = set(S["2023-10-02"].k) & set(S["2023-10-03"].k) & set(S["2023-10-17"].k)
print("stacks walked:", {d: len(S[d]) for d in W.DAYS}, "| walked on all three trade days (same key):", len(keys))
rows = []
for k in keys:
    r = {d: S[d].loc[k] for d in W.DAYS}
    if any(bool(r[d].known_only_afterwards) for d in W.DAYS):
        continue
    row = {"key": k, "yard": bool(r["2023-10-02"].a_yardstick)}
    for d in W.DAYS:
        n = d[-2:]
        row[f"tr_{n}"] = r[d].trades
        row[f"om_{n}"] = r[d].sum_own_with_the_open_mark
        row[f"oc_{n}"] = r[d].sum_own
        row[f"am_{n}"] = r[d].sum_across_with_the_open_mark
        row[f"ac_{n}"] = r[d].sum_across
    rows.append(row)
T = pd.DataFrame(rows)
T.to_parquet("/home/user/out/s48/all-stacks-three-days.parquet")
print("of them not known only afterwards:", len(T), "| yardsticks with no layer among them:", int(T.yard.sum()))
D = ("02", "03", "17")
def allpos(p):
    return (T[f"{p}_02"] > 0) & (T[f"{p}_03"] > 0) & (T[f"{p}_17"] > 0)
for p, name in (("om", "reading (i), with the open mark"), ("oc", "reading (i), closed trades"), ("am", "reading (ii), with the open mark"), ("ac", "reading (ii), closed trades")):
    print(f"  above zero on all three trade days, {name}: {int(allpos(p).sum())} of {len(T)}  | on each: " + " | ".join(f"{d}: {int((T[f'{p}_{d}'] > 0).sum())}" for d in D))
print()
print("BY HOW MANY TRADES A STACK TOOK (the most on any of the three trade days): how many stacks stood above zero on all three, in each reading (with the open mark)")
T["trmax"] = T[[f"tr_{d}" for d in D]].max(axis=1)
for lo, hi in ((0, 10), (11, 30), (31, 100), (101, 300), (301, 1000), (1001, 10**9)):
    t = T[(T.trmax >= lo) & (T.trmax <= hi)]
    a = t[(t.om_02 > 0) & (t.om_03 > 0) & (t.om_17 > 0)]
    b = t[(t.am_02 > 0) & (t.am_03 > 0) & (t.am_17 > 0)]
    print(f"  {lo:>5} to {hi if hi < 10**9 else 'more':>5} trades: {len(t):>5} stacks | (i) above zero on all three: {len(a):>5} | (ii) above zero on all three: {len(b):>5}")
print()
both = T[allpos("am") & allpos("ac")]
print(f"ABOVE ZERO ON ALL THREE TRADE DAYS IN READING (ii), WITH THE MARK AND CLOSED: {len(both)} stacks (found after their sums were seen, among {len(T)} looked at)")
for r in both.sort_values("key").to_dict("records"):
    s, c, l, w, p = json.loads(r["key"])
    print(f" starts {json.dumps(s)[:70]} | count {json.dumps(c) if c else 'none'} | layers {json.dumps(l)[:140]} | out {json.dumps(w)} | prove {p}")
    print("      " + " | ".join(f"{d}: tr {r[f'tr_{d}']:>4} (i)m {r[f'om_{d}']:+5.0f} cl {r[f'oc_{d}']:+5.0f} (ii)m {r[f'am_{d}']:+5.0f} cl {r[f'ac_{d}']:+5.0f}" for d in D))
onlym = T[allpos("am") & ~allpos("ac")]
print(f"\nABOVE ZERO ON ALL THREE IN READING (ii) WITH THE MARK, NOT CLOSED: {len(onlym)} stacks")
for r in onlym.sort_values("key").to_dict("records"):
    s, c, l, w, p = json.loads(r["key"])
    print(f" starts {json.dumps(s)[:70]} | count {json.dumps(c) if c else 'none'} | layers {json.dumps(l)[:140]} | out {json.dumps(w)} | prove {p}")
    print("      " + " | ".join(f"{d}: tr {r[f'tr_{d}']:>4} (i)m {r[f'om_{d}']:+5.0f} cl {r[f'oc_{d}']:+5.0f} (ii)m {r[f'am_{d}']:+5.0f} cl {r[f'ac_{d}']:+5.0f}" for d in D))
