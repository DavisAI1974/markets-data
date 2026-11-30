# Builder run 462 (Sonnet): tickets 48 and 50, the columns added to the sheet (first briefed as the every-tick table of a stretch)

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Builder run 462 (Sonnet): tickets 48 and 50, the every-tick table of a stretch

**Course changes.** The first brief (P1 to P3) was dropped on the coordinator's message that the sheet is already the every-tick table. I had written `run_every_tick` in `root/research_steps.py`, with its check file, and had not pushed it. It is dropped: `research_steps.py` is restored to 6391084, so P3 (byte-identical step table) holds without a test. The final brief (A to C) was built instead.

**A to C: pushed as b867567 on ccr-0fa81926-0jqgdu (merge a299156 after a refused push).**
- New `/home/user/Markets/root/research_after.py` (about 230 lines), run as `python3 -m root.research_after <day> --rows <stored files> --out <folder>`.
  - It reads only through `tape.rows_for_calculations`, plus the sheet parts' column statistics for part starts.
  - It writes one `after-ticks-<day>-partNNN.parquet` per sheet part, plus `after-ticks-RECEIPT-<day>.json`.
  - Every column begins `after.`.
  - `after.position_on_tape` and `after.received_time_ns` carry the sheet row's own keys.
  - For `best_bid` and `best_ask` each: `next_change_direction` (up, down, `changed to or from no quote`, or `none inside the table`; `none inside the stretch` when a stretch is named), `next_change_received_time_ns`, `next_change_ticks_between`. "Between" counts ticks strictly between.
  - For the run in progress on each quote: `after.move_in_progress_on_<quote>.next_line`, `_received_time_ns` and `_ticks_between`, as lists, one entry per run in progress. `next_line` is `step` or `ended`, as stored.
  - `--out` inside `--rows` (or equal to it) is refused through `checks.need`, before anything is written.
  - Optional `--from-ns`, `--to-ns` (half open) and `--expect-rows` exist for the checks.
- Check: `/home/user/Markets/tests/root/test_research_after.py`. It was seen failing first (import error). The fix changed the program, not the check: `main()` read `r[k]` where the check's stand-in returns fewer keys. Result: 7 passed, run twice, before and after the merge. Its 7 checks:
  - file and column naming;
  - positions and received times equal the sheet's for the same 50 rows;
  - both quotes' next change equals a plain second pass;
  - the next line of each run in progress equals a plain second pass from the stored move-steps facts;
  - no value at or after the end;
  - `--out` inside `--rows` is refused;
  - whole-day word and option parse.
- I ran no other check file. Checks used the first 50 ticks of the 18:30 stretch of 2023-10-02. No run of the half hour or of a whole trade day.

**Differences from the brief.**
1. The table is the ticks the gate passes (819,783 for 2023-10-02), not every sheet row. I read that from `CALC-research_columns-COUNT-20231002.json`, field `ticks`. The sheet has 820,670 rows (`RECEIPT.json`, field `rows`). The 887 rows the gate leaves out are the 17:00 to 18:00 stretches and the Sunday start-up. The two tables join by position, not row number. One output file per sheet part (4 parts of 262144, 262144, 262144 and 34238 rows; I counted them with pyarrow) holds only that part's gate ticks. A part's rows are therefore fewer than the sheet's.
2. The whole table's quote series and tick keys are held in memory, because the next change can lie in a later part. That is about 820k ticks of int64 plus two python lists, estimated at 100 to 200 MB.
3. One part's output is about 14 columns by up to 262k rows, estimated at under 100 MB. I did not measure it.
4. The stored step table and the gate's whole-part read are also in memory. With only 3 columns asked for, the gate is light; when 408 columns were asked it peaked at 6.5 GB, but that path is no longer in this program.

**Commands (the main session's, not run by me).**
- Whole trade day: `cd /home/user/Markets && MARKETS_PLANES_GIT=/home/user/planes.git python3 -m root.research_after 20231002 --rows <the 360fdaa stored files> --out <a folder outside it> --expect-rows 819783`. It should write 819,783 rows in 4 files.
- Half hour: add `--from-ns 1696199400000000000 --to-ns 1696201200000000000 --expect-rows 2271`.
  - 2,271 comes from the 30 minute test's README ("the stretch held the 2,271 rows proved before the first tick") and its `program-header.json`.
  - That test used the same half-open rule, `from <= received < to`.
  - The expected-rows guard stops the run before writing if the count differs.

**Open.**
- `ticks_between` and the "strictly between" reading are my choice; the brief did not say.
- Peak memory of the full-day run is untested.
- I did not run `tests/root/test_tape.py`. The new file lives in `root/` beside `research_steps.py`, not in `root/calcs/`.

**Working copy** `/home/user/wt/b462` is removed, with `/home/user/tmp-pytest/b462`, `/home/user/tmp-pytest/462-cache` and `/home/user/scr462`. `git status` was empty.

**Tool calls.** I counted about 36 across the three versions; the number is approximate. By name: Bash about 26, Read 4, Write 0 (files were written through Bash), Edit 0, plus a few more Bash calls that ran in the background. SubagentHandback not counted. That is under the plan's 120.
