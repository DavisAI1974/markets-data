# Builder run 463 (Sonnet): tickets 48 and 50, many columns together laid on the daily files

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 2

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

## Hand-back 2 of 2

# Builder run 463 (Sonnet): tickets 48 and 50, P9 and P10 on the many-columns-together program

P9 is commit `4792232` and P10 is commit `9cf1878`. Both are pushed to `ccr-62a68894-8lp7y6`; the merge was "already up to date". The working copy `/home/user/wt/b463` is removed. Checks ran at `--first-ticks 3000`, one file at a time.

Check files run, all clean:

| Check file | Passed |
|---|---|
| `test_research_sheet.py` | 14 |
| `test_research_changes.py` | 7 |
| `test_research_together.py` | 6 |
| `test_research_split.py` | 8 |

**P9**
- `--lay-groups` takes several groups files. Each is laid in its own file, `research-daily-laid-from-<found day>-on-<day>.csv.gz`, with nothing added across files. The found day is read from the file name.
- `--lay-only` makes this day's readings and lays the files, with no taking and no slides.
- Each laid row gives both days' four counts side by side. It also gives one word: "the same side", "the other side", or "no ticks with this joint reading on this trade day". I added a fourth word, "equal counts on a side: no larger side", for ties. The larger side is compared on ticks, and the column says so.
- Red before the code: `TypeError: run() got an unexpected keyword argument 'lay_only'`.
- Command:
```
python3 -m tools.decider.research_sheet 20231002 --rows /home/user/out/rows/20231002 --after /home/user/out/after/20231002 --out <A's output folder> --lay-only --lay-groups <B>/research-daily-together-20231003.csv.gz <C>/research-daily-together-20231017.csv.gz
```
- Add `--first-ticks 3000` for a short run. It writes a receipt `research-daily-laid-RECEIPT-from-<days>-on-<day>.json` and replaces none of A's own files.
- Check: on the 3,000 ticks the own groups file gives back its own counts, and two groups files give two blocks.

**P10**
- **The own-choice file.** The file made from a trade day's own taking is now `after-ticks-research-own-choice-<day>-partNNN.parquet`. Its columns begin `after.research.own_choice.`, and its receipt entry says `to_be_placed: afterwards/` with the reason.
- **The file beside the rows.** That file is `calc-research_together-found-on-<B>-<A>-partNNN.parquet`, made from another trade day's taking laid on this one. Its receipt entry names B, says nothing of this day's results enters it, and lists columns of B's taking that this day does not have.
- **Numbering.** Joint readings are numbered in the order they first appear.
- **Red before the code:** 3 checks failed, on the missing own-choice file and the missing found-on file (the cut-off gate failed for lack of the same file).
- **The cut-off gate.** It compares the stored indices and the word list's start between a 3,000-tick run and a run cut at 2,000 ticks. I put back `np.roll(codes, -1)` in the file's code and the gate failed ("diff: 3 != 0" at index 1999). I also put back a sort over the whole part instead of first-appearance numbering and it failed ("21 != 10").
- **P8 guards.** One new check in `test_research_changes.py` and one in `test_research_together.py`, each recomputing the slide's counts from the slid results. Under the `research_changes.py:132` put-back (counting against `labels`) the changes check failed, and the whole file went 1 failed, 6 passed. Under the `research_together.py` put-back (`_take(codes, labels)`) the together check failed, 1 failed, 5 passed. The code is back in place in both.

**Changed existing checks**
- I replaced the earlier cut-off check on the file beside the rows with the stored-values gate above.
- In the P9 test I changed the last assertion. Before, it said no `together` file is written. Now it says only laid files, found-on files and the receipt are new, and no own taking, one-column or `after-ticks` file is written.

**Open**
- The rows are unchanged since my last report, but I did not re-measure time or memory after P9 and P10.
- The whole-day found-on file's size is unmeasured.

Tool calls: about 24. Bash 17, Edit 0, Write 0, Read 0, Grep 0, SubagentHandback 1 (the rest were waits on background runs).
