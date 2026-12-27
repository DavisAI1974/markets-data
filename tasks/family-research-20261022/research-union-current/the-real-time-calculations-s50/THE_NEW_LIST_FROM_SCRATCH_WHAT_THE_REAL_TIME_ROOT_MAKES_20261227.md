# The new list, from scratch: what the real-time ROOT makes (fiftieth session, 2026-12-27 UTC)

For entry N-28 of `ALL_RESEARCH_IN_ONE_PLACE.md`. Greg, 2026-12-27: "We have to pare down what is actually needed first and not
just dump a lot of unnecessary calcs on him. Do we know exactly what we need for all of our stack pieces?" and "Correct a real
time version of root that only does necessary calcs and not the full list that he did before. This would be a new list that
starts from scratch."

HOW THE LIST WAS MADE. Upward from the pieces, never downward from what ROOT made before. The 42 pieces of the 86 stacks read
37 columns (`WHAT_THE_42_PIECES_READ_20261227.md` beside this page). Each of the 37 was traced down through the programs that
make it, statement by statement, to the row of the tape (scout runs 1077 to 1083 and 1090 to 1092, their hand-backs kept word
for word in `paper-trading-20261123/scout-20261124/`; audited by performance auditor run 1093, whose report is
`paper-trading-20261123/audits-20261124/AUDIT_RUN_1093.md`: every statement it held against the programs stood). A calculation
is on the list only because a piece reads it or because a calculation on the list is made from it. Programs are Markets
`697d49e`. Nothing here is ranked.

WHAT THE LIST IS NOT. Not a list of what trades well. The 86 stacks are FITTED (reached after sums of trade day 2023-10-02
were seen). The list says what must be made at the tick so that those pieces can be read on a trade day whose calculations do
not exist yet; a new piece that reads something else adds a line to the list on the day it is offered.

## 0. Taken from the row as it is (nothing is calculated)

`position_on_tape`, `received_time_ns`, `exchange_event`, `ends_exchange_event`, `action`, `side`, `size`, `price`,
`best_bid`, `best_ask` (two of the 37 columns are these two quotes), `best_bid_size`, `best_ask_size`, and the columns that
say what the tick did to a price line of the book (`touched_price`, `touched_line_size_before`, `touched_line_size_after`,
`left_price`, `left_line_size_before`, `left_line_size_after`). These are the tape as ROOT stores it. Live, the platform's
draft of the second ROOT keeps that book with ROOT's own book class; the real-time ROOT of this plan makes everything above it.

## The calculations (twelve)

Each line: what it is; which of the 37 columns need it; the program whose statements it must equal; when it is known.

1. **PRINTS.** Every row whose action is a trade, its price in price steps, and whether it has a side and its size. Needed by
   everything below. `root/swing_lows.py` 287 and 314; `root/crypto_ng_tick.py` 388 to 394. Known at its own tick.

2. **THE TWO LINES, read by read: the exhaustion line (20 seconds) and the dipole line (60 seconds).** Bought less sold over
   bought plus sold, over the trades with a side received in the span; a read after every such trade and at every moment trades
   leave the span. `crypto_ng/tick.py` `reads` (77 to 112) and `line` (115 to 122). At every tick, the read standing (the last
   made before the tick's nanosecond, or at it and not after the tick on the tape: `root/research_threads.py` `standing`, 157
   to 169) and which side of zero it is on for a trade's way. Needed by: `dipole_at_the_origin`, the members
   `dipole_with_at_the_origin` and `origin_line20`, the ways out b2 and x1, and every call. Known at the tick.

3. **HUMPS.** The time a line stays on one side of zero, and where each read stands among the prints.
   `root/swing_turns.py` `humps_of` (157 to 161) and `by_tape_place` (168 to 188). A hump's beginning is known at its first
   read; its end only when it is over (the end is not on the list: no piece reads it).

4. **LOWS (and highs for the way down).** Every first print at a price different from the print before it.
   `root/swing_candidates.py` `new_prices` (233 to 237). Known at its tick.

5. **STARTS.** The five kinds of start from a low (at the low; above; higher, under the low; higher, under the higher low;
   back), each with its side, its level, its start print, its ORIGIN (the last row of the start print's exchange event), whether
   a later print of that same event broke the level (`no_start`), and its number in the order the starts come.
   `root/swing_lows.py` `the_starts` (338 to 362) and `root/swing_trades.py` `the_starts` (310 to 329, 453 to 455). Needed by:
   `kind`, `side`, `apart`, `apart_free`, the key, and the tick a line is offered at. Known at the origin.

6. **CALLS.** One for each hump: its line, its way, its tick (the trade's own row, or for trades leaving the first tick
   received at or after that moment), whether it is a flip, the low it came out of (its level), whether it was seen at its
   tick, why no way out is read where none is, and its origin. `root/swing_fitting.py` `the_calls` (784 to 917) with the
   hump's low from `root/swing_turns.py` 303 to 312. Needed by: the sixth kind of start (the flips of line60), and the columns
   `line`, `way`, `tick_position_on_tape`, `is_a_flip`, `call_line`, `apart`, `apart_free`. Known at the call's tick.

7. **THE OLD STRETCH OF A CALL: four figures.** Over the prints from the line's first read off the call's side up to the
   call's own read: the prints, the contracts its way, the print steps its way, the fall into the low.
   `root/swing_fitting.py` 226 to 233 and `the_calls`. Needed only as the inputs of 8. Known at the call.

8. **STANDINGS.** Each of the four figures against those of the earlier flips of the same line, and the mean of the four.
   `root/swing_fitting.py` `standings` (403 to 415) and 684. Needed by: `standing__the_mean_of_the_four`,
   `standing__fall_into_the_low`, `standing__print_steps`, `standing__prints`. Reads earlier flips only. Known at the call.

9. **THE COUNT OF FLIPS, in five forms of the 51.** Flips to buying less flips to selling, running over the earlier calls of
   one line: for line60 `the_mean_of_the_four_at_0_9` and `fall_into_the_low_at_0_8`; for line20
   `the_mean_of_the_four_weighted`, `print_steps_weighted` and `print_steps_at_0_3`. `root/swing_fitting.py` `counted` (670 to
   701). Needed by two columns of the calls and by five of the ten members. Known at the call.

10. **THE BOOK AT THE SETTLED QUOTE: two readings.** Which side is larger at the best quote, and over the best 3 price
    levels, read on the last row of an exchange event. `root/look_ahead.py` `the_book` (150 to 194) and `the_readings` (329
    to 335). Needed by the members `origin_size_at_the_best_quote` and `origin_size_of_the_best_3_levels`. Known at that row.

11. **THE TEN MEMBERS, read at an origin.** `dipole_with_at_the_origin`; `origin_line20`; `origin_size_at_the_best_quote`;
    `origin_size_of_the_best_3_levels`; `line60_last_call_low_steps_from_the_bail_level`;
    `origin_line20_flips_with_less_against_the_mean_of_the_four_weighted`;
    `origin_line20_flips_with_less_against_print_steps_weighted`;
    `origin_line20_flips_with_less_against_print_steps_at_0_3`;
    `origin_line60_flips_with_less_against_the_mean_of_the_four_at_0_9`;
    `count_at_the_origin_with_less_against_the_mean_of_the_four_at_0_9`. Each is made from 2, 5, 6, 9 or 10 above (the count
    members from the last call of the line at or before the origin). `root/swing_trades.py` 481; `root/swing_fitting.py`
    `the_starts` (948 to 970) and `_look_ahead_at` (433 to 463); `root/fitting_counts.py` 261 to 264. Known at the origin.

12. **THE WAYS OUT OF A LINE, five of the ten.** For every start and every call: b2, b3 (with b1, the first later print
    beyond the level, as its condition), x1, x2 and x3p, each with the tick it falls on. `root/swing_trades.py` `trades` (488
    to 561); `root/swing_fitting.py` `ways_out` (468 to 569), `ride_exit` (349 to 362) and `the_guard` (365 to 401). Needed by
    the four columns of the closes. Each is a wait that ends at a later tick: it is handed at that tick, never before.

Handed empty, because the stored program refuses a filled cell there: the five columns `at_the_origin__b3`, `__b2`, `__x2`,
`__x3p`, `__x1`.

## Not on the list (made before, read by no piece of the 86 stacks)

- 307 of the 317 members of the fitting; 46 of the 51 forms of the count.
- The ways out bq, x3q, j1 and j2 as closes; the rides table; `began_by`; a third and a tenth of any figure.
- The swing list of `root/price_swings.py`, the turns table, a hump's end and everything said of a hump afterwards.
- The flow over 300 seconds and the turn of a line; the book readings at 2, 5 and 10 levels and of the whole book.
- The stored program's own trades, its turns and its hump table (`root/crypto_ng_tick.py`); the legs and their peaks; the quote
  runs; the flow peak; the information measure; the research threads; the peak story; the together facts; the book totals.
- Every outside column (weather, storage, positioning, wind, gas burn, the curve).

## Three things that are not knowable at the tick as they are stored, and what is done

1. **A call's number (`call_line`).** The stored table numbers all the 20-second calls first and then all the 60-second
   calls, which needs the whole trade day. The pieces use it only as a name, and to settle which of several lines at one tick a
   stack takes first. The real-time ROOT gives each call a number that keeps that same order inside a tick (the line, then the
   order the humps came); after a run the two numberings are matched one to one.
2. **Trades leaving the span at the very nanosecond of a later row.** The stored line books trades that leave at a
   nanosecond together with a trade received at that nanosecond, even for a tick of that nanosecond that stands before that
   trade on the tape. A forward program cannot know a trade is still to come. The real-time ROOT books the leaving at the first
   tick of that nanosecond (what the platform's draft already does; on the 9,230 ticks of the 30-minute test its two lines
   equalled the stored ones at all 18,460 values). Every tick where this differs from the stored line is counted and listed.
   The stored programs themselves stop if a read of trades leaving shares a nanosecond with a print (`root/swing_turns.py`
   183); that never happened on the three trade days. A live day cannot be stopped for it: it is counted.
3. **Reads after the last tick.** The stored line makes reads up to the trade day's close when no tick follows. Nothing can be
   traded on them. The real-time ROOT makes them when it is told the trade day has ended, marked as seen by no tick.

## What it is handed, and what it is never handed

Handed: the row's columns of section 0, one row at a time in tape order, and once at the start the book as it stands when the
trade day's rows begin. Never handed and never opened: anything under `afterwards/`, the three stack layers, the swing
tables, the fitting's tables, the stored lines, the research columns, or any other column made from the rows.
