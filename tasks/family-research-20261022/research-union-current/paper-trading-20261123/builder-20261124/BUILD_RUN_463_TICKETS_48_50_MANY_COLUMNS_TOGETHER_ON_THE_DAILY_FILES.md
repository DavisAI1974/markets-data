# Builder run 463 (Sonnet): tickets 48 and 50, many columns together laid on the daily files

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Builder run 463 (Sonnet): tickets 48 and 50, many columns together laid on the daily files

All pushed to `ccr-62a68894-8lp7y6`. The whole-trade-day runs have not been done: they are yours.

**Commits**
- `f165e0d`: P1 to P7. One commit, not one per point, because the points are one file.
- `be05969`: P7 changed on Greg's rule, plus your four points on P4/P5.
- `1ed9183`: P8.
- Merges `65a214b` and `29485b5` brought in the branch.

**Files:** `tools/decider/research_sheet.py` (new) and `tests/agent_program/test_research_sheet.py` (new, 12 checks, all pass). P8 touched `research_changes.py`, `research_together.py`, `research_split.py` and their three test files (19 checks, all pass).

**Checks of P1 to P7** (first 3,000 ticks of 2023-10-02)
- Readings are the same words when the rows after the tick are cut off.
- Readings equal `research_read.read_column` on the same ticks.
- Every column has a disposition line, in the daily files' order.
- P3 counts for three named columns equal a plain second count. The three are a word, a change and a which-is-larger. Ticks, units and runs all match.
- Slide 0 is the real results, and whole units move in a slide.
- A new guard check that I mutated: with the slides set to the real results it fails.
- Groups cover every tick of the cell at each depth.
- P6 on its own trade day gives back its own counts.
- Both files of P7 are lined up by position. The gate for (a) holds: with the columns taken fixed, its first 2,000 ticks are the same when the later rows are cut off, and it holds no `after.` column.
- Nothing is written under the rows folder, and an `--out` inside `--rows` or `--after` is refused.

**Not red first.** I wrote the code before the checks. The only red evidence is the mutations, run before commit: the guard check (slides set to the real results) failed, and so did the three P8 slide checks. The P7 cut-off gate was never shown red.

**Commands** (the same for each day: 20231002, 20231003, 20231017; run one at a time)
```
python3 -m tools.decider.research_sheet 20231002 --rows /home/user/out/rows/20231002 --after /home/user/out/after/20231002 --out <folder outside both> [--depth 6] [--slides 20]
python3 -m tools.decider.research_sheet 20231003 --rows /home/user/out/rows/20231003 --after /home/user/out/after/20231003 --out <folder> --lay-groups <folder of 20231002>/research-daily-together-20231002.csv.gz
```
The 20231017 command is the same with `--lay-groups` given the 20231002 file. Add `--first-ticks N` for a short run. Defaults are depth 6 and 20 slides. Depth is written into the output as a bound on the work.

**Measured, 20231002**

| Ticks | Seconds | Peak memory | Slides |
|---|---|---|---|
| 3,000 | 9.3 | 404 MB | 20 |
| 30,000 | 81 | 702 MB | 20 |

At 3,000 ticks there are 1,636 readings and 1,005 laid, across 19 lined-up tables. My figure for a whole trade day is estimated, not measured:
- **Time:** about 40 minutes if it scales linearly (820,000 ticks is 27 times the 30,000 run). It could be longer.
- **Memory:** about 4 to 6 GB, from the integer codes plus one part held raw.

**Departures from the brief**
1. One run's ticks do not share one result. In the stored data a run's ticks before a later step wait for `step`, and the ones after the last step wait for `ended`. So the unit is a run plus the next line it waits for. Counts are given by tick, by unit and by run, and the slides move whole units.
2. P7 is two files per part, as Greg ruled. (a) `calc-research_together-<day>-partNNN.parquet` goes beside the rows. (b) `after-ticks-research-<day>-partNNN.parquet` goes in `afterwards/`. Each file's receipt entry carries its place in `to_be_placed`. The receipt also carries your one-line note that the columns were found from this trade day's own results and the finding is read on another day.
3. P8 line cites. `research_together.py:282, 288, 289` do not exist, because the file has 120 lines. I applied the points at the equivalent lines, 75 and 81 to 88. `research_split.py` already marked equal slides, so I added only the check and the named columns there.
4. In `test_research_together.py` I changed the expected key set of a slide to include the new `same_as_the_real_results` key. That is a contract change, not a loosened check.

**Your four points on P4/P5**
- Each turn writes the column taken and the next four, ranked.
- A slide equal to the real results is marked and not counted.
- The "what a slide cannot show" line is on every slide line.
- Every column left out of a cell is named, with its reason, in `research-daily-cell-dispositions-<day>.csv.gz`.

**Open**
- At 3,000 ticks no named groups hold anything beyond "no run in progress" (5 and 11 ticks). The whole day may show more.
- The `closing_options.py` merge came from the branch, not from me.

My working copy `/home/user/wt/b463` is removed. Scratch outputs are removed too.

**Tool calls:** about 35 in total. Bash 22, Write 2, Read 7, Grep 0, Edit 0, SubagentHandback 1.
