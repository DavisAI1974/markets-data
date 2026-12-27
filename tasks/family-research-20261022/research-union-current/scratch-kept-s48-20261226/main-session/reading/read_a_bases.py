"""Reading (a): Desktop's stacks as the base, each trade day its own. Reads the placed files only."""
import json
import walkread as W

S = {d: W.stacks(d) for d in W.DAYS}
for name, key in W.BASES.items():
    print("=" * 150)
    print("BASE:", name)
    nl, nw = W.beside_keys(key)
    for d in W.DAYS:
        t = S[d]
        if key not in t.index:
            print(f"  {d}: NOT IN THE FILE")
            continue
        r = t.loc[key]
        print(f"  {d}  (stack {r.stack})")
        print(W.record(r, head="    "))
        if nl is None:
            print("    beside: under the turning alone no walk with no layer and no net way is made")
        else:
            for label, k in (("no layer", nl), ("the trade day's own net way (known only afterwards)", nw)):
                if k in t.index:
                    print(f"    beside, {label}: {W.short(t.loc[k])}")
                else:
                    print(f"    beside, {label}: not in the file")
