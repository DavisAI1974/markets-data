"""Reading (c), the small classes of change, whole: (a) the starts, (c) the way out, (d) the big push, (e) a layer out or in, (g) prove, (h) the dial."""
import changes as C
T, S = C.load()
print("stacks that are one change from a base, by base and class (a stack can be a change from more than one base):")
print(T.groupby(["base", "cls"]).size().unstack(fill_value=0).to_string())
print()
print("READ: on each trade day: trades | (i)m = reading (i) with the open mark [its change from the base] | cl = reading (i) over the closed trades [change] | (ii)m = reading (ii) with the mark")
for b in C.BASE_LABEL:
    print("=" * 200)
    base = {d: S[d].loc[C.BASE_KEY[b]] for d in C.W.DAYS}
    print("BASE", b, "=", C.BASE_LABEL[b], "| " + " | ".join(f"{d[-2:]}: tr {base[d].trades} (i)m {base[d].sum_own_with_the_open_mark:+.0f} cl {base[d].sum_own:+.0f} (ii)m {base[d].sum_across_with_the_open_mark:+.0f}" for d in C.W.DAYS))
    for cls in ["(a)", "(c)", "(d)", "(e)", "(g)", "(h)"]:
        t = T[(T.base == b) & (T.cls == cls)]
        if not len(t):
            continue
        print(f"  --- {cls}: {len(t)} changes")
        for r in t.sort_values("change").to_dict("records"):
            print(f"   {r['change'][:60]:<60} {C.differs(C.BASE_KEY[b], r['key'])[:110]:<110}")
            print(f"        {C.line(r)}")
