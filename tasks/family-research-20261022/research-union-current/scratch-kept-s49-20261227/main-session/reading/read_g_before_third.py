"""Reading (g), before the third lay is said: the trades of the second lay's stacks the tenth note builds on, in the order taken,
each trade day its own. Reads the placed files only (the second lay). Nothing is made, pooled, averaged or ranked."""
import walkread as W

KEPT, ABOVE0 = "its last side, kept through zero", "above zero"
HIS = ("line60", "the_mean_of_the_four_at_0_9", KEPT)
LOW = ("line60", "fall_into_the_low_at_0_8", KEPT)
M7 = ("line60", "the_mean_of_the_four_at_0_7", KEPT)
F60, UL = ["the flips of line60"], ["higher, under the low"]
PUSH = [["push", "line60", "the_mean_of_the_four", 9]]
NAMED = [
    ("the flip stack held, HIS count", W.K(F60, HIS, PUSH, ["turning"])),
    ("the flip stack held, the count on OUR LOW", W.K(F60, LOW, PUSH, ["turning"])),
    ("the flip stack, b3 and the turning, the count on OUR LOW", W.K(F60, LOW, PUSH, ["b3", "turning"])),
    ("the higher-low stack held, HIS count", W.K(UL, HIS, [], ["turning"])),
    ("the higher-low stack held, the count on OUR LOW", W.K(UL, LOW, [], ["turning"])),
    ("the five kinds held, the count on OUR LOW", W.K(W.FIVE, LOW, [], ["turning"])),
    ("the five kinds held, the count the mean of the four at 0.7, kept", W.K(W.FIVE, M7, [], ["turning"])),
]
for d in W.DAYS:
    S, T, at = W.stacks(d, "second-lay"), W.trades(d, "second-lay"), W.clock(d)
    print("#" * 150)
    print("TRADE DAY", d)
    for name, key in NAMED:
        if key not in S.index:
            print("-" * 150); print(name, "| NOT IN THE SECOND LAY"); continue
        r = S.loc[key]
        t = T[T["stack"] == r["stack"]].sort_values("n")
        print("-" * 150)
        print(name, "| stack", r.stack, "|", W.short(r))
        run = runx = 0.0
        last_close_ns = None
        for x in t.itertuples():
            o_t, o_px, o_ns = at(x.origin_position_on_tape)
            out = "" if last_close_ns is None else f"out {(o_ns - last_close_ns) / 1e9:>6.0f}s before"
            if x.close_event_end_position_on_tape >= 0:
                c_t, c_px, c_ns = at(x.close_event_end_position_on_tape)
                secs = (c_ns - o_ns) / 1e9
                run += x.own_steps; runx += x.across_steps
                tail = f"run (i) {run:+5.0f} (ii) {runx:+5.0f}"
                last_close_ns = c_ns
            else:
                c_t, c_px, secs = "open at the end", float("nan"), float("nan")
                tail = f"(mark; run with it (i) {run + x.own_steps:+5.0f} (ii) {runx + x.across_steps:+5.0f})"
            print(f"  {x.n:>3} {W.KIND[x.kind]:<28} {'BUY ' if x.side == 1 else 'SELL'} in {o_t} @{o_px:.3f}  out {c_t:<16} @{c_px:.3f}  {secs:>8.0f}s  "
                  f"{W.CLOSED_BY[x.closed_by]:<18} (i) {x.own_steps:+4.0f}  gap {x.gap_steps:.0f}  (ii) {x.across_steps:+4.0f}   {tail}   {out}")
