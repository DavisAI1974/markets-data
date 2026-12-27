"""Fiftieth session, 2026-12-27 UTC: the plans and briefs of builder run 1099 (the real-time ROOT, slices 3 and 4 of the mended
plan) and of performance auditor run 1100 (its audit), written and committed before either starts. Run once from research-union-current."""
import json
from pathlib import Path
plans = Path("paper-trading-20261123/run-plans")
RU = "/home/user/markets-data/tasks/family-research-20261022/research-union-current"
common = {"session": "session_017eY1WPr2UHKgRToGLGXR9K", "written_before_the_run_started": True, "max_sub_agents": 0, "max_concurrent_workers": 1, "max_retries": 0,
          "max_graph_writes": 0, "max_graph_writes_is": "writes into the real graph of markets-data",
          "max_tokens_is": "the transcript's sum (every model reply's usage record, cache reads included), by the rule of the forty-first session's audit"}
plan = dict(run=1099, agent="builder", model="sonnet (the builder's agent file)",
 task="The real-time ROOT (entry N-28), slices 3 and 4 of the mended plan's section E, on builder run 1097's commit (Markets 241ac87): the calls in their two parts, the old stretch's four figures, the standings and the mean of the four in exact fractions, the count of flips in its five forms, the book walked from its seat and held to each row's own totals, its two readings at the settled quote, the ten members, the rows of stack-calls and of stack-lines (the starts with their members; the flips of line60) as the list's table says; its checks on the real tape of trade days 2023-10-03 and 2023-10-17",
 max_model_calls=350, max_tool_calls=350, max_tokens=60000000, max_wall_clock_s=18000,
 max_retries_is="the same command run again after it failed; a script or check of the run's own that it changed and ran again is not counted as a retry and is said in the hand-back",
 on_reaching_a_limit="each figure is reported against and the run goes on to its end (Greg, 2026-11-30: a limit is gone through, not stopped at); a check that fails twice for the same cause is handed back with the cause",
 note="it writes only files under /home/user/Markets/root_real_time/ and /home/user/Markets/tests/root_real_time/ (new ones, and those of run 1097 where this brief says) and commits them by name, no push; root/, crypto_ng/, tests/root/, tools/ and the platform are not changed; nothing of trade days 2023-10-02 (the test day, unseen by the build), 2023-10-18 or 2023-10-16; no trader, no paper run; its scratch under /home/user/out/r1099/scratch (deleted at its end), its check outputs under /home/user/out/r1099/outputs (left for the main session); it starts after auditor run 1098 has handed back",
 tickets=["48", "50"], **common)
p = plans / "run-1099.json"; assert not p.exists(); p.write_text(json.dumps(plan, indent=1) + "\n")
audit = dict(run=1100, agent="frankie-performance-auditor", model="sonnet (the auditor's agent file)",
 task="the fiftieth session's audit of builder run 1099 (the real-time ROOT, slices 3 and 4), in its own block against its own plan; then the main session since auditor run 1098's report",
 max_model_calls=80, max_tool_calls=80, max_tokens=9000000, max_wall_clock_s=3600,
 on_reaching_a_limit="each figure is reported against and the audit goes on to its end",
 note="inspection commands only; never prints a transcript; nothing averaged or totalled across runs; its own scripts only count and search transcripts or read git (under 100 MB): no lock; it runs no check and no program of ours; its scratch files under /home/user/out/a1100 only, the folder deleted at its end",
 tickets=["03b"], **common)
p = plans / "run-1100.json"; assert not p.exists(); p.write_text(json.dumps(audit, indent=1) + "\n")

brief = f"""# Brief of builder run 1099 (Sonnet): THE REAL-TIME ROOT, SLICES 3 AND 4: the calls, the old stretch, the standings, the count, the book, the ten members

You are the builder. You build to a settled plan and run its checks. Read first, whole: this brief; the common head
`{RU}/paper-trading-20261123/run-plans/briefs-s50-20261227/head.md` (its rules hold for you, every one); your limits
`{RU}/paper-trading-20261123/run-plans/run-1099.json`; THE PLAN, whole:
`{RU}/the-real-time-calculations-s50/PLAN_THE_REAL_TIME_ROOT_AND_ITS_BLIND_TEST_20261227.md`; THE LIST, whole:
`{RU}/the-real-time-calculations-s50/THE_NEW_LIST_FROM_SCRATCH_WHAT_THE_REAL_TIME_ROOT_MAKES_20261227.md` (ITS TABLE "Exactly
what is made, layer by layer" is what you make and hold; its items 6 to 11 are this run); then what builder run 1097 built
and said: `{RU}/paper-trading-20261123/builder-20261124/BUILDER_RUN_1097_THE_REAL_TIME_ROOT_SLICES_1_AND_2_THE_DOOR_THE_TWO_LINES_HUMPS_LOWS_AND_STARTS.md`
and the package itself, `/home/user/Markets/root_real_time/` and `/home/user/Markets/tests/root_real_time/` (Markets `241ac87`).
You build SLICES 3 AND 4 of the plan's section E and nothing else: no way out (no close), no feed program, no compare program
(those are the next run). Where this brief, the plan and the list differ, stop and say so.

Greg, 2026-12-27: "Correct a real time version of root that only does necessary calcs and not the full list that he did before.
This would be a new list that starts from scratch. And let's test root on 1 of the 4 days that we already have calc so we can
test against it. Just make the old calcs blind to him."

## What you may not do

No push, no fetch, no pull. NOTHING OF TRADE DAY 2023-10-02: it is the test day and must stay unseen by the build; its daily
files are not unpacked, and you do not read, list or archive its branch in `/home/user/planes.git`. Nothing of trade days
2023-10-18 or 2023-10-16. No AWS, RunPod, Render, Supabase or GitHub tool. `root/`, `crypto_ng/`, `tests/root/`, `tools/` and the
platform checkout ARE NOT CHANGED (if one must change for your work, stop and hand back). No trader is run, no paper run, no
program of `tools/decider/`. No made-up number, not in a check either: every check is on the real stored rows. Your checks
print counts of rows, calls, lines and differences, seconds and memory; they print no price result, no sum and no count of
trades above or below anything.

## Your files

Under `/home/user/Markets/root_real_time/` and `/home/user/Markets/tests/root_real_time/`: new modules and a new check file
`test_slices_3_4.py`; and the files of run 1097 where they must grow (`door.py`, `names.py`, `lines.py`, `__init__.py`,
`test_text.py`'s written list of names). `test_slices_1_2.py` stays green and is changed only where a changed door needs it
(say each changed line in your hand-back; no assertion is taken out or made weaker). You add and commit only these, by name.

## Two things of run 1097 to change first

1. THE TRADE DAY'S CLOSE IS HANDED TO THE DOOR BY ITS CALLER (`RealTimeRoot(trade_day, closes_ns)`); the door's own calendar
   arithmetic and the names `EASTERN` and `HALT_EASTERN` go out of the package (nothing of `root/calendar.py` is written
   again). The check takes the close as `root/crypto_ng_tick.py` does.
2. A name in `names.py` that no file of the package uses goes out (`STEPS_PER_DOLLAR`, if it is not used).

## What to read before you write (Markets `697d49e` for `root/`; you change none of it)

Every statement you port you read in the program itself, with its line number from a numbered read. You may read any file of
`root/` these statements lead to; say which in your hand-back.
- `root/swing_turns.py` 295 to 315 (THE HUMP'S LOW: `since`, `w`, the low over the prints of the stretch, `low_at` the LAST
  print at that low) and its column list (which columns of a hump are known at its beginning).
- `root/swing_fitting.py`: 60 to 110 and 200 to 330 (the words, the column lists: `CALL_OWN`, the old stretch at 226 to 233,
  the known words; 260: `no_way_out_read` is known at the ORIGIN); 349 to 415 (`standings`, 403 to 415); 433 to 463
  (`_look_ahead_at`); 640 to 701 (`counted`, the forms; the mean of the four at 684; fractions at 412, 684, 694); 784 to 917
  (`the_calls`: a call for each hump, its tick, `seen_at_its_tick` 834 and 843, the reasons no way out is read at 831, 832
  to 833, 856 to 857, 868 to 873 and 883, `origin_last_call_line` 914, the numbering 885 to 886); 940 to 995 (`the_starts`:
  the members of a start from the line's last call at or before its origin, 951).
- `root/fitting_counts.py` 140 to 160 (the words of a sign), 250 to 290 (`count_at_the_origin_...`), and how `apart` of a
  start and of a call is made (`starts_table`, `calls_table`).
- `root/fitting_walk.py` 60 to 150 (the kinds' words; `apart_free` of a call, 131 to 135) and 580 to 605 (how a member is laid
  by its words or its sign; `NOT_HERE`).
- `root/look_ahead.py` 60 to 250 (`LEVELS`, `WALK_COLUMNS`, `the_book` 122 to 212 and its two seats at 152, `_stands` 213 to
  220, `_seat` 223 to 248) and 320 to 345 (`the_readings`: the state at a level; the check that level 1 is the stored best sizes).
- `root/swing_trades.py` 470 to 490 (`dipole_with_at_the_origin`, 481) and `root/stack_layers.py` 92 to 190 (what the placed
  `stack-lines` and `stack-calls` hold).
- AS POINTERS ONLY (the program stands where they differ): `{RU}/paper-trading-20261123/scout-20261124/` `SCOUT_RUN_1078_*`
  and `SCOUT_RUN_1079_*` (`swing_fitting.py`), `SCOUT_RUN_1077_*` (`fitting_counts.py`), `SCOUT_RUN_1083_*` (`look_ahead.py`),
  `SCOUT_RUN_1082_*` (`swing_turns.py`).

## Slice 3: the calls, the old stretch, the standings, the count

- A CALL FOR EACH HUMP, of both lines, IN TWO PARTS (the list's item 6).
  (a) AT THE CALL'S TICK (the trade's own row; for a read of trades leaving, the tick the read is seen at): its line, its way,
  whether it is a flip, the hump's low (its level), `seen_at_its_tick`, the four figures of the old stretch, the five
  standings (the four and their mean), the count in the forms of its line. The row of `stack-calls` is given back AT THIS TICK.
  (b) AT THE CALL'S ORIGIN (the last row of the call's exchange event): whether a later print of its own event broke its
  level, so `no_way_out_read`, `apart` and `apart_free`; then its members; and, for a call whose kind is "the flips of line60"
  and no other, its row of `stack-lines` (table 1), given back AT THE ORIGIN'S TICK.
- THE OLD STRETCH'S FOUR FIGURES from running sums over the prints, never by walking back over them.
- THE STANDINGS AND THE COUNT IN EXACT FRACTIONS (`fractions.Fraction`), as the stored program; a float only where a row is
  handed. A standing reads the earlier flips of the same line only.
- THE FORMS: line60 `the_mean_of_the_four_at_0_9` and `fall_into_the_low_at_0_8` (handed on line60's rows of `stack-calls`);
  line20 `the_mean_of_the_four_weighted`, `print_steps_weighted`, `print_steps_at_0_3` (kept inside; no count column is
  handed on a line20 row). No other form is made.
- THE CALL'S KEY: the line's index (line20 is 0, line60 is 1) times a large fixed number plus the hump's number on the line;
  the package stops if a hump's number reaches the fixed number. `call_line` of `stack-calls` and `key` of a call's row of
  `stack-lines` are that one number.
- THE ORDER INSIDE ONE TICK of what `tick(row)` gives back: `stack-calls` by line then hump; `stack-lines` by table then key.
  A call whose tick is an origin's own tick is worked BEFORE the lines of that origin (it is the last call for them).

## Slice 4: the book, its two readings, the ten members

- THE BOOK, as `root/look_ahead.py` `the_book`: the size at each price level kept from what each row says it did to a price
  line; EVERY stored row of the trade day's files goes to it in tape order: `outside(row)` for a row the rows gate does not
  pass, `tick(row)` for one it passes. TWO SEATS (`look_ahead.py` 152): `seat(picture)` where the stored rows begin from a book
  picture (both build days, by the reviewer's reading: you confirm it from each day's first stored row), and `seat(None)`
  where they begin at the cleared book (written, and named in your hand-back as never exercised if no build day takes it).
  The picture is read from `book-pictures-<N>-part*.parquet` BY THE CHECK and handed in; the package opens nothing.
  AT EVERY ROW the walked book is held to the row's own `bid_total_size`, `ask_total_size`, `bid_levels`, `ask_levels` and to
  `best_bid_size` and `best_ask_size` at the best level, and the package stops with its error at the first row that differs.
- ITS TWO READINGS at the last row of an exchange event: which side is larger at the best quote, and over the best 3 levels.
- THE TEN MEMBERS, as WORDS, by the table that holds each (the list's item 11); on a row of the table that does not hold a
  member, the stored program's word for that. The count member is "empty" on a call for which no way out is read. CONFIRM the
  table of each member from the placed `stack-lines` of a build day; if it differs from the list's item 11, STOP AND SAY SO.
- A START'S ROW of `stack-lines` now carries the ten `m__` columns and the five `at_the_origin__` columns (`b3`, `b2`, `x2`,
  `x3p`, `x1`), empty.
- COUNTED for the run's record: a clear of the book inside the trade day; a tick with one side of the book empty; which seat
  was taken.

## Checks, on each of the two trade days, over every stored row (in `tests/root_real_time/test_slices_3_4.py`)

In every file name `<N>` is the trade day without dashes. The tables under `afterwards/` and the placed layers are opened BY
THE TEST only.
9. THE CALLS against `afterwards/swing-fitting/research-fitting-calls-<N>.parquet`, matched by line and hump: every call that
   has a tick, none missing, none extra: its way, flip, tick, `seen_at_its_tick`, level, `no_way_out_read`, origin, the four
   figures, the five standings, and the forms made for its line (exactly; a fraction against the stored float by the float
   the stored program itself would write).
10. `stack-calls-<N>.parquet`: the rows and columns of the list's table: none missing, none extra, the same order, EACH GIVEN
    BACK AT ITS OWN TICK; the keys matched by line, tick and way and then by order inside the tick, and the stored order of
    any two calls kept by the real-time keys.
11. THE BOOK at every stored row (it stops itself), and its two readings against `root.look_ahead.the_readings` called by the
    test on the whole trade day.
12. `stack-lines-<N>.parquet`, table 0: every row, every column of the list's table, the ten members and the five empty
    columns among them, each at its origin's tick. Table 1: the rows whose kind is "the flips of line60", every column of the
    list's table, none missing, none extra among that kind, each at its origin's tick. What the placed layer holds that is not
    made is COUNTED AND LISTED by name (rows by kind, columns), not compared.
13. The members' own values against `research-fitting-starts-<N>.parquet` and `research-fitting-calls-<N>.parquet` where
    those tables hold them.
14. PREFIX, as check 8 of run 1097, at six rows chosen from the stored tables (one just before a call's tick, one between a
    call's tick and its origin if the day has such a call, one just after an origin): everything given back up to the row.
15. `test_text.py` and `test_slices_1_2.py` green on your tip.
WHERE THE COUNTS (c) OR (d) OF RUN 1097 ARE NOT ZERO the checks list every difference with its tick, as in run 1097.

## The machine, and how you run

The daily files: `/home/user/out/rows/2023-10-03` and `/home/user/out/rows/2023-10-17` (also `20231003`, `20231017`);
`ROOT_ROWS=/home/user/out/rows MARKETS_DATA=/home/user/markets-data`. MEASURED IN RUN 1097 (no lock for these two as they
stand; a changed or new check's first run takes the heavy lock): `tests/root_real_time/test_text.py` 1.0 s, 60 MB;
`tests/root_real_time/test_slices_1_2.py` for one trade day 26 to 35 s, 855 to 902 MB (878,671 and 845,246 rows walked in 19
and 14 s). Your scratch: `/home/user/out/r1099/scratch` (deleted at your end); your check outputs:
`/home/user/out/r1099/outputs` (left; each writes its own `EXIT=` line with an end time). EVERY new script's and new check's
first run takes the heavy lock (`flock /home/user/tmp-pytest/heavy.lock ...`) and runs under `/home/user/out/bin/peak`. A
whole-day check is started in the background and the reply ended; no `sleep`, no polling. Say the seconds, the memory at most
and the most calls and starts carried at once for each trade day in your hand-back.

## Commit and hand-back

Commit only after every check ended green in an EARLIER call, on both trade days: `git add` your files by name, `git commit`
(never `commit-tree`), subject beginning `PROPOSED, NOT YET READ BY THE REVIEWER: ` and ending ` [skip ci]`, no model name in
subject or body, the co-author line your own attribution reminder gives. No push.

Your hand-back's first line is exactly `# Builder run 1099`, written ONCE, only as the argument of the hand-back call. In this
order: what is built, file by file; each check with its trade day, its counts and its differences, seconds and memory, and the
path of its output; the table of each of the ten members as you found it; what the placed layers and the fitting's tables
hold that you did not make, by name with counts; what was never exercised on the build days; anything in the plan, the list or
this brief you found wrong or could not do as written (with the program's file and numbered line); every departure from the
head; THE DIFF: `git show --stat` of your commit and then the whole text of the package's NEW modules and the changed lines
of the others (not the tests'); your tool count, counted from your calls.
"""
b = plans / "briefs-s50-20261227/run-1099.md"; assert not b.exists(); b.write_text(brief)

a98 = (plans / "briefs-s50-20261227/run-1098.md").read_text()
a100 = (a98.replace("run 1098", "run 1100").replace("a1098", "a1100").replace("run-1097", "run-1099").replace("r1097", "r1099")
          .replace("BUILDER_RUN_1097", "BUILDER_RUN_1099").replace("Run 1097", "Run 1099").replace("builder run 1097", "builder run 1099")
          .replace("auditor run 1096", "auditor run 1098"))
start = a100.index("## The main session since auditor run 1098")
end = a100.index("END WITH the lines of WHAT CHANGES HOW WE WORK")
main = """## The main session since auditor run 1098, one block headed `## The main session since auditor run 1098`

From git and the kept files (the main session's own transcript is searched by script, never printed). SAY, each with what
shows it:
(1) whether builder run 1099 started only after auditor run 1098 had handed back and was kept, and whether its plan and brief
    were in git before its first message (they were written at markets-data commit named in the launch message, while
    auditor run 1098 was still running: say the times);
(2) whether the main session wrote into `/home/user/Markets` while builder run 1099 ran, and whether it pushed the builder's
    commit when the run ended (`git -C /home/user/Markets branch -r --contains <commit>`: a read of what was last pushed, no fetch);
(3) whether the main session ran a check, a test or a paper run, fetched or pulled, or called an outside service; which
    programs of ours it ran;
(4) what it read of the programs itself since auditor run 1098's report, and whether the ledger says so;
(5) whether what auditor run 1098 found was taken (its lines of WHAT CHANGES HOW WE WORK against the ledger and the head);
(6) whether anything is uncommitted in markets-data, and what of this session is only on the machine.

"""
a100 = a100[:start] + main + a100[end:]
a100 = a100.replace("its commit in `/home/user/Markets` (the launch message gives its id). SAY:",
                    "its commit in `/home/user/Markets` (the launch message gives its id; it stands on builder run 1097's `241ac87`). SAY:")
a100 = a100.replace("`git -C\n    /home/user/Markets diff --stat 697d49e HEAD`", "`git -C\n    /home/user/Markets diff --stat 697d49e HEAD -- root crypto_ng tests/root tools`")
a100 += ("\nADDED FOR THIS RUN: under (c) say also which files of builder run 1097 it changed and, for `tests/root_real_time/test_slices_1_2.py` and `test_text.py`, print every REMOVED line "
         "of its diff against `241ac87` and say whether an assertion was taken out or made weaker; under (f) say whether the names `EASTERN` and `HALT_EASTERN` are gone from the package "
         "and whether the package makes any arithmetic of bought and sold or of a calendar of its own.\n")
b = plans / "briefs-s50-20261227/run-1100.md"; assert not b.exists(); b.write_text(a100)
print("written", len(brief), len(a100), a100.count("1097"), a100.count("1096"))
