# The plan: a real-time version of ROOT that makes only what the stack pieces need, and its blind test (fiftieth session, 2026-12-27 UTC)

Written by the main session. READ BY THE REVIEWER BEFORE ANY BUILDER STARTS (it touches ROOT, the tape and what is known at a
tick). Nothing is built, fetched or run by this page.

## A. His words, and what they do not decide

Greg, 2026-12-27, entry N-28: "Correct a real time version of root that only does necessary calcs and not the full list that he
did before. This would be a new list that starts from scratch. And let's test root on 1 of the 4 days that we already have calc
so we can test against it. Just make the old calcs blind to him." Before it: "We have to pare down what is actually needed first
and not just dump a lot of unnecessary calcs on him."

The record it stands on (`WHAT_THE_RECORD_SAYS_BY_DATE_ON_WHO_MAKES_THE_CALCULATIONS_IN_REAL_TIME_20261227.md`): 2026-11-23, "A
SECOND VERSION OF ROOT does the live calculations. It sits beside ROOT, never replaces it, and uses ROOT's own calculation code
so live and historical numbers come from the same math."

Not decided by his words, and not taken: which of the trade days is the test (2023-10-02 was told to him as taken unless he
says otherwise; he has not answered); a paper run with a decider or an order; trade days 2023-10-18 and 2023-10-16; more trade
days. The blind test's last step runs the stack trader, which is a paper run: it is made only under a go file that holds his
words, after the number of trades it will make a line for has been said to him.

## B. The list

`THE_NEW_LIST_FROM_SCRATCH_WHAT_THE_REAL_TIME_ROOT_MAKES_20261227.md` beside this page: the row columns taken as they are
(section 0), twelve calculations, what is not on it, and three things that cannot be known at the tick as they are stored.

## C. What is built: three programs, all in Markets on the session's branch (nothing to the trunk)

**C1. The package `root_real_time/`, beside `root/`.** The twelve calculations of the list, forward only.
- ONE DOOR: a class made for one trade day, with `seat(book)` (the book as it stands when the day's rows begin), `tick(row)`
  (one row's columns of section 0 of the list, in tape order; it gives back what became known at that tick) and `end()` (the
  trade day has ended). It keeps its own state between ticks and never sees a row before it is handed.
- IT OPENS NOTHING: no file, no table, no tape, no folder. It does not import `pyarrow`, `pathlib` or `root.tape`. A test of
  the package's own text holds it to that (the same kind of test as `tests/root/test_tape.py` holds `root/calcs/` to).
- THE SAME MATH: it imports the constants and the words of the programs it must equal (`root.swing_lows`, `root.swing_trades`,
  `root.swing_fitting`, `root.look_ahead`, `root.fitting_counts`: step unit, kinds of start, the words for why no way out is
  read, the forms of the count, the standings' names) and copies none of them. It calls `crypto_ng.tick.line` exactly as it is
  for every value of the two lines; the spans 20 and 60 seconds are read from `root.leg_renders.LINES`. `crypto_ng.tick.reads`
  takes a whole trade day at once and cannot be called at a tick: the real-time ROOT keeps the span's trades forward itself,
  and a check calls `crypto_ng.tick.reads` on the same trades and holds every read to it (moment, trade, trades left, bought,
  sold). Nothing else of `crypto_ng` is imported.
- ROOT IS NOT TOUCHED: no file under `root/`, `crypto_ng/` or `tests/root/` changes; the four-trade-day gate stays as it is.
- WHAT IT GIVES BACK at a tick: rows in the shape of the three stack layers, holding only the columns the pieces and the
  trader read. `stack-lines`: `table`, `key`, `kind`, `side`, `apart`, `apart_free`, `dipole_at_the_origin`, the five
  `at_the_origin__` columns (empty), the ten `m__` columns, `origin_position_on_tape`, `origin_own_quote_steps`,
  `origin_other_quote_steps`. `stack-calls`: `line`, `way`, `tick_position_on_tape`, `is_a_flip`, `call_line`, the four
  `standing__` columns, the two `flips_buying_less_selling_` columns. `stack-closes`: `table`, `key`, `way`,
  `close_position_on_tape`. Which rows of the tables are in each layer is as `root/stack_layers.py` says; the builder reads it
  and `root/fitting_walk.py` whole before writing.
- KEYS. A start's key is its number in the order the starts come (`trade_line`: by start print, then kind, then way, then
  level), which is knowable by its origin. A call's key cannot be the stored `call_line` (list, thing 1): it is the line's
  index times a large fixed number plus the hump's number on that line, which keeps the stored order of any two lines at one
  tick (the trader sorts the lines of a tick by table and key; everywhere else it uses the key as a name).
- THE THREE THINGS of the list that are not knowable at the tick as stored are done as the list says, and each is counted in
  the run's record: the calls' numbering, a leaving that shares a later row's nanosecond, reads after the last tick.

**C2. `tools/decider/real_time_feed.py`.** The run program of the test.
- It walks the trade day's rows with `tools.decider.feed_rows.Walk`, ASKING FOR NO LAYER, takes from each tick's row only the
  columns of section 0, hands them to the real-time ROOT, and puts what comes back into the tick's `facts`. It then hands the
  tick to the stack trader's own class, UNCHANGED (`tools/decider/stack_trader.py` stays byte for byte the file of the first
  paper run; its sha256 is held to the first run's header).
- THE SEAT: before the first tick it reads the book as it stands at the trade day's first row, the way `root.look_ahead`
  `_seat` does (the stored book picture of the first written row, and any stored rows before the trade day's first tick, for
  the book only: nothing is calculated on them). This is the one stored file besides the rows that it opens.
- It stops if a tick arrives with a stack layer or any per-tick column on it, and if any path it is given holds `afterwards`.
- It is refused without a go file (the trader's own reader of a go), refuses trade day 2023-10-18 by its parsed date, and
  writes into a folder outside git: the trader's own outputs, every fact the real-time ROOT made (one file a layer), and a
  header that names every file opened, the counts of the three things, the time taken and the memory.

**C3. `tools/decider/real_time_compare.py`.** Run only after a run has ended. It opens the old calculations then, and only then.
- (a) Every fact made against the three placed layers of the trade day: the same rows (none missing, none extra), the same
  tick, and the same value in each of the 37 columns, the calls' keys matched one to one.
- (b) The trades against the first paper run's `stack-trades.jsonl.gz` (7,343 ended trades), field for field.
- Every difference is written whole, each on its own line with the tick, the row and both values; none is folded or counted
  in place of being shown; where the program can name the cause (thing 2 of the list) it does. Nothing is tuned to make a
  difference go away: a difference is a finding.

## D. Blind: how the old calculations are kept from it

1. The package cannot open anything (C1, held by a test).
2. The feed asks for no layer and stops if it is handed one (C2).
3. Only the columns of section 0 leave the row; the other columns of the stored row are not passed on.
4. The header names every file opened; the audit of the run holds that list to the rows and the seat.
5. The build never opens trade day 2023-10-02: the build's checks refuse it by its parsed date unless given the test's go file.

## E. The build, in slices, each held row for row to the stored tables of trade days 2023-10-03 and 2023-10-17 only

The daily files of those two trade days are fetched by name (`root-rows-20231003`, `root-rows-20231017`; never a fetch without
the branch's name, never a blob filter) into a folder outside git. Checks are made on the real tape only; no made-up row.

1. Rows in; prints; the two lines forward. Held to: `crypto_ng.tick.reads` read for read; the stored line files; the two
   columns `exhaustion_20s` and `dipole_60s` at every tick.
2. Humps; lows; starts, origins, `no_start`, the starts' numbers. Held to: the starts of the placed `stack-lines`.
3. Calls; the old stretch; standings; the count in its five forms. Held to: the placed `stack-calls`, every row and column.
4. The book's two readings; the ten members; `dipole_at_the_origin`. Held to: the placed `stack-lines`, every row and column.
5. The five ways out, for starts and for calls. Held to: the placed `stack-closes`, every row.
6. The feed and the compare; then, on each of the two trade days, the whole day's facts against the three placed layers.
   No trade is made on those two days (a run of the trader there waits for his own go of Job 1).

THE LEAKAGE GATE, before the test: on a build day, the facts handed up to a tick are the same whether the rows stop at that
tick or go on (the tape cut at several places, each compared with the whole); the reviewer says whether `odcore/leakage.py` is
put over it as well.

Slices 1 and 2 are one builder run, 3 and 4 a second, 5 and 6 a third; each has its plan and limits in git before it starts,
shows its diff before writing, stops after the second failure of the same check, and is audited. The reviewer reads the final
diff before the test. Memory is measured on the first whole-day check under the heavy lock.

## F. The test

One run of C2 over one already-calculated trade day (2023-10-02 unless he names another; never 2023-10-18), from its first row
to its last (819,783 rows on 2023-10-02), with the first paper run's file of 86 stacks, then C3. Before it he is told the
number of trades it will make a line for: 7,343 if the real-time ROOT hands what the placed layers handed. What it shows, said
plainly: whether calculations made at the tick, blind, give the pieces what the calculations made afterwards gave them. It
does not show that a stack holds on another trade day (the stacks are fitted to this one), and it is not a live run: the rows
and the book on them are the stored tape.

The run's header, trades, facts and compare are placed in git in the session that makes them.

## G. Said before the build, so the result is not read for more than it is

- THE BOOK ON THE ROWS IS TAKEN AS THE TAPE. The real-time ROOT does not rebuild the order book from the exchange's messages;
  ROOT's book class does that, and the platform's draft already runs it message by message. What is new here is everything
  above the book.
- THE TWO LINES ARE THE SAME FORMULA. `crypto_ng.tick.line` is called as it is. Only the keeping of the span's trades is made
  forward, and it is held read for read to `crypto_ng.tick.reads`.
- SIZE. About twelve state machines and three programs with their checks: three builder runs and more than one session.

## H. Asked of the reviewer

1. Is anything on the list not needed, or anything a piece or the trader reads missing from it? Hold it to
   `root/stack_layers.py`, `root/fitting_walk.py`, `tools/decider/stack_trader.py` and the 42 pieces.
2. Is each item knowable when the list says it is? Above all: a start's number by its origin; `no_start`; a call's tick,
   `seen_at_its_tick` and `no_way_out_read`; the hump's low; the members that read the last call at or before the origin; the
   ways out x2 and x3p.
3. Thing 2 of the list (a leaving that shares a later row's nanosecond): is booking it at the first tick of that nanosecond
   right, and is there another place where the stored tables lean on a later row that the list has missed?
4. The calls' keys: does the real-time key keep the trader's order inside a tick in every case, the closes among them?
5. Blind (section D): is there a way the old calculations could still reach it?
6. The standing rules: the crypto formulas not reinvented; every calculation at the tick; calculation modules opening no
   stored file; ROOT, its gate and its tests untouched; only the four trade days in a calculation (the seat reads outside
   rows for the book alone).
7. Are the build's checks enough to trust the test, and is trade day 2023-10-02 truly unseen by the build?
8. Is anything in section F or G liable to be read by Greg for more than it shows?
