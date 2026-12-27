"""Reading (c), the two large classes: (b) the count changed, (f) one member added; and (d) the big push, counted. For each base and class: on each trade day how many
changes made the trade day more | the same | less than the base, reading (i), with the open mark and closed. Then every change that made MORE on all three trade days
(said twice: with the mark; closed), written whole. Nothing is ranked: lists are in the order of the lay."""
import sys
import changes as C
T, S = C.load()
T.to_parquet("/home/user/out/s48/changes-table.parquet")
whole = "--whole" in sys.argv
for b in C.BASE_LABEL:
    print("=" * 200)
    base = {d: S[d].loc[C.BASE_KEY[b]] for d in C.W.DAYS}
    print("BASE", b, "=", C.BASE_LABEL[b], "| " + " | ".join(f"{d[-2:]}: tr {base[d].trades} (i)m {base[d].sum_own_with_the_open_mark:+.0f} cl {base[d].sum_own:+.0f} (ii)m {base[d].sum_across_with_the_open_mark:+.0f}" for d in C.W.DAYS))
    for cls in ["(a)", "(b)", "(c)", "(d)", "(e)", "(f)", "(g)", "(h)"]:
        t = T[(T.base == b) & (T.cls == cls)]
        t = t[t.key != C.BASE_KEY[b]]
        if not len(t):
            continue
        out = []
        for d in ("02", "03", "17"):
            m, c = t[f"d_mark_{d}"], t[f"d_closed_{d}"]
            out.append(f"{d}: m more {int((m > 0).sum())} same {int((m == 0).sum())} less {int((m < 0).sum())} nw {int(m.isna().sum())} ; cl more {int((c > 0).sum())} same {int((c == 0).sum())} less {int((c < 0).sum())}")
        allm = t[(t.d_mark_02 > 0) & (t.d_mark_03 > 0) & (t.d_mark_17 > 0)]
        allc = t[(t.d_closed_02 > 0) & (t.d_closed_03 > 0) & (t.d_closed_17 > 0)]
        both = t[(t.d_mark_02 > 0) & (t.d_mark_03 > 0) & (t.d_mark_17 > 0) & (t.d_closed_02 > 0) & (t.d_closed_03 > 0) & (t.d_closed_17 > 0)]
        none = t[(t.d_mark_02 < 0) & (t.d_mark_03 < 0) & (t.d_mark_17 < 0)]
        print(f"  {cls} {len(t):>4} changes | " + " | ".join(out))
        print(f"        more on all three trade days: with the mark {len(allm)} ; closed {len(allc)} ; both {len(both)} | less on all three with the mark {len(none)}")
        if cls in ("(b)", "(f)") or whole:
            show = t[t.key.isin(set(allm.key) | set(allc.key))] if not whole else t
            for r in show.to_dict("records"):
                print(f"      {C.differs(C.BASE_KEY[b], r['key'])[:170]}")
                print(f"          {C.line(r)}")
