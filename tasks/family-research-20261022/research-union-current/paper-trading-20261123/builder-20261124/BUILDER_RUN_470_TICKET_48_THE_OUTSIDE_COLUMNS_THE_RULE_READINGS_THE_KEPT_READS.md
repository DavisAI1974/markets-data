# Builder run 470 (Sonnet): ticket 48, the outside columns, the rule readings, the kept reads

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 2

# Builder run 470 (Sonnet): ticket 48, the outside columns, the rule readings, the kept reads

Branch b470 (from 36d7675), pushed to ccr-e06e2ba0-esr681; tip 881032c (a merge). All points pushed. Platform untouched. Nothing was written into markets-data, and no whole trade day was run.

**Checks.** Each check file ran once, with RESEARCH_AFTER and RESEARCH_OUT pointing at symlink trees in /home/user/tmp-after and /home/user/tmp-out. Those trees are outside every repository, because the check files expect /home/user/out/after/<day> and /home/user/out/exhaustion-shapes/<day>. Each file ran on the tree it was committed with. I did not re-run them after the merges of other builders' work, which touch none of my files.

**P1** (commit 448682f; merged as 579d3c6)
- Checks: test_research_sheet.py 16 passed, 41 s. test_research_combine.py 22 passed, 148 s.
- The new test failed first with `no attribute SET_ASIDE`.
- Lines: research_sheet.py +15/-2, research_combine.py +1/-7, test file +20.
- `SET_ASIDE`, `SET_ASIDE_WHY` and `set_aside` are now defined once in research_sheet.py, and research_combine imports them.
- `candidates` skips the outside columns, `not_taken` lists them with `SET_ASIDE_WHY`, and the receipt carries `set_aside_readings` and `set_aside_why`.
- The sign reading of a number column is set aside and its "change since the tick before" column stays laid. `rows.x10_oldest_temperature_reading` is a word column, so it has no change column.
- Command lines for the main session, one run for each trade day. Output goes under /home/user/out/together2/<day>/, and each run lays the other two days' groups files.

  Run 2023-10-02 and 2023-10-03 first, with no `--lay-groups`. Then 2023-10-17 on its own, since the other two groups files must exist.
  ```
  python3 -m tools.decider.research_sheet 20231002 --rows /home/user/out/rows/20231002 --after /home/user/out/rows/20231002/afterwards/research-after --out /home/user/out/together2/20231002
  python3 -m tools.decider.research_sheet 20231003 --rows /home/user/out/rows/20231003 --after /home/user/out/rows/20231003/afterwards/research-after --out /home/user/out/together2/20231003
  python3 -m tools.decider.research_sheet 20231017 --rows /home/user/out/rows/20231017 --after /home/user/out/rows/20231017/afterwards/research-after --out /home/user/out/together2/20231017
  ```
  After the three, each day's findings laid on the other two. Add `--lay-only` to skip the day's own taking:
  ```
  python3 -m tools.decider.research_sheet 20231002 --rows <20231002 rows> --after <20231002 after> --out /home/user/out/together2/20231002 --lay-groups /home/user/out/together2/20231003/research-daily-together-20231003.csv.gz /home/user/out/together2/20231017/research-daily-together-20231017.csv.gz --lay-only
  ```
  Do the same for 20231003, laying 20231002 and 20231017, and for 20231017, laying 20231002 and 20231003. I did not run any of these.

**P2** (commit 9bbfe1a; merged as 894cedc)
- Check: test_research_combine.py 25 passed, 140 s. The 3 new tests fail without the change, confirmed by stashing.
- Lines: research_combine.py +30/-8, research_rules32.py +20/-8, test file +59.
- The 32 block reads `buy`, `sell` or `not`; `cannot` is now read as `not`.
- New reading "rule CXnn: a field the rule reads is missing at this tick pair". Its words are the first missing field's name (for example `p.dipole`) or `no field missing`. It sits in the other block.
- A rule that holds at no trade's start on a trade day is listed in `not_ordered` of the order JSON. It also gets rows in the order CSV, in a new column `listed_without_a_place_because`, with no place, and it takes no place in the order. Its relative-to-the-trade form is listed the same way.
- New function `r32.conditions_with_missing_at`. `conditions_at` now returns only `buy`, `sell` or `not`.
- The existing assertion that allowed `cannot` in the test file is changed to match the new readings.
- Stored pieces show that 13 CX rules hold at no trade's start on each of the three trade days: CX01, 02, 05 to 15. CX03 and CX04 do hold. Words counted from the stored pieces:

| Rule | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---|---|---|
| CX13 | 1,459 not, 335 cannot | 1,527 not, 368 cannot | 1,397 not, 275 cannot |
| CX14 | 1,435 not, 359 cannot | 1,528 not, 367 cannot | 1,304 not, 368 cannot |

  These match the main session's figures.

**P3** (commit cc27361)
- Check: test_research_read32.py 5 passed, 17 s.
- Files: tools/decider/research_read32.py (+198) and its test (+111).
- Command: `python3 -m tools.decider.research_read32 --rows-root /home/user/out/rows --out <folder> --p2-moves`.
- Output: `research-read32-across-days.csv` (315 rows) and `research-read32-p2-moves.csv` (4,212 rows).
- Each row carries the moved, exceptions, place and listed-without-a-place figures for each day. The six ordered pairs of trade days sit on their own columns (same way, other way, no lean or absent).
- It reproduces every scratch line exactly: moved, places, pairs laid, and same, other and no-lean sums. The check filters to the rows that move on all three days, as the scratch did.
- It also keeps the readings that move an exception on only some days, flagged `moves_on_all_three_days = no`.
- **What P2 moves, from the stored outputs.** 66 of the 315 rows are readings of a rule that holds at no trade's start on some day: CX13 and CX14, and CX15 (28 + 3 rows). 25 of them, CX13 and CX14, are among the rows that move on all three days. Under P2 they leave the order, and the other readings below them move up. The p2-moves file gives each such reading's stored place and moved count. 28 of its stored lines were placed in the first twenty. The exact post-P2 figures need the main session's re-run.

**P4** (commit 9615201; merged as 881032c)
- Check: 13 passed (tail 8 across the three trade days, coverage 3 on 2023-10-02), 10 s.
- Files: research_tail_reads.py (+151, (a) and (b)), research_rules_coverage.py (+122, (c)) and two test files.
- Commands: `python3 -m tools.decider.research_tail_reads --day-folder /home/user/out/rows/<day> --out <folder>` and `python3 -m tools.decider.research_rules_coverage --day-folder /home/user/out/rows/<day> --out <folder>`.
- Coverage runs on 2023-10-03 and 2023-10-17 once their rules-say tables exist. Their tables are not on this machine, so those runs were not tried.
- **(a)** All 24 recorded extreme-group figures (22 and 23, and so on) are reproduced, and so is the "15 to 21 of 22 to 25" wait-out range. It also gives every trade by thirds in ticks, tape trades and seconds, each direction.
- **(b)** All 12 recorded pairs (for example 204 / 80) are reproduced by seconds. It also gives ticks and tape trades, with the trades that begin where no hump stands on their own line.
- **(c)** Every recorded figure is reproduced on 2023-10-02:

| Figure | Value |
|---|---|
| Fires | 44,220 |
| Fires while a trade is open | 35,615 |
| Fires with none open | 8,605 |
| Fires at a trade's own start tick | 155 |
| Per-rule fires | all 32 |
| Same side / other side | all 14 listed rules |
| Trades with no fire | 27 |
| Trades with 1 to 3 fires | 231 |
| Trades with 4 or more | 1,536 |

**Where the kept program had to differ from a first reading of the record** (none of these changes a recorded figure)
- (a) The picture is the hump frame, from its start read to its last read. Measuring from the arc's start read gave 0, 1 and 3 where the record has 2, 4 and 6.
- (b) The thirds are formed among the trades that begin inside a hump. A trade ending where no hump stands counts as a later hump.
- (c) A trade is open by received time, start and end both counted, and a tick where one trade ends and the next starts belongs to the next. Counting by position gave CL03 2,830 / 4,252, CL06 2,864 / 4,064 and CL15 1,825 / 1,402, against 2,831 / 4,251, 2,865 / 4,063 and 1,826 / 1,401 in the record.
- No recorded figure is left differing.

**Open.** The P1 and P3 outputs need the main session's runs. The new order-CSV column in P2 changes that file's layout for any consumer other than the P3 program, which tolerates it. The marks path (`combine_take`) does not apply the never-holds listing, because the brief spoke of the order only.

**Tool calls.** I did not keep a running count, and the harness total is not in front of me, so I do not give a figure against the 120 limit. By name: Bash is the large majority, plus Read 3, Write 1 and a few Edit-style scripted edits made through Bash. None were heavy, but two Bash runs went to the background. The test_research_combine.py file runs 140 to 148 s, which is over the 60 s "light" line (I ran it as the check file the brief names).

I stay on this ticket for messages.

## Hand-back 2 of 2

# Builder run 470 (Sonnet): ticket 48, P5 and P6 (the pieces map, the tick-pair wording, the table reading at the start)

Commits on b470, pushed to ccr-e06e2ba0-esr681 (tip a5e074b): 4b77cfb (P5 and P6b), a5e074b (P6a, P6c and the lay-groups mend). Earlier points are in my first hand-back. I ran no whole trade day. The P5 runs are on stored tables, 15 s each.

**Checks**, run once on the final tree:
- test_research_combine, test_research_read32, test_research_rules_pieces, test_research_rules_coverage and test_research_tail_reads together: 53 passed, 221 s.
- test_research_sheet: 17 passed, 41 s.
- I did not write the red check first for P6a. I wrote the tests after the code, and they check names and values that did not exist before.

**P5** (research_rules_pieces.py, +285; test file, +98 lines)
- Command line for any trade day's folder: `python3 -m tools.decider.research_rules_pieces --day-folder /home/user/out/rows/<day> [--rules-say <folder holding calc-rules_say-<day>-part*.parquet>] --out <folder>`
- Output: research-pieces-of-the-32.csv, research-pieces-map-<day>.csv, research-pieces-trades-<day>.csv and a receipt.
- **Pieces**, named from the rule files (platform 467f2b3), 96 lines (each rule's opening in `armed` and `fires`, and its close in `closes`):
  - Entry: 26 rules, opening. These are CL01 to CL17 and CX01 to CX04, CX07 to CX10 and CX15.
  - Hold: 2, CX11 and CX12 (`when_confirmed: hold`).
  - Exit: 30 closes. 2 manager openings, CX05 and CX06 (`when_confirmed: exit`), are also exit pieces.
  - "not said in its file": the openings of CX13 and CX14 (`suspend additions`), and the closes of CX05 and CX06 (no close condition).
- Each trade's own parts are the tick before its start, its start tick, the open ticks in thirds, and its end tick. A tick where one trade ends and the next starts counts as the end of the one and the start of the other. The receipt says this, and says 1,329 of 1,794 trades end at the next one's start (made by the program).
- Counts for each trade day, side by side (2023-10-02 / 2023-10-03 / 2023-10-17):

| Count | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---|---|---|
| Trades | 1,794 | 1,895 | 1,672 |
| Entry piece on its side at or before the start | 52 | 75 | 48 |
| Hold piece on its side while open | 156 | 163 | 168 |
| Exit piece on its side in the last part or at the end tick | 1,128 | 1,193 | 1,041 |
| All three | 6 | 5 | 8 |
| Fires with no trade open | 8,605 | 8,083 | 9,424 |

- Within each third of the trades by ticks (shortest / middle / longest), these hold the same way on all three trade days:
  - A hold piece on its side while open is 10 / 23 / 123, 9 / 32 / 122 and 18 / 29 / 121. It is rare in the shortest and common in the longest.
  - An exit piece on its side in the last part or at the end tick is 229 / 349 / 550, 231 / 405 / 557 and 194 / 350 / 497. It grows with length.
- The three pieces that speak most on the trade's side, 2023-10-02:
  - Entry, first open part: CL03 1,112, CL06 1,022, CL15 809. Against it: CL03 1,743, CL14 1,514, CL06 1,481.
  - Entry, last open part: CL06 734, CL03 640, CL11 471. Against it: CL06 1,371, CL03 1,292, CL14 713.
  - Entry, start tick: none on its side. Against it: CX07 2, CX10 2, CX09 1.
  - Hold, start tick: CX11 35, CX12 30. Against it: 0.
  - Hold, first open part: CX11 31, CX12 18. Against it: 44 and 33.
  - Hold, last open part: CX12 39, CX11 31. Against it: 16 and 11.
  - Hold, end tick on its side: 0, 0. Against it: 34 and 32.
  - Exit (close), first open part: CL06 1,703, CL03 1,341, CL15 767. Against it: CL03 1,498, CL14 1,217, CL06 1,129.
  - Exit, last open part: CL06 961, CL03 803, CL14 524. Against it: CL03 1,150, CL06 931, CL14 801.
  - Exit, end tick: CL17 112, CL16 25, CL07 11. Against it: CL05 89, CL07 36, CL17 18.
- Leaning the same way on all three trade days:
  - CL03, CL06 and CL15 lead the entry pieces in the open parts, and CL03 and CL06 lead the exit pieces.
  - The hold pieces fire on the trade's side at the start tick (CX11 and CX12 are 35 and 30, 38 and 26, 31 and 35), then more against it than for it in the first open part (44 and 33, 38 and 35, 49 and 32), then more for it in the last part.
  - No entry piece speaks on its side at the start tick on any day.
  - CL17, CL16 and CL07 lead the exit pieces at the end tick on its side on every day. CL05 leads against it on all three days.
  - The top of the CL05 and CL17 lists at the start and end ticks is partly the junction effect: one tick is the end of one trade and the start of the next.
- Say what I see: the rules speak mostly about the middle of a trade. The CX hold pieces fire at the trade's own start on its side, and an exit piece on its side comes in 1,041 to 1,193 trades. All three kinds on its side together fall in only 5 to 8 trades on each day, so most trades hold only one or two of the three. Nothing is coded from this.

**P6a**
- `RULE_READING` and `MISSING_READING` now say "worked over this tick and the tick before it (… not the platform's pair of prints)". `NEVER_HOLDS` now says "says neither buy nor sell over the tick and the tick before it at any trade's start … no place in the order".
- New readings in the 32 block, taken from the rules-say table at each trade's start tick: "rule <id> <armed|fires|closes> in the platform's own table at the start tick". There are 160 of them: each rule's `armed` and `fires` plus a relative-to-the-trade form of each, and `closes`. They sit beside the tick-pair reading.
- With no table beside the daily files, the receipt says so (`NO_TABLE`) and none are laid. A folder can be given with the new `rules_say=` option of `run`.
- The check finds the CX start-tick fires at 35, 30, 41 and 42 for CX11 to CX14 on 2023-10-02. I checked it only on 2023-10-02; the tables of the other two days were not used in a combine run, and the table-reading code is the same for all days.
- The full re-run of the combine on all three days is the main session's.

**P6b**: both the coverage and the pieces programs write a receipt. It gives how "open" is decided, the number of trades that end at the next one's start (1,329 of 1,794 on 2023-10-02), and the fires with no trade open.

**P6c**: `research-read32-bases-not-read.csv` names a base with the trade days it is missing on. The check removes one real order file and gets `early10 -> 20231003`. All nine bases are stored on all three days, so the real output is empty.

**lay-groups question**:
- Yes, `lay_groups` could count a groups file made before P1 that names an outside column as a standing value, and `takings_from_file` could pass such a name on to the daily columns.
- Both are mended. `lay_groups` gives the line zero counts and a note. `takings_from_file` raises: "made before they were set aside; make it again".
- A real groups line with one joint column renamed to `rows.x10_gw_temp_f` is the check.
- The loops at :292 and :498 are the disposition list and `one_column`. They still lay and count an outside column as a standing value in the one-column table. Only the taking and the ordering set it aside, as the brief said for P1. Say if the one-column table should skip them as well.

**Open**
- The re-runs of P1 and P2 on all three trade days. The order CSV and JSON now carry the `not_ordered` listing, so they and the groups files made before need remaking.
- The P3 program reads the stored old names. After the re-run, its p2-moves read finds the rules by the new wording (it takes both wordings).

**Tool calls**: I did not keep a running count and have no exact figure to give against the 120 limit.

I stay on this ticket for messages.
