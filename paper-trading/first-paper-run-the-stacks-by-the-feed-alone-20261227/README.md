# The first paper run: the 86 stacks traded at the tick by the feed alone, trade day 2023-10-02 (made 2026-12-27 UTC, forty-ninth session)

ONE RUN, under Greg's go ("Yes go", 2026-12-27; `../go/go-20261227-first-paper-run-the-stacks-by-the-feed-alone.json`), made after
the reviewer had read what was built and had nothing left to mend (reviewer runs 1065, 1070 and 1072). The entry that says what it
gave: `tasks/family-research-20261022/research-union-current/ALL_RESEARCH_IN_ONE_PLACE.md`, "N-27, THE FIRST PAPER RUN WITH THE
STACKS, MADE". This page only says what lies here and how it is read.

**THE STACKS ARE FITTED.** The 86 stacks were reached after sums of this same trade day were seen (the entry "N-27, THE THIRD LAY OF
THE WALK"). The run says nothing of whether a stack holds on a trade day it was not fitted to. The header's own `what` says "gross;
provisional" and not this word (reviewer run 1072, note N-a): it is said here and in the entry.

## What was run

`python3 -m tools.decider.stack_trader` (Markets `697d49e`; the program's sha256 is in the header) over the whole of trade day
2023-10-02 (18:00 to 17:00 Eastern: 819,783 rows of the gate), with the file of 86 stacks
(`tasks/family-research-20261022/research-union-current/scratch-kept-s49-20261227/main-session/first-paper-run/first-paper-run-stacks.json`),
by the kept script `.../first-paper-run/run_first_paper_run.sh`. Each stack trades by its own rules, one trade at a time, side by
side; a trade is LAID at the quote in both readings, not sent: no decider was asked, no order, no fill, no rule of the 32. Gross: no
fee, no slippage, no cost, no mid price. Then `tools.decider.feed_counts` (what the feed handed of the three stack layers beside the
files' own counts) and `tools.decider.stack_compare` (the run's trades against the walk, line by line).

## What lies here

- `run-1/header.json`: the run's header: what was run, the go, the counts, the branches used and not used, and for each stack its
  counts and its four sums. `PER_STACK.md` is that header as a table, in the order of the file of stacks.
- `run-1/stack-trades.jsonl.gz`: 14,686 lines for 7,343 trades: every trade has a line `record: "taken"` (written when it is taken;
  it carries `record_ends: "open"` also where the trade closes later) and a line `record: "ended"`. COUNT `record == "ended"` ONLY.
  7,293 ended `closed` (5,335 by one of the ten ways out, 1,370 by the next flip at or above against the trade, 588 by the count
  turning) and 50 are `cut by the end of the trade day` (open, marked at the last quote).
- `run-1/stack-pieces.json`: the 42 pieces the run offered (entry and exit), each with the layer and column it reads and its
  known-at entry. The exit pieces do not list the four row columns the close reads (`ends_exchange_event`, `exchange_event`,
  `best_bid`, `best_ask`, all known at the tick: reviewer run 1072, note N-c).
- `run-1/stack-differences.jsonl`: empty: no line's stored quote at the origin differs from the fed row's.
- `trader.out`, `feed-counts.out`, `compare.out`: each program's own output with its EXIT line; `feed-counts.json`; `compare.json`
  (its key `verdict` holds only `equal`, `differs` or `not walked`; it is not a judgement of a stack).

## What it gave

- The run: 819,783 ticks, 7,343 trades taken, 7,343 ended; 104 s, 1,873 MB at most. `EXIT=0`.
- The feed's counts: rows handed 819,783 (the rows), 28,954 (`stack-lines`), 7,005 (`stack-calls`), 258,286 (`stack-closes`): each
  equal to the files' own count. `EXIT=0`.
- The compare: all 86 stacks `equal` to the walk, line by line (line, side, origin, closing row, closed by, own, gap, across,
  seconds, and the counts); 0 differ, 0 not walked. `EXIT=0`.

## What an equal compare shows, and what it does not (reviewer run 1072)

IT SHOWS the trading at the tick: the feed's handing and order, the count and the flips remade from the calls one at a time, the
count's turning, one trade at a time, `prove`, a close waiting for its exchange event's end, the quotes at the origin, the close and
the mark read from the fed rows. Since the run equals the walk, it gives NO NEW FIGURE for trade day 2023-10-02.

IT DOES NOT SHOW that the lines, their members or the ten ways' closing ticks can be MADE at the tick from the tape: the three stack
layers were made afterwards from the whole trade day's tables and only placed at the time each row is known. A maker at the tick is
owed before any run on a trade day whose calculations are not already done (entry N-28).

BUILT, NOT USED BY ANY OF THE 86 STACKS, so not shown on this run: the count read above zero; the layer `brought`; the ways out b1,
bq, x3q, j1, j2; `at_the_origin__bq` and `at_the_origin__x3q`; the print across. WITH NO INSTANCE ON THIS TRADE DAY: a close with no
own-side quote; a quote missing at an origin; a line closed at its origin.

The reading (ii), across, carries the crossing assumption that waits for Greg's choice. Nothing here is ranked, pooled or averaged.
