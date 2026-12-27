# Scout run 1075 (Haiku; 2026-12-27 UTC, fiftieth session): pointers for the list of every calculation under the three stack layers: its hand-back, word for word

Everything below this line is the agent's own report, word for word; nothing below it is the main session's. IT SAYS ITSELF THAT IT IS PARTIAL (its section "Gaps").

# Scout run 1075: hand-back

This hand-back is partial. The brief asks for every block (a) to (j), and several blocks are not complete. Gaps are listed at the end.

Scope limits kept: no file of trade day 2023-10-18 or 2023-10-16 was opened (`root/stack_layers.py` and `tools/decider/stack_trader.py` refuse them). Nothing under `RU/architect-options-20261226/`, `artifacts/`, `tasks/`, or any packed file was opened. No AWS, RunPod, Render, Supabase or GitHub tool was called. No numbers are pooled, averaged or ranked.

## Items (a) to (f) by program, in the walk order

### 1. `root/stack_layers.py` (the three layers; Markets trunk `77f5e03` per the ledger)
- (a) Path `/home/user/Markets/root/stack_layers.py`, 293 lines. Docstring lines 1-22. Functions: `placing()` 82-87, `lines_layer` 95-154, `calls_layer` 157-188, `closes_layer` 191-224, `layers` 227-235, `run` 238-278, `main` 281-292. Imports 33-39. `DAYS` line 41 = `("20231002","20231003","20231017")`.
- (b) Writes `stack-lines-<day>.parquet`, `stack-calls-<day>.parquet`, `stack-closes-<day>.parquet`, `STACK-LAYERS-<day>.json` (lines 252-277). zstd, row group 2000.
- (c) Reads `fitting_walk` (`FW`), `fitting_counts` (`FC`), `price_swings`, `swing_fitting`, `swing_lows`, `swing_trades`, and `checks`. Placement uses `np.searchsorted` on `D.Q["position"]`.
- (d) Whole-day arrays: lexsort over the day at lines 104, 164, 210. Line 145 refuses net way. Line 134 refuses `at_the_origin` filled for non-bq/x3q ways. Lines 198-203 check that closes come after origin. The per-trade walk is `FW.Day(day, rows_folder, rows_folder/"afterwards"/"swing-fitting")` at line 247.
- (e) Ledger (`WHAT_IS_DONE_AND_IS_NOT_DONE_AGAIN.md`, line 152): "made again in 8 to 9 s and under 1,500 MB a trade day". DROP_IN_FIFTIETH lines 120-121: `python3 -m root.stack_layers` 8 to 9 s, 1,417 to 1,490 MB.
- (f) `/home/user/Markets/tests/root/test_stack_layers.py` (line 1: "The check of `root.stack_layers` (the three layers a stack reads at a start, beside the rows)..."). Timing: 13 s, 1,734 MB at most (DROP_IN_FIFTIETH).

### 2. `root/fitting_walk.py` (the walk, one trade at a time; 1,031 lines)
- (a) Docstring lines 1-45 (begins "The bigger swings, the fitting: THE WALK of a trade day, one trade at a time ..."; includes "WHAT IS KNOWN AT THE TICK: a layer reads only a column whose known-at word is the origin or earlier" and "WHICH STACK TO WALK IS NOT KNOWN AHEAD"). Functions: `read` 100-111, `lines_of` 121-160, `event_end` 163-172, `count_reading` 223-241, `next_flip_against` 284-294, `print_across` 297-307, `one_of_the_ten` 312-320, `first_of` 323-346, `walk` 351-368, `fall` 371-376, `class Walked` 379-436, `slid` 439-461, members 466-567, `class Day` 569-713 (`_members` 584-601, `line` 690-713), `first_lays` 739-814, `run` 891-998.
- (b) Writes `research-fitting-walk-stacks-<name>-<day>.parquet`, `research-fitting-walk-trades-<name>-<day>-partNN.parquet`, `FITTING-WALK-<name>-<day>.json`.
- (c) Reads whole-day `SL.stored_rows` (line 105) and `FC.calls_table` / `FC.starts_table`. Net way from `FC.net_way` (lines 577, 669), labelled "KNOWN ONLY AFTERWARDS" (lines 819, 855).
- (d) Whole-day lexsort at line 156. Lines 157-159: a trade whose way out never closes is marked at the trade day's last exchange event end. Lines 235-238 `count_reading`: "first turned call after last-at-or-before origin", a look-forward by design. Lines 290-293 `next_flip_against`: "whose tick is after the origin", a forward search. `print_across` 297-307 is a forward search. `walk` 351-368 is the only sequential, one-trade, stateful loop (taken, side, ref when prove).
- (e) Ledger lines 139-142 and 149: first lays 30-32 s, 2,310-2,464 MB; `--count-only` 6 s, 1,164 MB; test 190-206 s, 2,599-2,751 MB; third-lay walk on three days 90.2 and 95.0 s (figures partly cut by grep).
- (f) `/home/user/Markets/tests/root/test_fitting_walk.py` (line 1: "The check of `root.fitting_walk` ... THE WALK of a trade day, one trade at a time").

### 3. `root/fitting_counts.py`
- (a) Docstring lines 1-31: "The bigger swings, the fitting: THE COUNTS (section 5 of the page), made from stored tables only." Lines 3-4: "every group here ... is made from a whole cell of a trade day and is known only afterwards; nothing of it is handed to a decider." Imports 43-48. Readers: `columns_of` 103 (`pq.read_table` line 110), `starts_table` 160, `calls_table` 247, `members_of` 290, `net_way` 911 (`LR.table` line 915), `run` 922-989.
- (b) Writes counts, groups and sets parts (`run` 922-989).
- (c) Reads stored tables written by `swing_fitting` and `fitting_walk`; `net_way` reads `position_on_tape` and `price`.
- (d) Made from whole stored cells (not a tick walk). Body not fully read (see gaps).
- (e) Ledger line 129: 543 s, 2,965 MB; line 130: program 595.0 s, 2,984 MB; 747.4 s, 3,099 MB; 613.7 s, 2,963 MB; test five tests.
- (f) `/home/user/Markets/tests/root/test_fitting_counts.py` (line 1: "The check of `root.fitting_counts` ... Made on the REAL stored tables of a research...").

### 4. `root/swing_fitting.py` (the calls of the two stored lines; the starts; the new columns)
- (a) Docstring line 1: "THE BIGGER SWINGS, THE FITTING (entry N-27): the calls of the two stored lines, and the new columns on every start." Lines 33-36: both tables are in afterwards and never handed to a decider. Functions: `tape_sides` 370-376, `context` 379, `_look_ahead_at` 433-466 (line 438 check), `ways_out` 468, `look_ahead_of` 1037-1045, `placed` 1082-1089, `read` 1091-1108, `run` 1110, `write` 1121-1160.
- (b) Writes the swing-fitting tables under `afterwards/swing-fitting/`.
- (c) `placed()` reads `afterwards/swing-lows/research-swing-lows-<day>.parquet`, `research-swing-lows-candidates-<day>.parquet`, `afterwards/swing-turns/research-line-humps-and-price-<day>.parquet`, `afterwards/swing-candidates/research-swing-candidates-<day>.parquet`, `afterwards/swing-trades/research-swing-trades-<day>.parquet`. `read` (1091-1108) also calls `LR.stored`, `ST.by_tape_place`, `SL.stored_rows` (1100), `STR.lines_at_the_ticks`, and `look_ahead_of` (1106).
- (d) Whole-day arrays. `_look_ahead_at` 433-466 is the per-moment read.
- (e) Ledger lines 128-129: program 49.3 s, 1,821 MB; 55.9 s, 1,926 MB; 45.1 s, 1,789 MB; later 52.4 s, 2,087 MB; 78.5 s, 2,169 MB; 55.7 s, 2,019 MB. Test 414.9 s, 2,880 MB; 687.1 s, 3,078 MB; 360.3 s, 2,760 MB.
- (f) `/home/user/Markets/tests/root/test_swing_fitting.py` (line 1: "The check of `root.swing_fitting` (the bigger swings, the fitting: the calls of the two stored lines...").

### 5. `root/price_swings.py` (steps 1 and 1b)
- (a) Docstring lines 1-49. Lines 41-44: "EVERYTHING HERE IS KNOWN ONLY AFTERWARDS ... NO LINE EXISTS AT ITS ORIGIN'S OWN TICK". Functions: `refuse_the_test_day` 136-138, `stays` 141-144, `one_way` 147-178 (line 176 backward read `came`), `swings` 181, `run` 383-444. `PLACE` line 68, `WHY_PLACE` line 69.
- (b) Writes `afterwards/price-swings/` (swing tables and pictures).
- (c) Reads `LR.stored` (line 392), which reads the stored `crypto-ng-tick-tape-trades`, `crypto-ng-tick-line-20s` and `crypto-ng-tick-lean-60s` files (`leg_renders.py` 118-133).
- (d) Whole-day arrays. `one_way` uses monotone stacks over the whole day (lines 152-168). Line 176 is a backward read.
- (e) Ledger line 105: test 7 s, 214 MB; run 44 s, 403 MB on 2023-10-02; steps 1-2 "5 to 10 s, 218 MB"; pictures "42 to 45 s a trade day, 475 MB at most".
- (f) `/home/user/Markets/tests/root/test_price_swings.py` (line 1: "The check of `root.price_swings` (the bigger swings, steps 1 and 1b)...").

### 6. `root/swing_lows.py` (step 6 part 1)
- (a) Docstring lines 1-20 ("THE BIGGER SWINGS, STEP 6, PART 1: EVERY LOW ON ITS OWN LINE"; lines 19-20 "THE ROW OF A TRADE SHOWS THE BOOK BEFORE ITS EVENT'S TRADES TOOK FROM IT"). Functions: `stored_rows` 272-297 (line 278 `pa.concat_tables([pq.read_table(p, columns=ROW_COLUMNS) ...])`; line 280 gate; 281-282 check), `held` 299, `_whole` 307, `step_3` 726-727, `run` 730-801. Line 350 `np.maximum.accumulate(life)`.
- (b) Writes `afterwards/swing-lows/` tables (`research-swing-lows-<day>.parquet`, `research-swing-lows-candidates-<day>.parquet`).
- (c) Reads the whole-day stored rows (`stored_rows`), `afterwards/swing-candidates` (`step_3`), and `price_swings` and `swing_candidates` outputs.
- (d) Whole-day arrays; causal state at line 350.
- (e) Ledger line 116: run 6-7 s, 566 MB at most.
- (f) `/home/user/Markets/tests/root/test_swing_lows.py` (line 1: "The check of `root.swing_lows` (the bigger swings, step 6, part 1...").

### 7. `root/swing_candidates.py` (step 3)
- (a) Docstring lines 1-44 ("THE BIGGER SWINGS, STEP 3 ..."); lines 19-23 "THE ROW OF A TRADE SHOWS THE BOOK BEFORE THE TRADE TOOK FROM IT"; line 37 "AFTERWARDS (known only once price has printed beyond the low, or the trade day has ended)". Functions: `tick_layers` 175, `stored_rows` 196-216, `tape_trades` 218, `candidates` 281-395, `run` 428-484. Lines 140-166 `LATER_THAN_ITS_TICK` dict. Lines 262, 267 `maximum.accumulate`. Line 179 `from tools.kgraph import known_at`.
- (b) Writes `afterwards/swing-candidates/` (`research-swing-candidates-<day>.parquet`).
- (c) `stored_rows` (196-216) reads every per-tick layer by `pq.read_table` (line 201), including `calc-book_totals`, gated by `tape.rows_for_calculations` (line 209). `tape_trades` (218) uses `LR.table` on the crypto-ng-tick tape trades.
- (d) Whole-day arrays; `maximum.accumulate` is causal state at lines 262 and 267.
- (e) Ledger line 109: 15-17 s, 1,529 MB at most (shared with swing_rides).
- (f) `/home/user/Markets/tests/root/test_swing_candidates.py` (line 1: "The check of `root.swing_candidates` (the bigger swings, step 3)...").

### 8. `root/swing_turns.py` (step 2: do the lines turn before the price)
- (a) Docstring lines 1-49 ("ROOT, the bigger swings, step 2: DO THE LINES TURN BEFORE THE PRICE?"). Line 11 defines a hump. Lines 41-42 "KNOWN ONLY AFTERWARDS as a whole ... never handed to a decider". Line 104 "AFTERWARDS = only afterwards: when the hump is over ...". Functions: `by_tape_place` 168-188, `quote_rows` 191-205, `humps` 265-334, `run` 389-429. Line 64 imports `root.crypto_ng_tick.sides_of`.
- (b) Writes `afterwards/swing-turns/research-line-humps-and-price-<day>.parquet` and related tables.
- (c) Reads `LR.table` on crypto-ng-tick line files (`by_tape_place`), `tape.rows_for_calculations` (`quote_rows`).
- (d) Forward-looking: a hump is known only when it is over or price breaks the low (line 104).
- (e) Ledger line 107: 10-13 s, 518 MB; first run 496 MB.
- (f) `/home/user/Markets/tests/root/test_swing_turns.py` (line 1: "The check of `root.swing_turns` (the bigger swings, step 2)...").

### 9. `root/swing_bails.py` (step 5: the way out when wrong)
- (a) Docstring lines 1-51 ("THE BIGGER SWINGS, STEP 5: THE WAY OUT WHEN WRONG"). Lines 38-40: "WHEN A COLUMN IS KNOWN ... it holds nothing of the tape later than the place where the bail fires ... That a bail did NOT fire is known only at the trade day's end." Functions: `_first` 227, `tape_places` 238, `the_candidates` 270, `bails` 290-418 (forward search for a bail after entry), `make` 483, `run` 489-553.
- (b) Writes `afterwards/swing-bails/` tables.
- (c) Reads `swing_candidates` and `swing_turns` outputs.
- (d) Forward search per entry (`bails` 290-418).
- (e) Ledger line 112: 31-35 s, 642 MB at most; run 6-7 s, 399 MB.
- (f) `/home/user/Markets/tests/root/test_swing_bails.py` (line 1: "The check of `root.swing_bails` (the bigger swings, step 5: the way out when wrong)...").

### 10. `root/swing_rides.py` (step 4: the ride)
- (a) Docstring lines 1-43 ("THE BIGGER SWINGS, STEP 4: THE RIDE"). Lines 26-33 "WHEN A COLUMN IS KNOWN ... only afterwards", including "LATER THAN THE PRINT, at three different moments". Functions: `rides` 121-166, `run` 191-235. Lines 139-143 forward-looking `maximum.accumulate` (high, dip, high_at).
- (b) Writes `afterwards/swing-rides/` tables.
- (c) Reads the stored tape and the swing candidate outputs (through `run`).
- (d) Forward-looking maximum (lines 139-143).
- (e) Ledger line 109 (with candidates): tests up to 2,696 MB (heavy lock); candidates test 2,236 MB.
- (f) `/home/user/Markets/tests/root/test_swing_rides.py` (line 1: "The check of `root.swing_rides` (the bigger swings, step 4: the ride)...").

### 11. `root/swing_trades.py` (step 6 part 2: the join table)
- (a) Docstring lines 1-66 ("THE BIGGER SWINGS, STEP 6, PART 2: THE JOIN TABLE"). Lines 22-26 start origin "the last row of the start print's own exchange event". Lines 33-38: b3 "the first print below the lowest print before that bounce". Lines 49-53: "WHAT CAME OF A TRADE is read AT THE SETTLED QUOTE from the origin to the end of the closing tick's own exchange event". Line 83 `from .look_ahead import TENTHS, _tenths`. Functions: `lines_at_the_ticks` 261-273, `trades` 404-584, `rides_table` 737-742, `run` 750-800 (`SL.stored_rows` at 763; `LR.table` at 765-766).
- (b) Writes `afterwards/swing-trades/research-swing-trades-<day>.parquet` (the join table).
- (c) Reads `SL.stored_rows`, `LR.table` on `crypto-ng-tick` exhaustion_20s and dipole_60s files, and the rides output.
- (d) Settled-quote reads forward to the closing tick's end (lines 49-53).
- (e) Ledger line 121: test 89-147 s, 1,391-1,711 MB; run 15 s, 987-1,245 MB.
- (f) `/home/user/Markets/tests/root/test_swing_trades.py` (line 1: "The check of `root.swing_trades` (the bigger swings, step 6, part 2: the join table)...").

### 12. `root/look_ahead.py` (the natural gas look-ahead time)
- (a) Docstring lines 1-57 ("THE NATURAL GAS LOOK-AHEAD TIME, COUNTED FRESH (entry N-24 of the one research file)"). Lines 3-6 "NOTHING IS SET FROM ANY EARLIER FIGURE". Lines 7-9: "Here they are made AT THE TICK, timed to the nanosecond, with no grid". Lines 41-45: "A READING THAT CHANGES IN THE SAME EXCHANGE EVENT AS THE PRICE IS WRITTEN 'together', NEVER 'before'". Line 24 `flow_300s_side` via `crypto_ng.tick.reads`/`line`. Line 68 `from crypto_ng.tick import line as line_of_the_reads, reads as reads_of_a_line`. Readers: `the_book` 122-134 (line 132 `pq.read_table` of a whole day; line 134 gate), `_seat` 223-252, `the_lines` 272-312 (line 279 `LR.table` on crypto-ng-tick tape trades; line 301 stored lines), `the_readings` 325, `the_moves` 377, `counts_of` 583, `make` 739, `write` 770-846. Lines 256 and 268 `maximum.accumulate` (causal state).
- (b) Writes the look-ahead tables (`research-look-ahead-moves`, `research-look-ahead-readings`, per the known-at file).
- (c) Reads `the_book` (whole-day `calc-book_totals` via `pq.read_table`), `LR.table`, and the stored crypto-ng-tick lines.
- (d) Causal running state (lines 256, 268) plus a whole-day pass at `counts_of` 583. Lines 41-45 keep readings from looking ahead in the same event.
- (e) Ledger line 120: test 132.57 s, 2,334 MB (2023-10-02); 130.46 s, 2,408 MB (2023-10-03); run 38-41 s, 953-1,041 MB.
- (f) `/home/user/Markets/tests/root/test_look_ahead.py` (line 1: "The check of `root.look_ahead` (the natural gas look-ahead time, counted fresh: entry N-24)...").

### 13. `crypto_ng/tick.py` (the July exhaustion rules at the nanosecond)
- (a) Docstring lines 1-36. Constants 41-65: `LINE_SECONDS, LEAN_SECONDS, WAIT_SECONDS = 20, 60, 30` (line 42); `TURN = 0.10` (44); fee constants `MAKER_FEE_BPS, TAKER_FEE_BPS = 0.0, 5.0` (46; not used by any research calc, observation only). `half_spread_bps` 68-74. `reads` 77-112 (per-trade event loop; running totals `b`, `s`, lines 83-109; guard `until_ns` line 88; one read per trade in tape order and one per moment a trade leaves the span, lines 101-103). `line` 115-122 (vectorised bought minus sold over bought plus sold; zero where nothing traded). `recount` 125-133 (vectorised, `np.searchsorted` over whole arrays; backward window `gone = searchsorted(received, moment - span_ns)`). `turns` 136-157 (July turn finder, one read at a time in order, lines 144-156). `trades` 160+ (July trade maker; line 168 `after` by `searchsorted`; lines 173-175 backward loop for `next_buy`/`next_sell` over the whole array).
- (b) Writes nothing itself; returns arrays and tuples.
- (c) Reads `received`, `is_buy`, `size`, `span_ns`, `until_ns` (arrays from the caller `root/crypto_ng_tick.py`).
- (d) `reads` is one trade at a time in tape order, causal (docstring lines 26-28). `line` and `recount` are whole-array. `turns` is causal. `trades` has a backward pass at 173-175, a look-forward over the day for the program's exit logic.
- (e) Not found in the ledger or drop-in pages.
- (f) Not found: no `tests/` file for `crypto_ng` in the Glob (the Glob covered `tests/root` and `tests/agent_program` only).

### 14. `root/crypto_ng_tick.py` (the natural gas exhaustion calculation at the tick)
- (a) Docstring lines 1-30 ("ROOT: the natural gas exhaustion calculation of the 'crypto and ng' program, made AT THE TICK."). Lines 9-11: "Every trade enters each line at the nanosecond it was received and leaves it exactly 20 (or 60) seconds later. Nothing is put on a time grid of any size." Lines 13-24 list what it makes. Functions: `sides_of` 231-233, `whole_humps` 236-253, `legs_under_way` 256+, `read` ~202, `humps_table`/`line_table` ~273-316, `run` 376-592 (lines 407-408 `tick.reads`; 409-410 `tick.line`; 413 `tick.turns`; 414 `tick.trades`; 431-432 saves line tables; 436 turns; 456 program trades; 491 tape trades; 507 humps), `print_stretch` ~680, `print_one` ~728.
- (b) Writes `crypto-ng-tick-line-20s-<day>.parquet`, `crypto-ng-tick-lean-60s-<day>.parquet`, `crypto-ng-tick-turns-<day>.parquet`, `crypto-ng-tick-program-trades-<day>.parquet`, `crypto-ng-tick-tape-trades-<day>.parquet`, `crypto-ng-tick-humps-<day>.parquet` (docstring lines 31-35; code lines 431-507).
- (c) Reads the four trade days through `tape.rows_for_calculations` (line 205, `READS`), and `pq.read_table` of its own stored files for the drawings (lines 687, 700, 739, 743, 755). `legs_under_way` reads `calc-leg_peaks-<day>-part*.parquet` (lines 259, 263, 326).
- (d) `run` at line 205 reads `tape.rows_for_calculations`, one row per tick in tape order. `reads`, `turns` are causal. `whole_humps` (236-253) works within an event. Line 347 `tick.recount` is whole-array.
- (e) Not found in the ledger or drop-ins.
- (f) Not found: no `tests/root/test_crypto_ng_tick.py` in the Glob.

### 15. `root/leg_renders.py` (the reader used by most of the chain)
- (a) Docstring lines 1-51. `LINES` line 73 (`dipole=('crypto-ng-tick-lean-60s', 60), exhaustion=('crypto-ng-tick-line-20s', 20)`). `table` 112-115 (`pq.read_table(path, columns=columns).to_pydict()`). `stored` 118-133 (reads `crypto-ng-tick-tape-trades-<day>.parquet` and the two lines; checks time order). `legs_as_stored` 136-151 (reads `calc-leg_peaks-facts-<day>-part*.parquet`, line 143).
- (b) Writes nothing (reader).
- (c) Reads the crypto-ng-tick outputs of block 14 and the leg_peaks facts.
- (d) Whole-day arrays.
- (e) Not separately timed.
- (f) No `tests/root/test_leg_renders.py` found in the Glob.

### 16. `root/tape.py`, `root/rows.py`, `root/book.py`, `root/store.py`, `root/run.py` (the raw-tape foundation; partly read)
- (a) `tape.py` docstring lines 1-18 ("ROOT `tape`: reads the raw order-tape files of a trade week in order, every record, and says what each one is."). `TapeFolder.read` 63-77 (`db.DBNStore.from_bytes(raw)`, sha256 check line 71, record count line 75). `classify` 80-100. `WeekFile` 103-111. `read_week` 114-130. `ticks` 133-138 (generator, one pass, forward only). `calculation_eligible` 201-206, `for_calculations` 209-214 (one record at a time), `stored_row_files` 221-226 (glob `rows-{day}-part*.parquet`), `rows_for_calculations` 229-248 (reads each stored part by `pq.read_table` and `to_pylist`; lines 244-246 raise if out of tape order; yields one row at a time).
  `rows.py` docstring lines 1-16 ("ROOT `rows`: the one pass. One row per tick ... The tape is walked once from the week's Sunday start-up; one book is carried for the whole week ..."). `Walk` 182-194, `build` 197-202 (generator), `_rows` 205 (book.apply per message at 244 and 285; `yield row` at 374). Forward only.
  `book.py` docstring lines 1-17 ("ROOT `book`: one order book for the week ... never restarted and no vendor snapshot is ever applied to it."). `apply` per message; `Order`, `Line` classes.
  `store.py` lines 1-40 read: writes `rows-<trade day>-partNNN.parquet`, `book-pictures-...`, `vendor-restatements-...`, `RECEIPT.json`.
  `run.py` lines 1-40 read: docstring lists `calc flow_peak ...`; imports `checks, part2, pin, store, tape`.
- (b) Writes `rows-<day>-partNNN.parquet` (store), receipts.
- (c) Reads raw MBO files in `markets-data` through `MANIFEST.json` (`tape.py` 63-77). This is the foundation.
- (d) Forward only, one record at a time: `ticks` (133-138), `_rows` one message at a time (205-374).
- (e) Not found in the ledger or drop-in pages for these modules.
- (f) `/home/user/Markets/tests/root/test_tape.py`, `tests/root/test_rows.py`, `tests/root/test_book.py`, `tests/root/test_store.py` (from Grep/Glob). No `tests/root/test_run.py` found.

### 17. `root/calcs/` (18 calculation modules plus `__init__.py`; head words from line 1 of each)
- `root/calcs/__init__.py:1` "ROOT part 2: the calculations added on top of the foundation, one file each. A calculation receives ticks ..."
- `root/calcs/book_totals.py:1` "ROOT part 2, calculation `book_totals`: running totals of what happened in the resting orders (Step 2, piece C)." (docstring ends line 37)
- `root/calcs/chain_peaks.py:1` "ROOT part 2, calculation `chain_peaks`: what each peak did, on one line, and the ended peaks before it ..."
- `root/calcs/flow_peak.py:1` "ROOT part 2, calculation `flow_peak`: the signed trade flow at every tick, and every exhaustion peak (Step 1)."
- `root/calcs/in_play.py:1` "ROOT part 2: what is in play at a tick, for the pieces that lay one thing against another (Step 2, pieces I and ..."
- `root/calcs/leg_peaks.py:1` "ROOT part 2, calculation `leg_peaks`: the trade legs beside the peaks (Step 2, piece I, the print legs)."
- `root/calcs/move_steps.py:1` "ROOT part 2, calculation `move_steps`: every step of every move in price, with what was in play at that tick."
- `root/calcs/open_stories.py:1` "ROOT part 2, calculation `open_stories`: the state at each tick (Step 2, piece B)."
- `root/calcs/outside_changes.py:1` "ROOT part 2, calculation `outside_changes`: what was in play when an outside figure changed (addition O)."
- `root/calcs/peak_links.py:1` "ROOT part 2, calculation `peak_links`: how each peak stands to the peaks around it (Step 2, piece A)."
- `root/calcs/peak_story.py:1` "ROOT part 2, calculation `peak_story`: what each peak did before and after (Step 1, piece 2)."
- `root/calcs/quote_peaks.py:1` "ROOT part 2, calculation `quote_peaks`: the peaks in play at every turn of a run of the quote (Step 2, piece I, ..."
- `root/calcs/quote_runs.py:1` "ROOT part 2, calculation `quote_runs`: the runs of the best bid and of the best ask (Step 2, piece I, first part)."
- `root/calcs/refills.py:1` "ROOT part 2, calculation `refills`: orders that are traded against and have size put back (addition L)."
- `root/calcs/resting.py:1` "ROOT part 2, calculation `resting`: the resting orders through a peak, a run of the quote and a trade leg (Step 2, ..."
- `root/calcs/sweeps.py:1` "ROOT part 2, calculation `sweeps`: every trade event, and the moments the quote touches or crosses (addition M)."
- `root/calcs/together.py:1` "ROOT part 2, calculation `together`: orders that act together (addition N)."
- `root/calcs/trade_counts.py:1` "ROOT part 2, calculation `trade_counts`: the tape trades counted in the last 20 seconds, at every tick."
- `root/calcs/turn_peaks.py:1` "ROOT part 2, calculation `turn_peaks`: the peak worked out with no window, and every peak laid against the turns ..."
- Direct imports seen: `chain_peaks` imports `flow_peak` (line 43); `leg_renders` uses `LP` (leg_peaks) at line 145. Full import mapping not done.

### 18. Other modules reached or named (head words; not on the stack_layers chain unless stated)
- `root/checks.py:1` "ROOT `checks`: the success criteria of SPEC-root.md, made on the real rows as they are built." Imports lines 14-18; calcs modules imported inside functions (lines 280-2056), including `trade_legs as TL` at 1490 and 1592.
- `root/calendar.py:1` "The exchange's times for ROOT: the trade day, the 5 pm to 6 pm Eastern stretch, the settlement window."
- `root/pin.py:1` "ROOT `pin`: section G of a row. The 13 outside data points, pinned onto every tick row."
- `root/part2.py:1` "ROOT part 2: runs one named calculation over one trade day and stores its output beside the stored rows."
- `root/trade_renders.py:1` "ROOT: one picture for every trade of the crypto and ng program, set up as the crypto pictures were." Imports leg_renders and crypto_ng_tick (lines 72, 74). Not on the stack chain.
- `root/exhaustion_shapes.py:1` "ROOT, ticket 48 P11: THE EXHAUSTION LINE'S SHAPE OVER THE RUN OF EACH HISTORIC TRADE, in four groups by the extremes." Lines 20 and 44-45: `PLACE = "afterwards/exhaustion-shapes/"`, `WHY_PLACE` "a trade's length is known only at its end, so this is known only afterwards". Not on the stack chain.
- `root/dipole_peaks.py:1` "ROOT: Native's dipole beside the peaks (Step 2, piece D), on one trade day." Line 189 "One trade day, forward only". Not on the stack chain.
- `root/trade_legs.py:1` "ROOT: the missing two hours of the trade legs (6 pm to 8 pm Eastern) on trade days Oct 2 and Oct 17." Not on the stack chain. Imported by `checks.py` and `dipole_renders.py:41`.
- `root/chain_common.py:1` "ROOT part 2: what the chain ways share - the peak lines of a trade day rebuilt through the tape gate, the figures..."
- `root/chain_ways.py:1` "ROOT part 2: the chain links, peak by peak, in six ways. Each peak is its own case: nothing is averaged, blended,..." Line 31 "The lines are not known at a tick: they come from peaks of other trade days, some of them later." Not on the stack chain.
- `root/research_after.py:1` "ROOT, ticket 50: THE COLUMNS OF A TICK THAT ARE KNOWN ONLY AFTERWARDS, lined up row for row with the trade day's stored sheet." Not on the stack chain.
- `root/research_columns.py:1` "ROOT: the research columns put ONTO THE EVERY-TICK TABLES, lined up row for row with the stored rows." Imports research_threads.
- `root/research_steps.py:1` "ROOT, ticket 48: for EVERY STORED STEP LINE, THE ROW OF ITS TICK AS IT STANDS, and the steps left only afterwards." Imports `tools.decider.feed_rows.layer_files` (line 45) and `tools.kgraph.known_at` (line 46). Not on the stack chain.
- `root/research_threads.py:1` "ROOT: the earlier research threads read again on the rebuilt data. Questions only; no old value is carried." Not on the stack chain.
- `root/research_excel.py`, `root/crypto_ng_excel.py`: grep only; research_excel imports research_threads; crypto_ng_excel.py:39 imports `root.crypto_ng_tick` TRADE_COLUMNS.

### 19. `tools/decider/stack_trader.py` (the trader over the feed; read whole, 525 lines)
- (a) Head words lines 1-19: "THE STACKS TRADED AT THE TICK, one trade at a time, from what the feed hands ..."; lines 7-8 "THE TRADER (`Trader`) is handed `feed_rows.Tick` objects and the stacks and nothing else: it opens no other file and nothing under `afterwards/`"; lines 17-18 "THE ORDER AT A TICK: the calls handed; the closes ...; then the lines handed at this tick." Functions: `refuse_afterwards` 56-60, `load_stacks` 63-70, `class Trader` 78-345 (`_call` 113-139; `read` 147-191: layers at origin, count 161-162, dipole 168, push 173, member `line[f"m__{layer[1]}"]` 178, came over 188; `tick` 194-260: step 1 calls 211-225, step 2 closes 229-239, step 3 at event last row 242-245, step 4 lines 248-256, `self.differences` 252-254; `mark` 258-259; `_offer` 262-297 (line 280 `line[f"at_the_origin__{x}"]`; 284 `p < close_row or p <= origin`; 292-293 taken dict); `_named` 299-301; `_close` 303-324; `finish` 326-345 (line 334 open trades marked at `self.mark`)), `branches` 351-365, `pieces` 368-418 (line 378 `ka.resolve(layer,[column])`), `run` 424-454 (line 430 writes `stack-trades.jsonl.gz`; lines 442-444 write differences and `stack-pieces.json`; line 452 `peak_mb`), `read_go_for` 457-465, `main` 468-520 (lines 483-484 refuse 2023-10-18 and 2023-10-16; 486-487 need `--go`; 505-506 count proved; 510 `fr.Walk(...)`; 516 `run(...)`).
- (b) Writes `stack-trades.jsonl.gz`, the differences file, `stack-pieces.json`.
- (c) Reads only what `feed_rows` hands it; stacks from `load_stacks` (63-70).
- (d) One tick at a time: `tick` 194-260. Known-at discipline is enforced by the feed (block 20).
- (e) Drop-in: `python3 -m tools.decider.stack_trader` over a whole trade day 104 s, 1,873 MB; `tests/agent_program/test_stack_trader.py` 145 s, 1,849 MB (DROP_IN_FIFTIETH). Not separately timed in the ledger.
- (f) `/home/user/Markets/tests/agent_program/test_stack_trader.py` (line 1: "THE CHECK of the stack trader, the trader over the feed alone and the compare...").

### 20. `tools/decider/feed_rows.py` (lines 1-60 read only)
- (a) Head words lines 1-25: "The feeder of the 30 minute test (tickets 40, 41, 05): the trade day's STORED ROWS handed one tick at a time." Line 44 `ONLY_WHEN_ASKED = ("stack-lines", "stack-calls", "stack-closes")`. Lines 46-48 `PART_ROWS = 20000`, `WINDOW_TICKS = 2000`, `BATCH_ROWS = 20000`. Line 38 `from root import checks, tape`; line 39 `from tools.kgraph import known_at as ka`.
- (b) Hands ticks; writes nothing.
- (c) Reads stored rows and the three stack layers.
- (d) Forward reads in parts; full walk not read.
- (e) `tools.decider.feed_counts` 87 s, 1,864 MB (DROP_IN_FIFTIETH line 120); link to feed_rows not verified.
- (f) `/home/user/Markets/tests/agent_program/test_feed_rows_forward.py` (exists, not read).

### 21. `tools/decider/paper_from_rows.py` (lines 1-80 read)
- Head words lines 1-24: "THE RUN PROGRAM of the 30 minute test (tickets 40, 41, 05): the platform's own paper session fed from the trade day's sheet." Imports lines 39-44: feed_rows, row_feed, row_deciders, closing_options, closing_pieces, after_stretch. Line 47 PLAN file `ngx3-12be6ea6e40347def5f574b1c2f36093bba99200-giveback20.json`. Not further read.
- Test `tests/agent_program/test_paper_from_rows.py`: not found in the Glob.

### 22. `tools/decider/exits_at_the_quote.py` and `tools/decider/stack_compare.py` (imports only)
- `exits_at_the_quote.py:32` imports `root.swing_turns, tape`.
- `stack_compare.py:22-23` imports `root.fitting_walk as FW` and `root.price_swings as PS`; ledger 4 s, 1,228 MB (DROP_IN_FIFTIETH line 120).

### 23. Platform (`/home/user/paper-trading-platform`)
- `paper_platform/inputs.py` (read whole, 103 lines). Line 6 `from crypto_ng.tick import LEAN_NS, LINE_NS, line`. Lines 12-41 `class Flow` (`change` 19-22 calls `line(...)` at line 20; `expire` 27-35 causal; `add` 37-41 calls `self.change()` at 41). Lines 44-102 `class StrategyInputs`: `__init__` 45-53 (`Flow(LEAN_NS)` dipole, `Flow(LINE_NS)` exhaustion); `at(message)` 55-102 (one message at a time; line 61 raises if the received clock goes backwards; line 78 `self.quotes.tick(...)`; line 82 `self.legs.trade(...)`; line 101 `self.legs.now()`). Imports `root.calcs.quote_runs` (line 8) and `root.calcs.leg_peaks` (line 9). It does NOT call `crypto_ng.tick.reads`.
- Other platform references (grep): `crypto_ng/__init__.py:11`; `crypto_ng/tick.py:22`, `:77`; `paper_platform/test_answers.py:1116-1127`; `paper_platform/test_cl_observations.py:11,81`; `paper_platform/test_replay.py:12,75`; `paper_platform/session.py:270`, `:370`; `docs/platform/RUNNER_PLAN_20261123.md:17-20` ("calls `crypto_ng.tick.reads` and `crypto_ng.tick.line` as they are ... Nothing else of `crypto_ng` is imported"), `:56`, `:88-89`, `:106`, `:181`; `docs/platform/BUILD_NOTES_ANSWERS.md:19`; `OWN_PLATFORM_WISHLIST_20261123.md:99,101` (not read); `root/DECLARED_CONSTANTS.md:247-281`.

## (g) The 42 pieces of `stack-pieces.json`

Path: `/home/user/markets-data/paper-trading/first-paper-run-the-stacks-by-the-feed-alone-20261227/run-1/stack-pieces.json` (2,287 lines, read whole). 32 entry, 10 exit.

1. "start: the flips of line60" (entry). stack-lines: kind, side, apart, apart_free; rows: best_bid, best_ask. Stacks [0,4,5,9,10,11,12,13,70,71,72,73,74,75].
2. "count: line60, the_mean_of_the_four_at_0_9, its last side, kept through zero" (entry). stack-calls: line, way, flips_buying_less_selling_the_mean_of_the_four_at_0_9, tick_position_on_tape. 32 stacks.
3. "layer: [\"push\", \"line60\", \"the_mean_of_the_four\", 9]" (entry). stack-calls: line, way, is_a_flip, standing__the_mean_of_the_four. Stacks [0,5,10,11,12,13,70,71,72,73,74,75].
4. "way out: b3" (exit). stack-closes: table, key, way, close_position_on_tape; stack-lines: at_the_origin__b3. Stacks [0,1,5,6,13,52-59,70,71,72].
5. "way out: the count turning (line60, the_mean_of_the_four_at_0_9, its last side, kept through zero)" (exit). stack-calls: line, way, flips_..._the_mean_of_the_four_at_0_9, tick_position_on_tape. 32 stacks.
6. "start: higher, under the low" (entry). stack-lines: kind, side, apart, apart_free; rows: best_bid, best_ask. 62 stacks [1-3,6-8,14-69,76-85].
7. "way out: b2" (exit). stack-closes: table, key, way, close_position; stack-lines: at_the_origin__b2. Stacks [2,7].
8. "start: at the low" (entry). stack-lines: kind, side, apart, apart_free; rows: best_bid, best_ask. Stacks [3,8,20-25,60-69,79-85].
9. "start: above" (entry). Same reads. Stacks [3,8,20-25,60-69,79-85].
10. "start: higher, under the higher low" (entry). Same reads. Stacks [3,8,20-25,60-69,79-85].
11. "start: back" (entry). Same reads. Stacks [3,8,20-25,60-69,79-85].
12. "layer: [\"came over\"]" (entry). stack-calls: call_line, line, way, flips_..._the_mean_of_the_four_at_0_9. Stacks [4,9].
13. "count: line60, fall_into_the_low_at_0_8, its last side, kept through zero" (entry). stack-calls: line, way, flips_..._fall_into_the_low_at_0_8, tick_position_on_tape. 62 stacks.
14. "way out: the count turning (line60, fall_into_the_low_at_0_8, its last side, kept through zero)" (exit). Same reads as 13. 62 stacks.
15. "way out: [\"flip against\", \"line60\", \"the_mean_of_the_four\", 9]" (exit). stack-calls: line, way, is_a_flip, standing__the_mean_of_the_four. Stacks [11,13,16,22-25,52-65,70-72].
16. "way out: [\"flip against\", \"line60\", \"fall_into_the_low\", 9]" (exit). stack-calls: line, way, is_a_flip, standing__fall_into_the_low. Stacks [12].
17. "way out: [\"flip against\", \"line20\", \"print_steps\", 7]" (exit). stack-calls: line, way, is_a_flip, standing__print_steps. Stacks [15].
18. "layer: [\"member\", \"line60_last_call_low_steps_from_the_bail_level\", \"zero\"]" (entry). stack-lines: m__line60_last_call_low_steps_from_the_bail_level. Stacks [17].
19. "layer: [\"member\", \"origin_line20_flips_with_less_against_the_mean_of_the_four_weighted\", \"above zero\"]" (entry). stack-lines: m__origin_line20_flips_with_less_against_the_mean_of_the_four_weighted. Stacks [18,21].
20. "layer: [\"member\", \"origin_size_of_the_best_3_levels\", \"with the trade\"]" (entry). stack-lines: m__origin_size_of_the_best_3_levels. Stacks [19].
21. "layer: [\"push\", \"line20\", \"the_mean_of_the_four\", 9]" (entry). stack-calls: line, way, is_a_flip, standing__the_mean_of_the_four. Stacks [20].
22. "layer: [\"push\", \"line60\", \"the_mean_of_the_four\", 6]" (entry). Same reads. Stacks [23,65].
23. "layer: [\"last flip at or above\", \"line60\", \"the_mean_of_the_four\", 6, \"with the trade\"]" (entry). stack-calls: line, way, is_a_flip, standing__the_mean_of_the_four. Stacks [24,54,58].
24. "layer: [\"push\", \"line20\", \"print_steps\", 8]" (entry). stack-calls: line, way, is_a_flip, standing__print_steps. Stacks [25].
25. "way out: x2" (exit). stack-closes: table, key, way, close_position; stack-lines: at_the_origin__x2. Stacks [26-39,66-69].
26. "layer: [\"member\", \"origin_size_at_the_best_quote\", \"with the trade\"]" (entry). stack-lines: m__origin_size_at_the_best_quote. Stacks [27,34,46,50].
27. "layer: [\"member\", \"origin_size_at_the_best_quote\", \"against the trade\"]" (entry). Same column. Stacks [28,35].
28. "layer: [\"dipole\"]" (entry). stack-lines: dipole_at_the_origin. Stacks [29,36].
29. "layer: [\"member\", \"dipole_with_at_the_origin\", \"false\"]" (entry). stack-lines: m__dipole_with_at_the_origin. Stacks [30,37].
30. "layer: [\"member\", \"origin_line20\", \"with the trade\"]" (entry). stack-lines: m__origin_line20. Stacks [31,38,70,72].
31. "layer: [\"member\", \"origin_line20_flips_with_less_against_print_steps_weighted\", \"above zero\"]" (entry). stack-lines: m__origin_line20_flips_with_less_against_print_steps_weighted. Stacks [32,39,41,43,45,49,55,59,60,63,67,69].
32. "way out: x3p" (exit). stack-closes: table, key, way, close_position; stack-lines: at_the_origin__x3p. Stacks [40,41,42,43,82-85].
33. "way out: x1" (exit). stack-closes: table, key, way, close_position; stack-lines: at_the_origin__x1. Stacks [44-51].
34. "rule of the run: prove" (entry). rows: best_bid, best_ask; stack-closes: way. Stacks [47,51,83,85].
35. "layer: [\"push\", \"line20\", \"prints\", 7]" (entry). stack-calls: line, way, is_a_flip, standing__prints. Stacks [53,57].
36. "layer: [\"member\", \"origin_line20_flips_with_less_against_print_steps_at_0_3\", \"above zero\"]" (entry). stack-lines: m__origin_line20_flips_with_less_against_print_steps_at_0_3. Stacks [61,64].
37. "layer: [\"member\", \"count_at_the_origin_with_less_against_the_mean_of_the_four_at_0_9\", \"above zero\"]" (entry). stack-lines: m__count_at_the_origin_with_less_against_the_mean_of_the_four_at_0_9. Stacks [73].
38. Same member, "below zero" (entry). Stacks [74].
39. Same member, "zero" (entry). Stacks [75].
40. "layer: [\"member\", \"origin_line60_flips_with_less_against_the_mean_of_the_four_at_0_9\", \"above zero\"]" (entry). stack-lines: m__origin_line60_flips_with_less_against_the_mean_of_the_four_at_0_9. Stacks [76,79].
41. Same member, "below zero" (entry). Stacks [77,80].
42. Same member, "zero" (entry). Stacks [78,81].

Stacks named in the pieces run 0 to 85 (86 stacks).

## (h) Known-at entries

File: `/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/tickets-44-20261124/KNOWN_AT_TABLE_38_20261129.json` (63 layers, line 9 "layers_counted": 63). Named by `/home/user/Markets/tools/kgraph/known_at.py` lines 2 and 22.

- `stack-lines`: lines 6137-6144. `placed`: "packet: placed by origin_received_ns, origin_position_on_tape, at or before the signal's own tick". `shown_by` (line 6142): "every column of stack-lines is known at the origin: the walk's rule for a member (fitting_counts.EARLY; words or sign; never a third or a tenth); apart, apart_free; at_the_origin__<x> only for bq and x3q. STACK-LAYERS-<yyyymmdd>.json: each column's source and known word; root/stack_layers.py:45, :60-65, :95-154, :127-141". Builder run 1066 (2026-12-27).
- `stack-calls`: lines 6145-6152. `placed`: "packet: placed by tick_received_ns, tick_position_on_tape ...". `shown_by` (line 6150): "every column is known at the call's tick: the count after the call in each form, a flip's standing, how it began; a call not seen at its tick. ...; root/stack_layers.py:46, :60-65, :157-188".
- `stack-closes`: lines 6153-6160. `placed`: "packet: placed by close_received_ns, close_position_on_tape ...". `shown_by` (line 6158): "a row says only that a way out closed at a tick, handed at that tick: each of the ten is decided at its own tick; that a way out never closes is in no row and no column. ...; root/stack_layers.py:47, :60-65, :191-224".
- Rows (kind tick): `shown_by` cites `root/rows.py:56, :66, :74, :81`; `root/DECLARED_CONSTANTS.md:177-190`; `root/outside.py:111`; `root/pin.py:146-161`; reviewer run 203, item 2.
- Research-* entries (lines 6161-6368), all `"placed": "afterwards layer: stored under afterwards/ ..."` and `"replaces": "nothing: the layer had no entry"` (as read in the earlier pass; the three stack-layer `replaces` lines were not re-read): research-fitting-calls (6161-6168), research-fitting-counts-calls (6169-6176), research-fitting-counts-starts (6177-6184), research-fitting-groups-calls (6185-6192), research-fitting-groups-starts (6193-6200), research-fitting-sets-calls (6201-6208), research-fitting-sets-starts (6209-6216), research-fitting-starts (6217-6224), research-fitting-walk-stacks-first/second/third-lay (6225-6248), research-fitting-walk-trades-first/second/third-lay (6249-6272), research-line-humps-and-price (6273-6280), research-look-ahead-moves (6281-6288), research-look-ahead-readings (6289-6296), research-price-swings (6297-6304), research-swing-bails (6305-6312), research-swing-candidates (6313-6320), research-swing-lows (6321-6328), research-swing-lows-candidates (6329-6336), research-swing-rides (6337-6344), research-swing-trades (6345-6352), research-swing-turns (6353-6360), and a combined reviewer-1070 correction entry (6361-6368: "found by reviewer run 1070 (2026-12-27) ... 12 of the 25 have no known word for any column in any receipt beside them").
- Other entries seen by grep only: crypto-ng-tick layers (330-360, 467, 6059-6099); trade-legs (420, 555-587); ends-* layers; stack-base / stack-cells / stack-exceptions csv layers (5763-6043, names only); research-exhaustion-looking.csv (5395); research-prebirth-* (5579-5659); research-rules-coverage-trades.csv (5659); research-uncovered-fires-counts.csv (5707).

## (i) What a paper run already calls at the tick

From blocks 19 and 20. `stack_trader.py` `Trader.tick` (194-260) is handed `feed_rows.Tick` objects and the stacks and nothing else. Per tick it runs step 1 (calls, 211-225), step 2 (closes, 229-239), step 3 (at the event's last row, 242-245), step 4 (lines handed at this tick, 248-256). The platform `paper_platform/inputs.py` calls `crypto_ng.tick.line` (line 20) and imports `root.calcs.quote_runs` and `root.calcs.leg_peaks`. The platform does not call `crypto_ng.tick.reads`. Nothing in the paper-run chain calls `stack_layers.py`, `fitting_walk.py`, `swing_trades.py` or the other afterwards programs at the tick; the stacks are built afterwards and handed in. Whether any single calculation can be made at the tick is not stated here.

## (j) Plan G9, section 6, and reviewer run 1070 point 6

Plan: `/home/user/markets-data/tasks/family-research-20261022/research-union-current/the-first-paper-run-s49/THE_PLAN_OF_THE_FIRST_PAPER_RUN_WITH_THE_STACKS_20261227.md`.

- G9, lines 200-203 (quoted): "G9. What the compare proves and what it does not: with the closes handed from the stored table, equality proves the handing, the order, the one-at-a-time rule and the quotes; it does not prove again that each of the ten is decided at its tick (that rests on the join table's own program and its reviews). A maker of the ten at the tick from the tape alone, which a live tape needs, is NOT built here and is listed as owed before any live run."
- Section 6, lines 222-229, heading "## 6. NOT BUILT HERE, SAID SO THAT NOTHING IS LOST" (body quoted in the earlier pass): "The 32 rules' orders over a whole trade day (his two named measures: one hold call taken apart; how many trades stand open through a whole trade day; then R4, R3, R1, R2); a stack's trade as an order through the platform's venue; the stacks' start lines laid beside every exit of the register; the stack pieces joined to the hold call's options; the stack pieces' claims read into the graph (ticket 28, job 2); a maker of the three layers at the tick from the tape alone (G9); the rest of U1, U5 and U6 (the forty-seventh session's page, job 3) and that page's other short runs; more stacks than the 86 (any file in the walk's form can be offered to a later run)."
- Section 7, lines 231-241: a dated note about reviewer run 1065. Not quoted in full.

Reviewer run 1070 hand-back: `/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/reviews-20261124/REVIEW_RUN_1070_THE_THREE_STACK_LAYERS_AS_BUILT_AND_MADE_AND_THE_KNOWN_AT_ENTRIES_BEFORE_THE_PLACING.md`. Point 6 = "## 6. WHAT THE TRADER'S BUILDER SHOULD KNOW", lines 170-181. Bullets: "Two kinds of empty"; "Null counts (2023-10-02 / 10-03 / 10-17): the 51 counts on 5 / 2 / 2 calls..."; "`not on this table` has two meanings."; "`apart` and `apart_free` differ on 27 / 28 / 38 calls..."; "Most closes fall inside an event: 179,441 / 191,970 / 182,216 rows..."; "Many rows share a tick: at most 12 / 13 / 15 lines, 9 / 9 / 8 calls and 595 / 493 / 342 closes..."; "The mirror: quotes are in price steps..."; "Types: ..."; "bq and x3q at the origin say `no life at the quote` and `closed at the origin`..."; "If `root/research_steps.py` is run again after the placing..." (line 181 is the last bullet). Line 183 starts "## WHAT MUST BE MENDED" (MUST 1: "THE LAYERS ARE NOT MADE AGAIN").

## Check files under `/home/user/Markets/tests/` (Glob, 22 files found)

`tests/agent_program/test_known_at.py` (line 1: ticket 38, part E1, and ticket 44, 2026-12-25); `tests/agent_program/test_feed_rows_forward.py`; `tests/agent_program/test_stack_trader.py`; `tests/root/test_book.py`; `tests/root/test_exhaustion_shapes.py`; `tests/root/test_fitting_walk.py`; `tests/root/test_research_after.py`; `tests/root/test_fitting_counts.py`; `tests/root/test_price_swings.py`; `tests/root/test_look_ahead.py`; `tests/root/test_swing_turns.py`; `tests/root/test_tape.py`; `tests/root/test_swing_trades.py`; `tests/root/test_store.py`; `tests/root/test_swing_fitting.py`; `tests/root/test_stack_layers.py`; `tests/root/test_swing_bails.py`; `tests/root/test_swing_candidates.py`; `tests/root/test_research_steps.py`; `tests/root/test_swing_lows.py`; `tests/root/test_rows.py`; `tests/root/test_swing_rides.py`.

Not found by the Glob: test_chain_ways, test_chain_common, test_dipole_peaks, test_crypto_ng_tick, test_leg_renders, test_trade_renders, test_run, test_research_columns, test_research_threads, test_trade_legs, test_packet_by_place, test_paper_from_rows. No check file was located for `crypto_ng/tick.py` or for `root/calcs/*`.

## Gaps (what is not done, and why)

1. Full bodies of `fitting_counts.py` (beyond 1-60 and 911-989), `swing_fitting.py` (370-1160), `swing_lows.py` (beyond the docstring and 272-297, 730-801), `swing_candidates.py`, `swing_bails.py`, `swing_rides.py`, `swing_turns.py`, `swing_trades.py`, `look_ahead.py`, and `price_swings.py` (beyond 136-200 and 383-398) were read by grep and docstrings only. Their (d) look-forward and (e) timing statements are from the ledger and grep, not full reads.
2. `crypto_ng_tick.py` body, `leg_renders.py` (beyond 112-151), `trade_renders.py`, `calendar.py`, `pin.py`, `part2.py`, `outside.py`: not read in full.
3. `root/calcs/*` modules: head words quoted (block 17); bodies not read; which ones the stack chain reaches is not mapped.
4. Timing for `root.tape`, `root.rows`, `root.book`, `root.store`, `root.run`, `crypto_ng/tick.py`, `root/crypto_ng_tick.py`, `root/leg_renders.py`: none found in the ledger or drop-ins.
5. `tools/decider/feed_rows.py` beyond line 60, `row_feed.py`, `row_deciders.py`, `closing_pieces.py`, `closing_options.py`, `after_stretch`: not read (brief limits).
6. `tools/kgraph/known_at.py` `resolve`/`split`: not re-read in this pass.
7. Ledger lines 80-156 were read by Grep fragments only; some lines were cut at the match window (160 characters before, 200 after). Figures from those lines should be checked against the source before use.
8. Tool-call count: about 73. The brief's cap is 200.

## Totals
- Programs walked (blocks 1 to 23): stack_layers, fitting_walk, fitting_counts, swing_fitting, price_swings, swing_lows, swing_candidates, swing_turns, swing_bails, swing_rides, swing_trades, look_ahead, crypto_ng/tick.py, root/crypto_ng_tick.py, leg_renders, the raw-tape foundation (tape, rows, book, store, run), root/calcs (18 modules), stack_trader, feed_rows (partial), paper_from_rows (partial), platform inputs.py.
- Stack pieces: 42 (32 entry, 10 exit).
- Known-at entries for the three stack layers: 3 (lines 6137-6160). Research-* entries: 25 (lines 6161-6360) plus the reviewer-1070 combined entry (6361-6368).
- Check files under tests/ found: 22.
