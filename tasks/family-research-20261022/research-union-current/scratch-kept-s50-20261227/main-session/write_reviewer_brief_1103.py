"""Fiftieth session, 2026-12-27 UTC: the plans and briefs of reviewer run 1103 (the one read of the whole diff of the real-time
ROOT before the test) and of performance auditor run 1104 (its audit), written and committed before either starts, while
builder run 1101 is running. Run once from research-union-current."""
import json
from pathlib import Path
plans = Path("paper-trading-20261123/run-plans")
common = {"session": "session_017eY1WPr2UHKgRToGLGXR9K", "written_before_the_run_started": True, "max_sub_agents": 0, "max_concurrent_workers": 1, "max_retries": 0,
          "max_retries_is": "the same command run again after it failed",
          "max_graph_writes": 0, "max_graph_writes_is": "writes into the real graph of markets-data",
          "max_tokens_is": "the transcript's sum (every model reply's usage record, cache reads included), by the rule of the forty-first session's audit"}
plan = dict(run=1103, agent="reviewer", model="opus (the reviewer's agent file)",
 task="One read of THE WHOLE DIFF of the real-time ROOT (entry N-28) before its test: the package root_real_time/, the run program tools/decider/real_time_feed.py, the compare tools/decider/real_time_compare.py and their checks, as three builder runs left them (Markets 697d49e to the tip the launch message names), against the list, the plan and the stored programs they must equal",
 max_model_calls=200, max_tool_calls=200, max_tokens=45000000, max_wall_clock_s=10800,
 on_reaching_a_limit="each figure is reported against and the read goes on to its end (Greg, 2026-11-30: a limit is gone through, not stopped at)",
 note="read only: no edit, no commit, no fetch; it runs no program of ours, no check file, no test and no paper run; Read, Grep and Glob on the byte copies the launch message names (the new code at the tip, the diff as one file, the stored programs at 697d49e) and on the named pages of markets-data; inspection commands only in Bash (wc, grep -n, sed -n on the copies and on the builders' check outputs); nothing of trade days 2023-10-02, 2023-10-18 or 2023-10-16; /home/user/planes.git is not looked at in any way; no AWS, RunPod, Render, Supabase or GitHub tool",
 tickets=["48", "50"], **common)
p = plans / "run-1103.json"; assert not p.exists(); p.write_text(json.dumps(plan, indent=1) + "\n")
audit = dict(run=1104, agent="frankie-performance-auditor", model="sonnet (the auditor's agent file)",
 task="the fiftieth session's audit of reviewer run 1103 (the one read of the whole diff of the real-time ROOT before its test), in its own block against its own plan; then the main session since auditor run 1102's report",
 max_model_calls=80, max_tool_calls=80, max_tokens=9000000, max_wall_clock_s=3600,
 on_reaching_a_limit="each figure is reported against and the audit goes on to its end",
 note="inspection commands only; never prints a transcript; nothing averaged or totalled across runs; its own scripts only count and search transcripts or read git (under 100 MB): no lock; it runs no check and no program of ours; its scratch files under /home/user/out/a1104 only, the folder deleted at its end",
 tickets=["03b"], **common)
p = plans / "run-1104.json"; assert not p.exists(); p.write_text(json.dumps(audit, indent=1) + "\n")

brief = """# Reviewer run 1103 (fiftieth session, 2026-12-27 UTC): the whole diff of the real-time ROOT, read once before its test

Read `head.md` beside this brief first, whole (the common head of this session's briefs; its last lines among them). Then this
brief whole. RU = `/home/user/markets-data/tasks/family-research-20261022/research-union-current`.

## What you are asked

Greg, 2026-12-27: "Correct a real time version of root that only does necessary calcs and not the full list that he did before.
This would be a new list that starts from scratch. And let's test root on 1 of the 4 days that we already have calc so we can
test against it. Just make the old calcs blind to him." And, the same day: "use whichever of our test days you want as long as
we have the calcs we need already done to grade against what we do iin real time".

Three builder runs (1097, 1099, 1101) have built it on trade days 2023-10-03 and 2023-10-17; every check they wrote is green.
THE TEST IS NEXT, on trade day 2023-10-02, which no one of the build has opened: step 0 the book alone, step 1 the
calculations made blind and their compare with the calculations already made (these two on his words above), step 2 the
stack trader on what the real-time ROOT made (a paper run: it waits for his yes). YOU ARE THE ONE READ BETWEEN THIS CODE AND
THAT TEST. Green checks on two trade days are not your evidence: read the code against the stored programs and say what is
wrong, what is thin, what was never run, and what the checks cannot see. Agreement is worth nothing here. You are read-only:
you run no check, no test, no program of ours.

## What to read

1. THE DIFF AND THE NEW CODE, on the byte copies the launch message names (a folder holding every new or changed file at the
   tip, and the whole diff `697d49e..<tip>` as one file). Do not Read, Grep or Glob under `/home/user/Markets` where a copy
   exists (a Read there attaches about 68,000 characters to every later reply). Read every file of `root_real_time/` and the
   two new programs of `tools/decider/` WHOLE (add your ranges up against `wc -l` before you write "read whole"); the check
   files as far as each question needs, and say which lines.
2. The plan and the list, whole: `RU/the-real-time-calculations-s50/PLAN_THE_REAL_TIME_ROOT_AND_ITS_BLIND_TEST_20261227.md`
   (its three dated lines at the foot among them) and `RU/the-real-time-calculations-s50/THE_NEW_LIST_FROM_SCRATCH_WHAT_THE_REAL_TIME_ROOT_MAKES_20261227.md`
   (its foot's correction among them).
3. THE STORED PROGRAMS the code must equal, on their byte copies under `/home/user/out/s50/programs/` (Markets `697d49e`,
   platform `7cf28a1`; same line numbers): `root/swing_turns.py`, `swing_candidates.py`, `swing_lows.py`, `swing_trades.py`,
   `swing_fitting.py`, `fitting_counts.py`, `fitting_walk.py`, `look_ahead.py`, `stack_layers.py`, `crypto_ng_tick.py`,
   `tape.py`; `crypto_ng/tick.py`; `tools-decider/stack_trader.py`, `feed_rows.py` (the class `Tick` 211, the class `Walk` 222,
   `refuse_the_test_day` 851, `go_limits` 876, `read_go_for` 901, `main` 924), `stack_compare.py`; `tests-root/test_tape.py`;
   the platform's `/home/user/paper-trading-platform/paper_platform/answers.py` `read_go` (344). A line number you cite comes
   from a numbered read of your own.
4. The three builders' hand-backs and the three audits, as what was claimed and what was found, not as authority:
   `RU/paper-trading-20261123/builder-20261124/BUILDER_RUN_1097_*`, `BUILDER_RUN_1099_*`, `BUILDER_RUN_1101_*` and
   `RU/paper-trading-20261123/audits-20261124/AUDIT_RUN_1098.md`, `AUDIT_RUN_1100.md`, `AUDIT_RUN_1102.md`; their check
   outputs under `RU/scratch-kept-s50-20261227/main-session/checks-and-runs/builder-1097/`, `builder-1099/`, `builder-1101/`.
5. Your own earlier read of the plan, for what you asked for then: `RU/paper-trading-20261123/reviews-20261124/REVIEW_RUN_1095_*`
   and its audit `AUDIT_RUN_1096.md` (which corrected eight of its line numbers).
NOTHING OF TRADE DAY 2023-10-02 IS OPENED BY YOU (not its daily files, not `/home/user/planes.git` in any way, not the folder
of the first paper run), nor of 2023-10-18 or 2023-10-16.

## The questions, each answered by its number

1. KNOWN AT THE TICK. Is there any value the package gives back at a tick, or keeps and later uses, that depends on a row
   handed later? Go through every wait: a start's and a call's origin; `no_start` and a call's broken level; the members at
   the origin (the last call "at or before" it; the call at the origin's own tick); each of the five ways out; the reads of
   trades leaving; the hump's low and the old stretch. Name each place by file and line and say what it waits on.
2. THE TWO LINES. Is every read made by `crypto_ng.tick.reads` and every value by `line`, with nothing of either written
   again? THE LIST'S SECOND THING (trades leaving the span at the nanosecond of a later trade or print): its two branches
   never ran on the build days. Read them as written against the list's rule and against `crypto_ng/tick.py` and
   `root/crypto_ng_tick.py`: are they right, and what would the compare show on a trade day where they run?
3. THE PACKAGE'S OWN SUM OF BOUGHT LESS SOLD (`root_real_time/prints.py`, the running sum and its difference; `door.py`, the
   signed size of a print): it makes the old stretch's figure of contracts. Is it the stored program's figure (which
   statement), is it used for anything else, and does it stand against his rule that dipole and exhaustion are the crypto
   formulas and are not reinvented?
4. THE BOOK. Against `root/look_ahead.py` `the_book`, `_stands` and `_seat`: is the walked book the same book? THE SEAT AT THE
   CLEARED BOOK is first met on the test day and no check ran it; so is a picture that stands before the first row's own
   change; so is every refusal. Read those branches as written and say what could go wrong at the first rows of a trade day
   whose stored rows begin at the exchange's Sunday start-up.
5. NEVER EXERCISED. From the three hand-backs' lists and your own read: every branch, refusal, mode and door method that no
   check ran. For each: could it run on 2023-10-02, and if it is wrong, would step 0 or step 1 of the test show it or hide it?
6. THE CHECKS. What do the builders' checks NOT hold that the list's table says is made? The assertions that were changed
   or taken out between runs (the audits print them): is anything now held by no check? Is any check comparing the package
   with itself, or with a table read in a way that makes the compare empty (a join that drops the rows that differ, a
   compare on a subset, a zip that stops at the shorter)?
7. THE WAYS OUT (slice 5). Each of `b2`, `b3` (with `b1`), `x1`, `x2`, `x3p` against the stored statements
   (`root/swing_trades.py` `ride_exit`, `the_guard`, `trades`; `root/swing_fitting.py` `ways_out`; `root/fitting_walk.py`
   `one_of_the_ten`, `closer_at`, `print_across`; `root/stack_layers.py` `closes_layer`): the same rule, the same tick, never
   at or before the origin, never for a line that is apart.
8. THE WALL AND THE GO (`real_time_feed.py`). Can the program, as written, open an old calculation, or run on a trade day
   other than the two build days without a go, or run the trader's mode without one, or run more times than its go allows?
   What does importing the package load into the process (`root.fitting_walk`, `root.look_ahead`, `root.swing_fitting`,
   `root.tape`), and does any of that open a file at import? Is trade day 2023-10-18 refused before anything is read?
   THE TRADER'S MODE WAS WRITTEN AND NEVER RUN: read it line by line against the stack trader's `tick`, `_call`, `read`,
   `_offer` and `_close` and against how the walk lays the three placed layers on a `Tick`: would the trader, handed these
   ticks, read what it read in the first paper run? Is `tools/decider/stack_trader.py` unchanged?
9. THE COMPARE (`real_time_compare.py`). Does it fold, cap, sample or count in place of showing any difference? Can it
   report "no difference" while rows are missing on either side? Is the match of calls (line, tick, way, order inside the
   tick) sound where two calls of one line share a tick? Part (b), the trades, was written and never run: read it.
10. THE CUT TAPE. Does it test what his rule (the leakage gate before any backtest) wants of this program: that nothing
    handed up to a row depends on rows after it? What does it not test?
11. HIS STANDING RULES, in the new code: no fee, fill, slippage, cost or mid price anywhere; trade day never clock day;
    rows outside the trade day used only to seat the book; nothing made up, in a check either; `root/`, `crypto_ng/`,
    `tests/root/` and the existing files of `tools/` unchanged; nothing ranked, averaged or pooled.
12. WHAT THE TEST CAN AND CANNOT SHOW, said so the result is not read for more than it is; and whether the three steps, as
    the feed's modes are written, are the three steps of the plan's section F.

## Your report

First line exactly `# Reviewer run 1103`. Then: (A) MUST BE MENDED BEFORE THE TEST, numbered, each with file and line, what
is wrong, and what the mend is; (B) SHOULD BE MENDED, numbered the same way; (C) the twelve answers by number; (D) what you
could not determine and why; (E) what you read, file by file with the lines, added up against `wc -l`; your tool count by
name, counted from your calls. If nothing must be mended, say so in one line and say what makes you sure. Write the report
once, only as the argument of the hand-back call.
"""
b = plans / "briefs-s50-20261227/run-1103.md"; assert not b.exists(); b.write_text(brief)

a96 = (plans / "briefs-s50-20261227/run-1096.md").read_text()
print("1096 brief:", len(a96), "characters;", a96.count("1095"), "mentions of 1095;", a96.count("1093"), "of 1093")
