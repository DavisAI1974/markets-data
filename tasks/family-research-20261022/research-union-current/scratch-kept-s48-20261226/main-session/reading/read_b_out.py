"""Reading (b), second part: the time each base was OUT of a trade, each trade day its own, and what the prints did in it.
For each stretch between a trade's close and the next trade's origin: its seconds, and the print's move over it counted in the NEXT trade's way
(above zero: price went that way while the stack was out, and the stack came back in at a worse print than it left; below zero: it came back in at a
better print). Prints are used only to say where price stood; no result of the walk is made from them. Also the trades that stood below zero, by what
they share: side, what closed them, the hour of the trade day (ET) of their origin."""
import collections
import numpy as np, pandas as pd, pyarrow.parquet as pq
import walkread as W

for d in W.DAYS:
    S, T, at = W.stacks(d), W.trades(d), W.clock(d)
    n = d.replace("-", "")
    p = pq.read_table(W.ROWS / d / "crypto-ng-tick" / f"crypto-ng-tick-tape-trades-{n}.parquet", columns=["position_on_tape", "received_time_ns", "price"]).to_pandas()
    day_s = (p.received_time_ns.iloc[-1] - p.received_time_ns.iloc[0]) / 1e9
    first, last = p.price.iloc[0], p.price.iloc[-1]
    print("#" * 170)
    print(f"TRADE DAY {d}: first print {first:.3f}, last print {last:.3f} ({(last - first) * 1000:+.0f} steps), highest {p.price.max():.3f}, lowest {p.price.min():.3f}; {day_s:.0f} s from the first print to the last")
    for name, key in W.BASES.items():
        r = S.loc[key]
        t = T[T["stack"] == r["stack"]].sort_values("n")
        rows = list(t.itertuples())
        in_s, out, prev = 0.0, [], None
        o0 = at(rows[0].origin_position_on_tape)
        before = (o0[2] - p.received_time_ns.iloc[0]) / 1e9
        for x in rows:
            o_t, o_px, o_ns = at(x.origin_position_on_tape)
            if prev is not None:
                way = 1 if x.side == 1 else -1
                out.append(((o_ns - prev[2]) / 1e9, (o_px - prev[1]) * 1000 * way, prev[0], o_t, "BUY" if x.side == 1 else "SELL"))
            if x.close_event_end_position_on_tape >= 0:
                c = at(x.close_event_end_position_on_tape)
                in_s += (c[2] - o_ns) / 1e9
                prev = c
            else:
                in_s += (p.received_time_ns.iloc[-1] - o_ns) / 1e9
                prev = None
        out_s = sum(o[0] for o in out)
        print("-" * 170)
        print(f"{name}")
        print(f"   in a trade {in_s:>6.0f} s ({in_s / day_s:.0%} of the trade day) | before its first trade {before:.0f} s | out between trades {out_s:>6.0f} s in {len(out)} stretches "
              f"({sum(1 for o in out if o[0] >= 600)} of 10 minutes or more) | the prints' move over those stretches, the next trade's way: {sum(o[1] for o in out):+.0f} steps "
              f"(above zero in {sum(1 for o in out if o[1] > 0)}, zero in {sum(1 for o in out if o[1] == 0)}, below in {sum(1 for o in out if o[1] < 0)})")
        long = [o for o in out if o[0] >= 1800]
        for o in long:
            print(f"        out {o[0]:>6.0f} s from {o[2]} to {o[3]}, then a {o[4]}: the print moved {o[1]:+.0f} steps that way meanwhile")
        below = [x for x in rows if x.own_steps < 0 and x.close_event_end_position_on_tape >= 0]
        above = [x for x in rows if x.own_steps > 0 and x.close_event_end_position_on_tape >= 0]
        def share(xs):
            side = collections.Counter("BUY" if x.side == 1 else "SELL" for x in xs)
            by = collections.Counter(W.CLOSED_BY[x.closed_by] for x in xs)
            kind = collections.Counter(W.KIND[x.kind] for x in xs)
            hour = collections.Counter(at(x.origin_position_on_tape)[0][4:6] for x in xs)
            return f"{dict(side)} | closed by {dict(by)} | kind {dict(kind)} | hour of origin (ET) {dict(sorted(hour.items()))} | sum (i) {sum(x.own_steps for x in xs):+.0f}"
        print(f"   BELOW ZERO, closed: {len(below)} trades: {share(below)}")
        print(f"   ABOVE ZERO, closed: {len(above)} trades: {share(above)}")
