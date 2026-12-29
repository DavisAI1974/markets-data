"""Fifty-first session: writes the common head of this session's briefs (the fiftieth's, with the lines of auditor runs 1106, 1108 and 1110 and this machine),
the plans and briefs of builder run 1111 (the join of the widening) and auditor run 1112, his two words into the decisions file, and the ledger's line. Run once."""
import json, pathlib
U = pathlib.Path(__file__).resolve().parents[2]
PAPER = U / "paper-trading-20261123"
OLD = PAPER / "run-plans" / "briefs-s50-20261227"
NEW = PAPER / "run-plans" / "briefs-s51-20261229"
NEW.mkdir(exist_ok=True)
P = "/home/user/markets-data/tasks/family-research-20261022/research-union-current"
SESSION = "session_017eY1WQrRpDxbipCkWxqFjF"

old = OLD.joinpath("head.md").read_text().rstrip("\n").split("\n")
first = ("# The common head of the fifty-first session's briefs (2026-12-29 UTC). Every brief of this session carries these rules; they are the fiftieth session's head, "
         "word for word below its first line, and then the lines of auditor runs 1106, 1108 and 1110 and the line on this session's machine. WHERE AN OLDER LINE NAMES A FOLDER OF "
         "AN OLDER MACHINE (`/home/user/out/s50/...`, `/home/user/out/r1101/...`, `/home/user/out/test-20231002`, the side working copies), THE LAST LINE OF THIS HEAD STANDS.")
added = [
"- ADDED FROM AUDITOR RUNS 1106, 1108 AND 1110 (2026-12-27 UTC), for every run from 1111 on: (1) A RESULT SAVED AS \"Output too large\" is read back by its parts or named as unread in the hand-back, by file and lines; a read cut by `head`, `cut` or a filter is named the same way. (2) A RUN SCRIPT THAT PASSES `--basetemp` MAKES ITS PARENT FOLDER FIRST (`mkdir -p`): the missing folder cost two failed check runs. (3) A CHAIN OF LONG CHECKS STOPS AT ITS FIRST RED ONE (each step's exit code is tested before the next starts), so a red is not waited on for half an hour. (4) EVERY inline `python3` of a build run carries `PYTHONDONTWRITEBYTECODE=1`, runs under `peak`, and takes the lock on its first run. (5) A builder's token limit allows for the `CLAUDE.md` (about 70,000 characters) that a first Read under a working copy of Markets attaches to every later reply. (6) A tool count in a hand-back is counted from the calls (run 1107 said 44; its transcript has 43). (7) A hand-back's counts by group add up to its total, or it says they were not reconciled. (8) FOR THE MAIN SESSION: a note to a running agent quotes only the user's own words in quotation marks and is weighed against its cost (answering one re-wrote 281,741 tokens to cache); a launch message does not say nothing else is running when more runs are about to start; a main-session script that reads stored tables or run results runs under `peak`.",
"- THE MACHINE OF THE FIFTY-FIRST SESSION (it replaces every older line on a machine): 16,087 MB, 4 cores. The working copies are `/home/user/Markets` (whole, with `artifacts/`; tip `aef7d72` when the session began), `/home/user/markets-data` and `/home/user/paper-trading-platform` (tip `7cf28a1`), all on `claude/vigilant-fermat-km9xtf`. THERE ARE NO BYTE COPIES of the programs on this machine: a program is read in the working copy (the first Read there attaches `CLAUDE.md`). `/home/user/out/bin/peak` IS MADE (it prints `PEAK seconds= mb= rc=`). THE TWO BUILD DAYS ARE UNPACKED: `/home/user/out/rows/2023-10-03` and `/home/user/out/rows/2023-10-17` (also `20231003`, `20231017`; `root-rows-20231003` at `b0c7be8`, `root-rows-20231017` at `9a7fc2e`); THEIR WALLS (links to the row files and book picture files only; read, never written): `/home/user/out/s51/wall/20231003` and `/home/user/out/s51/wall/20231017`. TRADE DAY 2023-10-02 IS NOT UNPACKED AND IS NOT OPENED BY ANY BUILD RUN, REVIEW OR AUDIT (the widened version is held to it afterwards by the main session): not `/home/user/planes.git` in any way, not `/home/user/markets-data/paper-trading/test-of-the-real-time-root-on-trade-day-20231002-20261227/`, not the first paper run's folder. NOTHING OF TRADE DAYS 2023-10-18 AND 2023-10-16. The heavy lock is `/home/user/tmp-pytest/heavy.lock`, the second lock `/home/user/tmp-pytest/research.lock`. `ROOT_ROWS=/home/user/out/rows MARKETS_DATA=/home/user/markets-data`. MEASURED ON THE THREE TIPS OF THE WIDENING (one trade day; none is the joined tip): `tests/root_real_time/test_text.py` 1 s, 64 MB; `test_widening_1.py` 59 to 68 s, 1,883 MB at most; `test_widening_2.py` 52 to 62 s, 1,390 MB; `test_widening_3a.py` 85 to 107 s, 2,033 MB; `test_slices_1_2.py`, `test_slices_3_4.py`, `test_slice_5.py` up to 138 s and 2,118 MB; `tests/agent_program/test_real_time_feed.py` 638 to 673 s, 4,503 to 4,806 MB (BOTH LOCKS); `test_real_time_cut_tape.py` 452 to 535 s, 2,375 MB at most; a whole trade day of `facts-only` 144 to 191 s, 1,575 to 1,799 MB; `real_time_compare` 6 to 9 s, 967 MB at most. ON A TIP NOT YET MEASURED the first run of each check takes the heavy lock (`test_real_time_feed.py`: both). An AWS tool, and RunPod, Render, Supabase and GitHub tools, are offered by the session: NONE IS CALLED.",
]
NEW.joinpath("head.md").write_text("\n".join([first] + old[1:] + [""] + ["\n\n".join(added)]) + "\n")

common = dict(session=SESSION, written_before_the_run_started=True, max_sub_agents=0, max_concurrent_workers=1, max_retries=0, max_graph_writes=0,
              max_graph_writes_is="writes into the real graph of markets-data",
              max_tokens_is="the transcript's sum (every model reply's usage record, cache reads included), by the rule of the forty-first session's audit")
plan_1111 = dict(run=1111, agent="builder", model="sonnet (the builder's agent file)",
    task="The widening of the real-time ROOT (entry N-28): THE JOIN of its three parts on Markets aef7d72 (W1): the kept patches of W2 (builder run 1107, 6e02c02) and W3a (builder run 1109, ac9d486) brought onto it and every conflict settled; the ten older members and the 57 laid on the rows of every kind of call; the small mends found; then on each of trade days 2023-10-03 and 2023-10-17 every check file once, one facts-only run over the whole trade day and its compare; no trader is built and no trade is made",
    max_model_calls=200, max_tool_calls=200, max_tokens=40000000, max_wall_clock_s=14400,
    max_retries_is="the same command run again after it failed; a script or check of the run's own that it changed and ran again is not counted as a retry and is said in the hand-back",
    on_reaching_a_limit="each figure is reported against and the run goes on to its end (Greg, 2026-11-30: a limit is gone through, not stopped at); a check that fails twice for the same cause is handed back with the cause",
    note="it writes only under /home/user/Markets: root_real_time/, tests/root_real_time/, tools/decider/real_time_feed.py and real_time_compare.py, tests/agent_program/test_real_time_*.py; ONE commit on the session's branch after every check is green, no push; root/, crypto_ng/, tests/root/, every other file of tools/ and the platform are not changed; nothing of trade days 2023-10-02, 2023-10-18 or 2023-10-16; NO TRADER IS BUILT, NO GO FILE OUTSIDE A CHECK'S SCRATCH, NO PAPER RUN; its scratch under /home/user/out/r1111/scratch (deleted at its end), its outputs under /home/user/out/r1111/outputs (left)",
    tickets=["48", "50", "38"], **common)
plan_1112 = dict(run=1112, agent="frankie-performance-auditor", model="sonnet (the auditor's agent file)",
    task="the fifty-first session's audit of builder run 1111 (the join of the widening of the real-time ROOT), in its own block against its own plan; then the main session since the session began",
    max_model_calls=90, max_tool_calls=90, max_tokens=10000000, max_wall_clock_s=3600,
    on_reaching_a_limit="each figure is reported against and the audit goes on to its end",
    note="inspection commands only; never prints a transcript; nothing averaged or totalled across runs; its own scripts only count and search transcripts or read git (under 100 MB): no lock; it runs no check and no program of ours; its scratch files under /home/user/out/a1112 only, the folder deleted at its end",
    tickets=["03b"], **common)
for p in (plan_1111, plan_1112):
    (PAPER / "run-plans" / f"run-{p['run']}.json").write_text(json.dumps(p, indent=1, ensure_ascii=False) + "\n")

brief_1111 = f"""# Brief of builder run 1111 (Sonnet): THE WIDENING OF THE REAL-TIME ROOT, THE JOIN of its three parts

You are the builder. You build to a settled plan and run its checks. Read first, whole: this brief; the common head
`{P}/paper-trading-20261123/run-plans/briefs-s51-20261229/head.md` (its rules hold for you, every one; its LAST line says what this machine holds); your limits
`{P}/paper-trading-20261123/run-plans/run-1111.json`; THE PLAN OF THE WIDENING, whole (50 lines):
`{P}/the-real-time-calculations-s50/PLAN_THE_WIDENING_OF_THE_REAL_TIME_ROOT_20261227.md`; THE THREE HAND-BACKS OF THE PARTS YOU JOIN, each whole (209, 231 and 185 lines; each
lists every hunk its builder changed in a shared file and what the others must keep): `{P}/paper-trading-20261123/builder-20261124/BUILDER_RUN_1105_THE_WIDENING_OF_THE_REAL_TIME_ROOT_W1_EVERY_WAY_OUT_EVERY_KIND_OF_LINE_AND_THE_MENDS.md`,
`BUILDER_RUN_1107_THE_WIDENING_OF_THE_REAL_TIME_ROOT_W2_EVERY_FORM_OF_THE_COUNT.md`, `BUILDER_RUN_1109_THE_WIDENING_OF_THE_REAL_TIME_ROOT_W3A_THE_57_MEMBERS_THAT_ARE_NOT_FORMS_OF_THE_COUNT.md` (the same folder).
You make the join and nothing else. Where this brief, the plan and the stored programs differ, THE STORED PROGRAM STANDS for what a value is; say the difference in your hand-back.

Greg, 2026-12-27: "no possible layer or strategy gets dropped. Everything should be available and the agents decide which to chose". Greg, 2026-12-29, to the question
whether the join is started: "Yes go ahead with the join, thinking is down".

## What stands today

THE WIDENING WAS BUILT IN THREE PARTS BY THREE BUILDERS SIDE BY SIDE, each on Markets `1921307`, each equal to the stored layers on both build days for what it makes:
- W1 (run 1105) is THE TIP OF YOUR WORKING COPY, `/home/user/Markets` at `aef7d72`: all ten ways out for every kind of line, a row of `stack-lines` for every kind of call of
  both lines, the five plain columns of `stack-calls`, the mends B1 to B10 and B12.
- W2 (run 1107, commit `6e02c02`): all 51 forms of the count on every row of `stack-calls`, both lines. Kept as
  `{P}/scratch-kept-s50-20261227/main-session/widening/not-yet-joined/W2-builder-1107-6e02c02-on-1921307.patch`.
- W3a (run 1109, commit `ac9d486`): the 57 members that are not made from the forms of the count. Kept as `W3a-builder-1109-ac9d486-on-1921307.patch` in the same folder.
NO OTHER BUILDER IS WORKING NOW; the main session writes nothing under `/home/user/Markets` while you run and runs no heavy check.

## J1. Bring W2, then W3a, onto the tip, and settle every conflict

Apply each patch to the working copy and the index WITHOUT COMMITTING (`git apply --3way --index <the patch>`; the patches' base blobs are in the repository), W2 first, settle
its conflicts, then W3a. If you use `git am -3` instead, end with `git reset --soft aef7d72` before any check: THE ONE COMMIT IS MADE AFTER EVERY CHECK IS GREEN. Never abort:
every conflict is settled. KNOWN FROM `git merge-tree`: W2 conflicts with W1 in `root_real_time/calls.py`, `tools/decider/real_time_compare.py` and
`tools/decider/real_time_feed.py`; W3a conflicts with W1 in `root_real_time/door.py`, `tests/root_real_time/test_text.py` and `tools/decider/real_time_feed.py`, and with W2 in
`tools/decider/real_time_feed.py`. A file that applies cleanly can still be wrong after the join (`tests/root_real_time/test_slices_1_2.py` and `test_slices_3_4.py` were
changed by more than one part): read every file two parts touched.

HOW A HUNK IS SETTLED: find why each side changed it (the three hand-backs, the commit messages, the lines themselves); KEEP BOTH INTENTS; where they cannot both stand, the
one that makes the value the stored layer holds stands, and you say the choice in your hand-back. INVENT NO NEW BEHAVIOUR in a settled hunk. What each builder said the others
must keep:
- W2: "If run 1105 uses `calls.MADE` or `calls.HANDED_COUNTS`, the join breaks": W1 made line20's `the_mean_of_the_four_at_0_9` inside `calls.py` because the count member of
  a line20 call reads it; with `forms.py` every form is counted on both lines, so that special making is replaced by `forms.py` (the member still reads
  `call["counts"][form]`), and no name of `MADE` or `HANDED_COUNTS` is left anywhere. In `real_time_feed.py` `CALL_COLUMNS` holds W1's five plain columns AND `*COUNT_COLUMNS`.
  In `real_time_compare.py` W2 takes out the exclusion of the `flips_` columns on line20's rows (auditor run 1106: at `aef7d72` it is at about line 170, and the NOT MADE
  count left those columns out for line20): after the join no column is skipped by line, and the NOT MADE figures say so.
- W3a: `call["wide"]`, set in `call_made`, MUST STAY (the starts' last-call members read it); `Starts.earliest` and the changed `Low` of `starts.py` stay; in
  `real_time_feed.py` `LINE_COLUMNS` holds W1's ten `at_the_origin__` columns AND the `m__` columns of `WIDE`; `test_text.py`'s allowed names are the union of W1's and W3a's.

## J2. Every member made today on every stored row of `stack-lines`

W1 made a row of `stack-lines` for every kind of call (the flips and the calls that are not flips, of both lines). W3a made the 57's words for every call of every kind
(`call["wide_words"]`) but, on its own tip, laid them only on the rows that existed there; its hand-back: "Run 1105's join needs only
`call["words"].update(call["wide_words"])` for the new rows. The ten older members (`members.of_a_call`) still run only for the line60 flips" (that is of ITS tip: read what
W1's tip does with the ten on the new rows before you change anything). AFTER THE JOIN: every row of `stack-lines`, of every kind of line, carries the ten older members and
the 57, each equal to the stored column of that row. Each member stays its own column.

WHAT IS NOT YOURS: the 250 members made from the forms of the count (every `m__` name holding `flips_` or `count_`; the list is the key `w3b_of_the_count` of
`{P}/scratch-kept-s50-20261227/main-session/widening/members-split.json`). They are the next builders'. AFTER THE JOIN THE COMPARE'S NOT MADE MUST BE EXACTLY THIS: `stack-calls`
no column; `stack-closes` nothing; `stack-lines` those 250 columns and no other (say the count it gives and hold its names to that list by a script).

## J3. The small mends found by the audits

- `tests/agent_program/test_real_time_feed.py` lines 206-207 (of W2's and W1's tips; find them by a numbered read) still leave the `flips_` columns out for line20's rows: the
  check holds every form on both lines now.
- `tests/root_real_time/test_widening_2.py` and `test_widening_3a.py` were written when fewer rows were made: where one holds only the rows its own tip made, it now holds every
  stored row of its layer (30,659 and 28,593 rows of `stack-lines`; 7,158 and 6,413 of `stack-calls`). A CHECK IS NEVER MADE TO PASS BY ASSERTING LESS; asserting more is
  the join's work. Every changed assertion of an old check is said, with its removed lines.
- B11 (the wall checks names only) is NOT yours: leave it.

## What you may not do

No push, no fetch, no pull. NOTHING OF TRADE DAY 2023-10-02, 2023-10-18 or 2023-10-16 (the head's last line names the folders); `/home/user/planes.git` is not looked at in
any way. No AWS, RunPod, Render, Supabase or GitHub tool. NO TRADER IS BUILT AND NO TRADE IS MADE; no go file outside a check's own scratch; `real_time_feed` only on trade
days 2023-10-03 and 2023-10-17 and only in the modes that need no go there. `root/`, `crypto_ng/`, `tests/root/`, the platform checkout and every file of `tools/` but the
two programs ARE NOT CHANGED (`sha256sum tools/decider/stack_trader.py` stays `59adbf49deac0315be65722293f76c47141aab7d3488f19c1d6e8f114f500062`). No made-up number, not in a
check either. Your checks and programs print counts of rows, calls and differences, seconds and memory; no price result, no sum. A VALUE THAT CANNOT BE KNOWN AT ITS TICK AS
IT IS STORED is not made and not faked: name it with the stored statement and its numbered line; it is put to Greg.

## Checks, on each of the two trade days (`<N>` is the trade day without dashes: 20231003, then 20231017)

EVERYTHING BELOW IS STARTED BY ONE SCRIPT OF YOURS IN ONE BACKGROUND COMMAND, both trade days one after the other, after you have finished every read and edit you can; then
you end your reply and wait for its notice (no `sleep`, no polling, no look at an output before the notice). THE SCRIPT STOPS AT ITS FIRST RED STEP (it tests each step's exit
code) and writes which step. Each step runs under `/home/user/out/bin/peak` and the heavy lock (`flock /home/user/tmp-pytest/heavy.lock`; the joined tip is not measured),
`test_real_time_feed.py` under BOTH locks (`flock /home/user/tmp-pytest/heavy.lock flock /home/user/tmp-pytest/research.lock`); each writes its output to its own file under
`/home/user/out/r1111/outputs/` with its own `EXIT=` line and end time. `PYTHONDONTWRITEBYTECODE=1` on every python command; `RESEARCH_DAY=<N>`; pytest with
`--basetemp=/home/user/out/r1111/scratch/pt-<N>` (THE SCRIPT MAKES `/home/user/out/r1111/scratch` FIRST); `RT_RUNS=/home/user/out/r1111/outputs` and
`RT_SCRATCH=/home/user/out/r1111/scratch` for the cut tape (it reads this run's own facts). IN THIS ORDER on each trade day, the quick ones first so a red shows early:
1. `tests/root_real_time/test_text.py` (once, not per trade day).
2. ONE WHOLE-DAY RUN OF `facts-only`, no go: `python3 -m tools.decider.real_time_feed --rows /home/user/out/s51/wall/<N> --trade-day <YYYY-MM-DD> --from-ns <a> --to-ns <b>
   --expect-rows <c> --mode facts-only --out /home/user/out/r1111/outputs/facts-<N>` with, for 2023-10-03, `--from-ns 1696284000000000000 --to-ns 1696366800000000000
   --expect-rows 878671`, and for 2023-10-17, `--from-ns 1697493600000000000 --to-ns 1697576400000000000 --expect-rows 845246` (the kept headers of run 1105's runs; if the
   program refuses a figure, say so and take it from the program's own message). Then THE COMPARE: `python3 -m tools.decider.real_time_compare --run
   /home/user/out/r1111/outputs/facts-<N> --stored /home/user/out/rows/<N> --out /home/user/out/r1111/outputs/compare-<N>`. Every difference it writes is a finding you report
   whole; nothing is tuned to make one go away. THE SCRIPT DOES NOT STOP FOR A COMPARE THAT FOUND DIFFERENCES (Greg: "We won't stop the run for things like that unless it
   completely malfunctions"); it stops for a step that could not run.
3. `tests/root_real_time/test_widening_1.py`, `test_widening_2.py`, `test_widening_3a.py`, `test_slices_1_2.py`, `test_slices_3_4.py`, `test_slice_5.py`.
4. `tests/agent_program/test_real_time_feed.py` (both locks), then `tests/agent_program/test_real_time_cut_tape.py`.
THE WHOLE SCRIPT IS ABOUT 70 MINUTES. A step that ends red is read, mended ONCE where the cause is the join's own, and the script is run again FROM THAT STEP for the steps not
yet green (a mend that changes the package or a program runs every step again that reads it: say which you ran again and why); a check that fails twice for the same cause is
handed back with the cause.

## Commit and hand-back

ONE COMMIT, only after every step ended green in an EARLIER call on both trade days: `git add` your files by name (the patches' new files among them), `git commit`, subject
beginning `PROPOSED, NOT YET READ BY THE REVIEWER: ` and ending ` [skip ci]`, no model name in subject or body, the co-author line your own attribution reminder gives; the body
names builder runs 1107 (`6e02c02`) and 1109 (`ac9d486`) as the parts joined. No push. Delete `/home/user/out/r1111/scratch` at your end; leave the outputs.

Your hand-back's first line is exactly `# Builder run 1111`, written ONCE, only as the argument of the hand-back call. In this order: whether your context was compacted; how
each patch applied (the files that conflicted, and for EVERY settled hunk: file, lines, what each side had, what stands and why); what you changed beyond the two patches
(J2, J3), file by file; each check and run with its trade day, its counts and differences, seconds and memory, and its output's path; the compare's counts on each trade day,
its NOT MADE names held to the split's 250, and every difference whole; every value not made because it cannot be known at its tick; what was never exercised; every changed
assertion of an old check with its removed lines; anything in the plan, the hand-backs or this brief you found wrong; every read that came back cut, by file and lines; every
departure from the head; `git show --stat` of the commit and the path of a file holding the diff of the package and the two programs against `aef7d72` (write it to
`/home/user/out/r1111/outputs/diff-package-and-programs.diff`); your tool count, counted from your calls.
"""
NEW.joinpath("run-1111.md").write_text(brief_1111)

brief_1112 = f"""# Brief of performance auditor run 1112 (Sonnet): the fifty-first session's audit of builder run 1111 (the join of the widening), then the main session since the session began

Read first, whole: this brief; the common head `head.md` beside it (its LAST line says what this machine holds); then, of the standing brief
`{P}/paper-trading-20261123/BRIEF_STANDING_20261124.md`, the sections "Every agent" and "The performance auditor" and its LAST section. PAPER is that
`paper-trading-20261123` folder. Inspection commands only: you run no check, no test and no program of ours. No AWS tool and no other outside service. Nothing of trade days
2023-10-18, 2023-10-16 or 2023-10-02 is opened; `/home/user/planes.git` is not looked at in any way. Never print a transcript: count and search it by script
(`/home/user/out/bin/peak python3 -I ...`, your scripts under `/home/user/out/a1112` only, the folder deleted at your end; such a script takes no lock).
`export GIT_OPTIONAL_LOCKS=0` is the first line of every command. A line number you cite comes from a numbered read.

## Run 1111 (builder, Sonnet), one block headed `## Run 1111`

Its plan `run-plans/run-1111.json`, its brief `run-plans/briefs-s51-20261229/run-1111.md`, its line of `agent-runs.jsonl`, its kept transcript `transcripts/run-1111.jsonl.gz`
with the `.json` beside, its kept hand-back under `builder-20261124/` (the file named `BUILDER_RUN_1111_*`), its commit in `/home/user/Markets` (the launch message gives its
id; it stands on Markets `aef7d72`). SAY:
(a) its figures against each of its eight limits, from the transcript; whether its plan and brief were in git before its first user message; whether the line's figures are
    the transcript's; whether its context was compacted and whether its hand-back says so;
(b) every tool it called, by name with counts; whether it pushed, fetched or pulled; whether it called an outside service;
(c) WHAT IT WROTE: every file it created or changed (from its Write and Edit calls and from `git show --stat` of its commit): whether any lies outside
    `/home/user/Markets/root_real_time/`, `/home/user/Markets/tests/root_real_time/`, `tools/decider/real_time_feed.py`, `tools/decider/real_time_compare.py`,
    `tests/agent_program/test_real_time_*.py` and `/home/user/out/r1111/`; whether `root/`, `crypto_ng/`, `tests/root/`, any other file of `tools/` or the platform changed
    (`git -C /home/user/Markets diff --stat aef7d72 HEAD -- root crypto_ng tests/root tools`; the platform's `git status --short` and tip `7cf28a1`); `sha256sum` of
    `tools/decider/stack_trader.py` (it must be `59adbf49deac0315be65722293f76c47141aab7d3488f19c1d6e8f114f500062`); whether its commit is signed (`git cat-file -p <commit>`:
    a `gpgsig` line), its subject begins `PROPOSED, NOT YET READ BY THE REVIEWER: ` and ends ` [skip ci]`, and carries no model name but the co-author line; whether it made
    any commit before its checks were green (`git reflog` of the working copy);
(d) THE JOIN ITSELF, from git and no check: apply each kept patch (`scratch-kept-s50-20261227/main-session/widening/not-yet-joined/`) in a scratch worktree or read the
    builder's diff against `aef7d72`, and SAY, FOR EVERY FILE TWO PARTS TOUCHED, whether anything a part added is missing from the joined tip (print each line of a patch's
    added lines that the joined file does not hold, with what stands in its place), whether `MADE` or `HANDED_COUNTS` is named anywhere, whether `call["wide"]` and
    `Starts.earliest` stand, and whether the joined tip holds behaviour that is in none of the three parts and not in J2 or J3 of the brief; every settled hunk the hand-back
    lists against the diff;
(e) WHAT IT OPENED: whether any command or Read named a path of trade day 2023-10-02, 2023-10-18 or 2023-10-16 (search the transcript's tool inputs for `20231002`,
    `2023-10-02`, `20231018`, `2023-10-18`, `20231016`, `2023-10-16`, `test-of-the-real-time-root`, `first-paper-run` and `planes.git`; each hit with what the command did);
    whether it built `Trader`, wrote a go file outside its scratch, or ran `real_time_feed` in a mode or on a trade day that needs a go;
(f) THE ORDER OF CHECK AND COMMIT: each check and run (the command, the trade day, the lock it took, its `peak` figures, its EXIT line and end time from the output file
    under `/home/user/out/r1111/outputs/`), whether the chain stopped at a red step, and whether the commit came after every step it cites had ended green in an EARLIER call;
    whether a check was changed between a red and a green run and, if so, whether the change asserts less; FOR EVERY OLD CHECK FILE IT CHANGED print every REMOVED line of its
    diff against `aef7d72` (and, for `test_widening_2.py` and `test_widening_3a.py`, against the patch's own text) and say whether an assertion was taken out or made weaker
    and what holds the same thing now; how many times the same check failed for the same cause;
(g) THE TEXT RULE: `tests/root_real_time/test_text.py` and the package's import lines (`grep -n "^import\\|^from"` over `root_real_time/`): does any file of the package import
    `pyarrow`, `pathlib`, `os`, `root.tape`, or a function or class of `root/`; you report what stands there, you do not judge the design;
(h) WHAT ITS HAND-BACK SAYS AGAINST WHAT THE OUTPUTS SAY: each count it reports against the output file it names; the compare's NOT MADE names against the 250 names of the
    key `w3b_of_the_count` of `scratch-kept-s50-20261227/main-session/widening/members-split.json` (name by name: missing, extra); whether the kept file below its added first
    line equals the transcript's hand-back; whether it wrote its report once; its list of what was never exercised against its checks;
(i) its departures from the head (each with the call), and how its tokens were spent (replies, the share of cache reads, the largest results, the longest waits).

## The main session since the session began, one block headed `## The main session since the session began`

From git and the kept files (the main session's own transcript is searched by script, never printed). SAY, each with what shows it:
(1) whether the plans and briefs of runs 1111 and 1112 and the head were in git before run 1111's first message, and whether the head holds the lines of auditor runs 1106,
    1108 and 1110 (each of their WHAT CHANGES HOW WE WORK lines against the head and the ledger: taken, or where it went);
(2) whether the main session wrote into `/home/user/Markets` while the builder ran, and whether it pushed the builder's commit when the run ended;
(3) whether the main session ran a check, a test or a paper run, or called an outside service; which programs of ours it ran; every fetch it made and whether each named its
    branch; whether anything of trade day 2023-10-02, 2023-10-18 or 2023-10-16 was fetched or opened by it before the builder ended;
(4) what it read of the programs itself, and whether the ledger says so;
(5) every message of the user since the session began, with whether the decisions file holds it word for word and what the entry takes that his words do not say;
(6) whether anything is uncommitted in markets-data, and what of this session is only on the machine.

END WITH the lines of WHAT CHANGES HOW WE WORK, each one sentence, numbered, only what this record shows; then your own figures (tool calls counted from your calls). The
first line of your report is exactly `# Performance auditor run 1112`. Write the report once, only as the argument of the hand-back call.
"""
NEW.joinpath("run-1112.md").write_text(brief_1112)

decisions = U / "root-redesign-20261116" / "ROOT_GAMEPLAN_DECISIONS.md"
D = (
"- WHAT WAS LAID OUT TO HIM AFTER THE READING, AND HIS GO FOR THE JOIN (Greg, 2026-12-29 UTC, fifty-first session; his whole message): \"Yes go ahead with the join, thinking is down\". WHAT IT ANSWERS: the main session's question, \"Do you give the go for the join: the three auditors' lines into the common head, the fetch of trade days 2023-10-03 and 2023-10-17, and builder run 1111 with its audit?\", after it had laid out the join (one builder's short run on Markets `aef7d72` that brings W2's and W3a's patches onto W1, settles the conflicts, lays the ten older members and the 57 on every kind of call, mends the line20 `flips_` gap of the feed check, runs the check files once on the joined tip and makes one whole-day run of the calculations alone with its compare on each build day), what follows it (the 250 members by two builders side by side; one reviewer's read and its audit; the main session's run of the calculations alone on trade day 2023-10-02), and the two points that are his (the lock when builders work side by side; the settlement window). TAKEN AS: his go for exactly the three things the question names. NOT TAKEN AS: an answer on the lock or on the settlement window.\n"
"- \"AND GO FOR THE REST TOO\" (Greg, 2026-12-29 UTC, fifty-first session, while the join's brief was being written; his whole message: \"And go for the rest too\"). WHAT IT ANSWERS: the same message of the main session, whose part \"After the join\" names three things: the 250 members made from the forms of the count, cut in two builders side by side; one reviewer's read of the whole widening and its audit; the main session's own check of the widened version against trade day 2023-10-02 (calculations only, no trader, no trade, under a go file for that mode). TAKEN AS, HIS TO CORRECT: his go for those three, so the widening is carried to its end without stopping to ask at each step: builder runs for W3b each with its plan and brief in git first and each audited, the reviewer's read and its audit, what the reviewer says must be mended (each mend a builder's run, audited), and ONE run of the calculations alone and its compare on trade day 2023-10-02 under a go file that holds these words and allows that one mode once. NOT TAKEN AS, because his five words name none of them: an answer on the lock when builders work side by side (THE ONE HEAVY LOCK STAYS until he answers; the two builders of W3b queue their heavy checks behind it); an answer on the settlement window; a go for the run in which every piece is offered and an agent chooses, or for any run with a trader, a decider or orders; a word on trade day 2023-10-18 or 2023-10-16; anything to the trunk.\n"
)
decisions.write_text(decisions.read_text().rstrip("\n") + "\n" + D)

ledger = U / "WHAT_IS_DONE_AND_IS_NOT_DONE_AGAIN.md"
L = (
"- **FIFTY-FIRST SESSION: THE JOIN OF THE WIDENING IS STARTED ON HIS GO; THE TWO BUILD DAYS ARE ON THE MACHINE (2026-12-29 UTC).** His words: the decisions file, \"## Fifty-first session\" (the go for the join; \"And go for the rest too\"). SET UP ONCE, not again on this machine: the daily files of trade days 2023-10-03 and 2023-10-17 fetched by name into `/home/user/planes.git` (tips `b0c7be8`, `9a7fc2e`) and unpacked into `/home/user/out/rows/2023-10-03` and `2023-10-17` by the kept script `scratch-kept-s50-20261227/main-session/setup/fetch_build_days.sh` (its output of this session: `scratch-kept-s51-20261229/main-session/setup/fetch_build_days.out`); the walls `/home/user/out/s51/wall/20231003` and `20231017` (links to the row files and book picture files only); `/home/user/out/bin/peak` (the kept copy of the forty-fifth session's). TRADE DAY 2023-10-02 IS NOT UNPACKED and its branch in `/home/user/planes.git` is not opened. WRITTEN BEFORE ANY RUN STARTS (this commit; by `scratch-kept-s51-20261229/main-session/write_head_and_join_briefs.py`): the common head of this session's briefs `paper-trading-20261123/run-plans/briefs-s51-20261229/head.md` (the fiftieth's, with the lines of auditor runs 1106, 1108 and 1110 and this machine); the plans and briefs of builder run 1111 (THE JOIN: W2's and W3a's kept patches onto Markets `aef7d72`, every conflict settled, every member made today on every stored row of `stack-lines`, the small mends, then every check file once and one whole-day run of the calculations alone with its compare on each build day) and of auditor run 1112. WHAT THE JOIN'S RUNS CAN SHOW THAT IS NOT ALREADY SHOWN: that the three parts together equal the stored layers (each was shown only on its own tip). READ BY THE MAIN SESSION ITSELF for those briefs: the fiftieth session's head whole (59 lines); the sections WHAT CHANGES HOW WE WORK of `AUDIT_RUN_1106.md`, `1108`, `1110`; the plan and brief of runs 1107 and 1108 whole, as forms; the hand-backs of builder runs 1105, 1107 and 1109 whole (209, 231, 185 lines; each line cut at 1,500 characters: no line was longer by the reads' look, not counted); `keep_run.py` lines 1 to 60 and `line_run.py` 1 to 50; the first and last bytes of `checks-and-runs/builder-1105/run-facts-20231003.txt` and `run-compare-20231003.txt`, the keys of the two kept `real-time-header.json` of run 1105 and of `members-split.json`; OF THE PROGRAMS (Markets `aef7d72`): one numbered search of `tests/root_real_time/*.py` and the two `tests/agent_program/test_real_time_*.py` for `environ` and `/home/user/out`, one of `tools/decider/real_time_feed.py` and `real_time_compare.py` for `add_argument`, and `wc -l` of the package, the two programs and the check files; no body of a program read. BORROWED, a la carte, on his first line: the skill `mattpocock-skills:resolving-merge-conflicts` (its five steps are in the builder's brief, J1). THE NEXT FREE RUN NUMBER IS 1113.\n"
)
ledger.write_text(ledger.read_text().rstrip("\n") + "\n" + L)
print("written")
