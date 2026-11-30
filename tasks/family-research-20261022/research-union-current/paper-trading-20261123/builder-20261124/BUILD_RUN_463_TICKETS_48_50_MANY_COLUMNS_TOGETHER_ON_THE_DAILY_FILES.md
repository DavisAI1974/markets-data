# Builder run 463 (Sonnet): tickets 48 and 50, many columns together laid on the daily files

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 8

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

## Hand-back 2 of 8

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

## Hand-back 3 of 8

# Builder run 463 (Sonnet): ticket 48, P11 exhaustion line shapes in four groups

P11a to P11c are pushed as commit `a82e336` on `ccr-62a68894-8lp7y6`, the tip, "already up to date" at merge. Files: `root/exhaustion_shapes.py` and `tests/root/test_exhaustion_shapes.py`. The 6 checks pass on trade day 2023-10-02. The working copy is removed. I did not read or describe any shape.

**Red first.** The checks first failed with `ImportError: cannot import name 'exhaustion_shapes' from 'root'`. I did not run a put-back test on these checks.

**What the checks cover (real stored 2023-10-02 tables, `--extremes 2`)**
- Every stored trade has exactly one row, in order.
- No `program_*`, bps, net or gross column is in the table.
- Direction word: `up` for a buy, `down` for a sell.
- A named trade's arc equals a plain second read of the line between the same two moments. Two trades are named (first and 100th) plus every open trade.
- No arc holds a read after its trade's end. The frame start equals `root.trade_renders.edges`.
- The four groups equal a plain sort with ties taken.
- A picture exists for each grouped trade and for no other, and the receipt's counts match.
- An `--out` inside `--rows` is refused with nothing written.

**Command**
```
python3 -m root.exhaustion_shapes <day> --rows /home/user/out/rows/<day> --out /home/user/out/exhaustion-shapes/<day> [--extremes 25]
```
Each day ran in about 10 seconds. The default of 25 is written into the receipt (`extremes_asked`) and into the table. Output is in `/home/user/out/exhaustion-shapes/<day>/`: the arcs table, a receipt, and the pictures. Every receipt entry carries `to_be_placed: afterwards/exhaustion-shapes/` and the reason (a trade's length is known only at its end).

**Counts per trade day** (each group holds exactly 25 trades; no ties at any edge; all asked pictures were drawn)

| Day | Trades | Up | Down | Pictures |
|---|---|---|---|---|
| 20231002 | 1794 | 888 | 906 | 100 |
| 20231003 | 1895 | 946 | 949 | 100 |
| 20231017 | 1672 | 835 | 837 | 100 |

Shortest and longest length in seconds:

| Day | up-short | up-long | down-short | down-long |
|---|---|---|---|---|
| 20231002 | 0.004 to 0.017 | 75.649 to 142.011 | 0.003 to 0.014 | 73.781 to 141.141 |
| 20231003 | 0.003 to 0.017 | 69.098 to 89.918 | 0.004 to 0.028 | 82.920 to 138.346 |
| 20231017 | 0.002 to 0.023 | 75.423 to 95.429 | 0.002 to 0.017 | 80.969 to 117.431 |

The receipt records trades that ended at no tick and so have no end price: 99, 116 and 129 on the three days. No trade was open at the last tick on any day.

**Decisions to confirm**
1. The arc runs from the frame's start to the trade's end. It is not cut at the trade's start.
2. The star on a picture marks the furthest read from zero over the whole arc. The table also holds the furthest read within the run itself (`arc_furthest_in_the_run_index`).
3. Place by length is a plain sort order. Ties are broken by trade number.
4. A picture carries no legend, as the brief says. The receipt explains the marks: a green dashed line at the trade's start, a red one at its end, a star at the furthest read, and a zero line. Axis labels carry only the unit and the sign. Say so if you want a key.
5. Picture x-axis is seconds from the trade's start, each read at its own nanosecond.
6. I installed `matplotlib` with pip, because it was missing on this machine.
7. The frame uses the larger of the last tape trade and the last exhaustion read as the "last tick", so I did not read the quote rows.

**Open:** none beyond Greg's look at the pictures.

Tool calls: about 14. Bash 8, Write 2, Read 2, Edit 0, SubagentHandback 1 (plus background-wait checks).

## Hand-back 4 of 8

# Builder run 463 (Sonnet): ticket 48, P12 (hump frame, twelve groups, curved pictures)

P12 is pushed as two commits on `ccr-62a68894-8lp7y6`. `394605f` holds the hump frame and the twelve groups; `9e8a3e8` holds the curve drawing. The working copy is removed. `test_exhaustion_shapes.py` has 11 checks, all passing. The three trade days are redrawn into `/home/user/out/exhaustion-shapes/<day>/`: 295, 300 and 300 pictures (2023-10-02 has 295 because wait-out-up holds only 45 trades, split 22 and 23).

**Red seen before code**
- Hump frame: `KeyError: 'hump_frame_first_ns'`, `KeyError: 'trades_with_no_hump_before'` and `KeyError: 'x_limits_seconds'` (3 failed).
- Twelve groups: `KeyError: 'kind_of_ending'` and `KeyError: 'group_by_ending'` (2 failed).
- Curve: `AttributeError: module 'root.exhaustion_shapes' has no attribute 'curve_pieces'`.
- With the curve's slopes multiplied by 6, the curve check failed.

**What was built**
- The frame is set by the humps. No seconds are written in the code, and trades with no hump before are counted in the receipt (0 on 2023-10-02).
- The old `arc_*` columns are unchanged: 24 of 24 equal the earlier table.
- `kind_of_ending` and `group_by_ending` are added; `group` is kept. The receipt carries the 30-second line and the groups made by halves.
- Each picture is one unbroken curved line through every read, with no dots. It breaks where nothing was read, with a grey bar on the zero line, plus the note line under it. `scipy` is not on the machine, so I wrote the monotone cubic by hand.
- A single read with no neighbour is drawn as a small mark. Those are the only dots.

**Looking (counts of 25)**
I looked at the counts, and at three pictures myself (2023-10-02 trades 13, 249 and 21). Every group on every day is in `research-exhaustion-looking-<day>.csv`. It has the counts of the start hump's side, the line at start and end, crossings, the furthest read's place, a "usual shape" with its count, the two usual pictures and the one unusual picture.

- **Long groups.** The line crosses zero inside the run in 22 to 25 of 25 in all lead-in and other-side long groups, and in 15 to 23 of 25 in wait-out long. At the trade's start the line is on the other side from the trade in 14 to 22 of 25 in most long groups. The exceptions are lead-in-up-long and other-side-up-long on 2023-10-17 (19 and 14), and lead-in-down-long on 2023-10-02 (14 of 25).
- **Short groups, lead-in and other-side.** Crossing zero inside the run is rare: 1 to 10 of 25. The start side is split about half and half; for example, lead-in-down-short on 2023-10-02 has 19 of 25 on the trade's own side.
- **Short groups, wait-out.** These cross in 11 to 20 of 25. They are not short in the same sense: lengths run from 22.8 to 49.8 seconds.
- **No trade in the last 20 seconds at the end.** It holds in 0 of 25 for every lead-in and other-side group. For wait-out it holds in 13 to 23 of 25.
- **Furthest read from zero.** It lies before the trade's start in 13 to 23 of 25 in every group, and in the run in 0 to 12. The line often stands at exactly ±1, so ties put the star at the first such read, often at the frame's left edge. The star is not informative on its own.
- **Pictures.**
  - 249: the line sits at −1 before the start, rises across zero inside the run to about +0.6, and falls back through −1 at the end.
  - 21: it runs from +1 at the start, down through zero at about 9 s to −1 at 20 s, then has a stretch with no reads, then returns to +1.
  - 13: the line is at +1 before the start and at −0.4 to −1.0 through the run.

**Usual and unusual pictures.** "Usual" is the most common combination of start side, crossing and furthest-read place. That combination covers only 5 to 18 of 25, so call it the commonest, not the shape. Example for 2023-10-02: lead-in-down-short usual trades 13 and 104, unusual 210. All 36 group-days are in the csv.

**Open:** the picture lists and counts rest on my own combination rule, and I have not looked at every picture.

Tool calls: about 20.

## Hand-back 5 of 8

# Builder run 463 (Sonnet): ticket 48, P13 combining findings (a to f)

Working copy removed. Pushed to `ccr-62a68894-8lp7y6`: `3083702` (P13a to P13e), `68e74fd` (early movement, tape speed, length counted three ways), and the P13f commit (merged into `c1853fd`). Files are `tools/decider/research_combine.py` and `research_rules32.py`, plus `research_sheet.py` (one added option, `positions=`) and `tests/agent_program/test_research_combine.py`. 14 checks pass in 40 s. The three trade days are run for 9 bases each, with `--lay-order` from the other two, into `/home/user/out/combine/<day>/`. One run takes about 9 s and 2.4 GB.

**Red seen first**
- P13: `ImportError: cannot import name 'research_combine'`. P13a to P13c came out the same on the first run.
- Third rule: the first third rule gave 157|125|78 where 156|126|78 was quoted. The shortest and longest hold n//3 each, and the middle takes the rest.
- Early movement, tape speed, tape trades: `AttributeError: no attribute 'early_name'` and `KeyError: 'length_tape_trades'`.
- The early movement matched the scratch figures only with K+1 reads, meaning the read standing at the start plus the K after it.
- Ticks: red on `KeyError`, then green. The scratch figures come out the same: 91|95|120 ticks, 91|94|121 tape trades, 82|103|121 seconds, and 121|120|110 ticks with 142|121|88 seconds.
- P13f: its checks were written after the code, so not red first. Instead I broke the list's best-bid mapping and the ten-tick check failed (`('CX02', 'q.bid < p.bid')`). The first version passed even under that break, so I rebuilt it on ticks where the quotes moved.

**What P13f is.** The list `the-32-list-readings.csv` has all 32 rules and 246 term lines. The 15 CX rules are listed from their JSON conditions. The 17 CL rules are listed from their specification text, and most of their terms say "no stored reading" with the reason. The platform's `rulebook.confirmation` is called for the 15 CX rules on each trade-start tick and the tick before it. This is a tick pair, not the platform's print pair, and the list says so. The CL rules need the engine's state and get no reading. `pieces-<day>.csv` and the two-block order output are written.

**Looking, by ticks first**
1. **Does line against the trade go with lasting?**
   - Counted in seconds it holds on all three days in both directions. In ticks and tape trades it is flat or reversed: in ticks, ups hold only on 2023-10-02, and downs hold on none of the three days.
   - In tape trades, ups hold only on 2023-10-17 (and are flat on 2023-10-02).
   - Example, 2023-10-02 ups, shortest|middle|longest: ticks, other 127|119|143 against own 151|162|150.
   - Inside the three tape-speed groups it holds in at most 1 of 3 (by ticks and tape trades), against 3 of 3 by seconds on 2023-10-02.
2. **Does early movement add to "line and dipole both against"?** It does, but the direction flips with the length.
   - Seconds: moving goes with longest on all three days, both directions (2023-10-02 ups: calm 32|44|46, moving 17|29|47).
   - Ticks and tape trades: calm goes with longest and moving with shortest (2023-10-02 ups by ticks: calm 21|28|73, moving 46|28|19).
3. **Does either go away once tape speed is a piece?** The seconds effects mostly survive within speed groups: 3 of 3 groups for the line on 2023-10-02 and 2023-10-03 ups, and 2 of 3 for the early movement. The tick and tape-trade effects do not survive, at 0 or 1 of 3. The early movement behaves like a tape-speed stand-in.
4. **Dipole on the exceptions** (seconds; "other-short" and "own-long" are the two kinds of exception).
   - 2023-10-02 ups: other-short, dipole other 82, own 26, none 3; own-long, dipole other 45, own 88, none 3.
   - 2023-10-03 ups: other-short 73/31/4; own-long 51/83/3.
   - 2023-10-17 ups: other-short 58/36/1; own-long 43/78/4.
   - Downs are alike. When the dipole is "own" the line-against finding goes flat (2023-10-02 other,own: 26|24).
5. **First five on all three days** (readings that are in the first five on every trade day).
   - By ticks, base exhaustion: ups, the two quote-run direction words (`calc-quote_runs.bid_run_direction` and `ask_run_direction`: which way each best quote's run is going). Downs, none.
   - By seconds: `calc-research_columns.dipole_60s` (the 60-second dipole line's side) is there on both directions, with CX14 on ups and CX13 on downs.
   - I read none of these as a cause.
6. **32 list that fill gaps on all three days.**
   - By ticks, base exhaustion: ups have `bid_run_direction` and `ask_run_direction` moving about 170 of 277 exceptions on 2023-10-02. Downs have the quote-run words plus CX03, which moves 176 of 292 there.
   - The two-line pair base's best pieces on all three days include CX03, CX04 and the quote-run words.
7. **Unexplained after the best second piece** (ticks, 2023-10-02/03/17): ups 55, 53, 20 of 277, 297, 264; downs 63, 0, 24 of 292, 333, 271. The 0 for downs on 2023-10-03 is the constant-reading artefact in the next caveat, so ignore it. By seconds: ups 93, 85, 105; downs 88, 114, 118. After the best third (pair base, ticks): ups 85, 86, 71; downs 94, 50, 65.

**Caveat.** Where the stated rule contradicts the counts (the tick and tape-trade downs), any constant reading moves "all" exceptions (moved = exceptions). Treat those as artefacts, not explanations.

**Open**
- The time-of-day columns (`rows.x05_x07_grid_hour_utc` and similar) often rank high. I read them as clock stand-ins.
- The platform's CL rules have no one-tick reading.
- Early reads K=10 and the three lengths are named in the receipt.

Tool calls: about 40.

## Hand-back 6 of 8

# Builder run 463 (Sonnet): ticket 48, P14 readings while a trade is open, with the combining carried on

P14 is pushed to `ccr-62a68894-8lp7y6` (tip `1f53f49`, a merge on my P14 commit). Code is in `tools/decider/research_combine.py` and the check file, which has 18 checks, all passing, 97 s. The three trade days are run into `/home/user/out/combine/<day>/`: each ran without `--lay-order` first, then with the other two. One run takes 93 s and 2.4 GB. My working copy is removed.

**Red first.** `AttributeError: module 'tools.decider.research_combine' has no attribute 'run_marks'` (4 checks). The scratch figures came out exactly once I used these conventions:
- Open at a mark means the end row is after start + M.
- Ended by twice the mark means the end row is at most start + 2M.
- The seconds groups use the same n//3 rule as P13.

At 200 ticks, ups, the figures reproduced: line against 100/83, line with 123/150, against and dipole with 19/9, fast 58/97, slow 104/51, line with on a fast tape 32/62, line against on a slow tape 41/17.

**Your three items**
1. **Time-naming columns.**
   - Every `rows.x01_` to `rows.x13_` column is set aside by name from the ordering and the taking in both P13 and P14, with the reason, in `research-combine-set-aside-<day>.csv`.
   - Only their change since the tick before stays as a piece.
2. **Constant-reading artefact.**
   - A stated lean that is not in the counts lists no exceptions, and the receipt says so in a plain line for each direction and measure.
   - A reading's "moved" count stays the count of exceptions whose side changes when it is added.
3. **Bases run.** All nine, at all five marks:
   - dipole's side
   - dipole with each of the two quote-run words
   - each of those with CX03 and with CX04

**Rules-say file.** `/home/user/out/rules-say/` held only `chain.log` when I ran, so I went on without the 32 rules' sayings.

**P14b and P14d.** Each row has the program's result (ended by 2M or open), the quote's own next change (with or against), and the quote's run-in-progress next line (step or ended). Pairs of measures are taken as pieces: seconds with tape trades so far, and each line's amount with its direction. The reason for two results is written into the receipt.

**Looking (counts)**
1. **Program against quote.**
   - For base dipole at 200 ticks, ups, 2023-10-02: program 241 → 334 of 466 right (depth 0 → 6). Quote's next change 249 → 324. The quote's run next line 283 → 324.
   - All three results land close on the base. In short, the dipole side puts about half to 60% of rows right against either result, and each piece taken adds some on its own day.
2. **How many right at each depth.** Base `dipole & bid run & CX03` at 200 ticks (ups, 2023-10-02), laid on the other days, right at depth 0, then depth 6 on the other day:
   - Found on 2023-10-17, laid on 2023-10-02: program 285 → 231 of 466. Quote 281 → 246. Run 281 → 233.
   - Found on 2023-10-03, laid on 2023-10-02: program 285 → 167. Quote 282 → 264.
   - Found on 2023-10-02, laid on 2023-10-03: program 288 → 261 of 502. Quote 306 → 268.
   - Found on 2023-10-02, laid on 2023-10-17: program 262 → 240 of 446. Quote 242 → 227.
   - The own-day count at depth 6 is higher, for example 309 against 262 for the program at 2023-10-17.
3. **Where it stops holding.** At depth 0 or 1 on every trade day laid: `stop_depth_here` is 0 for the program on all of them and for the quote on 5 of 6, and 1 for the quote in one case (found 2023-10-02, laid on 2023-10-17). No piece beyond the base keeps adding right rows on another trade day. The base itself, the dipole's side, is what carries over.
4. **What the unexplained rows have in common.** I found no common mark in the counts. The unexplained rows are listed one line each in `research-combine-take-unexplained-from-<f>-on-<day>.csv.gz`, with their joint reading, result and (mark, trade), so all readings are in `research-combine-marks-<day>.parquet`. I did not look at the rows beyond that.

**Open**
- Pieces beyond the base do not hold across days, so the aim "none left" is not reached.
- Time and memory per run: 93 s, 2.4 GB.
- The take files (`research-combine-take-<day>.csv/.json`, `-laid-from-`, `-unexplained-from-`, `research-combine-marks-*`, `pieces-<day>.csv`) all carry results and are for `afterwards/combine/`.
- The P13 outputs in the same folders predate the set-aside and constant-reading changes.

Tool calls: about 30.

## Hand-back 7 of 8

# Builder run 463 (Sonnet): ticket 48, P15 the pass on the reviewer's read

P15 is pushed to `ccr-62a68894-8lp7y6` (tip `826a812`, a merge on my P15 commit). The check files `test_research_combine.py` and `test_research_sheet.py` give 36 passed (22 and 14), 109 s. Outputs are remade for all three trade days into `/home/user/out/combine/<day>/`, with no failures. My working copy is removed.

**Red seen first**
- Point 1, ticks: `KeyError: 'ticks_counted'`.
- Point 2, marks: `KeyError: 'trades_left_out_of_a_mark'`.
- Point 3, sided readings: `KeyError: 'sided'`.
- Point 5, receipt: `assert 'up to rounding' in 'by place by length...'`.
- Point 4 has no red (see below). The three-named-pairs check was green before and after, because the pair logic was already right for those names.

**The five points**
1. **Ticks the rows gate passes.**
   - The length is now counted over those ticks, both ends in. This is the same set research_sheet counts. The receipt says so in a plain line (`ticks_counted`) and the comment on that line is corrected.
   - Trades changing third: 0 on 2023-10-02, 0 on 2023-10-03, 0 on 2023-10-17, in both directions. No trade's length differs between the two counts, because no trade spans an un-gated stretch.
   - The quoted figure (2023-10-02, ups, line and dipole both against, by ticks) stays 91 | 95 | 120, and the check still passes.
2. **Marks left out.** The receipt (`trades_left_out_of_a_mark`) now counts them per mark, per direction, per trade day, split into "mark row not a gated tick" and "mark row beyond the daily file". On 2023-10-02 all ten counts are 0 (5 marks, 2 directions). Check the other two receipts for theirs.
3. **Sided readings.**
   - The list is `sided-readings-<day>.csv`: every sign column and every pair, with the buyward side, the source as file:line (found by searching the code for the phrase, and failing if it moves), and the reason where there is no relative form.
   - The sign columns that get one are:
     - `exhaustion_20s` and `dipole_60s`, from `root/research_columns.py` (the dipole's line says "read the same way")
     - `flow_20s`, from `root/calcs/flow_peak.py`
     - `info_lean_change` and `info_entropy_lean`, from `root/research_excel.py`
     - the change of each of those sign columns
   - The 65 other sign columns on 2023-10-02 are listed "not said relative to the trade: its buyward side is not stated in its code", including `info_ratio`, `info_flow` and the quote-run distances.
   - Pairs get a relative form only when each side's name carries exactly one side word, the first a buying one. 62 of 116 pairs do on 2023-10-02, and 54 do not (laid or not laid). I counted more than the reviewer's 12, because I also exclude names with a second side word, such as `bid_run__best_bid_at_first_step`.
   - Checks: both lines and three named pairs (best-bid size, total size, orders) come out right for a buy and for a sell, and the exclusion rule is tested against the list.
   - Results that changed:
     - The P13 order and `pieces-<day>.csv` changed, because fewer readings have a relative form. The 60-second dipole's place in the order moved: 2023-10-02, seconds, ups 12 → 9 and downs 28 → 4; ticks 123 ups and 140 downs.
     - The P14 take on 2023-10-02 is unchanged on its headline figures: base dipole at 200 ticks, ups, 241 → 334 of 466 for the program, and the quote's 249 → 324. I did not re-check every one of the P14 lines.
4. **Word list gate.**
   - `together_columns` already held only words that a written row used. I strengthened the cut-off gate to check exactly that (every word used, and the cut file's list equal to the words the full file's first 2,000 rows used).
   - It was already green, so I made no code change and there was no red to show.
5. **Receipts.** `thirds` says the shortest and the longest hold n//3 each and the middle the rest, "up to rounding". `first_twenty_is` says the twenty is a bound on the laying, not a finding, and the whole order is kept in `research-combine-order-*.csv`. Both are in the P13 and P14 receipts.

**Open:** I did not diff every old P13 and P14 result against the new ones. Only the dipole's place and the P14 headline figures are compared above.

Tool calls: about 40.

## Hand-back 8 of 8

P16 pushed to `ccr-62a68894-8lp7y6` as commit `675059d`; `test_research_sheet.py` gives 15 passed, and my working copy is removed.
Red first: `KeyError: 'named_groups'` from the new `--lay-only` command check. The line now prints the named groups only when the run made its own taking.
