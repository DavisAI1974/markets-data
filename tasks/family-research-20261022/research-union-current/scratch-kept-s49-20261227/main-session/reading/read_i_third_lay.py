"""THE ONE READING OF THE THIRD LAY (the fitting's page, tenth note, part E). It only READS the placed files of the three research trade days
(afterwards/swing-fitting/: the third lay; for part 8 the first lays). Each trade day its own; both readings of a trade side by side, each over
the closed trades and with the open trade's mark; nothing pooled, averaged or ranked; no stack is named over another; a sum is a stack's record.
Price steps, gross. A figure row is: 2023-10-02 | 2023-10-03 | 2023-10-17, each: trades, (i) with the mark / closed, (ii) with the mark / closed.
Run with PYTHONPATH=/home/user/Markets. argv: the third lay's file of stacks."""
import collections
import json
import sys

import walkread as W
from root import fitting_walk as P
from root import swing_fitting as SF

S = json.load(open(sys.argv[1]))
T, KEPT = P.TURNING, P.HIS
HIS = P.HIS_COUNT
LOW8 = ("line60", "fall_into_the_low_at_0_8", KEPT)
M7 = ("line60", f"{SF.MEAN}_at_0_7", KEPT)
CN = {HIS: "HIS count", LOW8: "the count on OUR LOW", M7: "the count at 0.7"}
F60, F20, UL, FIVE = P.F60, P.F20, P.UNDER_THE_LOW, list(P.FIVE)
PUSH, C14 = P.BIG_PUSH, P.BIG_AGAINST
FIG = ["sum_own_with_the_open_mark", "sum_own", "sum_across_with_the_open_mark", "sum_across"]
FN = ["(i) with the mark", "(i) closed", "(ii) with the mark", "(ii) closed"]
TAB = {d: W.stacks(d, "third-lay") for d in W.DAYS}
for d in W.DAYS:
    TAB[d] = TAB[d].set_index("key", drop=False)


def tup(x):
    return tuple(tup(i) for i in x) if isinstance(x, list) else x


def key(starts, count, layers, way, prove=False):
    return P.key_of(P.spec(list(starts), tuple(count) if count else None, [tuple(l) for l in layers], tuple(tup(p) if isinstance(p, list) else p for p in way), prove))


def rows(k):
    return [TAB[d].loc[k] for d in W.DAYS]


def fig(k):
    """[(trades, (i)m, (i)cl, (ii)m, (ii)cl)] for the three trade days."""
    return [(int(r.trades),) + tuple(float(r[c]) for c in FIG) for r in rows(k)]


def line(k):
    return " | ".join(f"tr {t:>4} (i) {a:+5.0f}/{b:+5.0f} (ii) {c:+5.0f}/{e:+5.0f}" for t, a, b, c, e in fig(k))


def slid(k, j=2):
    """The slid sums beside a stack, in figure j: how many slid sums stand above | at | below the stack's own, each trade day."""
    c = {0: "slid_own_with_the_open_mark", 1: "slid_own", 2: "slid_across_with_the_open_mark", 3: "slid_across"}[j]
    out = []
    for r in rows(k):
        out.append(f"{int(r[c + '_above'])}|{int(r[c + '_equal'])}|{int(r[c + '_below'])} of {int(r.slides_made)}" if r.slides_made else "none made")
    return " ; ".join(out)


def lw(l):
    l = tup(l)
    if l[0] == "member":
        return f"{l[1]} = {l[2]}"
    if l[0] == "last flip at or above":
        return f"the last flip of {l[1]} at or above 0.{l[4-1]} in {l[2]}: {l[4]}"
    if l[0] == "push":
        return f"it ended a push at or above 0.{l[3]} in {l[2]} on {l[1]}"
    if l[0] == "brought":
        return f"{l[2]} brought the flip of {l[1]}"
    return " ".join(str(x) for x in l)


def ww(way):
    return " + ".join(p if isinstance(p, str) else f"the next flip of {p[1]} at or above 0.{p[3]} in {p[2]}, against" for p in map(tup, way))


def so(v):
    return "SO" if v else "NOT SO"


out = []
pr = out.append
pr(__doc__)
SHAPE = {"flip": ("his flip stack", [F60], [PUSH]), "UL": ("his higher-low stack", [UL], []), "FIVE": ("the five kinds together", FIVE, [])}

# ============================================================================================================== 1. W-6
pr("=" * 170)
pr("1. W-6 (EXIT): on each shape held to the turning with the count on OUR LOW, the next flip of line60 at or above 0.8 in fall_into_the_low, against the trade, joined.")
pr("   SAID: the CLOSED sum is higher than without it on 2023-10-03 and on 2023-10-17, in reading (i) and in reading (ii). 2023-10-02 is shown beside.")
A8 = (P.FLIP_AGAINST, "line60", "fall_into_the_low", 8)
for sh in ("flip", "UL", "FIVE"):
    name, starts, layers = SHAPE[sh]
    b, w = key(starts, LOW8, layers, (T,)), key(starts, LOW8, layers, (T, A8))
    fb, fw = fig(b), fig(w)
    pr(f"   {name}")
    pr(f"      held to the turning          : {line(b)}")
    pr(f"      with the big flip against    : {line(w)}")
    pr("      closed (i): " + " | ".join(f"{d[5:]} {so(fw[i][2] > fb[i][2])} ({fw[i][2] - fb[i][2]:+.0f})" for i, d in enumerate(W.DAYS))
       + "   closed (ii): " + " | ".join(f"{d[5:]} {so(fw[i][4] > fb[i][4])} ({fw[i][4] - fb[i][4]:+.0f})" for i, d in enumerate(W.DAYS))
       + "   with the mark (i): " + " | ".join(f"{fw[i][1] - fb[i][1]:+.0f}" for i in range(3)) + "   (ii): " + " | ".join(f"{fw[i][3] - fb[i][3]:+.0f}" for i in range(3)))

# ============================================================================================================== 2. W-7
pr("=" * 170)
pr("2. W-7 (START, HOLD): the higher-low stack under the first of x1 and the turning; the layer `dipole_with_at_the_origin` is false.")
pr("   SAID: reading (ii) with the mark is higher than the base on all three trade days, with his count and with the count on our low.")
for count in (HIS, LOW8):
    b = key([UL], count, [], ("x1", T))
    pr(f"   {CN[count]}")
    pr(f"      the base                               : {line(b)}")
    for word in ("false", "true"):
        k = key([UL], count, [("member", "dipole_with_at_the_origin", word)], ("x1", T))
        fb, fk = fig(b), fig(k)
        pr(f"      dipole_with_at_the_origin = {word:<5}      : {line(k)}")
        pr(f"          (ii) with the mark against the base: " + " | ".join(f"{d[5:]} {so(fk[i][3] > fb[i][3])} ({fk[i][3] - fb[i][3]:+.0f})" for i, d in enumerate(W.DAYS))
           + f"   slid sums above|at|below its own, (ii) with the mark: {slid(k)}")

# ============================================================================================================== 3. W-8
pr("=" * 170)
pr("3. W-8 (START): the rule `prove` on the higher-low stack under the first of x1, of x2, of x3p and the turning.")
pr("   SAID: reading (ii) with the mark is higher than the base on all three trade days, on each of the six bases.")
for count in (HIS, LOW8):
    for x in ("x1", "x2", "x3p"):
        b, k = key([UL], count, [], (x, T)), key([UL], count, [], (x, T), True)
        fb, fk = fig(b), fig(k)
        pr(f"   {CN[count]}, {x}")
        pr(f"      the base    : {line(b)}")
        pr(f"      with prove  : {line(k)}   passed over by prove: " + " | ".join(str(int(r.passed_over_by_prove)) for r in rows(k)))
        pr("          (ii) with the mark: " + " | ".join(f"{d[5:]} {so(fk[i][3] > fb[i][3])} ({fk[i][3] - fb[i][3]:+.0f})" for i, d in enumerate(W.DAYS))
           + "   (i) with the mark: " + " | ".join(f"{fk[i][1] - fb[i][1]:+.0f}" for i in range(3)))

# ============================================================================================================== 4. G1
pr("=" * 170)
pr("4. G1: the next flip against the trade joined to the way out, big by each standing at 0.7, 0.8, 0.9 on each line. Every stack, beside the same stack as it stands.")
AGAINST = [(P.FLIP_AGAINST, ln, s, t) for ln in SF.LINES for s in SF.STANDINGS for t in (7, 8, 9)]
G1SUM = []
for sh, bails in (("flip", [(), ("b3",)]), ("UL", [(), ("b2",), ("b3",)]), ("FIVE", [()])):
    name, starts, layers = SHAPE[sh]
    for count in (HIS, LOW8, M7):
        for bl in bails:
            b = key(starts, count, layers, bl + (T,))
            fb = fig(b)
            pr(f"   {name} | {CN[count]} | {ww(bl + (T,))}")
            pr(f"      {'as it stands':<62}: {line(b)}")
            more = [[0, 0, 0, 0] for _ in range(4)]
            zero = [[0, 0, 0, 0] for _ in range(4)]
            for a in AGAINST:
                k = key(starts, count, layers, bl + (T, a))
                fk = fig(k)
                pr(f"      {'against: ' + a[1] + ' ' + a[2] + ' 0.' + str(a[3]):<62}: {line(k)}")
                for j in range(4):
                    m = [fk[i][j + 1] > fb[i][j + 1] for i in range(3)]
                    z = [fk[i][j + 1] > 0 for i in range(3)]
                    for i in range(3):
                        more[j][i] += m[i]
                        zero[j][i] += z[i]
                    more[j][3] += all(m)
                    zero[j][3] += all(z)
            for j in range(4):
                pr(f"      of 30, {FN[j]:<18}: more than as it stands 02 {more[j][0]:>2} | 03 {more[j][1]:>2} | 17 {more[j][2]:>2} | all three {more[j][3]:>2}   ; above zero 02 {zero[j][0]:>2} | 03 {zero[j][1]:>2} | 17 {zero[j][2]:>2} | all three {zero[j][3]:>2}"
                   f"   (as it stands: {fb[0][j+1]:+.0f} | {fb[1][j+1]:+.0f} | {fb[2][j+1]:+.0f})")

# ============================================================================================================== 5. G2
pr("=" * 170)
pr("5. G2: our starts added to his flips of line60, with and without his big push. Every stack.")
SN = [("his flips of line60", [F60]), ("his flips + higher, under the low", [F60, UL]), ("his flips + the five kinds", [F60] + FIVE),
      ("his flips + the flips of line20", [F60, F20]), ("his flips + the flips of line20 + the five kinds", [F60, F20] + FIVE)]
for count in (HIS, LOW8, M7):
    for layers in ([PUSH], []):
        for way in ((T,), ("b3", T), ("b3", T, C14)):
            pr(f"   {CN[count]} | {'with his big push' if layers else 'without his big push'} | {ww(way)}")
            for sn, starts in SN:
                pr(f"      {sn:<52}: {line(key(starts, count, layers, way))}")

# ============================================================================================================== 6. G3
pr("=" * 170)
pr("6. G3: ONE MORE LAYER on each of nineteen bases. A SEARCH: about 900 single layers a base, on three trade days. A layer that stands far from its base HAS BEEN FITTED.")
BASES = [("flip", LOW8, (T,)), ("flip", LOW8, ("b3", T)), ("UL", LOW8, (T,)), ("FIVE", LOW8, (T,)), ("FIVE", M7, (T,))]
for count in (HIS, LOW8):
    BASES += [("UL", count, (x, T)) for x in ("x1", "x2", "x3p")] + [("UL", count, ("b3", T, C14))]
    BASES += [("FIVE", count, ("x2", T)), ("FIVE", count, (T, C14)), ("flip", count, ("b3", T, C14))]
by_base = collections.defaultdict(list)          # base index -> [(layer, key)]
for o in S:
    if not o["why"].startswith("G3") or o["prove"]:
        continue
    for bi, (sh, count, way) in enumerate(BASES):
        name, starts, layers = SHAPE[sh]
        if o["starts"] == list(starts) and tuple(o["count"]) == count and tup(o["out"]) == tuple(way) and len(o["layers"]) == len(layers) + 1:
            extra = [tup(l) for l in o["layers"] if tup(l) not in [tup(x) for x in layers]]
            if len(extra) == 1:
                by_base[bi].append((extra[0], key(o["starts"], o["count"], o["layers"], o["out"], False)))
carry = {j: collections.defaultdict(list) for j in range(4)}      # figure -> layer -> [base index where it makes all three trade days more than the base]
level = collections.defaultdict(list)                              # layer -> [base index where reading (ii) with the mark is at or above zero on all three]
for bi, (sh, count, way) in enumerate(BASES):
    name, starts, layers = SHAPE[sh]
    b = key(starts, count, layers, way)
    fb = fig(b)
    pr("-" * 170)
    pr(f"   BASE {bi + 1:>2}: {name} | {CN[count]} | {ww(way)}")
    pr(f"      the base as it stands: {line(b)}")
    L = by_base[bi]
    pr(f"      single layers laid on it: {len(L)}")
    F = {l: fig(k) for l, k in L}
    KEY = dict(L)
    for j in range(4):
        m = [sum(F[l][i][j + 1] > fb[i][j + 1] for l in F) for i in range(3)]
        a = [l for l in F if all(F[l][i][j + 1] > fb[i][j + 1] for i in range(3))]
        z = [sum(F[l][i][j + 1] > 0 for l in F) for i in range(3)]
        za = sum(all(F[l][i][j + 1] > 0 for i in range(3)) for l in F)
        lo = [min(F[l][i][j + 1] for l in F) for i in range(3)]
        hi = [max(F[l][i][j + 1] for l in F) for i in range(3)]
        pr(f"      {FN[j]:<18}: base {fb[0][j+1]:+5.0f} | {fb[1][j+1]:+5.0f} | {fb[2][j+1]:+5.0f} ; layers that make it more: 02 {m[0]:>3} | 03 {m[1]:>3} | 17 {m[2]:>3} | all three {len(a):>3}"
           f" ; above zero: 02 {z[0]:>3} | 03 {z[1]:>3} | 17 {z[2]:>3} | all three {za:>3} ; lowest to highest 02 {lo[0]:+.0f} to {hi[0]:+.0f} | 03 {lo[1]:+.0f} to {hi[1]:+.0f} | 17 {lo[2]:+.0f} to {hi[2]:+.0f}")
        for l in a:
            carry[j][l].append(bi + 1)
    lev = [l for l in F if all(F[l][i][3] >= 0 for i in range(3))]
    for l in lev:
        level[l].append(bi + 1)
    both = [l for l in F if all(F[l][i][3] > fb[i][3] for i in range(3)) and all(F[l][i][1] > fb[i][1] for i in range(3))]
    pr(f"      THE LAYERS THAT MAKE ALL THREE TRADE DAYS MORE THAN THE BASE IN (ii) WITH THE MARK ({sum(all(F[l][i][3] > fb[i][3] for i in range(3)) for l in F)} of {len(L)}); * = also in (i) with the mark ({len(both)}):")
    for l in sorted((l for l in F if all(F[l][i][3] > fb[i][3] for i in range(3))), key=lw):
        pr(f"        {'*' if l in both else ' '} {lw(l):<110}: {line(KEY[l])}   slid (ii)m {slid(KEY[l])}")
    pr(f"      THE LAYERS WITH (ii) WITH THE MARK AT OR ABOVE ZERO ON ALL THREE TRADE DAYS ({len(lev)} of {len(L)}):")
    for l in sorted(lev, key=lw):
        pr(f"          {lw(l):<110}: {line(KEY[l])}")
pr("-" * 170)
pr("   ACROSS THE BASES: on how many of the nineteen bases a layer makes all three trade days more than the base (every layer that does so on at least one base is listed;")
pr("   bases 1 to 5 stood above zero in both readings, 6 to 12 are with HIS count, 13 to 19 with the count on OUR LOW; a layer is laid only on the shapes it can be read on).")
for j in (2, 0):
    pr(f"   IN {FN[j]}: layers on at least one base {len(carry[j])}; by how many bases: " + ", ".join(f"{n} bases: {c}" for n, c in sorted(collections.Counter(len(v) for v in carry[j].values()).items())))
    for l in sorted(carry[j], key=lambda l: (-len(carry[j][l]), lw(l))):
        pr(f"        {len(carry[j][l]):>2} bases {str(carry[j][l]):<64} {lw(l)}")
pr("   (ii) WITH THE MARK AT OR ABOVE ZERO ON ALL THREE TRADE DAYS, by layer: layers on at least one base " + str(len(level)) + "; by how many bases: "
   + ", ".join(f"{n} bases: {c}" for n, c in sorted(collections.Counter(len(v) for v in level.values()).items())))
for l in sorted(level, key=lambda l: (-len(level[l]), lw(l))):
    pr(f"        {len(level[l]):>2} bases {str(level[l]):<64} {lw(l)}")

# ============================================================================================================== 7. G4
pr("=" * 170)
pr("7. G4: the five kinds under the first of x3p and the turning (the cells where W-5 was not so), eight layers each alone, with and without `prove`.")
SECOND = {HIS: ("member", "origin_line60_flips_with_less_against_fall_into_the_low_at_0_8", "above zero"),
          LOW8: ("member", f"origin_line60_flips_with_less_against_{SF.MEAN}_at_0_9", "above zero")}
for count in (HIS, LOW8):
    for prove in (False, True):
        pr(f"   {CN[count]} | {'with prove' if prove else 'without prove'}")
        pr(f"      {'as it stands':<100}: {line(key(FIVE, count, [], ('x3p', T), prove))}")
        for l in (SECOND[count], PUSH, ("push", "line60", "fall_into_the_low", 8), P.FRESH, ("dipole",), P.LAST_BIG_AGREES,
                  ("last flip at or above", "line60", "fall_into_the_low", 8, P.WITH), ("member", "dipole_with_at_the_origin", "false")):
            pr(f"      {lw(l):<100}: {line(key(FIVE, count, [l], ('x3p', T), prove))}")

# ============================================================================================================== 8. N1
pr("=" * 170)
pr("8. N1: THE TWO COUNTS TOGETHER. (a) from the third lay: on each base, the other count as the one more layer; (b) from the placed FIRST lays (not walked again): his bases with")
pr("   the count on our low as a layer (`origin_line60_flips_with_less_against_fall_into_the_low_at_0_8`).")
OTHER = {HIS: "fall_into_the_low_at_0_8", LOW8: f"{SF.MEAN}_at_0_9", M7: f"{SF.MEAN}_at_0_9"}
for bi, (sh, count, way) in enumerate(BASES):
    name, starts, layers = SHAPE[sh]
    pr(f"   (a) BASE {bi + 1:>2}: {name} | {CN[count]} | {ww(way)}")
    pr(f"        {'as it stands':<100}: {line(key(starts, count, layers, way))}")
    for l, k in sorted(by_base[bi], key=lambda x: lw(x[0])):
        if l[0] == "member" and l[1].endswith("with_less_against_" + OTHER[count]) and (l[1].startswith("origin_line60_flips") or l[1].startswith("count_at_the_origin")):
            pr(f"        {lw(l):<100}: {line(k)}")
F1 = {d: W.stacks(d, "first-lays") for d in W.DAYS}
for bname, bk in W.BASES.items():
    starts, count, layers, way, prove = json.loads(bk)
    pr(f"   (b) {bname}")
    pr("        as it stands: " + " | ".join(W.short(F1[d].loc[bk]) if bk in F1[d].index else "not in the first lays" for d in W.DAYS))
    for mname in ("origin_line60_flips_with_less_against_fall_into_the_low_at_0_8", "count_at_the_origin_with_less_against_fall_into_the_low_at_0_8"):
        for word in ("above zero", "zero", "below zero"):
            k = W.K(starts, count, layers + [["member", mname, word]], way, prove)
            if all(k in F1[d].index for d in W.DAYS):
                pr(f"        {mname} = {word}")
                pr("              " + " | ".join(W.short(F1[d].loc[k]) for d in W.DAYS))
print("\n".join(out))
