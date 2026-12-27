"""Reading (a): his lattice E1 (a), said layer by layer. For each of his four layers (the count; the dipole's side; "it ended a big push"; "a fresh trade
brought it"): over the 12 pairs of a start and a bail and the 8 sets of the other three layers (96 pairs of stacks that differ by that one layer alone), on how
many the stack WITH the layer made more, the same, less than the one without, each trade day its own, both readings, with the mark and closed. Then every
stack's reading (i) with the mark and closed in one table per trade day (rows: start and bail; columns: the 16 sets of layers). Reads the placed first lays."""
import json
from itertools import combinations
import walkread as W

S = {d: W.stacks(d) for d in W.DAYS}
F60 = "the flips of line60"
STARTS = [[F60]] + [[k] for k in W.FIVE]
PUSH, FRESH, DIP = ["push", "line60", "the_mean_of_the_four", 9], ["brought", "line60", "a trade"], ["dipole"]
LAYERS = {"count": "count", "dipole": DIP, "push": PUSH, "fresh": FRESH}
ORDER = ["count", "dipole", "push", "fresh"]


def key(starts, b, chosen):
    has = "count" in chosen
    layers = sorted([LAYERS[c] for c in chosen if c != "count"], key=json.dumps)
    return json.dumps([starts, list(W.HIS) if has else None, layers, [b, "turning"] if has else [b], False])


def get(d, starts, b, chosen):
    k = key(starts, b, chosen)
    if k in S[d].index:
        return S[d].loc[k]
    for kk in S[d].index:                      # the files keep a stack's layers in the order it was laid in
        j = json.loads(kk)
        if j[0] == starts and (j[1] is not None) == ("count" in chosen) and sorted(map(json.dumps, j[2])) == sorted(json.dumps(LAYERS[c]) for c in chosen if c != "count") and j[3][0] == b and len(j[3]) == (2 if "count" in chosen else 1) and not j[4] and (j[1] is None or j[1] == list(W.HIS)):
            return S[d].loc[kk]
    return None


SETS = [c for r in range(5) for c in combinations(ORDER, r)]
FIG = [("(i) with the mark", "sum_own_with_the_open_mark"), ("(i) closed", "sum_own"), ("(ii) with the mark", "sum_across_with_the_open_mark"), ("(ii) closed", "sum_across")]
missing = 0
for layer in ORDER:
    print("=" * 150)
    print(f"THE LAYER: {layer}. Stacks with it against the same stack without it (12 pairs of a start and a bail x 8 sets of the other three layers)")
    others = [c for c in ORDER if c != layer]
    for label, col in FIG:
        cells = []
        for d in W.DAYS:
            more = same = less = 0
            for starts in STARTS:
                for b in ("b2", "b3"):
                    for r in range(4):
                        for rest in combinations(others, r):
                            a, z = get(d, starts, b, tuple(rest) + (layer,)), get(d, starts, b, tuple(rest))
                            if a is None or z is None:
                                missing += 1
                                continue
                            more += a[col] > z[col]; same += a[col] == z[col]; less += a[col] < z[col]
            cells.append(f"{d[-2:]}: more {more:>2} same {same:>2} less {less:>2}")
        print(f"   {label:<19} " + " | ".join(cells))
print("pairs not found in the files:", missing)
for d in W.DAYS:
    for label, col in FIG[:2]:
        print("=" * 150)
        print(f"TRADE DAY {d}, reading {label}: rows a start and a bail; columns the set of his layers (c count, d dipole, p big push, f fresh trade; - none)")
        print(" " * 40 + " ".join(f"{''.join(x[0] for x in s) or '-':>5}" for s in SETS))
        for starts in STARTS:
            for b in ("b2", "b3"):
                vals = []
                for s in SETS:
                    r = get(d, starts, b, s)
                    vals.append("   na" if r is None else f"{r[col]:+5.0f}")
                print(f"   {starts[0][:30]:<30} {b:<5} " + " ".join(vals))
        print(" " * 31 + "trades  " + " ".join(f"{''.join(x[0] for x in s) or '-':>5}" for s in SETS))
        for starts in STARTS:
            for b in ("b3",):
                print(f"   {starts[0][:30]:<30} {b:<5} " + " ".join("   na" if get(d, starts, b, s) is None else f"{get(d, starts, b, s).trades:>5}" for s in SETS))
