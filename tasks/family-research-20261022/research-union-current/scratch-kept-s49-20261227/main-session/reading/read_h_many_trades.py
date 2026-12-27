"""Reading (h), before the third lay is said: the trades of the second lay's many-trade stacks under our ways out, each trade day its own:
how many trades stood at or below zero, above zero by no more than the gap at the origin, and above by more than the gap, with each
group's sum in both readings; by what closed them; and by the gap's size. Reads the placed files only. Nothing pooled or ranked."""
import walkread as W

KEPT = "its last side, kept through zero"
HIS = ("line60", "the_mean_of_the_four_at_0_9", KEPT)
LOW = ("line60", "fall_into_the_low_at_0_8", KEPT)
F60, UL = ["the flips of line60"], ["higher, under the low"]
PUSH = [["push", "line60", "the_mean_of_the_four", 9]]
C14 = ["flip against", "line60", "the_mean_of_the_four", 9]
NAMED = []
for cn, c in (("HIS count", HIS), ("the count on OUR LOW", LOW)):
    for wn, w in (("x1", ["x1", "turning"]), ("x2", ["x2", "turning"]), ("x3p", ["x3p", "turning"]), ("j1", ["j1", "turning"]), ("b3 and C14", ["b3", "turning", C14])):
        NAMED.append((f"the higher-low stack, {cn}, {wn} and the turning", W.K(UL, c, [], w)))
    for wn, w in (("x1", ["x1", "turning"]), ("x2", ["x2", "turning"]), ("x3p", ["x3p", "turning"]), ("C14", ["turning", C14])):
        NAMED.append((f"the five kinds, {cn}, {wn} and the turning", W.K(W.FIVE, c, [], w)))
    NAMED.append((f"the flip stack, {cn}, b3, the turning and C14", W.K(F60, c, PUSH, ["b3", "turning", C14])))
for d in W.DAYS:
    S, T = W.stacks(d, "second-lay"), W.trades(d, "second-lay")
    print("#" * 150); print("TRADE DAY", d)
    for name, key in NAMED:
        if key not in S.index:
            print(name, "| NOT IN THE SECOND LAY"); continue
        r = S.loc[key]
        t = T[(T["stack"] == r["stack"]) & (T["close_event_end_position_on_tape"] >= 0)]
        g = lambda m: f"{int(m.sum()):>4} tr (i) {t.own_steps[m].sum():+6.0f} (ii) {t.across_steps[m].sum():+6.0f}"
        below, small, far = t.own_steps <= 0, (t.own_steps > 0) & (t.own_steps <= t.gap_steps), t.own_steps > t.gap_steps
        print("-" * 150); print(name, "|", W.short(r))
        print(f"    closed trades: at or below zero {g(below)} | above by no more than the gap {g(small)} | above by more than the gap {g(far)}")
        print("    by what closed: " + " | ".join(f"{W.CLOSED_BY[c]}: {g(t.closed_by == c)}" for c in sorted(t.closed_by.unique())))
        print("    by the gap at the origin: " + " | ".join(f"gap {int(k)}: {g(t.gap_steps == k)}" for k in sorted(t.gap_steps.unique())))
        print("    by the kind of start: " + " | ".join(f"{W.KIND[k]}: {g(t.kind == k)}" for k in sorted(t.kind.unique())))
        print("    by side: " + " | ".join(f"{'buys' if s == 1 else 'sells'}: {g(t.side == s)}" for s in sorted(t.side.unique())))
