# The new list, from scratch: what the real-time ROOT makes (fiftieth session, 2026-12-27 UTC)

For entry N-28 of `ALL_RESEARCH_IN_ONE_PLACE.md`. Greg, 2026-12-27: "We have to pare down what is actually needed first and not
just dump a lot of unnecessary calcs on him. Do we know exactly what we need for all of our stack pieces?" and "Correct a real
time version of root that only does necessary calcs and not the full list that he did before. This would be a new list that
starts from scratch."

MENDED 2026-12-27 UTC after reviewer run 1095 read it against the programs
(`paper-trading-20261123/reviews-20261124/REVIEW_RUN_1095_THE_PLAN_OF_THE_REAL_TIME_ROOT_AND_ITS_BLIND_TEST_BEFORE_ANY_BUILDER_STARTS.md`;
its line numbers corrected by auditor run 1096, `audits-20261124/AUDIT_RUN_1096.md`). The first writing is in git at
markets-data `dfde2040`. What the mend changed: four check columns added to section 0; the two lines are made by calling the
stored function itself; a call is split into what is known at its tick and what is known at its origin; the members' empty
cells and words; the ways out only for a line that is not apart; a table of exactly what is made; less is made (only the
lines a stack starts from); the second of the three things is said in full.

HOW THE LIST WAS MADE. Upward from the pieces, never downward from what ROOT made before. The 42 pieces of the 86 stacks read
37 columns (`WHAT_THE_42_PIECES_READ_20261227.md` beside this page). Each of the 37 was traced down through the programs that
make it, statement by statement, to the row of the tape (scout runs 1077 to 1083 and 1090 to 1092, their hand-backs kept word
for word in `paper-trading-20261123/scout-20261124/`; audited by performance auditor run 1093). A calculation is on the list
only because a piece reads it or because a calculation on the list is made from it. Programs are Markets `697d49e`. Nothing
here is ranked.

WHAT THE LIST IS NOT. Not a list of what trades well. The 86 stacks are FITTED (reached after sums of trade day 2023-10-02
were seen). The list says what must be made at the tick so that those pieces can be read on a trade day whose calculations do
not exist yet; a new piece that reads something else adds a line to the list on the day it is offered.

## 0. Taken from the row as it is (nothing is calculated)

FOR THE CALCULATIONS: `position_on_tape`, `received_time_ns`, `exchange_event`, `ends_exchange_event`, `action`, `side`,
`size`, `price`, `best_bid`, `best_ask` (two of the 37 columns are these two quotes), `best_bid_size`, `best_ask_size`, and
the columns that say what the tick did to a price line of the book (`touched_price`, `touched_line_size_before`,
`touched_line_size_after`, `left_price`, `left_line_size_before`, `left_line_size_after`).

FOR THE BOOK'S SEAT AND ITS OWN CHECK ONLY, never for a reading: `bid_total_size`, `ask_total_size`, `bid_levels`,
`ask_levels` (`root/look_ahead.py` `_stands`, 213 to 220: they say whether the book picture stands before or after its own
row's change, and they are the one row-by-row check of the walked book).

These are the tape as ROOT stores it. Both `ends_exchange_event` and `exchange_event` are known at the row itself
(`root/rows.py` 56 and 235). The stack trader is handed the stored row by the feed's walk and reads eight of its keys:
`position_on_tape`, `received_time_ns`, `best_bid`, `best_ask`, `action`, `price`, `ends_exchange_event`, `exchange_event`.
Live, the platform's draft of the second ROOT keeps the book with ROOT's own book class; the real-time ROOT of this plan
makes everything above it.

## The calculations (twelve)

Each line: what it is; which of the 37 columns need it; the program whose statements it must equal; when it is known.

1. **PRINTS.** Every row whose action is a trade, its price in price steps, whether it has a side, and its size. Needed by
   everything below. `root/swing_lows.py` 287 and 314; `root/crypto_ng_tick.py` 388 to 394. Known at its own tick.

2. **THE TWO LINES, read by read: the exhaustion line (20 seconds) and the dipole line (60 seconds).** Bought less sold over
   bought plus sold, over the trades with a side received in the span; a read after every such trade and at EVERY moment
   trades leave the span (humps, stretches and calls are made from reads, not from values at ticks). MADE BY CALLING THE STORED
   FUNCTIONS THEMSELVES: `crypto_ng.tick.reads` (77 to 112) on the trades still inside the span and the new one, keeping only
   the new reads, and `crypto_ng.tick.line` (115 to 122) for the value; nothing of either is written again. At every tick, the
   read standing (the last made before the tick's nanosecond, or at it and not after the tick on the tape:
   `root/research_threads.py` `standing`, 157 to 169) and which side of zero it is on for a trade's way. Needed by:
   `dipole_at_the_origin`, the members `dipole_with_at_the_origin` and `origin_line20`, the ways out b2 and x1, and every
   call. Known at the tick.

3. **HUMPS.** The time a line stays on one side of zero, and where each read stands among the prints.
   `root/swing_turns.py` `humps_of` (157 to 161) and `by_tape_place` (168 to 188). A hump's beginning is known at its first
   read; its end only when it is over (the end is not on the list: no piece reads it).

4. **LOWS (and highs for the way down).** Every first print at a price different from the print before it.
   `root/swing_candidates.py` `new_prices` (233 to 237). Known at its tick.

5. **STARTS.** The five kinds of start from a low (at the low; above; higher, under the low; higher, under the higher low;
   back), each with its side, its level, its start print, its ORIGIN (the last row of the start print's exchange event),
   whether a later print of that same event broke the level (`no_start`), and its number. THE NUMBER is its place in the
   order `(start print, the kind's place in the programs' own ORDER, buying before selling, the level in price steps turned
   over for a sell)`; lines that are no start are numbered too (`root/swing_trades.py` 325 to 327). Every start is decided
   at its own start print (`root/swing_lows.py` 338 to 362), so every smaller number is known by then. Needed by: `kind`,
   `side`, `apart`, `apart_free`, the key, and the tick a line is offered at. Known at the origin
   (`root/swing_trades.py` 310 to 329, 452 to 455).

6. **CALLS, in two parts.** One for each hump. `root/swing_fitting.py` `the_calls` (784 to 917), the hump's low from
   `root/swing_turns.py` 303 to 312.
   - **(a) AT THE CALL'S TICK** (the trade's own row, or for trades leaving the first tick received at or after that moment):
     its line, its way, whether it is a flip, the low it came out of (its level), whether it was seen at its tick, the four
     figures of 7, the standings of 8 and the count of 9. Needed by the columns `line`, `way`, `tick_position_on_tape`,
     `is_a_flip`, `call_line` and the standings and counts.
   - **(b) AT THE CALL'S ORIGIN** (the last row of the call's own exchange event): whether a later print of its own event
     broke its level, and so why no way out is read (`no_way_out_read`, 868 to 873; its known word is the origin, 260);
     `apart` and `apart_free`; its members; its row among the lines a stack may start from. Needed by the sixth kind of
     start (the flips of line60) and its `apart`, `apart_free` and members.

7. **THE OLD STRETCH OF A CALL: four figures.** Over the prints from the line's first read off the call's side up to the
   call's own read: the prints, the contracts its way, the print steps its way, the fall into the low.
   `root/swing_fitting.py` 226 to 233 and `the_calls`. Needed only as the inputs of 8. Known at the call's tick.

8. **STANDINGS.** Each of the four figures against those of the earlier flips of the same line, and the mean of the four.
   `root/swing_fitting.py` `standings` (403 to 415) and 684. IN EXACT FRACTIONS, as the stored program keeps them (the
   tenths are compared as fractions, 412, 684, 694), turned to a float once, when handed. Needed by:
   `standing__the_mean_of_the_four`, `standing__fall_into_the_low`, `standing__print_steps`, `standing__prints`. Reads
   earlier flips only. Known at the call's tick.

9. **THE COUNT OF FLIPS, in five forms of the 51.** Flips to buying less flips to selling, running over the earlier calls of
   one line (`root/swing_fitting.py` `counted`, 670 to 701; exact fractions). FOR LINE60: `the_mean_of_the_four_at_0_9` and
   `fall_into_the_low_at_0_8` (handed on line60's calls; read by the count pieces and by two members). FOR LINE20:
   `the_mean_of_the_four_weighted`, `print_steps_weighted` and `print_steps_at_0_3` (kept inside, for three members of the
   starts; not handed on a call). Known at the call's tick.

10. **THE BOOK AT THE SETTLED QUOTE: two readings.** Which side is larger at the best quote, and over the best 3 price
    levels, read on the last row of an exchange event. `root/look_ahead.py` `the_book` (150 to 194) and `the_readings` (329
    to 335). Needed by the members `origin_size_at_the_best_quote` and `origin_size_of_the_best_3_levels`. Known at that row.

11. **THE TEN MEMBERS, read at an origin, handed as WORDS** ("above zero", "zero", "below zero", "with the trade", "against
    the trade", "true", "false", "empty", "not on this table": `root/fitting_walk.py` 584 to 601; `root/fitting_counts.py`
    152 to 155). By the table that holds each (the builder confirms it from the stored tables of a build day and stops if it
    differs):
    - STARTS ONLY: `dipole_with_at_the_origin` (`root/swing_trades.py` 481); `line60_last_call_low_steps_from_the_bail_level`;
      `origin_line20_flips_with_less_against_the_mean_of_the_four_weighted`, `..._print_steps_weighted`,
      `..._print_steps_at_0_3`; `origin_line60_flips_with_less_against_the_mean_of_the_four_at_0_9` (from the line's last
      call at or before the origin: `root/swing_fitting.py` `the_starts`, 948 to 970).
    - CALLS ONLY: `count_at_the_origin_with_less_against_the_mean_of_the_four_at_0_9` (the call's own line's count at its
      last call at or before the origin: `root/fitting_counts.py` 261 to 265). IT IS EMPTY on a call for which no way out is
      read (`root/swing_fitting.py` 914), though a last call exists; such a call can still be offered to a stack with none
      of the ten ways out (it reads `apart_free`).
    - BOTH: `origin_line20`; `origin_size_at_the_best_quote`; `origin_size_of_the_best_3_levels`
      (`root/swing_fitting.py` `_look_ahead_at`, 433 to 463, called for calls at 850 and for starts at 990).
    A CALL AT THE ORIGIN'S OWN TICK COUNTS as the last call (`root/swing_fitting.py` 951): at a tick the calls are worked
    before the lines. Known at the origin.

12. **THE WAYS OUT OF A LINE, five of the ten.** b2, b3 (with b1, the first later print beyond the level, as its
    condition), x1, x2 and x3p, each with the tick it falls on. ONLY FOR A LINE THAT IS NOT APART, and only after its
    origin (`root/stack_layers.py` 198 and 203). `root/swing_trades.py` `trades` (488 to 561); `root/swing_fitting.py`
    `ways_out` (468 to 569), `ride_exit` (349 to 362) and `the_guard` (365 to 401). Needed by the four columns of the
    closes. Each is a wait that ends at a later tick: it is handed at that tick, never before.

Handed empty, because the stored program refuses a filled cell there: the five columns `at_the_origin__b3`, `__b2`, `__x2`,
`__x3p`, `__x1`.

## Exactly what is made, layer by layer (and so exactly what is held to the stored tables)

| layer | rows made | columns made | of the stored layer, NOT made |
|---|---|---|---|
| `stack-calls` | every call that has a tick, of both lines, in the order line then hump inside a tick | `call_line` (the number given at the tick), `line`, `way`, `is_a_flip`, `tick_position_on_tape`, `standing__prints`, `standing__print_steps`, `standing__fall_into_the_low`, `standing__the_mean_of_the_four`; ON LINE60'S ROWS ALSO `flips_buying_less_selling_the_mean_of_the_four_at_0_9` and `flips_buying_less_selling_fall_into_the_low_at_0_8` | `began_by` and the other stored words of a call; `standing__contracts` as a handed column; the 49 other forms; the two handed forms on line20's rows |
| `stack-lines`, the starts | every start that has an origin, all five kinds, both ways, those that are no start among them | `table`, `key`, `kind`, `side`, `apart`, `apart_free`, `dipole_at_the_origin`, `origin_position_on_tape`, `origin_received_ns`, `origin_own_quote_steps`, `origin_other_quote_steps`, the five `at_the_origin__` columns (empty), the ten `m__` columns (words) | the 307 other `m__` columns; `at_the_origin__` of the five other ways |
| `stack-lines`, the calls | ONLY the calls whose kind is "the flips of line60" (the one kind of call a stack starts from) and that have an origin | the same columns | the rows of line20's calls and of line60's calls that are not flips; the same columns as above |
| `stack-closes` | for each line made that is not apart, each of b2, b3, x1, x2, x3p that closes after the origin | `table`, `key`, `way`, `close_position_on_tape`, `close_received_ns` | the closes under b1, bq, x3q, j1, j2; the closes of lines not made |

MADE INSIDE AND NOT HANDED, held to the stored tables all the same wherever a stored table has them: every read of the two
lines; the value of each line at every tick; the humps; the starts' levels and start prints; a call's hump number, level,
`seen_at_its_tick` and `no_way_out_read`; the four figures of the old stretch; `standing__contracts`; line20's three forms
of the count; b1.

`stack-calls.call_line`, `stack-lines.key` of a call and `stack-closes.key` of a call are ONE number
(`tools/decider/stack_trader.py` 138, 186 to 187).

## Not on the list (made before, read by no piece of the 86 stacks)

- 307 of the 317 members of the fitting; 46 of the 51 forms of the count.
- The lines, members and closes of every call but the flips of line60 (no stack starts from another kind of call).
- The ways out bq, x3q, j1 and j2 as closes; the rides table; `began_by`; a third and a tenth of any figure.
- The swing list of `root/price_swings.py`, the turns table, a hump's end and everything said of a hump afterwards.
- The flow over 300 seconds and the turn of a line; the book readings at 2, 5 and 10 levels and of the whole book.
- The stored program's own trades, its turns and its hump table (`root/crypto_ng_tick.py`); the legs and their peaks; the quote
  runs; the flow peak; the information measure; the research threads; the peak story; the together facts; the book totals.
- Every outside column (weather, storage, positioning, wind, gas burn, the curve).

## Three things that are not knowable at the tick as they are stored, and what is done

1. **A call's number (`call_line`).** The stored table numbers all the 20-second calls first and then all the 60-second
   calls (`root/swing_fitting.py` 885 to 886), which needs the whole trade day. The pieces use it only as a name, and to
   settle which of several lines at one tick a stack takes first. The real-time ROOT gives each call the line's index times
   a large fixed number plus the hump's number on that line (it stops if a hump's number reaches the fixed number): the same
   order for any two calls. After a run the two numberings are matched by line, tick and way, then by order inside the tick,
   never by the hump's number (see 2).

2. **Trades leaving the span at the very nanosecond of a later row.**
   - WHAT THE STORED LINE DOES: one read at a trade, with the trades leaving at that same nanosecond folded into it
     (`crypto_ng/tick.py` 93 to 109). A tick of that nanosecond that stands BEFORE that trade on the tape has, in the stored
     columns, the value from before the leaving.
   - WHAT A FORWARD PROGRAM CAN DO: it cannot know a trade is still to come. It books the leaving at the first tick of that
     nanosecond, before that tick's own action. Where no trade with a side follows at that nanosecond this is exactly what
     the stored line does, and waiting would be late.
   - WHAT CAN DIFFER where a trade with a side does follow at that nanosecond: the value at the ticks of that nanosecond
     before the trade; one more read (the trade's own read then has none leaving); a hump that begins earlier, on trades
     leaving, at another tick; and, where the leaving takes the line across zero and the trade brings it back, TWO MORE HUMPS
     AND TWO MORE CALLS. FROM THERE ON every later hump number of that line, every later standing and every running count of
     that line can differ, and so can members, exits by the count turning, and trades: TO THE TRADE DAY'S END.
   - A PRINT WITH NO SIDE AT THAT NANOSECOND: the stored programs stop if a read of trades leaving shares a nanosecond with
     a print (`root/swing_turns.py` 183). That can only be a print with no side (a trade with a side is folded with the
     leaving and stops nothing). It did not happen on the three trade days; that is shown for prints with no side only. A
     live trade day cannot be stopped: the leaving comes first, and such a print counts for a call made on trades leaving
     only if it is at or before the call's tick on the tape.
   - COUNTED AND LISTED, each with its tick: every case of either kind. A difference from this is not a mistake of the
     real-time ROOT: there the stored line knew something early.
   - NOT SHOWN BY THE 30-MINUTE TEST of 2026-11-29: that test held the draft's VALUES AT TICKS to the stored columns (18,460
     values, none differing); it did not hold reads. The draft takes off all the trades due in one step, so several leaving
     moments between two ticks make one value there. And it was on trade day 2023-10-02 itself.
   - HOW OFTEN: not known. By the reviewer's own arithmetic, said by it as speculation, a trade leaving at exactly a later
     row's nanosecond should be very rare with nanosecond times; if it never happens on the build days, the build cannot
     show this branch works, and it is named as never exercised.

3. **Reads after the last tick.** The stored line makes reads up to the trade day's close when no tick follows. Nothing can be
   traded on them, and calls with no tick are not in the stack layers. The real-time ROOT makes them when it is told the
   trade day has ended, marked as seen by no tick.

## What it is handed, and what it is never handed

Handed: the row's columns of section 0, one row at a time in tape order (a stored row outside the trade day for the book
alone), and once at the start the book as it stands when the trade day's rows begin. Never handed and never opened: anything
under `afterwards/`, the three stack layers, the swing tables, the fitting's tables, the stored lines, the research columns,
or any other column made from the rows.

CORRECTED 2026-12-27 UTC, WHERE TWO FUNCTIONS ARE (a numbered search of the byte copies by the main session, before the third builder's brief was written; the item's own text stays as written above). Item 12 names `ride_exit` (349 to 362) and `the_guard` (365 to 401) as functions of `root/swing_fitting.py`: THEY ARE IN `root/swing_trades.py`, beginning at 349 and 365, and `trades` of that program begins at 404 (not 488). `ways_out` is in `root/swing_fitting.py`, beginning at 468, the next function (`hold_state`) at 572. In item 11, `_look_ahead_at` begins at 433 and the next function at 468. The closes layer (`root/stack_layers.py` `closes_layer`, 191 to 225) orders its rows by the close's received time, its tick, the line's table, its key, then the way's name as text.
