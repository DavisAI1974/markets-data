"""Reading helpers of the forty-eighth session: they only READ the walk's placed files of the three research trade days
(afterwards/swing-fitting/ of each trade day's daily files). Nothing is made, pooled, averaged or ranked here; each trade
day is its own; a sum is a stack's record on that trade day. Price steps throughout, gross, no cost, no mid price.
`own` is the own-side quote's change; `across` is `own` less the gap at the origin (Greg's to choose; shown beside)."""
import json
from pathlib import Path

import pandas as pd
import pyarrow.parquet as pq

ROWS = Path("/home/user/out/rows")
DAYS = ["2023-10-02", "2023-10-03", "2023-10-17"]
CLOSED_BY = {0: "one of the ten", 1: "the count turning", 2: "open at the end", 3: "the next flip against", 4: "the print across"}
KIND = {0: "at the low", 1: "above", 2: "higher, under the low", 3: "higher, under the higher low", 4: "back",
        5: "the flips of line20", 6: "the flips of line60", 7: "calls of line20 not flips", 8: "calls of line60 not flips"}


def folder(day):
    return ROWS / day / "afterwards" / "swing-fitting"


def stacks(day, name="first-lays"):
    n = day.replace("-", "")
    t = pq.read_table(folder(day) / f"research-fitting-walk-stacks-{name}-{n}.parquet").to_pandas()
    t["k"] = t["key"].map(lambda s: json.dumps(json.loads(s)))
    return t.set_index("k", drop=False)


def trades(day, name="first-lays"):
    n = day.replace("-", "")
    parts = sorted(folder(day).glob(f"research-fitting-walk-trades-{name}-{n}-part*.parquet"))
    return pd.concat([pq.read_table(p).to_pandas() for p in parts], ignore_index=True)


def K(starts, count=None, layers=(), way=("b3",), prove=False):
    """A stack's key as the files write it."""
    return json.dumps([list(starts), list(count) if count else None, [list(x) for x in layers], list(way), prove])


HIS = ("line60", "the_mean_of_the_four_at_0_9", "its last side, kept through zero")
FIVE = ("at the low", "above", "higher, under the low", "higher, under the higher low", "back")
BASES = {
    "F15 the flip stack (flips of line60; count; ended a big push; first of b3 and turning)":
        K(["the flips of line60"], HIS, [["push", "line60", "the_mean_of_the_four", 9]], ["b3", "turning"]),
    "F16 the higher-low stack, bail 3 (higher under the low; count; first of b3 and turning)":
        K(["higher, under the low"], HIS, [], ["b3", "turning"]),
    "F16 the higher-low stack, bail 2 (higher under the low; count; first of b2 and turning)":
        K(["higher, under the low"], HIS, [], ["b2", "turning"]),
    "the five kinds with the count, held to its turning":
        K(FIVE, HIS, [], ["turning"]),
    "the count alone, held (flips of line60 where the count came over; held to the turning)":
        K(["the flips of line60"], HIS, [["came over"]], ["turning"]),
}


def beside_keys(key):
    """The two yardsticks walked beside a stack: no layer, and the trade day's own net way, under its way out without the turning."""
    starts, count, layers, way, prove = json.loads(key)
    w = [x for x in way if x != "turning"]
    if not w:
        return None, None
    return json.dumps([starts, None, [], w, prove]), json.dumps([starts, None, [["the trade day's own net way"]], w, prove])


def f(x):
    if x is None or (isinstance(x, float) and x != x):
        return "."
    return f"{x:+.0f}" if isinstance(x, float) else str(x)


def record(r, head=""):
    """One stack's line on one trade day, in words and figures; nothing judged."""
    out = []
    out.append(f"{head}trades {r.trades} (buying {r.buying}, selling {r.selling}); closed {r.closed}, open at the end {r.open}; "
               f"offered {r.lines_offered}, passing {r.passing}, passing while a trade was open {r.passing_while_a_trade_was_open}, "
               f"closed at the origin or no life {r.passing_closed_at_the_origin_or_no_life}, passed over by prove {r.passed_over_by_prove}")
    out.append(f"    (i) own: closed {f(r.sum_own)} | with the open mark {f(r.sum_own_with_the_open_mark)} (the mark {f(r.open_mark_own)})   "
               f"(ii) across: closed {f(r.sum_across)} | with the open mark {f(r.sum_across_with_the_open_mark)}")
    out.append(f"    closed trades by (i): above {r.above_own}, unchanged {r.unchanged_own}, below {r.below_own}; smallest {f(r.smallest_own)}, largest {f(r.largest_own)}; "
               f"deepest fall (i) {f(r.fall_own)}, (ii) {f(r.fall_across)}")
    out.append(f"    closed by: one of the ten {r.closed_by_one_of_the_ten}, the count turning {r.closed_by_the_count_turning}, "
               f"the next flip against {r.closed_by_the_next_flip_against}, the print across {r.closed_by_the_print_across}; "
               f"seconds in closed trades {r.seconds_in_closed_trades:.0f}, in the open trade {r.seconds_in_the_open_trade:.0f}")
    out.append(f"    every start alone: lines {r.alone_lines} (closed {r.alone_closed}, open {r.alone_open}, distinct closing events {r.alone_distinct_closing_events}); "
               f"above {r.alone_above_own}, unchanged {r.alone_unchanged_own}, below {r.alone_below_own}; sum (i) {f(r.alone_sum_own)}, (ii) {f(r.alone_sum_across)}")
    if r.slides_made:
        out.append(f"    slid ({r.slides_made} slides; {r.what_is_slid}): slid sums above | at | below the stack's own: "
                   f"(i) closed {r.slid_own_above}|{r.slid_own_equal}|{r.slid_own_below}, with the mark {r.slid_own_with_the_open_mark_above}|{r.slid_own_with_the_open_mark_equal}|{r.slid_own_with_the_open_mark_below}; "
                   f"(ii) closed {r.slid_across_above}|{r.slid_across_equal}|{r.slid_across_below}, with the mark {r.slid_across_with_the_open_mark_above}|{r.slid_across_with_the_open_mark_equal}|{r.slid_across_with_the_open_mark_below}")
    else:
        out.append(f"    slid: no slide made ({r.what_is_slid})")
    return "\n".join(out)


def short(r):
    return (f"trades {r.trades:>4} (b {r.buying:>3}, s {r.selling:>3}, open {r.open}) | (i) {f(r.sum_own):>6} / with mark {f(r.sum_own_with_the_open_mark):>6} "
            f"| (ii) {f(r.sum_across):>6} / with mark {f(r.sum_across_with_the_open_mark):>6}")


def clock(day):
    """Tape position -> (ET clock time, the last stored print's price at or before it). The time is the last print's at or before the
    position: good to the nearest print, used only to say WHEN in the trade day a trade stood; no figure is made from it."""
    import numpy as np
    n = day.replace("-", "")
    p = pq.read_table(ROWS / day / "crypto-ng-tick" / f"crypto-ng-tick-tape-trades-{n}.parquet", columns=["position_on_tape", "received_time_ns", "price"]).to_pandas()
    pos, ns, px = p.position_on_tape.values, p.received_time_ns.values, p.price.values

    def at(position):
        i = int(np.searchsorted(pos, position, side="right")) - 1
        if i < 0:
            i = 0
        t = pd.Timestamp(int(ns[i]), unit="ns", tz="UTC").tz_convert("America/New_York")
        return t.strftime("%a %H:%M:%S"), float(px[i]), int(ns[i])
    return at
