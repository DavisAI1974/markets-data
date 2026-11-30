# Builder run 470 (Sonnet): ticket 48, the outside columns, the rule readings, the kept reads

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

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
