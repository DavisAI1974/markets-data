"""Reading (b), first part: every trade of each base, in the order taken, each trade day its own. Reads the placed files only."""
import walkread as W

for d in W.DAYS:
    S, T, at = W.stacks(d), W.trades(d), W.clock(d)
    print("#" * 150)
    print("TRADE DAY", d)
    for name, key in W.BASES.items():
        r = S.loc[key]
        t = T[T["stack"] == r["stack"]].sort_values("n")
        print("-" * 150)
        print(name, "| stack", r.stack)
        run = 0.0
        for x in t.itertuples():
            o_t, o_px, o_ns = at(x.origin_position_on_tape)
            if x.close_event_end_position_on_tape >= 0:
                c_t, c_px, c_ns = at(x.close_event_end_position_on_tape)
                secs = (c_ns - o_ns) / 1e9
                run += x.own_steps
                tail = f"run(i) {run:+5.0f}"
            else:
                c_t, c_px, secs = "open at the end", float("nan"), float("nan")
                tail = f"(mark; run with it {run + x.own_steps:+5.0f})"
            print(f"  {x.n:>3} {W.KIND[x.kind]:<28} {'BUY ' if x.side == 1 else 'SELL'} in {o_t} @{o_px:.3f}  out {c_t:<16} @{c_px:.3f}  {secs:>8.0f}s  "
                  f"{W.CLOSED_BY[x.closed_by]:<18} (i) {x.own_steps:+4.0f}  gap {x.gap_steps:.0f}  (ii) {x.across_steps:+4.0f}   {tail}")
