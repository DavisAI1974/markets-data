"""THE ROWS THE ENTRY OF THE THIRD LAY NAMES, each printed from the placed files (third lay; first lays for the last part), so every figure of the entry stands in a kept
output. Each trade day its own; tr trades; (i) and (ii) with the mark / closed; slid: the walk's slid sums in reading (ii) with the mark, above | at | below the stack's own."""
import json
import walkread as W
from root import fitting_walk as P
from root import swing_fitting as SF

T, KEPT, HIS = P.TURNING, P.HIS, P.HIS_COUNT
LOW8 = ("line60", "fall_into_the_low_at_0_8", KEPT)
M7 = ("line60", f"{SF.MEAN}_at_0_7", KEPT)
F60, UL, FIVE, PUSH, C14 = P.F60, P.UNDER_THE_LOW, list(P.FIVE), P.BIG_PUSH, P.BIG_AGAINST
TAB = {d: W.stacks(d, "third-lay").set_index("key", drop=False) for d in W.DAYS}
F1 = {d: W.stacks(d, "first-lays") for d in W.DAYS}


def row(what, starts, count, layers, way, prove=False):
    k = P.key_of(P.spec(list(starts), tuple(count), [tuple(l) for l in layers], tuple(way), prove))
    out, sl = [], []
    for d in W.DAYS:
        r = TAB[d].loc[k]
        out.append(f"tr {int(r.trades):>4} (i) {r.sum_own_with_the_open_mark:+5.0f}/{r.sum_own:+5.0f} (ii) {r.sum_across_with_the_open_mark:+5.0f}/{r.sum_across:+5.0f}")
        c = "slid_across_with_the_open_mark"
        sl.append(f"{int(r[c + '_above'])}|{int(r[c + '_equal'])}|{int(r[c + '_below'])}" if r.slides_made else "none")
    print(f"   {what:<118}: " + " | ".join(out) + "   slid " + " ; ".join(sl))


def M(name, word):
    return ("member", name, word)


L20W = lambda w: M(f"origin_line20_flips_with_less_against_{w}_weighted", "above zero")
A = lambda line, s, t: (P.FLIP_AGAINST, line, s, t)
print(__doc__)
print("A. THE POSITIVE NUMBERS BETTER")
print(" the flip stack, the count on our low")
row("held to the turning", [F60], LOW8, [PUSH], (T,))
row("held, with his next big flip against (line60, the mean of the four, 0.9)", [F60], LOW8, [PUSH], (T, C14))
row("held, with the next flip against at 0.9 in fall_into_the_low on line60", [F60], LOW8, [PUSH], (T, A("line60", "fall_into_the_low", 9)))
row("under bail 3, with his next big flip against", [F60], LOW8, [PUSH], ("b3", T, C14))
print(" the higher-low stack, the count on our low")
row("held to the turning", [UL], LOW8, [], (T,))
row("held, with the next flip against at 0.7 in print_steps on line20", [UL], LOW8, [], (T, A("line20", "print_steps", 7)))
row("held, with his next big flip against (line60, the mean of the four, 0.9)", [UL], LOW8, [], (T, C14))
row("held + the last call of line60's low stands at the bail level (line60_last_call_low_steps_from_the_bail_level = zero)", [UL], LOW8, [M("line60_last_call_low_steps_from_the_bail_level", "zero")], (T,))
row("held + a second count on line20, weighted by the mean of the four, with the trade", [UL], LOW8, [L20W(SF.MEAN)], (T,))
row("held + the larger size of the best 3 levels with the trade", [UL], LOW8, [M("origin_size_of_the_best_3_levels", "with the trade")], (T,))
print(" the five kinds, the count on our low")
row("held to the turning", FIVE, LOW8, [], (T,))
row("held + it ended a push at or above 0.9 in the mean of the four on line20", FIVE, LOW8, [("push", "line20", SF.MEAN, 9)], (T,))
row("held + a second count on line20, weighted by the mean of the four, with the trade", FIVE, LOW8, [L20W(SF.MEAN)], (T,))
row("with his next big flip against", FIVE, LOW8, [], (T, C14))
row("with his next big flip against + it ended a push at or above 0.6 in the mean of the four on line60", FIVE, LOW8, [("push", "line60", SF.MEAN, 6)], (T, C14))
row("with his next big flip against + the last flip of line60 at or above 0.6 in the mean of the four: with the trade", FIVE, LOW8, [("last flip at or above", "line60", SF.MEAN, 6, P.WITH)], (T, C14))
row("with his next big flip against + it ended a push at or above 0.8 in print_steps on line20", FIVE, LOW8, [("push", "line20", "print_steps", 8)], (T, C14))
print("B. THE NEGATIVE NUMBERS TO LEVEL")
print(" the higher-low stack under the ride exit x2 and the turning")
for count, nm in ((LOW8, "the count on our low"), (HIS, "his count")):
    row(f"{nm}: as it stands", [UL], count, [], ("x2", T))
    row(f"{nm}: + the larger size at the best quote with the trade", [UL], count, [M("origin_size_at_the_best_quote", "with the trade")], ("x2", T))
    row(f"{nm}: + the larger size at the best quote against the trade", [UL], count, [M("origin_size_at_the_best_quote", "against the trade")], ("x2", T))
    row(f"{nm}: + the dipole with the trade", [UL], count, [("dipole",)], ("x2", T))
    row(f"{nm}: + the dipole not with the trade", [UL], count, [M("dipole_with_at_the_origin", "false")], ("x2", T))
    row(f"{nm}: + the 20-second line with the trade", [UL], count, [M("origin_line20", "with the trade")], ("x2", T))
    row(f"{nm}: + a second count on line20, weighted by print steps, with the trade", [UL], count, [L20W("print_steps")], ("x2", T))
print(" the higher-low stack under the guard at the print x3p and the turning")
for count, nm in ((LOW8, "the count on our low"), (HIS, "his count")):
    row(f"{nm}: as it stands", [UL], count, [], ("x3p", T))
    row(f"{nm}: + a second count on line20, weighted by print steps, with the trade", [UL], count, [L20W("print_steps")], ("x3p", T))
print(" the higher-low stack under the exit state x1 and the turning")
for count, nm in ((LOW8, "the count on our low"), (HIS, "his count")):
    row(f"{nm}: as it stands", [UL], count, [], ("x1", T))
    row(f"{nm}: + a second count on line20, weighted by print steps, with the trade", [UL], count, [L20W("print_steps")], ("x1", T))
    row(f"{nm}: + the larger size at the best quote with the trade", [UL], count, [M("origin_size_at_the_best_quote", "with the trade")], ("x1", T))
    row(f"{nm}: with the rule prove", [UL], count, [], ("x1", T), True)
print(" the higher-low stack under bail 3, the turning and his next big flip against")
for count, nm in ((LOW8, "the count on our low"), (HIS, "his count")):
    row(f"{nm}: as it stands", [UL], count, [], ("b3", T, C14))
    row(f"{nm}: + it ended a push at or above 0.7 in prints on line20", [UL], count, [("push", "line20", "prints", 7)], ("b3", T, C14))
    row(f"{nm}: + the last flip of line60 at or above 0.6 in the mean of the four: with the trade", [UL], count, [("last flip at or above", "line60", SF.MEAN, 6, P.WITH)], ("b3", T, C14))
    row(f"{nm}: + a second count on line20, weighted by print steps, with the trade", [UL], count, [L20W("print_steps")], ("b3", T, C14))
print(" the five kinds under the turning and his next big flip against")
for count, nm in ((LOW8, "the count on our low"), (HIS, "his count")):
    row(f"{nm}: as it stands", FIVE, count, [], (T, C14))
    row(f"{nm}: + a second count on line20, weighted by print steps, with the trade", FIVE, count, [L20W("print_steps")], (T, C14))
    row(f"{nm}: + a second count on line20, print steps at 0.3, with the trade", FIVE, count, [M("origin_line20_flips_with_less_against_print_steps_at_0_3", "above zero")], (T, C14))
    row(f"{nm}: + it ended a push at or above 0.6 in the mean of the four on line60", FIVE, count, [("push", "line60", SF.MEAN, 6)], (T, C14))
print(" the five kinds under the ride exit x2 and the turning")
for count, nm in ((LOW8, "the count on our low"), (HIS, "his count")):
    row(f"{nm}: as it stands", FIVE, count, [], ("x2", T))
    row(f"{nm}: + a second count on line20, weighted by print steps, with the trade", FIVE, count, [L20W("print_steps")], ("x2", T))
print(" the flip stack under bail 3, the turning and his next big flip against")
for count, nm in ((LOW8, "the count on our low"), (HIS, "his count")):
    row(f"{nm}: as it stands", [F60], count, [PUSH], ("b3", T, C14))
    row(f"{nm}: + the 20-second line with the trade", [F60], count, [PUSH, M("origin_line20", "with the trade")], ("b3", T, C14))
print("C. THE TWO COUNTS, ONE AS THE COUNT AND THE OTHER AS A LAYER")
print(" the count on our low as the count, his count's side at the origin as the layer (third lay)")
for nm, starts, layers, mem in (("the flip stack held", [F60], [PUSH], f"count_at_the_origin_with_less_against_{SF.MEAN}_at_0_9"), ("the higher-low stack held", [UL], [], f"origin_line60_flips_with_less_against_{SF.MEAN}_at_0_9"),
                               ("the five kinds held", FIVE, [], f"origin_line60_flips_with_less_against_{SF.MEAN}_at_0_9")):
    row(f"{nm}: as it stands", starts, LOW8, layers, (T,))
    for word, said in (("above zero", "his count with the trade"), ("below zero", "his count against the trade"), ("zero", "his count at zero")):
        row(f"{nm}: {said}", starts, LOW8, layers + [M(mem, word)], (T,))
print(" his count as the count, the count on our low's side at the origin as the layer (the placed FIRST lays)")
for bname, bk in W.BASES.items():
    starts, count, layers, way, prove = json.loads(bk)
    for word, said in ((None, "as it stands"), ("above zero", "the count on our low with the trade"), ("below zero", "the count on our low against the trade"), ("zero", "the count on our low at zero")):
        for mem in ("origin_line60_flips_with_less_against_fall_into_the_low_at_0_8", "count_at_the_origin_with_less_against_fall_into_the_low_at_0_8"):
            k = bk if word is None else W.K(starts, count, layers + [["member", mem, word]], way, prove)
            if all(k in F1[d].index for d in W.DAYS):
                rs = [F1[d].loc[k] for d in W.DAYS]
                print(f"   {bname[:74] + ': ' + said:<118}: " + " | ".join(f"tr {int(r.trades):>4} (i) {r.sum_own_with_the_open_mark:+5.0f}/{r.sum_own:+5.0f} (ii) {r.sum_across_with_the_open_mark:+5.0f}/{r.sum_across:+5.0f}" for r in rs))
                break
print("D. THE TWO READINGS OVER EVERY STACK OF THE THIRD LAY, BY THE MOST TRADES A STACK TOOK ON A TRADE DAY (stacks that take a trade on all three trade days)")
import pandas as pd
J = pd.concat({d: TAB[d][["trades", "sum_own_with_the_open_mark", "sum_own", "sum_across_with_the_open_mark", "sum_across"]] for d in W.DAYS}, axis=1, join="inner")
tr = J.xs("trades", axis=1, level=1)
J = J[(tr > 0).all(axis=1)]
tr = J.xs("trades", axis=1, level=1)
most = tr.max(axis=1)
up = lambda c: (J.xs(c, axis=1, level=1) > 0).all(axis=1)
print(f"   stacks walked on all three: {len(TAB[W.DAYS[0]])} ; taking a trade on all three: {len(J)}")
print(f"   {'the most trades on a trade day':<32}{'stacks':>8}{'(i) m':>8}{'(i) cl':>8}{'(ii) m':>8}{'(ii) cl':>8}{'both, m':>9}{'both, cl':>9}   (above zero on ALL THREE trade days)")
for lo, hi in ((1, 10), (11, 30), (31, 100), (101, 300), (301, 1000), (1001, 10 ** 9)):
    m = (most >= lo) & (most <= hi)
    a, b, c, e = (up("sum_own_with_the_open_mark") & m), (up("sum_own") & m), (up("sum_across_with_the_open_mark") & m), (up("sum_across") & m)
    print(f"   {str(lo) + ' to ' + (str(hi) if hi < 10 ** 9 else 'the most'):<32}{int(m.sum()):>8}{int(a.sum()):>8}{int(b.sum()):>8}{int(c.sum()):>8}{int(e.sum()):>8}{int((a & c).sum()):>9}{int((b & e).sum()):>9}")
big = J[(most > 100) & up("sum_across_with_the_open_mark")]
print(f"   stacks that took more than 100 trades on a trade day and stand above zero in (ii) with the mark on all three: {len(big)}")
for k, r in big.iterrows():
    print("      " + k + " : " + " | ".join(f"tr {int(r[(d, 'trades')])} (i) {r[(d, 'sum_own_with_the_open_mark')]:+.0f} (ii) {r[(d, 'sum_across_with_the_open_mark')]:+.0f}" for d in W.DAYS))
