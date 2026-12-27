"""Reading (d): the three claims of the walk, each read where the eighth note says, every cell said (SO or NOT SO), each trade day its own.
W-1 on E1 (d); W-2 on the five kinds together with the count; W-3 on E1 (e). Reads the placed files only."""
import json
import walkread as W

S = {d: W.stacks(d) for d in W.DAYS}
ref = S["2023-10-02"]
SIX = [["at the low"], ["above"], ["higher, under the low"], ["higher, under the higher low"], ["back"], W.FIVE]
name = lambda s: "the five together" if len(s) > 1 else s[0]


def rec(d, k):
    t = S[d]
    return t.loc[k] if k in t.index else None


print("=" * 170)
print("W-1  THE COUNT AS A LAYER MAKES A TRADE DAY MORE. Read on E1 (d): six starts, the count the only layer, under b2 alone and b3 alone.")
print("     a cell is SO where reading (i) is above the sum with no layer AND above more of its slid sums than it is below; said with the open mark (m) and closed (cl).")
for bail in ("b2", "b3"):
    for s in SIX:
        k = W.K(s, W.HIS, [], [bail])
        nk = W.K(s, None, [], [bail])
        out = []
        for d in W.DAYS:
            r, n = rec(d, k), rec(d, nk)
            if r is None or n is None:
                out.append(f"{d[-2:]}: not walked ({'stack' if r is None else 'no layer'})")
                continue
            so_m = r.sum_own_with_the_open_mark > n.sum_own_with_the_open_mark and r.slid_own_with_the_open_mark_below > r.slid_own_with_the_open_mark_above
            so_c = r.sum_own > n.sum_own and r.slid_own_below > r.slid_own_above
            out.append(f"{d[-2:]}: m {r.sum_own_with_the_open_mark:+5.0f} vs no layer {n.sum_own_with_the_open_mark:+5.0f}, slid below|above {r.slid_own_with_the_open_mark_below:.0f}|{r.slid_own_with_the_open_mark_above:.0f} {'SO    ' if so_m else 'NOT SO'}"
                       f" ; cl {r.sum_own:+5.0f} vs {n.sum_own:+5.0f}, {r.slid_own_below:.0f}|{r.slid_own_above:.0f} {'SO    ' if so_c else 'NOT SO'} ; tr {r.trades}/{n.trades}")
        print(f"  {bail} {name(s):<30} " + " | ".join(out))
print("  NOTE: 'slid below|above' = how many of the 20 slid sums stood BELOW | ABOVE the stack's own sum (below = the stack's sum is above that slid sum).")

print("=" * 170)
print("W-2  A BAIL TAKES FROM THE COUNT HELD. The five kinds together with the count: held to the turning alone, against the first of a bail and the turning.")
held = W.K(W.FIVE, W.HIS, [], ["turning"])
for bail in ("b1", "bq", "b2", "b3"):
    k = W.K(W.FIVE, W.HIS, [], [bail, "turning"])
    out = []
    for d in W.DAYS:
        h, r = rec(d, held), rec(d, k)
        out.append(f"{d[-2:]}: held m {h.sum_own_with_the_open_mark:+5.0f} cl {h.sum_own:+5.0f} ({h.trades} tr) ; with {bail} m {r.sum_own_with_the_open_mark:+5.0f} cl {r.sum_own:+5.0f} ({r.trades} tr, {r.closed_by_one_of_the_ten} bails) "
                   f"m {'SO    ' if h.sum_own_with_the_open_mark > r.sum_own_with_the_open_mark else 'NOT SO'} cl {'SO    ' if h.sum_own > r.sum_own else 'NOT SO'}")
    print(f"  {bail:<3} " + " | ".join(out))

print("=" * 170)
print("W-3  A WAY OUT THAT WAITS FOR THE LINES MAKES MORE THAN A BAIL (reading (i) only). Read on E1 (e): each of the five kinds and the five together, with the count;")
print("     the exit state (x1), the ride exit (x2), the guard (x3p, x3q) as the first of it and the turning, against the same stack's under b2 and under b3 (the first of the bail and the turning).")
for s in SIX:
    print(f"  {name(s)}")
    for way in ("x1", "x2", "x3p", "x3q", "j1", "j2"):
        k = W.K(s, W.HIS, [], [way, "turning"])
        out = []
        for d in W.DAYS:
            r, b2, b3 = rec(d, k), rec(d, W.K(s, W.HIS, [], ["b2", "turning"])), rec(d, W.K(s, W.HIS, [], ["b3", "turning"]))
            if r is None:
                out.append(f"{d[-2:]}: not walked")
                continue
            so_m = r.sum_own_with_the_open_mark > max(b2.sum_own_with_the_open_mark, b3.sum_own_with_the_open_mark)
            so_c = r.sum_own > max(b2.sum_own, b3.sum_own)
            part_m = r.sum_own_with_the_open_mark > min(b2.sum_own_with_the_open_mark, b3.sum_own_with_the_open_mark)
            part_c = r.sum_own > min(b2.sum_own, b3.sum_own)
            w = lambda so, part: "SO    " if so else ("SO b? " if part else "NOT SO")
            out.append(f"{d[-2:]}: m {r.sum_own_with_the_open_mark:+5.0f} (b2 {b2.sum_own_with_the_open_mark:+5.0f}, b3 {b3.sum_own_with_the_open_mark:+5.0f}) {w(so_m, part_m)} ; cl {r.sum_own:+5.0f} (b2 {b2.sum_own:+5.0f}, b3 {b3.sum_own:+5.0f}) {w(so_c, part_c)} ; tr {r.trades:>4} ; (ii)m {r.sum_across_with_the_open_mark:+6.0f}")
        print(f"    {way:<4} " + " | ".join(out))
print("  NOTE: 'SO b?' = above one of the two bails' sums and not the other. j1 and j2 are not named in the claim and are shown beside.")
