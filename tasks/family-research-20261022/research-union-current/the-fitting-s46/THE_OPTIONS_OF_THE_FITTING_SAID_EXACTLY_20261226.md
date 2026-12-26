# The fitting: its two tables, its stacks and their claims, said exactly (forty-sixth session, 2026-12-26; first writing)

WHAT THIS PAGE IS. The design `THE_FITTING_DESIGN_20261226.md` (beside this file) as Greg took it ("Yes to all three, you have my go and I'll raise your
thinking"), with every new column, every stack and every count said exactly enough to be built ONE way only, and with each stack's claim. IT IS WRITTEN AND
COMMITTED BEFORE ANY TABLE OF THE FITTING EXISTS: when this page is committed no table that lays a call of a line, a reading of the look-ahead, a count of
flips or a hold beside what came of a start has been made by us, on any trade day. Nothing here is a result. Results stay in `ALL_RESEARCH_IN_ONE_PLACE.md`.

HIS THREE CHOICES, TAKEN: (1) no size of "big" is chosen: the count of flips so far is carried at every tenth of standing and weighted by standing; (2) the
architect's readings are made again by our own checked program from our stored files, and no figure of his is entered or used; (3) the first second after
18:00 is its own piece, laid apart.

HOW IT IS READ (his words): there is no right or wrong, only why and how; a count says what stood and what came; a piece may explain one case only; nothing
is dropped, ranked, eliminated or discounted for being only part of the picture; "this isn't a contest or a this or that thing, it's a this and that thing";
everything is there for the deciders to select from; anything that goes further is better. EVERY PIECE AND EVERY STACK BELOW IS AN OPTION with its counts as
its record, never a gate. PROVISIONAL AND GROSS: no fee, fill, slippage or other cost is in any figure and no fill is assumed. Each trade day and each way
its own (2023-10-02 | 2023-10-03 | 2023-10-17; six cells); trade day 2023-10-18 is refused before anything of it is read. No fixed count of ticks, trades or
seconds is a start, a hold or an exit (the 20 and the 60 seconds are the two lines' own formulas; the 300 seconds is the flow's own span, under its own
name). No mid price is used: price is the print, the settled best bid and the settled best ask, each its own.

WHAT HAS ALREADY BEEN SEEN, SAID ONCE FOR ALL OF IT. Everything of entries BS-01 to BS-07 and D-08 (the join table's counts of BS-07 (2) to (6) among
them). The architect looked at all three research trade days many times, with the dipole's calls, the size of the push that ended, the first going back
and the count of flips (his addenda 2 to 4; his figures cross the quote or stand at a middle price and are not ours), and the main session read his pages
and all 309 of his pictures. So for these three trade days NOTHING BELOW IS REGISTERED BEFORE IT WAS SEEN IN SOME FORM. What has not been seen by anyone
when this page is committed: the calls of our own stored lines laid on our starts and our ten ways out at the settled quote; our own count of flips; the
look-ahead's readings at a start; the holds on a trade's own life; a way back in after bail 2. That is the new thing. A claim registered from this page
says both.

Everything is said for a BUY AT A LOW and for A CALL TO BUYING. A sell at a high and a call to selling are the same turned over: low, below, above,
higher, bid, buyers, buying mean high, above, below, lower, ask, sellers, selling, and the lines' signs are turned with it.

## 1. The readings this page stands on (the words of the join table's page, unchanged)

A TICK, THE PRINT STANDING, THE SETTLED QUOTE, THE OWN-SIDE AND THE OTHER-SIDE QUOTE, THE TWO LINES AT A TICK (the decider's columns `exhaustion_20s` and
`dipole_60s`; WITH a buy above zero, AGAINST below zero, neither at zero or empty), AN ORIGIN, THE TEN WAYS OUT (b1, bq, b2, b3, x1, x2, x3p, x3q, j1, j2)
and THE GUARD are those of `the-bigger-swings-step-6-part-2-s45/THE_OPTIONS_OF_STEP_6_PART_2_20261226.md` (third writing) as `root/swing_trades.py` builds
them (Markets `8cdb7ef`). A READ of a line is one value of the stored line (`crypto-ng-tick/`): made by a trade received, or by trades leaving the line's
span at a moment with no tick; reads are laid among the prints BY PLACE ON THE TAPE as `root.swing_turns.by_tape_place` lays them. A HUMP is step 2's:
the reads a line stays on one side of zero (`root.swing_turns.humps_of`); at zero or empty the line is on neither side and in no hump.

THE JOIN TABLE IS NOT MADE AGAIN. The new columns on the starts lie in a table BESIDE it, one line for every line of the join table in the same order,
joined by `trade_line`. His answer 7 (the two holds given columns on the trades) is met there; the join table's program does not change, so the mend
`8cdb7ef` needs only its read.

## 2. A CALL (the architect's "flip", made from our stored lines)

- A CALL is the first read of a hump: one line of step 3's table of kind "a line came over" (`afterwards/swing-candidates/`), which is one line of step
  2's humps table (`afterwards/swing-turns/research-line-humps-and-price-<trade day>.parquet`), for the 20-second line and for the 60-second line, each
  its own. A call TO BUYING is a hump on the buying side. THE TABLE OF CALLS HAS ONE LINE FOR EVERY SUCH LINE, none left out, in step 3's order,
  named by step 3's `candidate_line` (its number in step 3's table) and by `line` and `hump`.
- WHERE IT CAME FROM is step 2's `came_from`, copied; a call "from the other side" is A FLIP; the others (from zero on its own side again; the first of
  the trade day) are kept with every column and are not counted as flips. HOW IT WAS BROUGHT OVER is step 2's `began_by`, copied: "a trade" (a fresh
  trade received) or "trades leaving" (old trades leaving the span).
- THE CALL'S TICK: for a call made by a trade, that trade's own row; for a call made by trades leaving, the first tick received after that moment (a
  decider is asked at ticks). `seen_at_its_tick`: true where the decider's column of that line at the call's tick stands on the call's side; false where
  the line had left that side before a tick came, or no tick of the trade day follows. A call not seen at its tick keeps its line and every column that
  is known without a tick; no origin, no way out and no hold is read on it, and its line says so.
- THE CALL'S ORIGIN: the last row of the call's tick's own exchange event. THE CALL'S START PRINT, for the bookkeeping of price only (the highest print,
  the dip, the guard): the print standing at the call's tick.
- THE CALL'S BAIL LEVEL: step 2's `low_price` of its hump: the lowest print since the line was last on the buying side (the architect's "the old push's
  furthest price", from our prints). Where step 2 holds no low, the line says "no low" and no way out is read.
- NO START: where a print of the origin's own exchange event, received after the call's tick, is below the bail level, the line says so (the join
  table's own words) and no way out is read. Where the print standing at the origin is itself below the bail level, the same.
- THE OLD STRETCH of a call: the places on the tape after the line's last read on the call's side before this hump (from the trade day's first print
  where there is none) up to, and not with, the call's own read. ITS PRINTS are the prints in it; a print that made the call's own read is not among
  them. Four figures of it, each known at the call's own place on the tape:
  `old_stretch_prints` how many prints;
  `old_stretch_contracts_its_way` the contracts sold less the contracts bought over those prints for a call to buying (a print's side is the tape's own
  mark, as the line's formula reads it; a print with no side counts nothing);
  `old_stretch_print_steps_its_way` the print standing just before the stretch began less the last print of the stretch (the print standing just before
  the call's own read), in price steps, a fall counted up for a call to buying (empty where no print stood before the stretch);
  `old_stretch_fall_into_the_low_steps` the highest print from the print standing just before the stretch began up to the low's print, less the low, in
  price steps (empty where there is no low).
- THE STANDING of each figure, a number from 0 to 1, never a cut-off: among the FLIPS of the same line already made on that trade day before this call
  (both ways together), the share whose figure is smaller plus half the share whose figure is equal; empty where no earlier flip holds the figure.
  `old_stretch_standing` is the plain mean of the four standings (empty where any of the four is empty). It is one number for reading four numbers at once;
  the four are carried beside it and none is dropped for it.
- THE COUNT OF FLIPS SO FAR (his choice 1), for the 60-second line and for the 20-second line each its own, known at a call's place on the tape with
  that call counted: for each tenth t = 0.0, 0.1, ... 0.9, `flips_so_far_buying_less_selling_at_<t>`: the flips so far of that line whose
  `old_stretch_standing` is at or above t (at 0.0 every flip, one with an empty standing too) to buying, less those to selling; and
  `flips_so_far_weighted_buying_less_selling`: the sum of `old_stretch_standing` (empty counted 0) of the flips to buying less that of the flips to
  selling. No tenth is named over another.
- HOW FAR A CONTRACT MOVED PRICE SO FAR, BUYING LESS SELLING (the architect's A12, from our prints): over the flips so far of the 60-second line with this
  one, for the old stretches of the buying side (those that ended in a flip to selling) the sum of `old_stretch_print_steps_its_way` over the sum of
  `old_stretch_contracts_its_way` where that sum is above zero, less the same for the selling side; empty until both sides hold one.
- ON EVERY CALL'S LINE BESIDE THESE: the clock (`seconds_since_the_trade_day_opened`, from 18:00 Eastern; `seconds_left_in_the_trade_day`); at the call's
  start print the join table's own readings of the trade day so far (the lows of its way still unbroken and at how many prices; the steps above the trade
  day's low so far; the place in the trade day's range so far) and `later_extreme_so_far` ("the low" where the trade day's lowest print so far was printed
  after its highest so far, "the high" the other way, empty where they are one price) with the seconds since each; the look-ahead's readings at the
  origin (section 3 (c)); the best bid and ask and their sizes at the origin; the other line's side at the origin; `low_line`, the line of the lows table
  (`afterwards/swing-lows/`) whose print is the call's low print for the call's way (empty where that print is not a low of that table); the ten ways
  out read from the call's origin with the call's bail level, with the join table's own columns for each (`<way out>`, its closing tick, both quotes'
  changes, its result, how long by seconds, ticks, exchange events and prints, the guard's columns, which piece spoke, what came after the ride exit's
  close); the holds of section 3 (e); the first going back of section 3 (f), read for the call's own line. SO THE FLIP ALONE IS KEPT AS A START OF ITS OWN.
  What kind a call was by price's own swings is NOT made again: step 2's table holds it on the same line (`low_is_swing`, `low_swing_steps`,
  `steps_still_to_go`, `low_broken`), known only afterwards.

## 3. The new columns on every start (one line for every line of the join table, by `trade_line`)

(a) THE LAST CALL AND THE NEXT, for the 20-second line and the 60-second line each (`line20_`, `line60_`): `last_call_line` (the call's line in the table
    of calls: the last call of that line whose tick is at or before the origin; empty where none); `last_call_is` (with the trade, against the trade);
    `last_call_still_stands` (the line at the origin is still on that call's side); how long ago, from the call's tick to the origin, in seconds, ticks,
    exchange events and prints side by side; its `began_by`, `came_from` and `old_stretch_standing`, copied; `last_call_low_steps_from_the_bail_level`
    (that call's bail level less the start's bail level, in price steps: above zero where the call's low stands above the start's);
    `next_call_with_line` (the first call of that line TO THE TRADE'S SIDE whose tick is after the origin; empty where none by the trade day's end) and
    the seconds, ticks, exchange events and prints from the origin to it: known at that call's tick, not at the origin.
(b) THE COUNT OF FLIPS AT THE ORIGIN, the trade's way counted up, for each line: the eleven figures of section 2 as they stood after the last call at or
    before the origin (`origin_<line>_flips_with_less_against_at_<t>`, `..._weighted`); and for the 60-second line the contract figure, the trade's way
    counted up. Empty before the trade day's first flip.
(c) THE LOOK-AHEAD AT THE ORIGIN (entry D-08's twelve readings, by `root.look_ahead`'s own functions, none made anew): for each reading
    (`size_at_the_best_quote`, `size_of_the_best_2_levels`, `_3_`, `_5_`, `_10_`, `size_of_the_whole_book`, `line_20s_side`, `line_20s_turn`,
    `line_60s_side`, `line_60s_turn`, `flow_300s_side`, `flow_300s_turn`): `origin_<reading>` (with the trade, against the trade, no reading) and how
    long it had stood so at the origin, in seconds, exchange events and prints. A book reading is the one at the origin's own settled quote; a line's
    reading is its last read at or before the origin by place on the tape.
(d) THE TRADE DAY SO FAR: `seconds_since_the_trade_day_opened`; `later_extreme_so_far` at the start print and the seconds since each. (The lows still
    unbroken, the steps above the trade day's low so far and the place in its range so far are on the join table's own line.)
(e) THE HOLDS ON THE TRADE'S OWN LIFE (his answer 7). THE TRADE'S HIGHEST PRINT at a print is the highest print from the start print up to and with it.
    THE HOLD STATE AT A TICK AFTER THE ORIGIN, by the print standing and the two lines at that tick, one of four words:
    "H1": the print standing is the trade's highest print, it stands above the start print, and both lines are against the trade;
    "H2": the print standing is below the trade's highest print, that highest print stands above the bail level, the 20-second line is with the trade,
    and price has come back half or less (highest less print is at most print less bail level);
    "the ride exit's state": below the highest print, the highest above the bail level, both lines against the trade, back more than half;
    "none of them".
    H1 SPEAKS at a print after the origin that is above every print of the trade before it, where the state at its tick is "H1". H2 SPEAKS at EVERY print
    after the origin (a print at the price of the print before too) where the state at its tick is "H2". THE TRADE'S LIFE, for counting them, runs from
    the origin to the print bail's print (or the trade day's end). For each of the two: `<h>_prints_in_the_life`; the first print it spoke at (its place,
    its received time, its steps from the start print, and seconds, ticks, exchange events and prints from the origin); and, known only afterwards, of the
    prints it spoke at, how many were followed first by a print above the trade's highest print as it stood there, how many first by a print below the
    bail level, how many by neither. For each of the ten ways out: `<way out>_h1_prints_before` and `<way out>_h2_prints_before` (the prints each spoke
    at after the origin up to and with the closing tick) and `<way out>_hold_state_at_the_close` (the hold state at the closing tick).
(f) THE DIPOLE'S FIRST GOING BACK (the architect's F11, in our readings): the first tick after `dipole_first_with_position_on_tape` (the join table's
    column) at which the 60-second dipole is AGAINST the trade. Its place and received time; seconds, ticks, exchange events and prints from the origin
    and from the first tick the dipole was with the trade; the print standing less the bail level and the trade's highest print less the bail level, in
    price steps; the own-side and the other-side quote at that tick's event's end less the bail level; the 20-second line there; the hold state there;
    and, known only afterwards: `first_going_back_then`, whichever came first after it: "a new high of the trade" (a print above the trade's highest
    print as it stood there), "a print below the bail level", "neither by the trade day's end", "it stood below the bail level already". Empty where the
    dipole was never with the trade or never went back.
(g) BACK IN AFTER BAIL 2 (the architect's C7 and C5, his rule kept as it is), on the kinds whose bail level is the low (at the low; above; higher, under
    the low): `back_in_trade_line`, the line of this table of kind "back" and the same side whose `low_lines` hold this line's earliest low (empty where
    that low gave no start "back"); `back_in_is` ("after bail 2 closed", "before bail 2 closed", "bail 2 never closed"), by the back start's origin
    against bail 2's closing tick; and, where it came after: the seconds, ticks, exchange events and prints from bail 2's closing tick to the back
    start's origin; the back start print less the print standing at bail 2's close, in price steps; the own-side quote at the back start's origin less
    the own-side quote at the end of bail 2's closing event, and the same for the other-side quote, each its own. No fill is assumed: what coming back in
    costs is read from both quotes, not written as one figure.

## 4. When each column is known

Every column of the receipt carries one of: at the call's own place on the tape; at the start print's own tick; at the origin; at its own tick (a close,
a first going back, a next call: and that it did NOT come is known only at the trade day's end); at its tick's event's end; only afterwards; a key, never a
reading. Both tables lie in `afterwards/swing-fitting/` and are never handed to a decider as they are. The columns of section 2 and of 3 (a) to (d), and the
hold state of 3 (e), are in a form a decider could be handed at the tick; which of them get a checked known-at entry (his answer 4) is decided when the
counts have been read, and is put to him.

## 5. The counts

THE LAYING, one rule for every stack. A stack names MEMBERS: columns of the two tables and of the join table. A member that holds words is laid by its
words; a member that holds a number is laid by its sign (above zero, zero, below zero, empty) and, beside that, by the tenth it stands in among the lines of
its own cell that hold it (THE TENTHS ARE GROUPS ONLY TO BE READ: no tenth is a cut-off and none is named over another). A CELL is one trade day, one way
and one kind of start (for the table of calls: one trade day, one way, one line). For every cell, for every combination of the members' groups that occurs,
AND FOR EVERY SMALLER SET OF THE SAME MEMBERS DOWN TO EACH MEMBER ALONE AND TO NO MEMBER AT ALL (the whole cell), and under each of the ten ways out: the
lines; the distinct closing ticks (so starts that share one close are seen as one happening beside the lines); the lines by the join table's result (above,
unchanged, below, open at the end of the trade day, no own-side quote), with "closed at the origin" and "no life at the quote" counted apart; of those
above, how many by more than the gap at the origin; the own-side quote's change and the other-side quote's change in whole tenths of their spread (the
whole distribution, never a mean). A combination that holds one line is laid like any other. BESIDE EVERY COUNT, THE SAME COUNT SLID, 20 times: the lines
of the cell are kept in the order of their origins, and for the k-th slide a line's members are laid beside what came of the line whose origin is the
first at or after its own origin plus k parts in 21 of the trade day, going round at the trade day's end. A count is said by its side beside its 20 slid
counts (above, below, inside): THAT IS NOT A VERDICT AND NAMES NO CAUSE.

THE STACKS (S1 to S8 of the design; S9, two trades beside one another, is laid from the others' tables and has no count of its own), each with ITS CLAIM
(what the members together are thought to say and why), WHAT WOULD SHOW IT DOES NOT HOLD ON A CELL, and WHAT ELSE COULD EXPLAIN IT. A claim that does not
hold on a cell is kept with that cell beside it; what differs between the cells is then looked for. No claim is a gate.

S1. THE LOW IS THERE FIRST, THE CALL CONFIRMS. Members, on the starts whose dipole is not with the trade at the origin: the kind of start;
    `line60_next_call_with` by its `old_stretch_standing` and its `began_by`; which came first after the origin, that call's tick or the print bail's.
    CLAIM: where the next call to the trade's side comes before the level breaks, more starts close with the own-side quote above the origin under the
    handover (j2) than where the level breaks first, and more so the higher the standing of the push that ended. MECHANISM: a selling push that ends at a
    level still standing has spent itself against resting size; the bigger the push, the more of the day's selling it held. NOT SO ON A CELL where the
    two groups close above alike or the other way, or no differently from their slid counts. ELSE: the call comes first simply where price has already
    risen (the dipole is made of the same trades), so the reading is price's own; the trade day's way.
S2. THE CALL IS THERE FIRST, THE NEXT START THAT WAITS ENTERS. Members, on the kinds above, higher (both) and back, where the dipole's last call is with
    the trade and still stands at the origin: that call's `old_stretch_standing`, its `began_by`, `line60_last_call_low_steps_from_the_bail_level` (the
    start stands on a low above, at or below the call's low), how long ago the call was. CLAIM: a start that waits, taken after a call with a high
    standing and on a low at or above the call's low, closes above the origin more often under the exit state (x1) and the handover than one with no
    such call. MECHANISM: a higher low after a big push has ended is the first test of the old low by sellers who are no longer leading. NOT SO where the
    groups do not differ, or not past slid. ELSE: the starts that wait already close above in all six cells under x1 (BS-07 (6)); a call still standing
    is nearly always there (the dipole is with half the starts), so the standing must carry it, not the call.
S3. THE LOOK-AHEAD ON THE ENTRY TICK. Members: each of the twelve readings of 3 (c) at the origin, alone; then the size at the best quote with the best 2
    and the best 3 levels; then the two turns of the lines. On every kind of start, and on the calls. CLAIM: at a start at the low, where the size at the
    best quote leans against the trade at the origin, more starts have no life at the quote or are closed by the quote bail at once than where it leans
    with; the reading says nothing past the first second or so. MECHANISM: D-08: the larger size at the best quote goes with the quote's next change for
    milliseconds to tenths of a second. NOT SO where the two groups hold no-life and quick quote bails alike. ELSE: at a low the bid has just been hit,
    so its size is small by what a low is: the reading may only say again that this is a low.
S4. THE TRADE DAY'S WAY, KNOWN AT THE TICK. Members, each alone and together: `origin_line60_flips_with_less_against_at_<t>` for every tenth and the
    weighted one; `later_extreme_so_far` turned to the trade's way; the place in the trade day's range so far; `origin_flow_300s_side`; the contract
    figure; the lows still unbroken. The lines whose origin lies in the first second after 18:00 are laid apart and are in no other group. CLAIM: starts
    taken with the count of flips (more big pushes of the other side have ended than of the trade's side) close above the origin more often, and stay
    open longer under the guard, than starts against it; the lean grows with the tenth. MECHANISM: the side whose pushes keep running out is losing the
    trade day. NOT SO where with and against close alike, or the lean does not grow with the tenth, or on the cells against the trade day's net way
    (2023-10-02 up, 2023-10-03 down) only. ELSE: three research trade days, two that fell and one that rose, none sideways: any reading that leans with
    the trade day's way does this; the count has no way out of its own.
S5. THE DIPOLE'S FIRST GOING BACK IS A HOLD QUESTION. Members, at the first going back of 3 (f): the hold state there; the print standing less the bail
    level; the share of the way up still held (print less level over highest less level); the 20-second line there. What came is read by
    `first_going_back_then` and under each way out that closes after it. CLAIM: where at the first going back the hold state is H2, or price stands well
    above the bail level, a new high of the trade comes first more often than a print below the level; where it is the ride exit's state, the level
    breaks first more often. MECHANISM: BS-04: on the way back a new high is still to come more often where the 20-second line is still with the ride
    and price has come back half or less. NOT SO where H2 and the ride exit's state are followed alike. ELSE: a trade already far above its level needs
    a longer fall to break it: the reading may be distance alone, which is why the steps are a member of their own.
S6. A WAY OUT BY THE KIND OF START AND BY WHAT STOOD AT ITS ORIGIN (N-26 (a) to (d) by a checked count). Members: the kind; `origin_line20`;
    `origin_line60`; whether the exit state already stood at the origin; life or no life at the quote. CLAIM: the difference between the kinds under one
    way out (BS-07 (6)) stays when the starts with no life at the quote and those the exit state closed at the next tick are laid apart, and when closes
    are counted as distinct ticks: the exit state carries on the starts that wait and the ride exit at the low. MECHANISM: a start at the low stands ON
    its bail level; a start that waits stands above it with the dipole more often already with it. NOT SO where the difference is gone once those lines
    are laid apart. ELSE: BS-07 (5) itself: shared closes, no life at the quote, the gap.
S7. BAIL 2, THEN BACK IN. Members, on the starts bail 2 closed: `back_in_is`; the steps between; the back start's own readings of (a) to (d). What came
    is the back start's own line under each way out. CLAIM: where the low is back over after bail 2 closed and the dipole's last call at the back
    start is with the trade, the back start closes above its origin more often than the starts "back" with no bail 2 before them. MECHANISM: a break
    that fails quickly has shown that the sellers who were back could not hold price below the level. NOT SO where the two kinds of back start close
    alike. ELSE: "back" already closes above in all six cells under x1; what the second start cost at both quotes may be more than it gives.
S8. ROOM FOR A FAR RUN AFTER A BIG PUSH ENDS. Members: `line60_last_call` standing (and `next_call_with` standing where the dipole was not with the
    trade); the way out. CLAIM: after a push of high standing has ended, the guard (x3p, x3q) and the ride exit close further above the origin than the
    exit state does on the same starts; after a push of low standing they do not. MECHANISM: the architect's lead (his point 6): the far runs came more
    often after a big life ended. NOT SO where the spread of the own-side quote's change under the guard is no wider on the high tenths than on the low.
    ELSE: a bigger push leaves price further from the trade day's other extreme, so any way out that waits has more room.
THE FLIP ALONE (the table of calls, the flips of each line): members `old_stretch_standing`, `began_by`, the count of flips at the call turned to the
    call's way, the look-ahead at the call's origin. CLAIM: under every way out a flip taken at its own origin closes with the own-side quote above the
    origin less often than below, at every standing; a fresh trade and more size on the call's own best quote lean it the other way for the first
    fractions of a second only. MECHANISM: the call is made by the trade that also moved the print, so the quote has already moved when a decider sees
    it. NOT SO on a cell where the flips of a high standing close above more often than below past their slid counts: that cell is then a start of its
    own, kept. ELSE: the bail level of a call is far below it after a big push, so a way out that reads the level leaves it open longer.

WHAT THE STACKS LEAVE. Every combination in which more starts closed below than above in all six cells, and every one that differs between the cells, is
listed as it stands, as conditions not to trade in or to leave fast and as things still to be explained; none is deleted and none is called a failure.

## 6. What is built, and how it is checked

- ONE PROGRAM, `root/swing_fitting.py`, with `tests/root/test_swing_fitting.py`. For a trade day it writes, into a folder outside the daily files:
  `research-fitting-calls-<trade day>.parquet` (section 2), `research-fitting-starts-<trade day>.parquet` (section 3), and `FITTING-<trade day>.json`
  (every column with what it is and when it is known; the lines by kind, way and line; how many calls are flips, were seen at their tick, hold no low or
  no start; sha256 of each table; the commits and tables it stood on). It reads the tape and the rows only through the gates the six steps use, the
  placed tables of steps 2, 3 and 6 and the look-ahead's own functions; it makes no line, changes no stored file and writes nothing into the daily files.
- THE COUNTS of section 5 are made by a second part (`root/fitting_counts.py` with its own check) from the three placed tables, after the two tables
  have been checked and read: it is a count over stored tables and holds no reading of its own.
- THE CHECKS, on the real stored files of each research trade day, each a recount by a second method, none made to pass by asserting less: every call
  found again by a plain walk over the line's reads; the old stretch's four figures, the standings, the counts of flips and the contract figure by a plain
  pass in tape order that keeps only what it has seen; every start's last and next call by a plain search; the look-ahead's readings at the origin
  against the placed readings table; the ten ways out on the calls by the join table's own plain walk tick by tick, on at least one call in ten of each
  line and on every call the first time a column is new; the hold states, the first going back and the way back in by a plain walk on at least one
  line in ten; every column's known-at word; the tape cut at an event's end (what is known at a place is the same when the tape ends there).
- ONE REVIEWER READ BEFORE THE BUILD (this page: is each column said one way only; does it agree with the built programs; can each be known where it is
  said to be; can each claim be shown not to hold by the counts as said). ONE REVIEWER READ AFTER (the new program, with the unread mends Markets
  `8cdb7ef` and `9a114ad`). The tables are placed on the daily files only after that read, one signed commit a branch.

## 7. What is not in it

The architect's dollar figures; an order rested at the own quote and a delay to the exchange (his F9 and F8: fill questions, Greg's, for a paper run);
any fixed count of ticks, trades or seconds; any cut-off on a line or on a standing; a mid price; anything of trade days 2023-10-16 and 2023-10-18; the
workbook that names 2023-10-18. The kinds of a flip by price's swings are known only afterwards and stay on step 2's table. THE CLAIMS ARE NOT YET IN THE
GRAPH: they are in git at this page's commit, before any table of the fitting exists, and are registered in the real graph, once, with the other new
entries (ticket 28), each naming this page and its commit.
