"""Reading (a), second part: his lattice E1 (a), (b), (c) and his `hole` E1 (f), each stack on each trade day, with the yardsticks where they are made.
And reading (d): the cells of W-1 (E1 (d)) and W-3 (E1 (e)). Reads the placed files only; nothing is ranked (stacks listed in the order of the lay)."""
import json, sys
import walkread as W

S = {d: W.stacks(d) for d in W.DAYS}
ref = S["2023-10-02"]
want = sys.argv[1:]


def cell(d, k):
    t = S[d]
    if k not in t.index:
        return f"{d[-2:]}: not walked"
    r = t.loc[k]
    slid = ""
    if r.slides_made and r.slides_made == r.slides_made and r.slides_made > 0:
        slid = f" slid above|below: m {r.slid_own_with_the_open_mark_above:.0f}|{r.slid_own_with_the_open_mark_below:.0f} cl {r.slid_own_above:.0f}|{r.slid_own_below:.0f}"
    return (f"{d[-2:]}: tr {r.trades:>4} (b{r.buying}/s{r.selling}) (i)m {r.sum_own_with_the_open_mark:+5.0f} cl {r.sum_own:+5.0f} "
            f"(ii)m {r.sum_across_with_the_open_mark:+5.0f} cl {r.sum_across:+5.0f} ten/turn {r.closed_by_one_of_the_ten}/{r.closed_by_the_count_turning}{slid}")


seen = set()
for tag in want:
    print("=" * 190)
    print("LAY:", tag)
    for k, la in zip(ref.k, ref.laid_as):
        if not any(seg.startswith(tag) for seg in la.split(" || ")) or (tag, k) in seen:
            continue
        seen.add((tag, k))
        s, c, l, w, p = json.loads(k)
        print(f" starts {json.dumps(s)[:95]} | count {json.dumps(c)[26:] if c else 'none'} | layers {json.dumps(l)} | out {json.dumps(w)} | prove {p}")
        for d in W.DAYS:
            print("     " + cell(d, k))
        nk, wk = W.beside_keys(k)
        for name, kk in (("no layer", nk), ("net way", wk)):
            if kk in ref.index and kk != k:
                print(f"       beside, {name}: " + " | ".join(cell(d, kk)[:62] for d in W.DAYS))
