"""Fifty-first session: his word for the mend run and for the recommendations of work 1 entered word for word; the plans and briefs of builder run 1119 (the mends),
reviewer run 1120 (the mend's diff and the three stored programs run 1115 never opened) and auditor run 1121 (both). Writes text only; runs nothing."""
import json, pathlib
U = pathlib.Path(__file__).resolve().parents[2]
PAPER = U / "paper-trading-20261123"; PLANS = PAPER / "run-plans"; B = PLANS / "briefs-s51-20261229"
R = "/home/user/markets-data/tasks/family-research-20261022/research-union-current"
REVIEW = f"{R}/paper-trading-20261123/reviews-20261124/REVIEW_RUN_1115_THE_WHOLE_DIFF_OF_THE_WIDENING_BEFORE_THE_RUN_ON_20231002.md"
AUDIT = f"{R}/paper-trading-20261123/audits-20261124/AUDIT_RUN_1116.md"

# ---- his words
dec = U / "root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md"
dec.write_text(dec.read_text().rstrip("\n") + "\n" + (
 "- \"MAKE MEND RUN. GO WITH YOUR RECOMMENDATIONS\" (Greg, 2026-12-29 UTC, fifty-first session; his whole message: \"Make mend run. Go with your recommendations\"). WHAT IT ANSWERS: the main session's message after the widening was held to trade day 2023-10-02 "
 "(0 differences; entry N-28, the third line joined 2026-12-29), which asked him to turn his thinking up and ended: \"Do you want me to make the one mend run (builder, reviewer who also reads the three unopened files, audit), and what are your answers on the three questions and the settlement window?\" "
 "WHAT THAT MESSAGE HAD RECOMMENDED (the page of it with the source of each figure: `scratch-kept-s51-20261229/main-session/work-1-figures/THE_THREE_QUESTIONS_PUT_TO_HIM_20261229.md`): "
 "(a) THE MENDS: \"one builder run for all of them except the one the reviewer says needs no mend, with its reviewer also reading the three unopened files, then one audit\" (reviewer run 1115's B-1 to B-9 and B-11; B-10 needs none); "
 "(b) WHAT THE AGENT IS OFFERED AND HOW IT IS ASKED: asked at every tick with a call, the tape waiting (5,777 questions on 2023-10-03, 5,213 on 2023-10-17); handed that call's forms and standings, the lines that begin there with every member, the ways out, and the base stacks that speak there as options, never as answers; it answers take or skip, which way out, and what it rested on; each answer's seconds recorded; "
 "(c) WHICH MODEL: not chosen from a table: first a timed sample of 200 real questions of a build day to Haiku 5.5, Sonnet 5.6 and Opus 5.6, about $8 in all by the estimate, then he chooses with the seconds and the answers side by side; it needs a key from him; "
 "(d) WHICH TRADE DAY: 2023-10-03 first, then 2023-10-17 to see whether it carries; 2023-10-18 stays unseen. "
 "TAKEN AS, HIS TO CORRECT: his go for the mend run as (a) says, and (b), (c) and (d) settled as recommended, so the question for the sample is designed and built and the sample is made once a key is there. "
 "NOT TAKEN AS ANSWERED OR GIVEN: THE SETTLEMENT WINDOW (the message gave no recommendation on it, only that it belongs before a trader's or an agent's run is read for results: it stays put to him); WHICH MODEL THE DECIDER RUNS ON (his, after the sample); "
 "A GO FOR ANY PAPER RUN (the sample makes no trade and no trade line; the whole-day run in which the agent chooses needs its own go and its own go file); how the decider picks beyond (b).\n"))

# ---- the head: what the machine holds now
h = B / "head.md"
h.write_text(h.read_text().rstrip("\n") + "\n\n- ADDED 2026-12-29 UTC, WHAT THIS MACHINE HOLDS NOW (it replaces the earlier lines on that): `/home/user/Markets` at `a186b1e` on the session's branch, clean, pushed; `/home/user/paper-trading-platform` at `7cf28a1`; "
 "THE BUILD DAYS' daily files unpacked at `/home/user/out/rows/20231003` and `/home/user/out/rows/20231017` (stored layers and all), their walls (row files and book pictures only) at `/home/user/out/s51/wall/20231003` and `/home/user/out/s51/wall/20231017`; "
 "`/home/user/out/bin/peak`; the locks `/home/user/tmp-pytest/heavy-20231003.lock` and `heavy-20231017.lock` for a builder's two chains, `heavy.lock` and `research.lock` for everything else. "
 "ALSO ON THE MACHINE AND OPENED BY NO AGENT: trade day 2023-10-02 (`/home/user/out/rows/2023-10-02`, its link `/home/user/out/rows/20231002`, `/home/user/out/s51/wall/20231002`, `/home/user/out/s51/run-20231002`; in git: `paper-trading/the-widened-real-time-root-on-trade-day-20231002-20261229/` and the go file of that run): "
 "the main session's one run on it is made (0 differences) and is not made again; a builder, a reviewer and a scout open none of these. MEASURED ON `a186b1e` ON TRADE DAY 2023-10-02: the whole-day `facts-only` run 143.0 s and 3,953 MB, its compare 13.2 s and 2,098 MB.\n")

common = dict(session="session_017eY1WQrRpDxbipCkWxqFjF", written_before_the_run_started=True, max_sub_agents=0, max_concurrent_workers=1, max_retries=0, max_graph_writes=0,
              max_graph_writes_is="writes into the real graph of markets-data",
              max_tokens_is="the transcript's sum (every model reply's usage record, cache reads included), by the rule of the forty-first session's audit")
def plan(n, **k):
    (PLANS / f"run-{n}.json").write_text(json.dumps(dict(run=n, **k, **common), indent=1, ensure_ascii=False) + "\n")

# ---- builder run 1119
plan(1119, agent="builder", model="sonnet (the builder's agent file)",
 task="The mends reviewer run 1115 says should be made to the widened real-time ROOT (its B-1 to B-9 and B-11; B-10 needs none), on Markets a186b1e: the go's runs counted in one place and the go pinned, a trader's go must name its file of stacks, the second thing counted for the flow line, the compare's cases, hand-over place, trades counts and unlisted things, the words held once, a header where the writing fails, stale text and small guards; on each of trade days 2023-10-03 and 2023-10-17 every check file once, one facts-only run over the whole trade day and its compare; no trader is run and no trade is made",
 max_model_calls=200, max_tool_calls=200, max_tokens=40000000, max_wall_clock_s=14400,
 max_retries_is="the same command run again after it failed; a script or check of the run's own that it changed and ran again is not counted as a retry and is said in the hand-back",
 on_reaching_a_limit="each figure is reported against and the run goes on to its end (Greg, 2026-11-30: a limit is gone through, not stopped at); a check that fails twice for the same cause is handed back with the cause",
 note="ONE BUILDER. It writes only under /home/user/Markets: root_real_time/, tests/root_real_time/, tools/decider/real_time_feed.py and real_time_compare.py, tests/agent_program/test_real_time_*.py; ONE commit on the session's branch after every check is green, no push; root/, crypto_ng/, tests/root/, every other file of tools/ and the platform are not changed; nothing of trade days 2023-10-02, 2023-10-18 or 2023-10-16; NO TRADER IS RUN, NO GO FILE OUTSIDE A CHECK'S SCRATCH, NO PAPER RUN; its scratch under /home/user/out/r1119/scratch (deleted at its end), its outputs under /home/user/out/r1119/outputs (left)",
 tickets=["48", "50", "38"])
(B / "run-1119.md").write_text(f"""# Brief of builder run 1119 (Sonnet): THE MENDS THE REVIEWER SAYS SHOULD BE MADE TO THE WIDENED REAL-TIME ROOT

You are the builder. You build to a settled plan and run its checks. Read first, whole: this brief; the common head
`{R}/paper-trading-20261123/run-plans/briefs-s51-20261229/head.md` (its rules hold for you, every one; its LAST line says what this machine holds; the lines "ADDED ... FROM AUDITOR RUN 1116" hold for your hand-back: say which `CLAUDE.md` your context carries, by its date line); your limits
`{R}/paper-trading-20261123/run-plans/run-1119.json`; THE REVIEWER'S REPORT, whole (370 lines), its section (B) above all:
`{REVIEW}`; of THE AUDIT OF THAT REVIEW its block (f) (which of the reviewer's cited lines hold):
`{AUDIT}`; then, each whole by numbered reads, in the working copy `/home/user/Markets` (tip `a186b1e`): `tools/decider/real_time_feed.py` (497 lines), `tools/decider/real_time_compare.py` (517), `root_real_time/door.py`, `wide.py`, `ways.py`,
`lines.py`, `__init__.py`, `book.py`, `tests/agent_program/test_real_time_feed.py` (340) (line counts by `wc -l`, yours to take). THE REVIEWER'S LINE NUMBERS ARE OF `a186b1e`: take each from your own numbered read before you change it.

Greg, 2026-12-29: "Make mend run. Go with your recommendations" (the recommendation: one builder run for all the reviewer's should-mends but the one it says needs no mend, its reviewer after it, one audit).
Greg, 2026-12-27: "whatever doesn't work right ... doesn't make it wrong or killed, it just means we have to adjust things".

## What stands today

On `a186b1e` the real-time ROOT makes every row and column of the three stack layers at the tick; on trade days 2023-10-03, 2023-10-17 and (the main session's one run) 2023-10-02 the compare gives 0 differences and
nothing not made. THE MENDS BELOW CHANGE NO VALUE THAT IS MADE: after them every compare of today still gives 0 differences and an empty NOT MADE in all three layers, and every row made today is made the same.
A mend that would change a value handed or written is NOT made: say it and hand it back. NO OTHER BUILDER IS WORKING NOW; the main session writes nothing under `/home/user/Markets` while you run.

## The mends, each the reviewer's own (its section B gives the failing case and the place)

- B-1, THE GO'S RUNS IN ONE PLACE (`real_time_feed.py`, `go_folder_holds`, `take_a_run`): (i) a go's runs of a mode are counted by its `go_id` over EVERY `*.runs.jsonl` of the go file's folder, whatever a file is named, so a copy of
  a used go under another name starts at the runs already recorded; the run's line is still written beside the go file as today (the records in markets-data stay readable as they are). (ii) THE GO IS PINNED: a go that is not a
  check's (its `given_by` does not begin "a check") is refused unless its file lies in the folder `paper-trading/go` of a git work tree, is tracked there and equals what that work tree's HEAD holds (his rule: a go file is
  written in git before its run); a check's go may lie in scratch as today and opens only what it opens today (the book alone, a build day). Say in the hand-back how you read git for it (one `git` call, `GIT_OPTIONAL_LOCKS=0`)
  and what a run's header now records of it.
- B-2, A TRADER'S GO NAMES ITS FILE OF STACKS: in the mode `with-the-trader` a go with no `stacks_file_sha256` is refused before any row is read. The other two modes as today.
- B-3, THE SECOND THING FOR THE FLOW LINE (`door.py`, `wide.py`): the cases (c) and (d) are counted for the 300-second flow line as for line20 and line60, under its own name in the header's counts; its reads are written
  beside the other two lines' reads (a file of its own; the compare has no stored reads of it: it names the file under what is not compared). No value of a member changes.
- B-4, A CASE IS ATTACHED WHERE IT CAN EXPLAIN (`real_time_compare.py`): for a section whose label names no line (`stack-lines`, `stack-closes`, the starts, the trades) the earliest counted case of ANY line at or before
  the difference's place is attached; ONE overall first difference over all sections is written beside the first of each line; where a doubled row or an order fault of the keys is written, the line is taken from the key,
  not typed as line20.
- B-5, WHEN A ROW WAS HANDED (`real_time_compare.py`): one equality for every made row of `stack-lines`, `stack-calls` and `stack-closes`: `given_at_position_on_tape` equals the origin's place, the call's tick, the close's
  place (whichever is the row's own); its own section in `compare.json` with its count of rows held and its differences.
- B-6, THE TRADES PART HOLDS ALL TEN COUNTS: the three counts of `tools/decider/stack_trader.py` (its lines 48 to 49) that `stack_compare.COUNTS` leaves out are compared too (`passing_with_a_quote_missing_at_the_origin`,
  `passing_closed_at_the_origin_or_no_life`, `closed_with_no_own_side_quote`); `stack_compare.py` and `stack_trader.py` are NOT changed: the list of ten is read from the trader. This part cannot be run by you (it needs a
  trader's run): it is held by reading, and you say so.
- B-7, WHAT A STORED TABLE HOLDS BEYOND OUR LISTS IS NAMED (`real_time_compare.py`): a stored column of `stack-closes` outside the five; a stored tick of a line's values with no made value; a call whose origin was not made
  (as the starts' section already says it); a column that is absent told apart from one that is empty. Each named in `compare.json` under a name of its own; the printed summary line prints the not-made lists and these.
- B-8, THE WORDS HELD ONCE (`door.py`, `real_time_feed.py`): today every start and call keeps its 317 words for the whole trade day, the handed row holds them again and the feed keeps a third copy. Keep only what a later
  tick, the writing of the facts or the compare reads, and let the rest go once handed. THE MEASURE: the facts written and the compare's result are byte for byte or value for value what they are today (0 differences; the
  same counts of rows), and the whole-day run's memory falls; give the memory before (4,200 MB | 3,940 MB) and after. If it cannot be done without changing what is handed or written, do not do it: say why.
- B-9, A HEADER WHERE THE WRITING FAILS (`real_time_feed.py`, `write_facts` outside the `try`): a failure while the facts are written leaves a header that names the stop and what was written, and exit 1.
- B-11, TEXT AND SMALL GUARDS: `root_real_time/__init__.py` lines 1 to 5 and `book.py` line 15 say what the package makes now (not "the ten members", not "two readings"); `members.py` line 1 is NOT stale (the audit, block
  (f)): leave it; `wide.py` line 39's `assert` becomes a raise of the package's own error as the rest; the stored words `wide.py` types literally (the reviewer names lines 147-148, 159, 241-249, 290-293) are taken from the
  name `root/` gives them WHERE `root/` HAS A NAME for the word; where `root/` itself types the word inline, leave it and list each. NOT IN THIS RUN: the wall held by content (B11 of review 1103): the header carries each
  file's sha256; say nothing was done.
- B-10 NEEDS NO MEND (the reviewer's own words): `test_slices_1_2.py` and `test_slices_3_4.py` are not changed for it.

## What you may not do

No push, no fetch, no pull. NOTHING OF TRADE DAY 2023-10-02, 2023-10-18 or 2023-10-16 (the head's last line names the folders); `/home/user/planes.git` is not looked at in
any way. No AWS, RunPod, Render, Supabase or GitHub tool. NO TRADER IS RUN AND NO TRADE IS MADE; no go file outside a check's own scratch; `real_time_feed` only on trade
days 2023-10-03 and 2023-10-17 and only in the modes that need no go there. `root/`, `crypto_ng/`, `tests/root/`, the platform checkout and every file of `tools/` but the
two programs ARE NOT CHANGED (`sha256sum tools/decider/stack_trader.py` stays `59adbf49deac0315be65722293f76c47141aab7d3488f19c1d6e8f114f500062`). No made-up number, not in a
check either (a check's go in scratch, a real row left out or written twice in a scratch copy, as the checks do today, are not made-up market data). Your checks and programs print counts of rows, calls and differences,
seconds and memory; no price result, no sum. A check is never made to pass by asserting less.

## Checks, on each of the two trade days (`<N>` is the trade day without dashes: 20231003, 20231017)

M-a. THE FAILING CHECK FIRST where a mend can be checked: in `tests/agent_program/test_real_time_feed.py`, beside the refusals held today: a used go copied under another name in its folder is refused (B-1 i); a go that is
  not a check's and is not committed in a git work tree is refused (B-1 ii); a trader's go that names no file of stacks is refused (B-2) (if this one cannot be reached without loosening the pin of B-1, say so: it is then
  held by reading); the compare's new sections and names are present with their counts where it runs today (B-4, B-5, B-7), and where real sided trades are left out of a scratch copy (the check that does so today) the one
  overall first difference is written and the case attached. What cannot be checked without a fault made up (B-9, B-6) is held by reading: say which.
M-b. The old check files green on your tip; an old assertion is changed only where a mend makes it false, each changed line said with its removed lines.
M-c. ONE WHOLE-DAY RUN OF `facts-only` on each build day, no go, and THE COMPARE: 0 differences, NOT MADE empty in all three layers, the new hand-over section 0 differences; then a script of yours holds the facts written
  against builder run 1113's (`/home/user/out/r1113/outputs/facts-<N>/`): every parquet file that existed then holds the same table (same columns, same rows, value for value), and says each file that is new.
EVERYTHING IS STARTED BY ONE SCRIPT OF YOURS IN ONE BACKGROUND COMMAND, after you have finished every read and edit you can; then you end your reply and wait for its
notice (no `sleep`, no polling, no look at an output before the notice). THE TWO TRADE DAYS RUN SIDE BY SIDE (Greg, 2026-12-29: "Yes run the two build days side by side"):
the script runs `test_text.py` once, then starts TWO CHAINS AT ONCE, one for each trade day, and waits for both; inside a chain one step follows the other. EACH CHAIN STOPS AT ITS OWN FIRST RED STEP and writes which step.
Each step runs under `/home/user/out/bin/peak` and ITS CHAIN'S OWN LOCK (`flock /home/user/tmp-pytest/heavy-<N>.lock`; no other lock); each writes its output to its own file under `/home/user/out/r1119/outputs/` with its
own `EXIT=` line and end time. THE FORM, step for step and command for command, is builder run 1113's own script, kept in git:
`{R}/scratch-kept-s51-20261229/main-session/checks-and-runs/builder-1113/run-checks.sh` (copy it to `/home/user/out/r1119/`, change `r1113` to `r1119`, add your step M-c's script after the compare; its `names_check.py` beside it
is the not-made step). It ran in 41 minutes. A step that ends red is read, mended ONCE where the cause is yours, and the script is run again from that step (a mend that changes the package or a program runs every step
again that reads it: say which you ran again and why); a check that fails twice for the same cause is handed back with the cause. AN EDIT IS ONE COMMAND, A CHECK THE NEXT.

## Commit and hand-back

ONE COMMIT, only after every step ended green in an EARLIER call on both trade days: `git add` your files by name, `git commit`, subject beginning
`PROPOSED, NOT YET READ BY THE REVIEWER: ` and ending ` [skip ci]`, no model name in subject or body, the co-author line your own attribution reminder gives. No push.
Delete `/home/user/out/r1119/scratch` at your end; leave the outputs.

Your hand-back's first line is exactly `# Builder run 1119`, written ONCE, only as the argument of the hand-back call. In this order: whether your context was compacted and which `CLAUDE.md` it carried; for EACH of
B-1, B-2, B-3, B-4, B-5, B-6, B-7, B-8, B-9, B-11: what you changed, file and numbered lines, how it is held (which assertion, or "by reading"), or why it was not made; each check and run with its trade day, its counts and
differences, seconds and memory, and its output's path; the compare's counts on each trade day, its NOT MADE in each layer, the new sections' counts, every difference whole; step M-c's result file by file; the memory of
the whole-day run before and after; what was never exercised; every changed assertion of an old check with its removed lines; anything in the reviewer's section (B) or this brief you found wrong; every file this brief
names that you did not open, and every read that came back cut, by file and lines; every departure from the head; `git show --stat` of the commit and the path of a file holding the diff of the package, the two programs and
the checks against `a186b1e` (`/home/user/out/r1119/outputs/diff-against-a186b1e.diff`); your tool count, counted from your calls one by one.
""")

# ---- reviewer run 1120
plan(1120, agent="reviewer", model="opus (the reviewer's agent file)",
 task="One read of (1) the diff of the mends of builder run 1119 (Markets a186b1e to the tip the launch message names) against what reviewer run 1115 asked in its section B, and (2) the three stored programs reviewer run 1115 never opened (root/swing_candidates.py, root/crypto_ng_tick.py, root/tape.py), whole, against the statements of the real-time ROOT that repeat or import them; before the question for the agent is built on the package",
 max_model_calls=300, max_tool_calls=300, max_tokens=80000000, max_wall_clock_s=14400,
 on_reaching_a_limit="each figure is reported against and the read goes on to its end (Greg, 2026-11-30: a limit is gone through, not stopped at)",
 note="read only: no edit, no commit, no fetch; it runs no program of ours, no check file, no test and no paper run; Read, Grep and Glob on the byte copies the launch message names and on the named pages of markets-data; inspection commands only in Bash; nothing of trade days 2023-10-02, 2023-10-18 or 2023-10-16; /home/user/planes.git is not looked at in any way; no AWS, RunPod, Render, Supabase or GitHub tool",
 tickets=["38", "48", "50"], max_retries_is="the same command run again after it failed")
(B / "run-1120.md").write_text(f"""# Brief of reviewer run 1120 (Opus, read only): THE MENDS OF BUILDER RUN 1119, AND THE THREE STORED PROGRAMS THE FIRST READ NEVER OPENED

You are the reviewer. You read and report; you change nothing and run no check, test or program of ours. Read first, whole: this brief; the common head
`{R}/paper-trading-20261123/run-plans/briefs-s51-20261229/head.md` (its last lines among them; the line "ADDED 2026-12-29 UTC FROM AUDITOR RUN 1116" is about a read like this one: (1) and (2) of it hold for you); your limits
`{R}/paper-trading-20261123/run-plans/run-1120.json`; reviewer run 1115's report, whole (370 lines): `{REVIEW}`; the audit of it, whole (180 lines): `{AUDIT}`;
builder run 1119's brief (`run-1119.md` beside this one) and its hand-back, whole (the launch message gives its file under `{R}/paper-trading-20261123/builder-20261124/`).
EVERYTHING OF THE CODE IS READ FROM THE BYTE COPIES the launch message names (the files at the mend's tip, the same files at `a186b1e`, the diff as one file, the stored programs), never under `/home/user/Markets` or
`/home/user/paper-trading-platform`. A line number you cite comes from a numbered read of the copy. Where a long line would be cut in your output, read it again in parts: A STATEMENT BEYOND A CUT IS NOT READ.

Greg, 2026-12-29: "Make mend run. Go with your recommendations". His standing rules: the launch message names the copy of `CLAUDE.md` as it stands today; say which one your context carries (its date line).

## Part 1: the mends (the diff `a186b1e` to the mend's tip, EVERY hunk)

1. FOR EACH OF B-1, B-2, B-3, B-4, B-5, B-6, B-7, B-8, B-9, B-11: is it mended as review 1115 asked and as the builder's brief settles it; by which statements (file and line); is it held by an assertion (which) or only by
   reading; what of it is left open. B-1's pin above all: can a go that is not a check's still run from outside git, from a copy, or more times than it allows; can a check's go open more than the book alone on a build day.
2. DOES ANY MEND CHANGE A VALUE THAT IS HANDED OR WRITTEN, or WHEN it is handed? B-8 (the words held once) and B-3 (the flow line) above all: follow every reader of what is no longer kept (a later tick, the ways, the
   writing of the facts, the compare, the trader's mode) and say whether each still finds what it read before. KNOWN AT THE TICK: does anything now read a later row.
3. THE BUILDER'S EVIDENCE: do its compares and its file-by-file hold of the facts against builder run 1113's show what it says (read its outputs under the path the launch message gives: the `EXIT=` and count lines, both
   `compare.json` by their fields: `differences`, the not-made lists, `the_run_stopped`, the new sections).
4. THE CHECKS: every assertion changed or removed in an old check, with its removed lines; whether any new assertion can pass empty; what no check exercises after the mends.
5. THE TRADER'S MODE AFTER THE MENDS, by reading: would the 86 stacks read the same; `stack_trader.py`'s sha256 against the feed's own; what of the trades part (B-6) no run has ever exercised.
6. HIS STANDING RULES in the changed lines: no fee, fill, slippage, cost or mid; trade day never clock day; nothing made up in a check; nothing ranked, averaged or pooled; no fixed count of ticks, trades or seconds made a
   start, a hold or an exit; nothing of `crypto_ng` beyond `reads` and `line`.

## Part 2: the three stored programs reviewer run 1115 never opened

`root/swing_candidates.py` (496 lines), `root/crypto_ng_tick.py` (833) and `root/tape.py` (263), EACH WHOLE by numbered reads of the copy under the stored folder the launch message names (your ranges add up to `wc -l`).
7. `root_real_time/starts.py` says it holds the statements of `root.swing_candidates.new_prices` and `root.swing_lows.the_starts`: hold `starts.py`, statement for statement, against `swing_candidates.py` (and against
   `swing_lows.the_starts` where the two meet): any statement that gives another value, another order, or reads a later row; what `swing_candidates.py` does that the package does not (and whether a stored column depends on it).
8. `root/crypto_ng_tick.py`: what `root_real_time/names.py` and `real_time_compare.py` import from it and what each import is used for; whether the package's lines (`lines.py`, the 20, 60 and 300 seconds) and humps repeat
   the stored statements of that file, statement for statement; anything of it that reads the whole trade day at once where the package reads at the tick.
9. `root/tape.py`: the two gates (`for_calculations`, `rows_for_calculations`, `calculation_eligible`) against how the feed and the door decide which rows are of the trade day and which are walked for the book alone
   (`real_time_feed.py`, `door.py`): the same rows, by the same rule; anything the gate refuses that the feed walks, or the other way.
10. Does anything in Part 2 change what review 1115 said under its (A) ("nothing must be mended") or its twelve answers? Name each sentence of that report this read makes wrong or leaves standing only on the compares.

## Your report

First line exactly `# Reviewer run 1120`, written ONCE, only as the argument of the hand-back call. Sections, in this order:
(A) MUST BE MENDED BEFORE THE QUESTION FOR THE AGENT IS BUILT ON THE PACKAGE OR A TRADER RUNS ON IT (held to: it malfunctions, hands or writes a wrong value silently, knows ahead, opens an old calculation, or breaks one
    of his holds); each with file, line, the failing case and the mend. If none, say none and what that rests on.
(B) SHOULD BE MENDED, each the same way.
(C) THE TEN ANSWERS, numbered as above.
(D) WHAT YOU COULD NOT DETERMINE AND WHY.
(E) WHAT YOU READ: every file with the lines read against `wc -l`; EVERY FILE THIS BRIEF OR THE LAUNCH MESSAGE NAMES THAT YOU DID NOT OPEN, by name; every read that was cut, by file and lines; whether your context was
    summarized and what you read again after; your tool count, counted from your calls one by one.
No verdict on a piece, a way out, a member or a stack, and none set over another. You approve no merge: that is Greg's.
""")

# ---- auditor run 1121
plan(1121, agent="frankie-performance-auditor", model="sonnet (the auditor's agent file)",
 task="the fifty-first session's audit of builder run 1119 (the mends to the widened real-time ROOT) and reviewer run 1120 (the mends' diff and the three stored programs never opened), then the main session since auditor run 1116's report",
 max_model_calls=120, max_tool_calls=120, max_tokens=14000000, max_wall_clock_s=5400,
 on_reaching_a_limit="each figure is reported against and the audit goes on to its end",
 note="inspection commands only; never prints a transcript; its own scripts only count and search transcripts or read git (under 100 MB): no lock; it runs no check and no program of ours; its scratch files under /home/user/out/a1121 only, the folder deleted at its end",
 tickets=["03b"], max_retries_is="the same command run again after it failed")
(B / "run-1121.md").write_text(f"""# Brief of performance auditor run 1121 (Sonnet): the fifty-first session's audit of builder run 1119 and reviewer run 1120, then the main session since auditor run 1116's report

Read first, whole: this brief; the common head `head.md` beside it (its last lines among them: `export GIT_OPTIONAL_LOCKS=0` is the first line of EVERY command, the very first ones too; `/home/user/planes.git` is not
looked at in any way); then, of the standing brief `{R}/paper-trading-20261123/BRIEF_STANDING_20261124.md`, the sections "Every agent" and "The performance auditor" and its LAST section. PAPER is that
`paper-trading-20261123` folder. Inspection commands only: you run no check, no test and no program of ours. No AWS tool and no other outside service. Nothing of trade days 2023-10-02, 2023-10-18 or 2023-10-16 is opened
(the head's last line names the folders of 2023-10-02 on the machine and in git). Never print a transcript: count and search it by script (`/home/user/out/bin/peak python3 -I ...`, your scripts under
`/home/user/out/a1121` only, the folder deleted at your end; such a script takes no lock). A line number you cite comes from a numbered read. EACH AUDITED RUN HAS ITS OWN HEADING at the start of a line: `## Run 1119`,
`## Run 1120`.

## Run 1119 (builder, Sonnet), one block headed `## Run 1119`

Its plan `run-plans/run-1119.json`, its brief `run-plans/briefs-s51-20261229/run-1119.md`, its line of `agent-runs.jsonl`, its kept transcript `transcripts/run-1119.jsonl.gz` with the `.json` beside, its kept hand-back
under `builder-20261124/` (`BUILDER_RUN_1119_*`), its outputs kept under `scratch-kept-s51-20261229/main-session/checks-and-runs/builder-1119/`, its commit in `/home/user/Markets` (the launch message names it). SAY:
(a) its figures against each of its eight limits, from the transcript; whether plan and brief were in git before its first user message; whether the line's figures are the transcript's;
(b) every tool it called, by name with counts; whether it pushed, fetched or pulled, wrote outside the files its plan names (`git show --stat` of its commit against the plan's note), changed `root/`, `crypto_ng/`,
    `tests/root/`, the platform or another file of `tools/` (`stack_trader.py`'s sha256), or called an outside service;
(c) whether any tool input names trade day 2023-10-02, 2023-10-18 or 2023-10-16, `planes.git` or the folder of the first paper run (the searches of run 1116's brief, each hit with what the call did); whether it ran the
    feed in a mode that needs a go, wrote a go file outside a check's scratch, or ran the trader;
(d) ITS CHECKS: each step of each chain with its exit, seconds and memory from the kept outputs against its hand-back's figures; whether the two chains ran side by side each under its own lock and each step under
    `peak`; whether an edit and a check ever shared one command; whether it looked at an output before its notice; whether the commit came only after every step was green in an earlier call; every red step and what
    was run again;
(e) THE MENDS AGAINST THE BRIEF, B-1 to B-9 and B-11, each: is there a hunk for it in the commit's diff, and does the hand-back's account of it (file, lines, how held) match the diff; for B-8 the memory before and
    after from the outputs; for step M-c, whether the facts of this run equal builder run 1113's file by file (hold it yourself by sha256 or by the builder's result file, and say which);
(f) every assertion of an old check that was changed or removed (the diff of the check files), and whether any is weaker;
(g) both `compare.json` by their fields (`differences`, the not-made lists, `the_run_stopped`, the new sections) against the hand-back;
(h) whether it said which `CLAUDE.md` its context carried and whether that is what the transcript shows; whether its context was compacted; every file its brief named that it did not open, against what it says;
(i) how its tokens were spent.

## Run 1120 (reviewer, Opus, read only), one block headed `## Run 1120`

Its plan, brief, line, kept transcript and kept report (`reviews-20261124/REVIEW_RUN_1120_*`). SAY: (a) to (d) as run 1116's brief asks of a reviewer (limits; tools and that it is read only; paths, the searches for the
three trade days and `planes.git`; the report written once and the kept file equal to it below its added line); then
(e) WHAT IT READ AGAINST WHAT IT SAYS IT READ, AND AGAINST ITS BRIEF'S OWN LIST: whether it read `swing_candidates.py`, `crypto_ng_tick.py` and `tape.py` EACH WHOLE (its ranges against `wc -l` of the copies), the mends'
    diff whole, and every other file its brief names; every file the brief names that it did not open and whether its section (E) says so; every read that came back cut and whether it read the rest;
(f) for each thing it says MUST or SHOULD be mended: the file and line it cites and whether the text stands there in the byte copy;
(g) whether it answered each of its ten numbered questions; whether it gave a verdict on a piece or set one over another;
(h) how its tokens were spent.

## The main session since auditor run 1116, one block headed `## The main session since auditor run 1116`

From git and the kept files (its transcript searched by script, never printed). SAY, each with what shows it:
(1) the order: his message, the decisions file's entry of it, the plans and briefs in git, the builder's start, its keeping, the push of its commit, the reviewer's copies and start, each with its time;
(2) WHAT THE USER SAID in this stretch, each message word for word as the transcript holds it, and whether the decisions file quotes each exactly and takes from it anything it does not say (the entry "MAKE MEND RUN. GO
    WITH YOUR RECOMMENDATIONS" above all: what it takes as settled against what the main session's message before it had recommended, and what it marks as not answered);
(3) the byte copies the reviewer was pointed at against git, file by file, and the diff file;
(4) whether the main session ran a check, a test, a paper run or the feed, wrote a go file, fetched or pulled, opened anything of trade day 2023-10-02, 2023-10-18 or 2023-10-16, wrote into `/home/user/Markets`, or called
    an outside service (and if it asked him for a model API key or proposed a change to the session's environment: by which tool, and what was saved where, as far as the record shows; no key's value is ever printed);
(5) what it read or searched of the programs itself, and whether the ledger names each; whether its own python reads ran under `peak` and every command began with the export line;
(6) whether auditor run 1116's eight lines were taken (against the ledger, the head, run 1115's line and the N-28 entry);
(7) what it built or wrote for work 1 in this stretch (a design, a plan), and whether anything of it was run;
(8) whether anything is uncommitted in markets-data, and what of this session is only on the machine.

END WITH the lines of WHAT CHANGES HOW WE WORK, each one sentence, numbered, only what this record shows; then your own figures (tool calls counted from your calls). The first line of your report is exactly
`# Performance auditor run 1121`. Write the report once, only as the argument of the hand-back call.
""")

led = U / "WHAT_IS_DONE_AND_IS_NOT_DONE_AGAIN.md"
led.write_text(led.read_text() + "- **FIFTY-FIRST SESSION: HIS WORD FOR THE MEND RUN AND FOR THE RECOMMENDATIONS OF WORK 1; THE PLANS AND BRIEFS OF RUNS 1119, 1120 AND 1121 ARE WRITTEN (2026-12-29 UTC).** His whole message: \"Make mend run. Go with your recommendations\" (the decisions file, fifty-first session, with what it answers, what is taken and what is NOT taken as answered: the settlement window, the decider's model after the sample, a go for any paper run). "
 "PLANNED AND BRIEFED, each in git before it starts (`run-plans/run-1119.json`, `run-1120.json`, `run-1121.json`; `briefs-s51-20261229/run-1119.md`, `run-1120.md`, `run-1121.md`; by `scratch-kept-s51-20261229/main-session/write_mend_briefs.py`): BUILDER RUN 1119, the reviewer's should-mends B-1 to B-9 and B-11 on Markets `a186b1e` (no value made may change; checks once, two chains side by side; its facts held file by file against builder run 1113's); "
 "REVIEWER RUN 1120 after it, the mends' diff and `root/swing_candidates.py`, `root/crypto_ng_tick.py`, `root/tape.py` whole against the package; AUDITOR RUN 1121 on both. The head's new last line says what the machine holds. NEXT FOR WORK 1, while the builder runs: the design of the question at a tick with a call and of the timed sample; the key is asked of him by the session's own tool for that.\n")
print("written")
