"""Fiftieth session, 2026-12-27 UTC: the plans and briefs of builder run 1101 (the real-time ROOT, slices 5 and 6 of the mended
plan, and the cut tape) and of performance auditor run 1102 (its audit), written and committed before either starts. Every line
number in the brief is where a function begins, from the main session's numbered searches of this session (the ledger names
them). Run once from research-union-current."""
import json
from pathlib import Path
plans = Path("paper-trading-20261123/run-plans")
RU = "/home/user/markets-data/tasks/family-research-20261022/research-union-current"
common = {"session": "session_017eY1WPr2UHKgRToGLGXR9K", "written_before_the_run_started": True, "max_sub_agents": 0, "max_concurrent_workers": 1, "max_retries": 0,
          "max_graph_writes": 0, "max_graph_writes_is": "writes into the real graph of markets-data",
          "max_tokens_is": "the transcript's sum (every model reply's usage record, cache reads included), by the rule of the forty-first session's audit"}
plan = dict(run=1101, agent="builder", model="sonnet (the builder's agent file)",
 task="The real-time ROOT (entry N-28), slices 5 and 6 of the mended plan's section E and its cut tape, on builder run 1099's commits (Markets 9493e46): the five ways out of a line that is not apart and the rows of stack-closes; the run program tools/decider/real_time_feed.py in its three modes with its own go and the folder that is the wall; the compare program tools/decider/real_time_compare.py; on each of trade days 2023-10-03 and 2023-10-17 one facts-only run over the whole trade day and its compare, and the cut-tape runs; no trader is built and no trade is made",
 max_model_calls=400, max_tool_calls=400, max_tokens=80000000, max_wall_clock_s=21600,
 max_retries_is="the same command run again after it failed; a script or check of the run's own that it changed and ran again is not counted as a retry and is said in the hand-back",
 on_reaching_a_limit="each figure is reported against and the run goes on to its end (Greg, 2026-11-30: a limit is gone through, not stopped at); a check that fails twice for the same cause is handed back with the cause",
 note="it writes only: files under /home/user/Markets/root_real_time/ and /home/user/Markets/tests/root_real_time/; the two NEW programs /home/user/Markets/tools/decider/real_time_feed.py and real_time_compare.py; NEW check files /home/user/Markets/tests/agent_program/test_real_time_*.py; and commits them by name, no push; root/, crypto_ng/, tests/root/, every other file of tools/ (stack_trader.py and feed_rows.py byte for byte) and the platform are not changed; nothing of trade days 2023-10-02 (the test day, unseen by the build), 2023-10-18 or 2023-10-16; NO TRADER IS BUILT, NO GO FILE IS WRITTEN, NO PAPER RUN; its scratch under /home/user/out/r1101/scratch (deleted at its end), its outputs under /home/user/out/r1101/outputs (left for the main session); it starts after auditor run 1100 has handed back",
 tickets=["48", "50"], **common)
p = plans / "run-1101.json"; assert not p.exists(); p.write_text(json.dumps(plan, indent=1) + "\n")
audit = dict(run=1102, agent="frankie-performance-auditor", model="sonnet (the auditor's agent file)",
 task="the fiftieth session's audit of builder run 1101 (the real-time ROOT, slices 5 and 6 and the cut tape), in its own block against its own plan; then the main session since auditor run 1100's report",
 max_model_calls=90, max_tool_calls=90, max_tokens=10000000, max_wall_clock_s=3600,
 on_reaching_a_limit="each figure is reported against and the audit goes on to its end",
 note="inspection commands only; never prints a transcript; nothing averaged or totalled across runs; its own scripts only count and search transcripts or read git (under 100 MB): no lock; it runs no check and no program of ours; its scratch files under /home/user/out/a1102 only, the folder deleted at its end",
 tickets=["03b"], **common)
p = plans / "run-1102.json"; assert not p.exists(); p.write_text(json.dumps(audit, indent=1) + "\n")

brief = f"""# Brief of builder run 1101 (Sonnet): THE REAL-TIME ROOT, SLICES 5 AND 6: the five ways out, the run program, the compare, the cut tape

You are the builder. You build to a settled plan and run its checks. Read first, whole: this brief; the common head
`{RU}/paper-trading-20261123/run-plans/briefs-s50-20261227/head.md` (its rules hold for you, every one, its LAST lines among
them); your limits `{RU}/paper-trading-20261123/run-plans/run-1101.json`; THE PLAN, whole (its sections C2, C3, D, E and F are
this run): `{RU}/the-real-time-calculations-s50/PLAN_THE_REAL_TIME_ROOT_AND_ITS_BLIND_TEST_20261227.md`; THE LIST, whole (its
item 12, its table "Exactly what is made, layer by layer" and its foot's correction):
`{RU}/the-real-time-calculations-s50/THE_NEW_LIST_FROM_SCRATCH_WHAT_THE_REAL_TIME_ROOT_MAKES_20261227.md`; then what the two
builder runs before you built and said, each whole (look for `truncated`; read what was cut by its parts):
`{RU}/paper-trading-20261123/builder-20261124/BUILDER_RUN_1099_THE_REAL_TIME_ROOT_SLICES_3_AND_4_THE_CALLS_STANDINGS_COUNTS_THE_BOOK_AND_THE_TEN_MEMBERS.md`
and the package and its checks as they stand, `/home/user/Markets/root_real_time/` and `/home/user/Markets/tests/root_real_time/`
(Markets `9493e46`). You build SLICES 5 AND 6 of the plan's section E and its cut tape, and nothing else. Where this brief,
the plan and the list differ, stop and say so.

Greg, 2026-12-27: "Correct a real time version of root that only does necessary calcs and not the full list that he did before.
This would be a new list that starts from scratch. And let's test root on 1 of the 4 days that we already have calc so we can
test against it. Just make the old calcs blind to him."

## What you may not do

No push, no fetch, no pull. NOTHING OF TRADE DAY 2023-10-02: it is the test day and stays unseen by the build; you do not read,
list or archive its branch, and `/home/user/planes.git` is not looked at in any way; you do not open
`/home/user/markets-data/paper-trading/first-paper-run-the-stacks-by-the-feed-alone-20261227/` (its files are of that trade
day). Nothing of trade days 2023-10-18 or 2023-10-16. No AWS, RunPod, Render, Supabase or GitHub tool.
NO TRADER IS BUILT AND NO TRADE IS MADE: you never construct `tools.decider.stack_trader.Trader`, never call its `run` or
`main`, never write a go file, and you run `real_time_feed` only on trade days 2023-10-03 and 2023-10-17 and only in the
modes that need no go there. `root/`, `crypto_ng/`, `tests/root/`, the platform checkout and EVERY EXISTING FILE OF `tools/`
ARE NOT CHANGED: `tools/decider/stack_trader.py` stays sha256 `59adbf49deac0315be65722293f76c47141aab7d3488f19c1d6e8f114f500062`
(the first paper run's header holds this figure; the main session read it there) and `tools/decider/feed_rows.py` stays
`812d223b87366d9642698cabc3216506acf1ce241ebf3f9019bca8a60eaf0a82`; if one must change for your work, stop and hand back.
No made-up number, not in a check either: every check is on the real stored rows. Your checks and programs print counts of
rows, calls, lines, closes and differences, seconds and memory; they print no price result, no sum and no count of trades
above or below anything.

## Your files

- `/home/user/Markets/root_real_time/` (a new module for the ways out; `door.py`, `names.py`, `__init__.py` and
  `test_text.py`'s written list where they must grow) and `/home/user/Markets/tests/root_real_time/test_slice_5.py`.
  `test_slices_1_2.py` and `test_slices_3_4.py` stay green and change only where the changed door needs it (every changed
  line said in your hand-back; no assertion taken out or made weaker).
- NEW: `/home/user/Markets/tools/decider/real_time_feed.py` and `/home/user/Markets/tools/decider/real_time_compare.py`.
- NEW: `/home/user/Markets/tests/agent_program/test_real_time_feed.py` and `test_real_time_cut_tape.py` (the decider's
  checks live in `tests/agent_program/`).
You add and commit only these, by name.

## What to read before you write (Markets `697d49e` for `root/` and `tools/`; you change none of it)

EVERY LINE NUMBER BELOW IS WHERE A FUNCTION OR A NAME BEGINS, from the main session's numbered searches; the lines inside a
function are yours to find by numbered reads, one file a command. You may read any file of `root/` and `tools/decider/`
these lead to; say which in your hand-back. By `wc -l`: `swing_trades.py` 812, `swing_fitting.py` 1173, `fitting_walk.py` 1030,
`stack_layers.py` 292, `tools/decider/feed_rows.py` 985, `tools/decider/stack_trader.py` 524.
- THE WAYS OUT: `root/swing_trades.py` `ride_exit` 349, `the_guard` 365, `trades` 404; `root/swing_fitting.py` `ways_out` 468
  (the next function, `hold_state`, at 572), `life` 584; `root/fitting_walk.py` `closer_at` 175, `print_across` 297,
  `one_of_the_ten` 312, `first_of` 323, the class `Day` 569; `root/stack_layers.py` `closes_layer` 191 to 226 (a close is laid
  only for a line that is not apart and only at a tick after its origin; the rows are ordered by the close's received time,
  its tick, the line's table, its key, then the way's name as text).
- THE FEED AND THE TRADER'S HAND-OVER (read, never changed, the trader never built): `tools/decider/feed_rows.py` the class
  `Tick` 211, the class `Walk` 222 (`only_layers` at 228, 234, 283, 292 and 294; `_plan` 269; `__iter__` 438, `_iter_forward`
  441, `_iter_whole` 492), `count_rows` 827, `end_of_first` 832, `refuse_the_test_day` 851, `go_limits` 876, `rows_to_run` 895,
  `read_go_for` 901, `inside_git` 916, `main` 924; `tools/decider/stack_trader.py` `PROGRAM` 39, `LAYERS` 40, `REFUSED_DAYS`
  41, `refuse_afterwards` 56, `load_stacks` 63, `day_end_ns` 73, the class `Trader` 78 (`aligned` 108, `_call` 113, `read` 147,
  `tick` 194, `_offer` 262, `_close` 303, `finish` 326), `run` 424, `read_go_for` 457, `main` 468; the platform's go reader
  `/home/user/paper-trading-platform/paper_platform/answers.py` `read_go` 344 (it holds a go to its program, trade day,
  stretch and answers, and to nothing else).
- AS POINTERS ONLY (the program stands where they differ): `{RU}/paper-trading-20261123/scout-20261124/`
  `SCOUT_RUN_1080_THE_TRACE_SWING_TRADES.md`, `SCOUT_RUN_1078_*` and `SCOUT_RUN_1079_*` (`swing_fitting.py`),
  `SCOUT_RUN_1090_THE_TRACE_WHAT_THE_STACK_TRADER_TAKES_AT_A_TICK.md`,
  `SCOUT_RUN_1091_THE_TRACE_HOW_THE_FEED_HANDS_THE_ROWS_AND_THE_THREE_LAYERS.md`.

## Slice 5: the five ways out

- FOR EACH LINE MADE THAT IS NOT APART (a start, table 0; a flip of line60, table 1), from its origin on: `b2`, `b3` (with
  `b1`, the first later print beyond the level, as its condition, made inside), `x1`, `x2` and `x3p`, each a wait that ends at
  a later tick. AT THE TICK A WAY CLOSES its row of `stack-closes` is given back: `table`, `key`, `way`,
  `close_position_on_tape`, `close_received_ns`. Never before that tick; never for a line that is apart; never at or before
  the line's origin. A way that has not closed when the trade day ends gives no row.
- THE ORDER INSIDE ONE TICK of what `tick(row)` gives back: `stack-calls` (line then hump), then `stack-closes` (table, key,
  the way's name as text), then `stack-lines` (table, key).
- EVERY WAIT IS CARRIED FORWARD: nothing walks back over the prints or the rows, and nothing waits on a row not yet handed.
- COUNTED for the run's record: the most lines open at once (a line with at least one of its five ways not yet closed), and
  the lines whose ways were still open at the trade day's end, by way.

## Slice 6, first program: `tools/decider/real_time_feed.py` (`PROGRAM = "tools.decider.real_time_feed"`)

- THE FOLDER IT IS GIVEN IS THE WALL (`--rows`): it holds ONLY the trade day's stored row files (`rows-<N>-part*.parquet`),
  its book picture files (`book-pictures-<N>-part*.parquet`) and any file the rows gate itself (`root.tape`'s
  `stored_row_files` and `rows_for_calculations`) cannot run without: NAME EACH SUCH FILE AND WHY in your hand-back. No
  research column, no stored line, no stack layer, no `crypto-ng-tick/`, no `afterwards/`. THE PROGRAM LISTS THE FOLDER AND
  STOPS, before a row is read, if it holds any file or folder beyond those; its header names every file with its sha256.
  For the two build days you make `/home/user/out/r1101/wall/<N>/` of links to the files under `/home/user/out/rows/<N>/`.
- THE WALK: `tools.decider.feed_rows.Walk(rows, day, from_ns, to_ns, warm_ns=None, only_layers=())`, as the stack trader's
  `main` makes it but with the empty list; the program stops if a tick arrives with anything in `per_tick` or `facts`.
- EVERY STORED ROW OF THE FOLDER GOES TO THE REAL-TIME ROOT, in tape order: the rows the walk yields as ticks of the stretch
  go to `tick(row)`; every other stored row goes to `outside(row)` (the book alone). The program proves at every tick that
  the walk's position is the stored row's position, and at the end that every tick of the walk was met and every stored row
  was handed once.
- THE SEAT: where the first stored row is a clear of the book, nothing is seated (`seat(None)`); else the book picture of
  the first stored row is seated, read by this program (the package opens nothing). Which seat was taken goes in the header.
- THE CLOSE OF THE TRADE DAY is handed to the door as `tools.decider.stack_trader.day_end_ns` gives it (a function of that
  program may be imported and called; the class `Trader` is imported only inside the trader's mode).
- THREE MODES (`--mode`): `the-book-alone` (the rows go to a book alone, `root_real_time.book.Book`, seated the same way; no
  calculation is made; it writes the header: rows walked, the seat, the first row that differs or none); `facts-only` (no
  trader; it writes every fact and what was made inside, below); `with-the-trader` (the same, and each tick is handed to the
  stack trader's own `Trader`, unchanged, with the facts the real-time ROOT gave back at that tick laid on the walk's `Tick`
  in the shape the walk lays the three placed layers; the trader's records are written as its own `run` writes them (the
  same four file names) and the program holds `stack_trader.py`'s sha256 to the figure above and stops if it differs).
  YOU WRITE THE TRADER'S MODE AND NEVER RUN IT; what you run of it is the check "the hand-over" below, which builds no trader.
- ITS OWN GO (`--go`, `--platform`): read by the platform's `read_go` for `PROGRAM`, the trade day and the stretch
  (`answers` false), as `stack_trader.read_go_for` does. BESIDE THE PLATFORM'S KEYS the go holds `runs_allowed_by_mode`: an
  object of mode names to whole numbers from 1; a mode not named is refused. THE PROGRAM HOLDS THE GO TO ITS NUMBER OF RUNS
  ITSELF: before any row is read it appends one line (go_id, the go file's sha256, the mode, the UTC start, the out folder)
  to the file `<the go file's name>.runs.jsonl` beside the go file, and it refuses, writing nothing, when the lines of that
  go_id and mode already number what the go allows. WITHOUT A GO it runs only on trade days 2023-10-03 and 2023-10-17 and only
  in the modes `the-book-alone` and `facts-only`; `with-the-trader` always needs a go; every other trade day needs a go in
  every mode. It refuses trade days 2023-10-18 and 2023-10-16 by their parsed date with or without a go
  (`feed_rows.refuse_the_test_day`, `stack_trader.REFUSED_DAYS`), any path that holds `afterwards`
  (`stack_trader.refuse_afterwards`), an `--out` inside git or inside the daily files or that already holds a run, and a
  stretch whose count of rows is not `--expect-rows` (as the trader's `main` does).
- IT WRITES, into `--out`: `real-time-stack-lines-<N>.parquet`, `real-time-stack-calls-<N>.parquet`,
  `real-time-stack-closes-<N>.parquet` (the rows given back, in the order given, each with the columns of the list's table
  and `given_at_position_on_tape`); what was made inside, one file a kind, each named `real-time-inside-<kind>-<N>.parquet`
  (every read of each line; the value of each line at every tick; the humps; the starts with their levels, start prints and
  `no_start`; the calls with hump number, level, `seen_at_its_tick`, `no_way_out_read`, the four figures, the five
  standings, every form made; `b1`); and `real-time-header.json` (the program and its sha256, the package's files with their
  sha256, the trade day, the folder's files with their sha256, the mode, the go's id and sha256 or "no go: a build day's
  check", rows walked of the trade day and outside it, the seat, every count the door keeps, seconds, memory at most).

## Slice 6, second program: `tools/decider/real_time_compare.py`

Run only after a run has ended; given the run's `--out`, the FULL daily files folder (`--stored`, the old calculations: it
opens them then and only then) and its own `--out`. As the plan's section C3, part (a): everything made against the stored
tables that hold it; the rows and columns of the list's table against the three placed layers (none missing, none extra
among the rows made; the same tick; the same value in every column made); what was made inside against the stored line
files, the research columns, the join table and the fitting's two tables. CALLS ARE MATCHED by line, tick and way, then by
their order inside the tick, never by the hump's number; the match's map of keys (real-time key to stored `call_line`) is
written as a file. For each line the FIRST difference is named with its tick; EVERY difference is written whole, each on its
own line with the tick, the row and both values, none folded or counted in place of being shown. What the stored layers hold
that the list does not make is listed as NOT MADE, NOT COMPARED, with its counts of rows and columns. Part (b) (the trades
against a stored `stack-trades.jsonl.gz`, field for field, the calls' keys translated by that map) IS WRITTEN AND NOT RUN:
there is no trader's output on a build day. It writes `compare.json` (every count) and `differences.jsonl`.

## Checks, on each of the two trade days

In every file name `<N>` is the trade day without dashes. Stored tables under `afterwards/` and the placed layers are opened
BY THE TESTS AND THE COMPARE only.
16. THE CLOSES (in `test_slice_5.py`) against `stack-closes-<N>.parquet`: every row whose way is one of the five and whose
    line is a line made: none missing, none extra, the same tick, the same order, EACH GIVEN BACK AT ITS OWN CLOSING TICK;
    the stored rows of the five other ways and of lines not made COUNTED AND LISTED by way and kind, not compared. `b1`
    against the fitting's tables where they hold it. The prefix check of run 1099 (check 14), the closes among what is held.
17. `test_text.py`, `test_slices_1_2.py`, `test_slices_3_4.py` green on your tip.
18. THE WALL: the feed stops on a folder that holds one more file (a real file of the daily files linked in, e.g. a stack
    layer), on a tick with a layer on it, on trade days 2023-10-18 and 2023-10-16 and on 2023-10-02 without a go, on
    `with-the-trader` without a go, and on a go whose runs are used up (a go file written BY THE CHECK into its scratch for
    trade day 2023-10-03, mode `the-book-alone`, one run allowed, `given_by` beginning "a check": the second call is refused).
19. ONE RUN OF `the-book-alone` AND ONE WHOLE-DAY RUN OF `facts-only` on each build day, no go, into
    `/home/user/out/r1101/outputs/facts-<N>/`; then THE COMPARE into `/home/user/out/r1101/outputs/compare-<N>/`. Every
    difference it writes is a finding you report whole; nothing is tuned to make one go away.
20. THE HAND-OVER, NO TRADER BUILT: for every tick of the build day, what the trader's mode would lay on the walk's `Tick`
    from the real-time ROOT equals what `Walk(..., only_layers=LAYERS)` lays on it from the placed layers, in the columns
    the list makes and for the rows the list makes, the calls' keys translated by the compare's map; the rows and columns
    the walk hands that the list does not make are counted and listed.
21. THE CUT TAPE (the leakage gate of this program; `odcore/leakage.py` is not used: it shuffles later prices and sizes).
    For each build day, the stored row files are written again holding ONLY THE ROWS UP TO A CHOSEN ROW (real rows,
    unchanged, nothing made up), the book pictures linked, into `/home/user/out/r1101/scratch/cut-<N>-<k>/`; the facts-only
    run is made on each cut folder; EVERY FACT AND EVERY INSIDE VALUE IT WROTE is held, row for row, to what the whole-day
    run of check 19 wrote up to that row, and it wrote nothing more. FIVE CUTS A DAY, chosen from the stored tables: inside an
    exchange event; between two ticks that share a nanosecond; just before a call's tick; just before an origin; just before
    a close.
EVERY new check's first run takes the heavy lock and runs under `/home/user/out/bin/peak`; a whole-day check or run is
started in the background and the reply ended; no `sleep`, no polling.

## The machine

The daily files: `/home/user/out/rows/2023-10-03` and `/home/user/out/rows/2023-10-17` (also `20231003`, `20231017`);
`ROOT_ROWS=/home/user/out/rows MARKETS_DATA=/home/user/markets-data`; the platform checkout `/home/user/paper-trading-platform`
(`7cf28a1`; read, never changed). MEASURED IN RUN 1099 (each for one trade day; over 2,000 MB or never measured takes the
heavy lock; these stand under it as measured but a changed check is measured again under the lock): `test_slices_3_4.py` 67
to 75 s, 1,743 to 1,756 MB; `test_slices_1_2.py` 50 to 58 s, 1,685 to 1,794 MB; `test_text.py` 0.8 s, 60 MB; the walk of
every stored row of a trade day 24 to 28 s. Your scratch: `/home/user/out/r1101/scratch` (deleted at your end); your
outputs: `/home/user/out/r1101/outputs` (left; each check and run writes its own `EXIT=` line with an end time);
`PYTHONDONTWRITEBYTECODE=1` on every python command; `export GIT_OPTIONAL_LOCKS=0` the first line of every command.

## Commit and hand-back

Commit only after every check ended green in an EARLIER call, on both trade days: `git add` your files by name, `git commit`
(never `commit-tree`), subject beginning `PROPOSED, NOT YET READ BY THE REVIEWER: ` and ending ` [skip ci]`, no model name in
subject or body, the co-author line your own attribution reminder gives. No push. A check changed after a green run is run
again green before its commit.

Your hand-back's first line is exactly `# Builder run 1101`, written ONCE, only as the argument of the hand-back call. In this
order: what is built, file by file; each check and run with its trade day, its counts and its differences, seconds and
memory, and the path of its output; the compare's counts on each trade day and every difference whole; the files of the wall
folder with why each is there; what the stored tables hold that is not made, by name with counts; what was never exercised
on the build days (every branch, refusal, mode and door method no check ran: the trader's mode and the compare's part (b)
among them); anything in the plan, the list or this brief you found wrong or could not do as written (with the program's file
and numbered line); every departure from the head; THE DIFF: `git show --stat` of each commit and then the whole text of the
NEW files of the package and of the two new programs, and the changed lines of the others (not the tests'); your tool count,
counted from your calls.
"""
b = plans / "briefs-s50-20261227/run-1101.md"; assert not b.exists(); b.write_text(brief)

a = (plans / "briefs-s50-20261227/run-1100.md").read_text()
a2 = (a.replace("run 1100", "run 1102").replace("a1100", "a1102").replace("run-1099", "run-1101").replace("r1099", "r1101")
       .replace("BUILDER_RUN_1099", "BUILDER_RUN_1101").replace("Run 1099", "Run 1101").replace("builder run 1099", "builder run 1101")
       .replace("auditor run 1098", "auditor run 1100").replace("builder run 1097's `241ac87`", "builder run 1099's `9493e46`")
       .replace("builder run 1097", "builder run 1099").replace("`241ac87`", "`9493e46`"))
a2 += ("\nADDED FOR RUN 1102, WHICH HOLDS OVER THE LINES ABOVE WHERE THEY DIFFER: builder run 1101 MAY write two NEW programs, `/home/user/Markets/tools/decider/real_time_feed.py` and "
       "`real_time_compare.py`, and NEW check files `/home/user/Markets/tests/agent_program/test_real_time_*.py`; under (c) say whether ANY OTHER file of `tools/` changed (`git -C "
       "/home/user/Markets diff --stat 9493e46 HEAD -- tools root crypto_ng tests/root`), and give `sha256sum` of `tools/decider/stack_trader.py` (must be `59adbf49deac0315be65722293f76c47141aab7d3488f19c1d6e8f114f500062`) "
       "and `tools/decider/feed_rows.py` (must be `812d223b87366d9642698cabc3216506acf1ce241ebf3f9019bca8a60eaf0a82`); print every REMOVED line of the three earlier check files of "
       "`tests/root_real_time/` against `9493e46`. Under (d) say also: WHETHER A TRADER WAS EVER BUILT OR A TRADE MADE (search the transcript's tool inputs and the new check files for "
       "`Trader(`, `stack_trader.run`, `stack_trader.main`, `with-the-trader`: give each hit with what it does); whether a go file was written anywhere but a check's own scratch, and "
       "whether any file was written under `/home/user/markets-data/paper-trading/go/`; on which trade days and in which modes `real_time_feed` was run (every run, with its out folder); "
       "whether it opened `/home/user/markets-data/paper-trading/first-paper-run-the-stacks-by-the-feed-alone-20261227/`. Under (g) hold the compare's counts and the number of lines of "
       "each `differences.jsonl` to what the hand-back says, and say whether a difference the compare wrote is missing from the hand-back.\n")
b = plans / "briefs-s50-20261227/run-1102.md"; assert not b.exists(); b.write_text(a2)
print("written", len(brief), len(a2), a2.count("1099"), a2.count("1097"), a2.count("1098"))
