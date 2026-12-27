"""THE THIRD LAY, PART 6 OF ITS ONE READING, SAID MORE CLOSELY (the same placed files, nothing walked): on each of the nineteen bases, the single layers whose
stack TAKES TRADES ON ALL THREE TRADE DAYS and stands ABOVE ZERO IN READING (ii) WITH THE MARK ON ALL THREE (read_i counted a layer that takes no trade as "at or
above zero"; here it is not). Beside each: both readings, closed and with the mark; how many of the nineteen bases it does so on. A SEARCH among about 900 layers a
base: each of these HAS BEEN FITTED. Nothing ranked; the order is the layer's words. argv: the third lay's file of stacks."""
import collections
import json
import sys

import walkread as W
from root import fitting_walk as P
from root import swing_fitting as SF

S = json.load(open(sys.argv[1]))
T, KEPT, HIS = P.TURNING, P.HIS, P.HIS_COUNT
LOW8 = ("line60", "fall_into_the_low_at_0_8", KEPT)
M7 = ("line60", f"{SF.MEAN}_at_0_7", KEPT)
CN = {HIS: "HIS count", LOW8: "the count on OUR LOW", M7: "the count at 0.7"}
F60, UL, FIVE, PUSH, C14 = P.F60, P.UNDER_THE_LOW, list(P.FIVE), P.BIG_PUSH, P.BIG_AGAINST
FIG = ["sum_own_with_the_open_mark", "sum_own", "sum_across_with_the_open_mark", "sum_across"]
TAB = {d: W.stacks(d, "third-lay").set_index("key", drop=False) for d in W.DAYS}


def tup(x):
    return tuple(tup(i) for i in x) if isinstance(x, list) else x


def key(starts, count, layers, way, prove=False):
    return P.key_of(P.spec(list(starts), tuple(count) if count else None, [tuple(l) for l in layers], tuple(tup(p) if isinstance(p, list) else p for p in way), prove))


def fig(k):
    return [(int(TAB[d].loc[k].trades),) + tuple(float(TAB[d].loc[k][c]) for c in FIG) for d in W.DAYS]


def line(f):
    return " | ".join(f"tr {t:>4} (i) {a:+5.0f}/{b:+5.0f} (ii) {c:+5.0f}/{e:+5.0f}" for t, a, b, c, e in f)


def lw(l):
    if l[0] == "member":
        return f"{l[1]} = {l[2]}"
    if l[0] == "last flip at or above":
        return f"the last flip of {l[1]} at or above 0.{l[3]} in {l[2]}: {l[4]}"
    if l[0] == "push":
        return f"it ended a push at or above 0.{l[3]} in {l[2]} on {l[1]}"
    if l[0] == "brought":
        return f"{l[2]} brought the flip of {l[1]}"
    return " ".join(str(x) for x in l)


def ww(way):
    return " + ".join(p if isinstance(p, str) else "his next big flip against" for p in way)


SHAPE = {"flip": ("his flip stack", [F60], [PUSH]), "UL": ("his higher-low stack", [UL], []), "FIVE": ("the five kinds together", FIVE, [])}
BASES = [("flip", LOW8, (T,)), ("flip", LOW8, ("b3", T)), ("UL", LOW8, (T,)), ("FIVE", LOW8, (T,)), ("FIVE", M7, (T,))]
for count in (HIS, LOW8):
    BASES += [("UL", count, (x, T)) for x in ("x1", "x2", "x3p")] + [("UL", count, ("b3", T, C14))]
    BASES += [("FIVE", count, ("x2", T)), ("FIVE", count, (T, C14)), ("flip", count, ("b3", T, C14))]
F = collections.defaultdict(dict)
for o in S:
    if not o["why"].startswith("G3") or o["prove"]:
        continue
    for bi, (sh, count, way) in enumerate(BASES):
        name, starts, layers = SHAPE[sh]
        if o["starts"] == list(starts) and tuple(o["count"]) == count and tup(o["out"]) == tuple(way) and len(o["layers"]) == len(layers) + 1:
            extra = [tup(l) for l in o["layers"] if tup(l) not in [tup(x) for x in layers]]
            if len(extra) == 1:
                F[bi][extra[0]] = fig(key(o["starts"], o["count"], o["layers"], o["out"], False))
up = collections.defaultdict(list)          # layer -> bases where it trades on all three and (ii) with the mark is above zero on all three
both = collections.defaultdict(list)        # the same, and (i) with the mark above the base's on all three
for bi in range(len(BASES)):
    sh, count, way = BASES[bi]
    fb = fig(key(SHAPE[sh][1], count, SHAPE[sh][2], way))
    for l, f in F[bi].items():
        if all(x[0] > 0 for x in f) and all(x[3] > 0 for x in f):
            up[l].append(bi + 1)
            if all(f[i][1] > fb[i][1] for i in range(3)):
                both[l].append(bi + 1)
print(__doc__)
for bi in range(len(BASES)):
    sh, count, way = BASES[bi]
    fb = fig(key(SHAPE[sh][1], count, SHAPE[sh][2], way))
    here = sorted((l for l in F[bi] if bi + 1 in up[l]), key=lw)
    print("-" * 200)
    print(f"BASE {bi + 1:>2}: {SHAPE[sh][0]} | {CN[count]} | {ww(way)}   ({len(F[bi])} single layers; trading on all three and above zero in (ii) with the mark on all three: {len(here)};"
          f" of those, (i) with the mark also above the base's on all three, marked *: {sum(bi + 1 in both[l] for l in here)})")
    print(f"      {'the base as it stands':<104}: {line(fb)}")
    for l in here:
        print(f"    {'*' if bi + 1 in both[l] else ' '} {lw(l):<104}: {line(F[bi][l])}   on bases {up[l]}")
print("=" * 200)
print("ACROSS THE BASES 6 TO 18 (the thirteen that stood below zero in reading (ii) on at least one trade day): a layer that trades on all three trade days and stands above zero in (ii) with the mark on all three, by how many of those bases:")
c = {l: [b for b in v if 6 <= b <= 18] for l, v in up.items()}
c = {l: v for l, v in c.items() if v}
print("   layers:", len(c), "; by how many bases:", ", ".join(f"{n}: {k}" for n, k in sorted(collections.Counter(len(v) for v in c.values()).items())))
for l in sorted(c, key=lambda l: (-len(c[l]), lw(l))):
    if len(c[l]) >= 2:
        print(f"   {len(c[l])} bases {str(c[l]):<28} {lw(l)}")
print("   (the layers on one base only are in the lists above)")
