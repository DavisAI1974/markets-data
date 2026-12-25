# Reviewer run 1023 (Opus), ticket 50: the read of job B as built (calculation `trade_counts`), before it is brought in and before its full run

Its plan and brief: `run-plans/run-1023.json`, `run-plans/briefs-s41-20261225/run-1023.md`. Its reading scripts: `run-1023-files/` beside this file. The hand-back, word for word:

# Reviewer run 1023 (Opus): ticket 50, job B as built (`trade_counts`, `b2726b1` and `0791df8`), before it is brought in and before its full run

**MAY JOB B's TWO COMMITS BE BROUGHT IN AND ITS FULL RUN BE MADE: YES.** Bring in both together; no line has to change first.
- Trade days 2023-10-02 and 2023-10-03: nothing in the code stands in the way.
- Trade day 2023-10-17: the code is right there too. The run as written loads 16,885 ticks of trade day 2023-10-18 into memory, so that one run waits for Greg's word (point 8).

I made no run, ran no check file whole and opened no raw tape. The working copy `/home/user/wt/b1014` is clean at `0791df8`.

## 1. Reviewer 1017's six points: all six are in
| Point | Where |
|---|---|
| B1, no extra playback cut | `playback_cuts` is not in the diff. The cut between two trades of one nanosecond is in `test_a_cut_between_two_trades_of_one_nanosecond_changes_nothing_before_it` |
| B2, program starts | Each is fed from 40 s back (`FURTHER_BACK_NS`) and must have trades that left. At every one of the 26, 28 and 33 starts it is held against the direct count by place, and against the whole nanosecond |
| B3, text to bytes | `a.encode(), s.encode()` in the `stored` fixture |
| B4, the edge | Span set to a real gap, on all three research trade days, with the words 1017 gave |
| B5, recount refuses a changed cell | `test_the_recount_refuses_a_real_slice_with_one_count_changed`, and a second one with a stored `flow_peak` size made zero |
| B6, two texts | `DECLARED_CONSTANTS.md` section; `root/run.py` docstring |

## 2. At the tick, at the nanosecond
- **Only trades already given.** `tick()` drops the old trades, adds this tick if it is a trade, then returns the counts. Of two ticks sharing a nanosecond, the first does not hold the second and the second holds both.
- **A trade exactly 20 seconds old is out.** This is decided at `root/calcs/trade_counts.py:49` (`window[0][0] + FLOW_SPAN_NS <= received`) and at `root/calcs/flow_peak.py:102`, the same expression.
- **The check sees that edge.** In a scratch copy I changed `<=` to `<`. The edge check then failed on all three trade days; unchanged, it gives 3 passed.
- **The 20 seconds are read, not rewritten.** `flow_peak.FLOW_SPAN_NS` is looked up at each tick, and the tape's codes are `flow_peak`'s.
- **No time grid.** A received time that goes backwards is refused.

## 3. The gates
- The module has no `READS`, so `part2.stream` gives it `part2.gated`, which goes through `tape.for_calculations()`. It opens nothing.
- `test_calculation_code_cannot_read_the_tape_itself` walks `root/calcs/**/*.py`, so `trade_counts.py` is among those files. The builder's run on the tip content: 1 passed.

## 4. The recount can fail
It is made another way: running count minus the running count at `searchsorted(r, r - span, 'right')`, over whole columns of the stored rows, compared on every row. I ran the recount function on the first 60,000 trade-day ticks of 2023-10-17, stored rows only. The counts it was given came from the class itself, over that slice.

| What was changed | What it gave |
|---|---|
| nothing | passed: 60,422 rows, 60,000 in the trade day, 422 empty |
| each tick given its whole nanosecond (a leak; 203 ticks differ) | `trades_bought_20s differs from the recount` |
| no-side count one less | `trades_no_side_20s differs` |
| an empty cell on a trade-day row | `trades_sold_20s differs` |
| a stored size of 1 under a count above 1 | `is above flow_bought_20s` |
| a 0 on a row of no trade day | `is filled on a row of no trade day` |
| no `flow_peak` files | refused by name |
| span of 19 s in module and recount alike | `not zero exactly where flow_bought_20s is zero` |

- **Shared parts.** It shares the span and the codes with the module (imported), so its words "shares no code" are true of the method only. The last row shows that the stored sizes still catch a wrong span.
- **What it cannot see.** The full run does not test the edge at exactly 20 seconds, because no real tick falls there. Only the check in point 2 does.
- **Trades with no side** are counted in the third column, by the same rule as `flow_peak` (any side that is not B or A). On the trade day there are 2,230 | 1,870 | 2,647 such trades, stored as `N`.

## 5. `part2.py`, `run.py` and other calculations
- `part2.py`: one import, one `CALCS` entry, one `LAID_OUT` entry. `run.py`: a docstring word only.
- `checks.py`: one new function and one new dictionary entry. The only removed line is the dictionary's closing line, extended.
- Nothing loops over `CALCS`, `CALC_CHECKS` or `LAID_OUT`; each is looked up by name. No other calculation's run or output changes.
- `playback_cuts` is unchanged. `trade_counts` falls through to `{}` and is cut at the middle tick.
- `root/pod.py:61` has its own list without `trade_counts`, so a pod would refuse it. Nothing is needed there now.

## 6. The checks
**What the ticks are:**
- **`stretch`**: the first 60,000 ticks of trade day 2023-10-02 from the raw tape (files 20231001 and 20231002).
- **`stored`**: the stored rows of 2023-10-02, 2023-10-03 and 2023-10-17, through the rows gate.
- **`real_slice`**: the head of the stored rows and stored `calc-flow_peak` of 2023-10-02.
- **Changed cases**, all from real records: one cell plus one, one stored size made zero, two real ticks in the wrong order. No tick is made up.

Trade day 2023-10-18 appears once, in the docstring, saying nothing of it is read. It is in no list. There is no refusal, as agreed.

**Assertions that cannot fail by themselves** (each sits beside one that can):
- `assert result['passed']`: the recount returns a literal `True` or raises.
- `whole nanosecond minus counts == later` (two places): it follows from the assertion just above it plus the helper's own arithmetic, so it tests the helper, not the module.
- `sum(closed) > sum(counts)` in the edge check: true by construction. It shows the case is not an empty one.

**Not exercised by the check file:** the recount's "is above" line and its "filled on a row of no trade day" line. Taking either out would go unnoticed. Both do fire (point 4).

## 7. Hidden numbers
- I ran the builder's listing again on the tip: 145 offenders, the same listing as `numbers-tip.txt`. None is in `trade_counts.py`, `part2.py` or `run.py`.
- The four in `root/checks.py` are at lines 1754, 1757, 1832 and 1836. The recount is lines 1952-1998.
- The listing's rules are the check's own. If the check reached these lines it would refuse nothing in them. At `b2726b1` alone the bare `2` stood; `0791df8` removed it.

## 8. The full run, from the code
**It opens:**
- **Raw tape** (`part2.py:140`): `MANIFEST.json`, plus
  - 20231002: files 20231001, 20231002
  - 20231003: files 20231001, 20231002, 20231003
  - 20231017: files 20231015, 20231016, 20231017 (never 20231018)
- **`--rows`**: the four `rows-<day>-part*.parquet` and the four `calc-flow_peak-<day>-part*.parquet`. All are there for the three trade days.

**The plain fact for trade day 2023-10-17:**
- Raw file 20231017 runs to 20:00 ET that evening. It holds **16,885 ticks labelled trade day 2023-10-18** (18:00 to 20:00 ET), counted in the stored receipt `check-week-20231017.json`.
- The whole file is decompressed into memory with them in it.
- `tape.for_calculations()` **passes them on**, because 2023-10-18 is one of `BUILT_TRADE_DAYS`. The one line that keeps them out is the label test at `root/part2.py:70`.
- The code reads their flags, contract number and exchange time. It never looks at their price, size, side or action. None reaches the calculation, the output or the recount. The playback stops at the middle tick, before them.
- This load is not new: `CALC-flow_peak-20231017.json` lists the same raw file. That does not settle whether it is wanted now.

**Can it be made without loading them? Yes, from the stored rows alone, but not with today's runner.**
- The stored rows of 2023-10-17 hold no row of trade day 2023-10-18; the last is at 17:59:59 ET. They carry the received time, action and side.
- Adding `READS` to the module is not enough, because `read_week` runs at `part2.py:140` whatever the calculation reads. What would have to change:
  1. `trade_counts.py`: `READS = ['received_time_ns', 'action', 'side']`, and `calculate()` takes those values and turns the text into the tape's bytes.
  2. `part2.run`: a named way to run without the raw week, leaving out `read_week`. The playback then needs no week.
  3. `same_ticks` (`part2.py:142`) walks the raw week, so it cannot run. `CLAUDE.md` says the runner proves this on every run, so leaving it out is Greg's to allow. In its place: the positions equal those of the stored `calc-flow_peak`, which came through the tape gate (845,246 ticks).
  4. The receipt's `inputs` (`part2.py:175`) name the rows files and their fingerprints instead of the raw files.
  5. The check file's `stretch`, which feeds raw records.

**The run's order:** `part2.run` writes the output files before the recount. A failed run leaves parquet files with no `CALC-trade_counts-<day>.json` beside them. Give `--out` a scratch folder and place only what has that receipt.

## 9. The known-at entry: right as worded
`kind='tick'`, `pos='position_on_tape'`, `via_rows=True` and `strict=False` are what `calc-flow_peak` has, and the module bears them out. What changes with it, in the same step as the files or before them (`PlaneLayer` raises for a layer with no entry):
- **The markets-data source JSON:** an entry for the layer, `layers_counted` 63 to 64, then the new `SOURCE_COMMIT` in `known_at.py`.
- **`test_known_at.py`:** `SPLIT` gains `'calc-trade_counts': (4, 0, 0)`; `TOTALS` becomes (1187, 439, 37); 63 becomes 64 at lines 148 and 205 (twice there), and in the comments (1,659 becomes 1,663).
- **`test_decider.py`:** line 676, 50 becomes 51; `EXPECTED_ROOT_LAYERS` (line 634 on) gains the name, because it is compared as an equal set. `EXPECTED_PLANES_2023_10_02` (line 422) need not change; it is a "holds at least" list.
- **One figure not measured:** `test_decider.py` also holds each packet within 12,000 tokens, and one more layer adds at least one line.
- **These figures hold on today's base only.** If builder 1010's entries go in first, count again.

## 10. Nothing fixed, nothing ranked, no cost
There is no cut-off, average, cap, rank, fee or fill in what these commits add. The 20 seconds are the line's own span. The three columns are counts, and no trade is dropped or passed over.

---

# The list

**A builder must still change:** nothing before it is brought in. Optional, when the file is next opened:
1. Two more refusal cases for the recount: a size below its count, and a filled cell on a row of no trade day.

**The main session's:**

2. Bring in both commits together.
3. Make the run for 20231002 and 20231003, behind the heavy lock the first time, because whole-day memory is unmeasured. Use a scratch `--out`, and place only what has its `CALC-` receipt. Hold 20231017 until Greg answers.
4. The known-at entry and the check figures of point 9, before or with the files, settled with builder 1010's entries.
5. The builder's red checks outside this change (`test_research_prebirth_combine`, `test_research_prebirth`, the second failure of `test_research_combine`): those three programs use only `checks.need` and `checks.CheckFailed`, plus a `tape` import in `research_combine`, and nothing from `part2`. I see no path from these commits to them. I did not run them at `a46a1c1`.

**Greg's:**

6. Trade day 2023-10-17: may the run be made as the runner stands, with the 16,885 ticks of trade day 2023-10-18 loaded into memory and kept out of the calculation? Or is it to be made from the stored rows alone, after the changes in point 8, without the tape-gate proof?

# What I read, and my counts
- **Whole:** my brief, the common head, builder 1014's brief and both hand-backs, both commits' diffs, `trade_counts.py`, `flow_peak.py`, `part2.py`, `tape.py`, `store.py`, `calendar.py`, `run.py`, `test_tape.py`, `test_flow_peak.py`.
- **In part:**
  - Build plan: lines 1-68 and job B. Jobs C, A, D, E and the amendment are not read.
  - Reviewer 1017: lines 1-95 and 140-186. Lines 96-139 (job C) are not read.
  - Standing brief: "Every agent", "A reviewer" and the last section.
  - `checks.py`: the head, the new function and `playback_cuts`.
  - `known_at.py`: lines 1-75 and 180-253, long lines cut. `test_known_at.py`: lines 1-260.
  - Stretches of `test_decider.py`, `signal_packet.py`, `pod.py`, `test_outside.py`, `in_play.py`, the ledger, entry H-17 and the source JSON.
- **Tool calls:** 20, this hand-back apart (all Bash), against 100. I cannot see my token total or my wall time.
- **Outside the common head:** my two reading scripts and the `-k` edge check had never been measured, and I ran them without the heavy lock. Their peaks were 455, 315 and 672 MB.
- **My files:** `/home/user/out/r1023/`: `labels.py`, `recount.py`, `numbers.txt`, `log.txt`, and `copy/`, a scratch copy of `root/` and `tests/root/`. That copy still holds my changed `<`; it is not to be used.
