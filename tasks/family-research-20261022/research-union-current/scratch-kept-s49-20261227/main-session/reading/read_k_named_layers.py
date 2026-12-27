"""THE THIRD LAY: NINE LAYERS NAMED IN ITS ONE READING, EACH ON ALL NINETEEN BASES (the same placed files; nothing walked). They are named because the reading met them on
more than one base, or because a registered claim names them; they were met AFTER the sums were seen: FITTED, among about 900 layers a base. Each trade day its own; both
readings, closed and with the mark; beside each the base as it stands and the walk's slid sums in reading (ii) with the mark (slid sums above | at | below the stack's own).
argv: the third lay's file of stacks."""
import sys

import walkread as W
from root import fitting_walk as P
from root import swing_fitting as SF

T, KEPT, HIS = P.TURNING, P.HIS, P.HIS_COUNT
LOW8 = ("line60", "fall_into_the_low_at_0_8", KEPT)
M7 = ("line60", f"{SF.MEAN}_at_0_7", KEPT)
CN = {HIS: "HIS count", LOW8: "the count on OUR LOW", M7: "the count at 0.7"}
F60, UL, FIVE, PUSH, C14 = P.F60, P.UNDER_THE_LOW, list(P.FIVE), P.BIG_PUSH, P.BIG_AGAINST
FIG = ["sum_own_with_the_open_mark", "sum_own", "sum_across_with_the_open_mark", "sum_across"]
TAB = {d: W.stacks(d, "third-lay").set_index("key", drop=False) for d in W.DAYS}


def key(starts, count, layers, way, prove=False):
    return P.key_of(P.spec(list(starts), tuple(count), [tuple(l) for l in layers], tuple(way), prove))


def line(k):
    out = []
    for d in W.DAYS:
        if k not in TAB[d].index:
            return None
        r = TAB[d].loc[k]
        out.append(f"tr {int(r.trades):>4} (i) {r[FIG[0]]:+5.0f}/{r[FIG[1]]:+5.0f} (ii) {r[FIG[2]]:+5.0f}/{r[FIG[3]]:+5.0f}")
    return " | ".join(out)


def slid(k):
    c = "slid_across_with_the_open_mark"
    return " ; ".join(f"{int(r[c + '_above'])}|{int(r[c + '_equal'])}|{int(r[c + '_below'])}" if r.slides_made else "none" for r in (TAB[d].loc[k] for d in W.DAYS))


SHAPE = {"flip": ("his flip stack", [F60], [PUSH]), "UL": ("his higher-low stack", [UL], []), "FIVE": ("the five kinds together", FIVE, [])}
BASES = [("flip", LOW8, (T,)), ("flip", LOW8, ("b3", T)), ("UL", LOW8, (T,)), ("FIVE", LOW8, (T,)), ("FIVE", M7, (T,))]
for count in (HIS, LOW8):
    BASES += [("UL", count, (x, T)) for x in ("x1", "x2", "x3p")] + [("UL", count, ("b3", T, C14))]
    BASES += [("FIVE", count, ("x2", T)), ("FIVE", count, (T, C14)), ("flip", count, ("b3", T, C14))]
NAMED = [("the dipole with the trade at the origin", ("dipole",)),
         ("the 20-second line with the trade at the origin", ("member", "origin_line20", "with the trade")),
         ("the larger size at the best quote with the trade", ("member", "origin_size_at_the_best_quote", "with the trade")),
         ("the larger size at the best quote against the trade", ("member", "origin_size_at_the_best_quote", "against the trade")),
         ("a second count, on the 20-second line, weighted by print steps, with the trade", ("member", "origin_line20_flips_with_less_against_print_steps_weighted", "above zero")),
         ("a second count, on the 20-second line, weighted by the mean of the four, with the trade", ("member", f"origin_line20_flips_with_less_against_{SF.MEAN}_weighted", "above zero")),
         ("it ended a push at or above 0.6 in the mean of the four on line60", ("push", "line60", SF.MEAN, 6)),
         ("the last flip of line60 at or above 0.6 in the mean of the four: with the trade", ("last flip at or above", "line60", SF.MEAN, 6, P.WITH)),
         ("the dipole NOT with the trade at the origin (W-7)", ("member", "dipole_with_at_the_origin", "false"))]
WAY = lambda way: " + ".join(p if isinstance(p, str) else "his next big flip against" for p in way)
print(__doc__)
for name, l in NAMED:
    print("=" * 200)
    print(name, " ", l)
    for bi, (sh, count, way) in enumerate(BASES):
        nm, starts, layers = SHAPE[sh]
        if l in layers:
            continue
        b, k = key(starts, count, layers, way), key(starts, count, layers + [l], way)
        if line(k) is None:
            print(f"   base {bi + 1:>2} {nm + ' | ' + CN[count] + ' | ' + WAY(way):<86}: not laid on this shape")
            continue
        print(f"   base {bi + 1:>2} {nm + ' | ' + CN[count] + ' | ' + WAY(way):<86}: as it stands  {line(b)}")
        print(f"           {'':<86}: with the layer {line(k)}   slid {slid(k)}")
