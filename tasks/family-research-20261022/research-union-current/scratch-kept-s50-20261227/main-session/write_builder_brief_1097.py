"""Fiftieth session, 2026-12-27 UTC: the plan and the brief of builder run 1097 (the real-time ROOT, slices 1 and 2 of the
mended plan), written and committed before the run starts. Run once from research-union-current."""
import json
from pathlib import Path
plans = Path("paper-trading-20261123/run-plans")
RU = "/home/user/markets-data/tasks/family-research-20261022/research-union-current"
plan = {
 "run": 1097, "session": "session_017eY1WPr2UHKgRToGLGXR9K", "agent": "builder", "model": "sonnet (the builder's agent file)",
 "task": "The real-time ROOT (entry N-28), slices 1 and 2 of the mended plan's section E: the package root_real_time/ with its door, the rows in, the prints, the two lines made by calling crypto_ng.tick.reads and line themselves at the tick, the value of each line at every tick, the humps' beginnings, the lows, the five kinds of start with their origin, no_start and number, and the starts' rows of stack-lines without their members; its text test; its checks on the real tape of trade days 2023-10-03 and 2023-10-17",
 "written_before_the_run_started": True,
 "max_model_calls": 300, "max_sub_agents": 0, "max_concurrent_workers": 1, "max_tool_calls": 300, "max_tokens": 45000000, "max_wall_clock_s": 14400,
 "max_retries": 0, "max_retries_is": "the same command run again after it failed; a script or check of the run's own that it changed and ran again is not counted as a retry and is said in the hand-back",
 "max_graph_writes": 0, "max_graph_writes_is": "writes into the real graph of markets-data",
 "max_tokens_is": "the transcript's sum (every model reply's usage record, cache reads included), by the rule of the forty-first session's audit",
 "on_reaching_a_limit": "each figure is reported against and the run goes on to its end (Greg, 2026-11-30: a limit is gone through, not stopped at); a check that fails twice for the same cause is handed back with the cause",
 "note": "it writes only new files under /home/user/Markets/root_real_time/ and /home/user/Markets/tests/root_real_time/ and commits them by name, no push; root/, crypto_ng/, tests/root/, tools/ and the platform are not changed; nothing of trade days 2023-10-02 (the test day, unseen by the build), 2023-10-18 or 2023-10-16; no trader, no paper run; its scratch under /home/user/out/r1097/scratch (deleted at its end), its check outputs under /home/user/out/r1097/outputs (left for the main session)",
 "tickets": ["48", "50"]}
p = plans / "run-1097.json"
assert not p.exists()
p.write_text(json.dumps(plan, indent=1) + "\n")

brief = f"""# Brief of builder run 1097 (Sonnet): THE REAL-TIME ROOT, SLICES 1 AND 2: the door, the rows in, the prints, the two lines by the stored functions themselves, humps, lows, starts

You are the builder. You build to a settled plan and run its checks. Read first, whole: this brief; the common head
`{RU}/paper-trading-20261123/run-plans/briefs-s50-20261227/head.md` (its rules hold for you, every one); your limits
`{RU}/paper-trading-20261123/run-plans/run-1097.json`; THE PLAN, whole:
`{RU}/the-real-time-calculations-s50/PLAN_THE_REAL_TIME_ROOT_AND_ITS_BLIND_TEST_20261227.md`; THE LIST, whole:
`{RU}/the-real-time-calculations-s50/THE_NEW_LIST_FROM_SCRATCH_WHAT_THE_REAL_TIME_ROOT_MAKES_20261227.md`.
You build SLICES 1 AND 2 of the plan's section E and nothing else: no call, no standing, no count, no book, no member, no way
out, no feed program, no compare program (those are the next two runs). Where this brief and the plan differ, stop and say so.

Greg, 2026-12-27: "Correct a real time version of root that only does necessary calcs and not the full list that he did before.
This would be a new list that starts from scratch. And let's test root on 1 of the 4 days that we already have calc so we can
test against it. Just make the old calcs blind to him."

## What you may not do

No push, no fetch, no pull. NOTHING OF TRADE DAY 2023-10-02: it is the test day and must stay unseen by the build; its daily
files are not unpacked, and you do not read, list or archive its branch in `/home/user/planes.git`. Nothing of trade days
2023-10-18 or 2023-10-16. No AWS, RunPod, Render, Supabase or GitHub tool. `root/`, `crypto_ng/`, `tests/root/`, `tools/` and the
platform checkout ARE NOT CHANGED (if one must change for your work, stop and hand back). No trader is run, no paper run, no
program of `tools/decider/`. No made-up number, not in a check either: every check is on the real stored rows. Your checks
print counts of rows, reads and differences, seconds and memory; they print no price result, no sum and no count of trades
above or below anything.

## Your files (all new; you add and commit only these, by name)

In `/home/user/Markets` (branch `claude/vigilant-albattani-wcb965`, tip `697d49e`):
- `root_real_time/__init__.py` and the package's modules (you choose them; one module, `root_real_time/names.py`, holds EVERY
  name taken from `root/`, see "The text rule");
- `tests/root_real_time/` with `test_text.py` (the text rule) and `test_slices_1_2.py` (the checks on the real tape), and what
  a test folder of this repository needs beside them (look at `tests/root/`).

## What to read before you write (Markets `697d49e`; you change none of it)

- `crypto_ng/tick.py` whole (135 lines): `reads` (77 to 112) and `line` (115 to 122).
- `root/crypto_ng_tick.py` 225 to 240 (`sides_of`) and 370 to 430 (how the trade day's trades with a side are taken, the codes
  `TRADE, BUY, SELL`, how `reads` is called for a whole trade day and its `until`).
- `root/leg_renders.py` 60 to 120 (`LINES`: the two spans; `table`).
- `root/research_threads.py` 150 to 175 (`standing`: the read that stands at a tick) and `root/research_columns.py` 95 to 115.
- `root/swing_turns.py` 150 to 190 (`humps_of`, `by_tape_place`).
- `root/swing_candidates.py` 225 to 240 (`new_prices`).
- `root/swing_lows.py` 268 to 365 (`stored_rows`, `held`, `the_starts`) and the constants above them (the kinds, their order).
- `root/swing_trades.py` 300 to 335 (`the_starts`: the order the starts are numbered in), 440 to 490 (the origin, `no_start`,
  what is read at the origin) and its list of columns (150 to 210).
- `root/stack_layers.py` 92 to 150 (`lines_layer`: what the placed `stack-lines` holds for a start) and `root/fitting_walk.py`
  60 to 150 (the kinds' words; how `apart` and `apart_free` of a start are made).
- `tests/root/test_tape.py` whole (the kind of text test you write) and `tests/root/test_stack_layers.py` (a check on the real
  rows: how it finds the daily files; measured 13 s, 1,734 MB).
- AS POINTERS ONLY (the program stands where they differ; a statement you rely on you read in the program with its line
  number from a numbered read): the kept hand-backs of the trace, `{RU}/paper-trading-20261123/scout-20261124/`
  `SCOUT_RUN_1081_*` (`swing_lows.py`), `SCOUT_RUN_1080_*` (`swing_trades.py`), `SCOUT_RUN_1082_*` (`swing_turns.py`,
  `swing_candidates.py`), `SCOUT_RUN_1092_*` (the two lines).

## The door (the plan's C1)

A class `RealTimeRoot` importable as `from root_real_time import RealTimeRoot`, made for one trade day:
- `seat(book)`: accepted and kept; nothing is made from it in this run (the book is the next run's).
- `outside(row)`: a stored row that is not of the trade day; nothing is calculated on it (the book is the next run's).
- `tick(row)`: ONE row of the trade day, a dict holding the columns of the list's section 0, in tape order. It gives back
  what became known at that tick (see "What it gives back"). It never sees a row before it is handed and keeps its own state.
- `end()`: the trade day has ended; it makes the reads the stored line makes after the last tick (the list's third thing),
  marked as seen by no tick.
It stops with its own error (one class, named in the package) when a row is not in tape order, a price or a quote is not a
whole price step, or a row lacks a column of section 0.

## The text rule (the plan's C1 and M4), held by `tests/root_real_time/test_text.py`

Read with `ast`, every file of `root_real_time/`: (1) no `import` or `from` of `pyarrow`, `pandas`, `pathlib`, `os`, `io`,
`glob`, `shutil`, `gzip`, `json`, `root.tape` or `root.store`, and no call named `open`; (2) from `root` ONLY lines of the form
`from root.<program> import <NAME>, ...` and ONLY in `root_real_time/names.py`, every NAME a constant or a word list written in
capitals in that program (the test holds each to a written list in the test itself and fails on a name that is a function or
a class); (3) from `crypto_ng` ONLY `from crypto_ng.tick import reads, line`; (4) no other import of a package of this
repository. `numpy`, `fractions`, `heapq`, `collections`, `dataclasses`, `bisect`, `math` are free.

## Slice 1: the rows in, the prints, the two lines

- A PRINT is a row whose `action` is the trade code; its price in whole price steps (the step unit by name from `root/`); it has
  a side where `side` is the buy or the sell code.
- THE TWO LINES (the list's item 2 and its second thing; the plan's C1). At a row received at nanosecond t: (i) every moment
  before t at which trades leave a span and that has no read yet gets ITS OWN read, in order; (ii) if the row is a trade with a
  side, one read at t, with the trades leaving at t folded into it, as `reads` does; if it is not and trades leave at exactly
  t, a read of those trades leaving, made BEFORE the row's own action. EVERY READ IS MADE BY CALLING `crypto_ng.tick.reads`
  ITSELF on the trades still inside the span (and the new one), with its end one nanosecond past t, keeping only the reads not
  kept before; every value by `crypto_ng.tick.line`. Nothing of either function is written again: no sum of bought and sold of
  your own, no formula of your own. The spans are `root.leg_renders.LINES`. If `reads` cannot be called so that the reads are
  right, STOP AND HAND BACK with what you found; do not write the span's arithmetic yourself.
- THE VALUE AT A TICK: the last read made, for each line; the side by the rule of `sides_of` (nothing traded: zero).
- COUNTED, never stopped for: (c) a trade with a side at a nanosecond at which a read of trades leaving was already made at an
  earlier tick; (d) a print with no side at a nanosecond at which a read of trades leaving is made. Each kept with its tick.
- `end()` makes the remaining reads up to the end the stored program uses.

CHECKS OF SLICE 1, on each of the two trade days, over every row the rows gate passes (take the rows as `root/swing_lows.py`
`stored_rows` does: `tape.stored_row_files` and `tape.rows_for_calculations`, asking for the columns of section 0; the TEST
may call `root/` functions, the package may not):
1. The package's reads, both lines, equal READ FOR READ (moment, trade, trades left, bought, sold, in order, the same number of
   reads) those of ONE whole-day call of `crypto_ng.tick.reads` made by the test as `root/crypto_ng_tick.py` makes it.
2. They equal the stored line files `crypto-ng-tick/crypto-ng-tick-line-20s-<trade day>.parquet` and
   `crypto-ng-tick/crypto-ng-tick-lean-60s-<trade day>.parquet`, every row and column those files hold.
3. The value at every tick equals `exhaustion_20s` and `dipole_60s` of `calc-research_columns-<trade day>-part*.parquet`,
   exactly (an empty value equal to an empty value).
WHERE THE COUNTS (c) OR (d) ARE NOT ZERO on a trade day, the reads and values CAN differ there by the list's second thing: the
check then lists every difference with its tick and asserts that each lies at or after the first counted case of its line;
you say the counts in your hand-back and change nothing to make them go away.

## Slice 2: humps, lows, starts

- HUMPS, each line: a hump begins at a read whose side is not zero and differs from the side of the read before it
  (`humps_of`). Keep for each: its line, its number on the line (from 0, in order), its side, its first read, the tick it is
  seen at, and where that read stands among the prints (`by_tape_place`: a trade's read at its own print; a read of trades
  leaving after the last print received at or before its moment, and by the list's second thing a print at that very
  nanosecond counts only if it is at or before the tick on the tape). NO CALL IS MADE from a hump in this run.
- LOWS: every first print at a price different from the print before it, as `new_prices` (a print below the one before: way
  up; above: way down). Known at its tick.
- STARTS: the five kinds, both ways, as `root/swing_lows.py` `the_starts` and `root/swing_trades.py` `the_starts`, each decided
  at its own start print: its kind, side, level, start print, its ORIGIN (the last row of the start print's exchange event:
  the row that carries `ends_exchange_event`), `no_start` (a later print of that same event beyond the level), its NUMBER (the
  order of the list's item 5: start print, the kind's place in the programs' order, buying before selling, the level in price
  steps turned over for a sell; lines that are no start are numbered too).
- WHAT IT GIVES BACK: `tick(row)` returns a dict with the key `"stack-lines"`: a list (empty at most ticks) of the starts
  whose origin is THIS row, in the order of their number, each a dict with `table` (0), `key` (the number), `kind` (the word),
  `side`, `apart`, `apart_free`, `dipole_at_the_origin` (the word the placed layer uses for the 60-second line's side at the
  origin), `origin_position_on_tape`, `origin_received_ns`, `origin_own_quote_steps`, `origin_other_quote_steps`. The members
  and the `at_the_origin__` columns are the next run's. The keys `"stack-calls"` and `"stack-closes"` are present and empty.

CHECKS OF SLICE 2, on each of the two trade days:
4. The humps' beginnings equal those `root.swing_turns.humps_of` and `by_tape_place` give when the test calls them on the
   whole trade day, and the columns of `afterwards/swing-turns/research-line-humps-and-price-<trade day>.parquet` that are
   known at a hump's beginning and that you make (name in your hand-back the columns you held and those you did not make).
5. The lows equal `root.swing_candidates.new_prices` called by the test on the whole trade day's prints.
6. The starts equal the join table `afterwards/swing-trades/research-swing-trades-<trade day>.parquet` in its number, kind,
   way, level, start print, origin and `no_start` columns: every line, none missing, none extra.
7. The rows given back equal the rows of table 0 of the placed layer `stack-lines-<trade day without dashes>.parquet` in every
   column you make, none missing, none extra, in the same order, AND EACH WAS GIVEN BACK AT THE TICK OF ITS OWN ORIGIN (the
   test records the row at which `tick` returned it).
8. PREFIX: for at least six rows of a trade day chosen from the real tape (one inside an exchange event, one between two rows
   that share a nanosecond if the day has such a pair, one just before an origin, one just after), a second `RealTimeRoot`
   handed only the rows up to that row has given back exactly what the whole-day one gave back up to that row.
The tables under `afterwards/` are opened by the TEST only. The package opens nothing.

## The machine, and how you run

The daily files: `/home/user/out/rows/2023-10-03` and `/home/user/out/rows/2023-10-17` (also `20231003`, `20231017`);
`ROOT_ROWS=/home/user/out/rows MARKETS_DATA=/home/user/markets-data`. `/home/user/out/bin/peak` is made. Your scratch:
`/home/user/out/r1097/scratch` (deleted at your end); your check outputs: `/home/user/out/r1097/outputs` (left; each writes its
own `EXIT=` line with an end time). EVERY script's first run and every check's first run takes the heavy lock
(`flock /home/user/tmp-pytest/heavy.lock ...`) and runs under `peak`; a check that then measured under 2,000 MB needs no lock
after. A whole-day check is started in the background and the reply ended; no `sleep`, no polling. A row is a Python dict
handed one at a time: the whole trade day must walk in minutes, not hours; say the seconds and the memory at most for each
trade day in your hand-back. Line numbers you cite come from a numbered read.

## Commit and hand-back

Commit only after every check ended green in an EARLIER call, on both trade days: `git add` your files by name, `git commit`
(never `commit-tree`), subject beginning `PROPOSED, NOT YET READ BY THE REVIEWER: ` and ending ` [skip ci]`, no model name in
subject or body, the co-author line your own attribution reminder gives. No push.

Your hand-back's first line is exactly `# Builder run 1097`, written ONCE, only as the argument of the hand-back call. In this
order: what is built, file by file; each check with its trade day, its counts (rows walked, reads compared, lines compared,
differences), seconds and memory, and the path of its output; the counts (c) and (d) on each trade day; what the stored tables
hold that you did not make; anything in the plan, the list or this brief you found wrong or could not do as written (with the
program's file and numbered line); every departure from the head; THE DIFF: `git show --stat` of your commit and then the
whole text of the package's files (not the tests'); your tool count, counted from your calls.
"""
b = plans / "briefs-s50-20261227/run-1097.md"
assert not b.exists()
b.write_text(brief)
print("written", len(brief))
