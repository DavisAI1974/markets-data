"""Fiftieth session, 2026-12-27 UTC, after auditor runs 1093 and 1094 were kept: enters the complete history, the new list and
the plan of the real-time ROOT under entry N-28 of the one research file, the line of the decisions file that names the entry,
the ledger's line, the lines of the two audits in the common head of the briefs, and the plan and brief of reviewer run 1095.
Run once from research-union-current; it refuses to run twice (each text is added only if its first words are not there)."""
import json
from pathlib import Path

RU = Path(".")
S50 = "the-real-time-calculations-s50"
HIST = f"`{S50}/THE_COMPLETE_HISTORY_OF_WHO_MAKES_THE_CALCULATIONS_IN_REAL_TIME_20261227.md`"
BYDATE = f"`{S50}/WHAT_THE_RECORD_SAYS_BY_DATE_ON_WHO_MAKES_THE_CALCULATIONS_IN_REAL_TIME_20261227.md`"
LIST = f"`{S50}/THE_NEW_LIST_FROM_SCRATCH_WHAT_THE_REAL_TIME_ROOT_MAKES_20261227.md`"
PLAN = f"`{S50}/PLAN_THE_REAL_TIME_ROOT_AND_ITS_BLIND_TEST_20261227.md`"

joined = (
    "  JOINED 2026-12-27 UTC, FIFTIETH SESSION: THE COMPLETE HISTORY, THE NEW LIST FROM SCRATCH AND THE PLAN OF THE REAL-TIME ROOT ARE WRITTEN "
    "(ANSWERED IN PART: nothing is built, fetched or run; the plan waits for the reviewer's read; the test waits for the build and a go file that holds his words). "
    "(1) THE COMPLETE HISTORY, on his word \"Get the complete history though. Get him back out to complete what he missed\": " + HIST +
    " (every one of 1,657 windows of the uncut text of the three repositories placed once; 785 speak of it, each given whole with its file and line; scout runs 1084 to 1089; "
    "auditor run 1094: a tenth of the quoted words held against the windows, all held). THE MAIN SESSION'S READING, BY DATE: " + BYDATE +
    ": 2026-11-16 ROOT is the piece that calculates and the agent learns and recognizes (\"So root will do this part in the build and then play a similar but slightly different role in rt.\"); "
    "2026-11-23 a SECOND VERSION OF ROOT for the live calculations, beside ROOT, never in its place (\"Correct, 2nd ver and not replacement of root\"), drafted in the platform; "
    "2026-11-29 the 30-minute test, where the draft's two lines made message by message equalled the stored columns at all 18,460 values of 9,230 ticks of trade day 2023-10-02; "
    "2026-11-30 each finding becomes a calculation made at the tick when the work goes live. NOT IN THE FILES: a ChatGPT conversation; a statement that Frankie or any agent makes "
    "the calculations in real time; a list, before this session, of which calculations. "
    "(2) THE NEW LIST, FROM SCRATCH, on his word \"a new list that starts from scratch\": " + LIST + ". Built upward from the 37 columns the 42 pieces read, each traced statement by "
    "statement to the row of the tape (scout runs 1077 to 1083 and 1090 to 1092; auditor run 1093: every statement held against the programs stood). TWELVE CALCULATIONS: prints; the "
    "two lines read by read (20 and 60 seconds) and the read standing at every tick; humps; lows; the five kinds of start with their origin, `no_start` and number; calls; the old "
    "stretch's four figures; the standings and the mean of the four; the count of flips in FIVE of its 51 forms; the book's side at the best quote and over the best 3 levels at the "
    "settled quote; the ten members at an origin; five of the ten ways out (b2, b3 with b1 as its condition, x1, x2, x3p). TAKEN FROM THE ROW AS IT IS: its place, times, exchange "
    "event and its end, action, side, size, price, the two best quotes and their sizes, and what the tick did to a price line of the book. NOT ON IT: 307 of the 317 members; 46 of "
    "the 51 forms; the ways out bq, x3q, j1, j2; the rides; the swing list and the turns; a hump's end; the 300-second flow; the book at 2, 5, 10 levels and whole; the stored "
    "program's own trades; the legs, the quote runs, the flow peak, the information measure, the research threads, the peak story, the together facts, the book totals; every outside "
    "column. THE LIST IS WHAT THE 86 FITTED STACKS READ, not a list of what trades well; a new piece that reads something else adds a line to it. "
    "(3) THREE THINGS ARE NOT KNOWABLE AT THE TICK AS THEY ARE STORED (the list's last section but one): a call's number (`call_line` numbers all the 20-second calls before the "
    "60-second ones, which needs the whole trade day; the pieces use it as a name and for the order of lines inside one tick, which a number given at the tick keeps); trades that "
    "leave the span at the very nanosecond of a later row (the stored line books them with a trade still to come at that nanosecond; a forward program books them at that "
    "nanosecond's first tick, and every tick where the two differ is counted and listed); reads after the trade day's last tick (made when the day is ended, seen by no tick). "
    "(4) THE PLAN, written, NOT YET READ BY THE REVIEWER: " + PLAN + ": a package `root_real_time/` in Markets beside `root/` that opens no file and is handed one row at a time (and "
    "once the book as it stands when the trade day's rows begin); `tools/decider/real_time_feed.py`, which walks the rows asking for no layer and hands what the real-time ROOT makes "
    "to the stack trader, unchanged; `tools/decider/real_time_compare.py`, which opens the old calculations only after a run has ended. The build checks itself row for row on trade "
    "days 2023-10-03 and 2023-10-17 only, so 2023-10-02 is unseen by it. SAID BEFORE THE BUILD: the book on the rows is taken as the tape (ROOT's book class makes it; the platform's "
    "draft already runs it message by message); the two lines are the crypto formula function called as it is, only the keeping of the span's trades is made forward and held read "
    "for read to the stored reads; the size is three builder runs and more than one session. PUT TO HIM: which trade day is the test (2023-10-02 told to him as taken unless he says "
    "otherwise; never 2023-10-18)."
)

research = RU / "ALL_RESEARCH_IN_ONE_PLACE.md"
text = research.read_text()
mark = "  JOINED 2026-12-27 UTC, FIFTIETH SESSION: THE COMPLETE HISTORY, THE NEW LIST FROM SCRATCH"
assert mark not in text
lines = text.split("\n")
at = [i for i, l in enumerate(lines) if l.startswith("  JOINED 2026-12-27 UTC, FIFTIETH SESSION, HIS WORDS IN THE TALK")]
assert len(at) == 1 and lines[at[0] + 1] == "" and lines[at[0] + 2].startswith("## 9. OLDER BODIES OF RESEARCH"), at
lines.insert(at[0] + 1, joined)
research.write_text("\n".join(lines))

decisions = RU / "root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md"
d = decisions.read_text()
dline = ("\n- AFTER HIS WORDS ON ENTRY N-28, WHAT WAS WRITTEN (2026-12-27 UTC, fiftieth session; nothing built, fetched or run; no new word of his). The complete history he asked for, "
         "the new list from scratch and the plan of the real-time ROOT are written and entered under entry N-28 of `ALL_RESEARCH_IN_ONE_PLACE.md` (its joined line \"THE COMPLETE "
         "HISTORY, THE NEW LIST FROM SCRATCH AND THE PLAN OF THE REAL-TIME ROOT ARE WRITTEN\"); what they hold is said there and not here. DECIDED BY THE MAIN SESSION, HIS TO "
         "CORRECT: the real-time ROOT is a package of Markets beside `root/` (the platform already imports Markets' `root` and `crypto_ng`, so the platform's draft of the second "
         "ROOT can take it later); it is built on the session's branch and nothing goes to the trunk; the plan is read by the reviewer before any builder starts. PUT TO HIM, NOT "
         "ANSWERED: which trade day is the test (2023-10-02 was told to him as taken unless he says otherwise). STILL HIS, UNCHANGED: the go for the test itself (its last step "
         "runs the stack trader, a paper run), and every point put to him earlier and not answered.\n")
assert "AFTER HIS WORDS ON ENTRY N-28, WHAT WAS WRITTEN" not in d
decisions.write_text(d.rstrip("\n") + "\n" + dline)

ledger = RU / "WHAT_IS_DONE_AND_IS_NOT_DONE_AGAIN.md"
l = ledger.read_text()
assert "THE TRACE AND THE COMPLETE HISTORY ARE DONE AND AUDITED" not in l
lline = (
    "- **FIFTIETH SESSION: THE TRACE AND THE COMPLETE HISTORY ARE DONE AND AUDITED; THE NEW LIST AND THE PLAN OF THE REAL-TIME ROOT ARE WRITTEN, ONCE (2026-12-27 UTC).** "
    "(The line above says the next free run number is 1081: that was before the runs below; it is 1097 now.) DONE ONCE, NOT DONE AGAIN unless a program of Markets `697d49e` named "
    "here, the platform's `paper_platform/inputs.py` (`7cf28a1`) or `stack-pieces.json` changes: THE TRACE of the 37 columns down to the tape, each program read statement by "
    "statement on a byte copy under `/home/user/out/s50/programs/`: scout runs 1077 (`root/fitting_counts.py` whole), 1078 and 1079 (`root/swing_fitting.py` 1 to 620 and 580 to "
    "1173), 1080 (`root/swing_trades.py` whole), 1081 (`root/swing_lows.py` whole), 1082 (`root/swing_turns.py` and `root/swing_candidates.py` whole), 1083 (`root/look_ahead.py` 1 "
    "to 350 and 739 to 770; `root/swing_fitting.py` 100 to 470), 1090 (`tools/decider/stack_trader.py` and `stack_compare.py` whole), 1091 (`tools/decider/feed_rows.py` whole), "
    "1092 (`crypto_ng/tick.py` 1 to 135, `root/crypto_ng_tick.py`, `root/leg_renders.py`, `root/research_columns.py` whole, parts of `root/research_threads.py` and `root/tape.py`); "
    "their hand-backs word for word in `paper-trading-20261123/scout-20261124/SCOUT_RUN_10NN_THE_TRACE_*.md`. THE COMPLETE HISTORY: 1,657 windows cut from 5,796 files of the three "
    "repositories (`" + S50 + "/history-windows/`, `INDEX.json`), every window placed once by scout runs 1084 to 1089; the page " + HIST + " (by "
    "`scratch-kept-s50-20261227/main-session/make_history_page.py`, each window's words taken again from its source line). AUDITED: auditor run 1093 (the ten trace scouts and the "
    "main session; `paper-trading-20261123/audits-20261124/AUDIT_RUN_1093.md`) and auditor run 1094 (the six history scouts; `AUDIT_RUN_1094.md`); `python3 -m "
    "tools.kgraph.auditor_called` after both: `runs=1004 not_audited=0 no_report=0`, EXIT=0. THE AUDITS' FINDINGS TAKEN: (1) the hand-backs of runs 1082, 1083, 1090 and 1091 had "
    "reached the main session as previews and were read in part: ALL FOUR ARE NOW READ WHOLE from the kept files (1082 and 1083 from line 1 to their last; 1090 lines 1 to 55 and "
    "288 to 330 beside 56 to 287 read before; 1091 lines 1 to 84 and 235 to 361 beside 85 to 234 and 362 to 408 read before); (2) scout run 1092 gave no block for the classes "
    "`Flow` and `StrategyInputs` and said it had read the file whole: THE MAIN SESSION READ THE COPY OF `paper_platform/inputs.py` ITSELF, lines 1 to 102, whole (the platform's "
    "draft takes trades out of a span at every message whose received time has reached their leaving, and calls `crypto_ng.tick.line` for the value); (3) the seven windows auditor "
    "run 1094 named as borderline were read from their source lines by the main session: none says who calculates in real time (the by-date page lists them); (4) the extract "
    "passed over files named for a closed trade day but not lines that name one inside other files: 21 windows are receipt lines of the graph naming files of trade days "
    "2023-10-18 or 2023-10-16 (names, sizes, counts, hashes; no price, no row); the scouts read them inside their parts and auditor run 1094's sample printed one; said here and "
    "to Greg; (5) the lines for later briefs are added to the common head (`briefs-s50-20261227/head.md`). ON RECORD ALREADY, NOT COUNTED AGAIN: the platform's draft made the two "
    "lines message by message in the 30-minute test of 2026-11-29 (trade day 2023-10-02, 9,230 ticks) and they were held against `exhaustion_20s` and `dipole_60s`: 18,460 values "
    "compared, none differing (`paper-trading-20261123/trials-20261129/30-minute-test-from-the-sheet-9c738b138d67400ab24718466c34041f/header.json`, `row_for_row`). WRITTEN ONCE: "
    "the by-date reading " + BYDATE + "; the new list " + LIST + "; the plan " + PLAN + ". ENTERED under entry N-28 of the one research file (the decisions file names the entry). "
    "NOT YET DONE: the reviewer's read of the plan (run 1095, its plan and brief written before it starts) and its audit (run 1096); the build (three builder runs, the daily files "
    "of trade days 2023-10-03 and 2023-10-17 fetched by name first); the test (a go file that holds his words; the number of trades said before it). NO PROGRAM OF OURS, NO CHECK, "
    "NO FETCH AND NO PAPER RUN WAS MADE IN THIS SESSION SO FAR; Markets stands at `697d49e` and the platform at `7cf28a1`, both unchanged. THE NEXT FREE RUN NUMBER IS 1097.\n")
ledger.write_text(l.rstrip("\n") + "\n" + lline)

head = RU / "paper-trading-20261123/run-plans/briefs-s50-20261227/head.md"
h = head.read_text()
assert "ADDED FROM AUDITOR RUNS 1093 AND 1094" not in h
hline = (
    "\n- ADDED FROM AUDITOR RUNS 1093 AND 1094 (2026-12-27), for every brief after them: (1) a brief asks for one `###` block for every named class as well as every named function, "
    "or the name under what was not found, and the main session holds the hand-back's headings against the brief's named things before it plans on the run; (2) a hand-back that "
    "comes back as \"Output too large\" is read whole from the kept file before the main session writes that it read it, and the run's line says the size was the cause; (3) where "
    "the main session reads a program itself because a run left it unanswered, the record says so with the lines; (4) one pointer form: `file.py:line` followed by a verbatim "
    "one-line quote, no lines joined and no dots inside a quote; (5) an extract made for agents passes over LINES that name a closed trade day, not only files named for one; (6) "
    "an entry's file and line are taken from the window's head line only; (7) a gaps section is written even when the answer is none; (8) a brief and its auditor's brief give the "
    "test of what counts in the same words; (9) a brief that gives part files gives each one's line count; (10) search exclusions are written as the literal glob to send; (11) "
    "the docstring pointer `paper_platform/answers.py:328` at `tools/decider/feed_rows.py:902` is stale (`read_go` is at 344 at `7cf28a1`): a later builder mends it. BYTE COPIES "
    "ADDED under `/home/user/out/s50/programs/`: `tools-decider/` (`stack_trader.py`, `stack_compare.py`, `feed_rows.py`, `feed_counts.py`), `crypto_ng/tick.py`, "
    "`paper_platform/inputs.py`, `tools-kgraph/known_at.py`, `tests-root/test_tape.py`, `leakage.py` (Markets `odcore/leakage.py`).\n")
head.write_text(h.rstrip("\n") + "\n" + hline)

plans = RU / "paper-trading-20261123/run-plans"
plan = {
 "run": 1095, "session": "session_017eY1WPr2UHKgRToGLGXR9K", "agent": "reviewer", "model": "opus (the reviewer's agent file)",
 "task": "One read, BEFORE ANY BUILDER STARTS, of the plan of the real-time ROOT and its blind test (entry N-28; it touches ROOT, the tape and what is known at a tick): the plan, the new list from scratch, and the programs the list must equal",
 "written_before_the_run_started": True,
 "max_model_calls": 150, "max_sub_agents": 0, "max_concurrent_workers": 1, "max_tool_calls": 150, "max_tokens": 24000000, "max_wall_clock_s": 7200,
 "max_retries": 0, "max_retries_is": "the same command run again after it failed",
 "max_graph_writes": 0, "max_graph_writes_is": "writes into the real graph of markets-data",
 "max_tokens_is": "the transcript's sum (every model reply's usage record, cache reads included), by the rule of the forty-first session's audit",
 "on_reaching_a_limit": "each figure is reported against and the read goes on to its end (Greg, 2026-11-30: a limit is gone through, not stopped at)",
 "note": "read only: no edit, no commit, no fetch; it runs no program of ours, no check file, no test and no paper run (the daily files are not on this machine, so there is nothing stored to read by script); Read, Grep and Glob on the byte copies under /home/user/out/s50/programs/ and on the named pages of markets-data; a Read under /home/user/Markets or /home/user/paper-trading-platform only for a file that has no copy, said in the hand-back; inspection commands only in Bash (wc, grep -n, sed -n on the copies); nothing of trade days 2023-10-18 or 2023-10-16; no AWS, RunPod, Render, Supabase or GitHub tool",
 "tickets": ["48", "50"]}
p = plans / "run-1095.json"
assert not p.exists()
p.write_text(json.dumps(plan, indent=1) + "\n")

brief = f"""# Reviewer run 1095 (fiftieth session, 2026-12-27 UTC): the plan of the real-time ROOT and its blind test, read before any builder starts

Read `head.md` beside this brief first, whole (the common head of this session's briefs). Then this brief whole.

## What you are asked

Greg, 2026-12-27: "Correct a real time version of root that only does necessary calcs and not the full list that he did before.
This would be a new list that starts from scratch. And let's test root on 1 of the 4 days that we already have calc so we can
test against it. Just make the old calcs blind to him."

The main session has written a list and a plan from the trace of ten scout runs. Nothing is built. You read the plan against the
programs themselves and say what must be mended BEFORE a builder starts. You are the one read that stands between this plan and
code that touches ROOT, the tape and what is known at a tick. Say plainly where the plan is wrong, thin or says more than it
knows; agreement is worth nothing here.

## What to read (RU = `/home/user/markets-data/tasks/family-research-20261022/research-union-current`)

1. The plan, whole: `RU/{S50}/PLAN_THE_REAL_TIME_ROOT_AND_ITS_BLIND_TEST_20261227.md`.
2. The list, whole: `RU/{S50}/THE_NEW_LIST_FROM_SCRATCH_WHAT_THE_REAL_TIME_ROOT_MAKES_20261227.md`.
3. The table of what the 42 pieces read, whole: `RU/{S50}/WHAT_THE_42_PIECES_READ_20261227.md` (132 lines).
4. THE PROGRAMS, on their byte copies under `/home/user/out/s50/programs/` (Markets `697d49e`, platform `7cf28a1`; same line
   numbers). Do not Read, Grep or Glob under `/home/user/Markets` or `/home/user/paper-trading-platform` where a copy exists (a
   Read there attaches about 68,000 characters to every later reply). The copies: `root/*.py` (44 files, among them
   `stack_layers.py` 293 lines, `fitting_walk.py`, `fitting_counts.py` 1,004, `swing_fitting.py` 1,173, `swing_trades.py` 812,
   `swing_lows.py` 814, `swing_turns.py` 441, `swing_candidates.py` 496, `look_ahead.py`, `crypto_ng_tick.py` 833,
   `research_threads.py`, `research_columns.py` 240, `leg_renders.py` 388, `tape.py`); `crypto_ng/tick.py`;
   `paper_platform/inputs.py` (102 lines); `tools-decider/stack_trader.py` (524), `stack_compare.py` (156), `feed_rows.py`
   (985: the head forbids a whole read of it; read the class `Tick`, the class `Walk` and `_known`, and say which lines you
   read), `feed_counts.py`; `tools-kgraph/known_at.py`; `tests-root/test_tape.py`; `leakage.py` (Markets `odcore/leakage.py`).
5. As pointers only, not as authority: the kept hand-backs of the trace, `RU/paper-trading-20261123/scout-20261124/`
   `SCOUT_RUN_1077_*` to `SCOUT_RUN_1083_*` and `SCOUT_RUN_1090_*` to `SCOUT_RUN_1092_*` (each names the statements with their
   lines). Where a hand-back and a program differ, the program stands and you say so.
6. The file of the 86 stacks, if you need it: `RU/scratch-kept-s49-20261227/main-session/first-paper-run/first-paper-run-stacks.json`
   (it holds no result). Do not open the first paper run's trades or header: nothing in this read needs a result.

## What you answer (the plan's section H, and two more)

1. THE LIST AGAINST THE PIECES. Is anything on the list not needed? Is anything a piece or the stack trader reads missing from
   it? Hold it to `root/stack_layers.py` (which rows and columns the three layers hold), `root/fitting_walk.py`,
   `tools-decider/stack_trader.py` and the 42 pieces. Name every column the trader reads from a handed row that the plan's C1
   does not list.
2. KNOWN WHEN THE LIST SAYS. For each of the twelve calculations, can a program that has seen only the rows up to a tick make
   it then, exactly as the stored program makes it? Above all: a start's number (`trade_line`) by its origin; `no_start`; a
   call's tick, `seen_at_its_tick` and `no_way_out_read`; the hump's low; the old stretch's four figures; the standings and
   the count; the members that read the last call at or before the origin; the ways out, x2 and x3p among them. Where the
   stored program reads a later row, say the statement and whether the value is truly later or only made in a whole-day pass.
3. THE THREE THINGS that the list says are not knowable at the tick as stored. Is each stated rightly? For the second (a
   leaving that shares a later row's nanosecond): read `crypto_ng/tick.py` 77 to 112, `root/research_threads.py` 157 to 169,
   `root/swing_turns.py` 168 to 188, `root/swing_fitting.py` `the_calls` and `paper_platform/inputs.py`; is booking the leaving
   at the first tick of that nanosecond right; what exactly can differ from the stored tables (a value at a tick, an extra
   read, an extra hump and so an extra call); and is there ANOTHER place where the stored tables lean on a later row that the
   list has missed?
4. THE KEYS. Does the real-time key of a call (the line's index times a large fixed number plus the hump's number on that
   line) keep the trader's order inside a tick in every case (`stack_trader.py` sorts the lines of a tick by table and key)?
   Is a start's number knowable by its origin in the stored order? Is every other use of a key only as a name, the closes and
   `origin_last_call_line` among them?
5. BLIND (the plan's section D). Is there a way the old calculations could still reach the real-time ROOT or the trader in the
   test: through the row's other columns, the walk, the seat, the stacks file, a constant imported from a `root/` program, or
   the build's own checks leaving something fitted to the stored tables?
6. THE STANDING RULES (Markets `CLAUDE.md`; you hold them already). The crypto formulas are not reinvented (is keeping the
   span's trades forward, held read for read to `crypto_ng.tick.reads`, inside the rule that the runner may CALL `reads` and
   `line` exactly as they are and import nothing else?); every calculation at the tick; calculation modules open no stored
   file and do not read the tape themselves; ROOT, its gate and its tests untouched; only the four trade days in a
   calculation (the seat reads outside rows for the book alone); a new top-level package beside `root/` against the rule
   that calculation modules live in `root/calcs/`.
7. THE BUILD'S CHECKS. Are the six slices held to the right stored tables? Is row-for-row equality on trade days 2023-10-03
   and 2023-10-17 enough to trust the test on a third day? Is trade day 2023-10-02 truly unseen by the build? What should the
   leakage gate be here, and does `odcore/leakage.py` fit a streaming program?
8. WHAT GREG WILL TAKE FROM IT. Is anything in the plan's sections F or G liable to be read for more than it shows?
9. THE HOME. The record of 2026-11-23 puts the second version of ROOT's draft in the platform (`paper_platform/inputs.py`,
   which imports Markets' `root` and `crypto_ng`). The plan puts the real-time ROOT in Markets beside `root/`. Which is right,
   and does anything in the plan cut across the draft?
10. A STURDIER WAY. Is there a simpler or safer shape than a statement-by-statement forward port with row-for-row checks?

## What you hand back

The first line is exactly `# Reviewer run 1095`. Write the report ONCE, only as the argument of the hand-back call, never as
plain text first. In this order: MUST BE MENDED BEFORE A BUILDER STARTS (each with the program's file and line and what to
change in the plan or the list); SHOULD BE MENDED; NOTES; then, for each numbered question above, your answer in a few lines;
then THE LINES YOU READ of every file (and which you saw only in part or cut, with how much); then your tool count, counted
from your calls. No ranking of a piece, a stack or a finding; no result figure. Nothing of trade days 2023-10-18 or
2023-10-16; do not open `architect-options-20261226/`; searches carry the exclusions `!**/*20231018*` and `!**/*20231016*`.
Read only: no edit, no commit, no fetch, no program of ours run, no check, no test.
"""
b = plans / "briefs-s50-20261227/run-1095.md"
assert not b.exists()
b.write_text(brief)
print("entered; plan and brief of run 1095 written")
