"""Fifty-first session: writes the plans and briefs of builder run 1113 (W3b: the 250 members made from the forms of the count) and auditor run 1114. Run once."""
import json, pathlib
U = pathlib.Path(__file__).resolve().parents[2]
PAPER = U / "paper-trading-20261123"
NEW = PAPER / "run-plans" / "briefs-s51-20261229"
P = "/home/user/markets-data/tasks/family-research-20261022/research-union-current"
common = dict(session="session_017eY1WQrRpDxbipCkWxqFjF", written_before_the_run_started=True, max_sub_agents=0, max_concurrent_workers=1, max_retries=0, max_graph_writes=0,
              max_graph_writes_is="writes into the real graph of markets-data",
              max_tokens_is="the transcript's sum (every model reply's usage record, cache reads included), by the rule of the forty-first session's audit")
plan_1113 = dict(run=1113, agent="builder", model="sonnet (the builder's agent file)",
    task="The widening of the real-time ROOT (entry N-28), its last part W3b, on the joined tip of Markets: the 250 members of stack-lines that are made from the forms of the count (five families over the 51 forms, less the five made), on every row of stack-lines; on each of trade days 2023-10-03 and 2023-10-17 every check file once, one facts-only run over the whole trade day and its compare; no trader is built and no trade is made",
    max_model_calls=200, max_tool_calls=200, max_tokens=40000000, max_wall_clock_s=14400,
    max_retries_is="the same command run again after it failed; a script or check of the run's own that it changed and ran again is not counted as a retry and is said in the hand-back",
    on_reaching_a_limit="each figure is reported against and the run goes on to its end (Greg, 2026-11-30: a limit is gone through, not stopped at); a check that fails twice for the same cause is handed back with the cause",
    note="ONE BUILDER, NOT TWO SIDE BY SIDE: the 250 are five families that each repeat over the forms a member already made for one form, so cutting it in two would save nothing. It writes only under /home/user/Markets: root_real_time/, tests/root_real_time/, tools/decider/real_time_feed.py and real_time_compare.py, tests/agent_program/test_real_time_*.py; ONE commit on the session's branch after every check is green, no push; root/, crypto_ng/, tests/root/, every other file of tools/ and the platform are not changed; nothing of trade days 2023-10-02, 2023-10-18 or 2023-10-16; NO TRADER IS BUILT, NO GO FILE OUTSIDE A CHECK'S SCRATCH, NO PAPER RUN; its scratch under /home/user/out/r1113/scratch (deleted at its end), its outputs under /home/user/out/r1113/outputs (left)",
    tickets=["48", "50", "38"], **common)
plan_1114 = dict(run=1114, agent="frankie-performance-auditor", model="sonnet (the auditor's agent file)",
    task="the fifty-first session's audit of builder run 1113 (the widening of the real-time ROOT, W3b: the 250 members made from the forms of the count), in its own block against its own plan; then the main session since auditor run 1112's launch",
    max_model_calls=90, max_tool_calls=90, max_tokens=10000000, max_wall_clock_s=3600,
    on_reaching_a_limit="each figure is reported against and the audit goes on to its end",
    note="inspection commands only; never prints a transcript; nothing averaged or totalled across runs; its own scripts only count and search transcripts or read git (under 100 MB): no lock; it runs no check and no program of ours; its scratch files under /home/user/out/a1114 only, the folder deleted at its end",
    tickets=["03b"], **common)
for p in (plan_1113, plan_1114):
    (PAPER / "run-plans" / f"run-{p['run']}.json").write_text(json.dumps(p, indent=1, ensure_ascii=False) + "\n")

brief_1113 = f"""# Brief of builder run 1113 (Sonnet): THE WIDENING OF THE REAL-TIME ROOT, ITS LAST PART (W3b): the 250 members made from the forms of the count

You are the builder. You build to a settled plan and run its checks. Read first, whole: this brief; the common head
`{P}/paper-trading-20261123/run-plans/briefs-s51-20261229/head.md` (its rules hold for you, every one; its LAST line says what this machine holds); your limits
`{P}/paper-trading-20261123/run-plans/run-1113.json`; THE PLAN OF THE WIDENING, whole (50 lines):
`{P}/the-real-time-calculations-s50/PLAN_THE_WIDENING_OF_THE_REAL_TIME_ROOT_20261227.md`; THE HAND-BACK OF THE JOIN, whole (the launch message gives its file under
`{P}/paper-trading-20261123/builder-20261124/`, named `BUILDER_RUN_1111_*`); then, each whole by numbered reads, in the working copy `/home/user/Markets` (its tip is the
joined tip the launch message names): `root_real_time/members.py`, `forms.py`, `calls.py`, `wide.py`, `door.py`, `names.py`, `tools/decider/real_time_feed.py`,
`tests/root_real_time/test_widening_3a.py` (line counts by `wc -l`, yours to take). You build W3b and nothing else. Where this brief, the plan and the stored programs
differ, THE STORED PROGRAM STANDS for what a value is; say the difference in your hand-back.

Greg, 2026-12-27: "no possible layer or strategy gets dropped. Everything should be available and the agents decide which to chose"; "keep the pieces we're using in the
stacks also as individual pieces too so a builder can create new different stacks if needed or just to use as individual pieces if needed". Greg, 2026-12-29: "And go for
the rest too".

## What stands today

On the joined tip the real-time ROOT makes every row of the three stack layers and every column but 250: the `m__` members of `stack-lines` made from the forms of the count.
THE LIST OF THE 250, name by name: the key `w3b_of_the_count` of `{P}/scratch-kept-s50-20261227/main-session/widening/members-split.json` (read it by a script; it is the
measure). THEY ARE FIVE FAMILIES, each over the 51 forms of `root.swing_fitting.FORMS` (which `root_real_time/forms.py` now counts, every one, on both lines), less the five
members made today (the main session's count of the list):
- `m__flips_buying_less_selling_<form>` (51 of the 250)
- `m__count_with_less_against_<form>` (51)
- `m__count_at_the_origin_with_less_against_<form>` (50; `the_mean_of_the_four_at_0_9` is made today)
- `m__origin_line20_flips_with_less_against_<form>` (48; three forms are made today)
- `m__origin_line60_flips_with_less_against_<form>` (50; `the_mean_of_the_four_at_0_9` is made today)
`root_real_time/members.py` makes the five of today from a list of (line, form) pairs and one form (`START_COUNTS`, `CALL_FORM`): W3b is those members for EVERY form, and
the two families of the call's own count at the call. NO OTHER BUILDER IS WORKING NOW; the main session writes nothing under `/home/user/Markets` while you run.

## What to read of the stored programs (in the working copy; you change none)

EVERY LINE NUMBER BELOW IS A LINE THAT NAMES THE FAMILY, from the main session's one numbered search of `root/` at `aef7d72` (`root/` is not changed by the widening); the
statements around them are yours to find by numbered reads, one file a command:
- `root/swing_fitting.py`: 239 (the calls' columns `flips_buying_less_selling_<form>` and what they say), 334 and 354 (the starts' columns
  `origin_<line>_flips_with_less_against_<form>`), 897 (the call's counts made), 966 (the starts' counts at the origin made, the trade's way counted up); `FORMS` 81,
  `_count_form_said` 182, `_number` (find it: how a form's value is stored).
- `root/fitting_counts.py`: 255 to 257 (`count_with_less_against_<form>`: the call's way counted up, known at the call), 263 to 267
  (`count_at_the_origin_with_less_against_<form>`: at the call's origin), 278 to 285 (`count_form`), `NO_SIZE` 98, 620, 637, 656.
- `root/stack_layers.py`: how a member is laid on a row of `stack-lines` as a word, on which kinds of row, and the word where a table does not hold it (`lines_layer`; the
  known-at words 45 to 47; 185).
- `root/fitting_walk.py` 205 to 223 (`count_sign`, `last_side`, `count_reading`: how a count is read as a word).
A FORM'S MEMBER IS EMPTY WHERE THE STORED COLUMN IS EMPTY (the count member is empty on a call for which no way out is read; before a line's first flip), and holds the
stored word where the family is not of that kind of row: the stored layer is the measure of every word, on every row.

## W3b: make the 250

- MAKE, ON EVERY ROW OF `stack-lines` (the five kinds of start; the flips and the calls that are not flips of both lines), all 250 members, each as the stored layer holds
  it: the same word, the same emptiness, at the row's own tick. A member reads the counts as they stand at its origin or its call, carried forward: nothing walks back over
  the calls, nothing reads a later row.
- EACH MEMBER STAYS ITS OWN COLUMN, as stored: a stack reads any one of them alone. The list of the columns is ONE constant of the package, read by the feed and the compare
  from there, not typed again.
- THE FIVE MEMBERS MADE TODAY keep their names and values; they become five of the same families and are made by the same statements (no second way for one form).
- A VALUE THAT CANNOT BE KNOWN AT ITS TICK AS IT IS STORED is not made and not faked: name it with the stored statement and its numbered line, and list it as NOT MADE; it
  is put to Greg.
- THE COMPARE holds every one of the new columns to `stack-lines-<N>.parquet`, and the feed writes them into `real-time-stack-lines-<N>.parquet`. AFTER W3b THE COMPARE'S
  NOT MADE IS EMPTY IN ALL THREE LAYERS (say what it gives; a column still listed is a finding).

## What you may not do

No push, no fetch, no pull. NOTHING OF TRADE DAY 2023-10-02, 2023-10-18 or 2023-10-16 (the head's last line names the folders); `/home/user/planes.git` is not looked at in
any way. No AWS, RunPod, Render, Supabase or GitHub tool. NO TRADER IS BUILT AND NO TRADE IS MADE; no go file outside a check's own scratch; `real_time_feed` only on trade
days 2023-10-03 and 2023-10-17 and only in the modes that need no go there. `root/`, `crypto_ng/`, `tests/root/`, the platform checkout and every file of `tools/` but the
two programs ARE NOT CHANGED (`sha256sum tools/decider/stack_trader.py` stays `59adbf49deac0315be65722293f76c47141aab7d3488f19c1d6e8f114f500062`). No made-up number, not in a
check either. Your checks and programs print counts of rows, calls and differences, seconds and memory; no price result, no sum. A check is never made to pass by asserting
less.

## Checks, on each of the two trade days (`<N>` is the trade day without dashes: 20231003, then 20231017)

W3b-a. A NEW check file `tests/root_real_time/test_widening_3b.py`: every row of `stack-lines-<N>.parquet`, of every kind: all 250 columns, the same word in every one; no
  `m__` column of the stored layer is left unmade (the set of the made columns equals the stored layer's); the prefix check as in `test_widening_3a.py` (what is given up to
  a row equals what a run that stops there gives), the new columns among what is held.
W3b-b. The old check files green on your tip; an old assertion is changed only where your wider columns make it false, each changed line said with its removed lines.
W3b-c. ONE WHOLE-DAY RUN OF `facts-only` on each build day, no go, and THE COMPARE.
EVERYTHING IS STARTED BY ONE SCRIPT OF YOURS IN ONE BACKGROUND COMMAND, both trade days one after the other, after you have finished every read and edit you can; then you
end your reply and wait for its notice (no `sleep`, no polling, no look at an output before the notice). THE SCRIPT STOPS AT ITS FIRST RED STEP (it tests each step's exit
code) and writes which step; it does not stop for a compare that found differences, only for a step that could not run. Each step runs under `/home/user/out/bin/peak`
and the heavy lock (`flock /home/user/tmp-pytest/heavy.lock`), `test_real_time_feed.py` under BOTH locks (`flock /home/user/tmp-pytest/heavy.lock flock
/home/user/tmp-pytest/research.lock`); each writes its output to its own file under `/home/user/out/r1113/outputs/` with its own `EXIT=` line and end time.
`PYTHONDONTWRITEBYTECODE=1` on every python command; `RESEARCH_DAY=<N>`; pytest with `--basetemp=/home/user/out/r1113/scratch/pt-<N>` (THE SCRIPT MAKES
`/home/user/out/r1113/scratch` FIRST); `RT_RUNS=/home/user/out/r1113/outputs` and `RT_SCRATCH=/home/user/out/r1113/scratch` for the cut tape. THE JOIN'S OWN RUN SCRIPT IS
THE FORM (the launch message gives its path): the same steps in the same order, with `test_widening_3b.py` after `test_widening_3a.py`:
1. `tests/root_real_time/test_text.py` (once).
2. `python3 -m tools.decider.real_time_feed --rows /home/user/out/s51/wall/<N> --trade-day <YYYY-MM-DD> --from-ns <a> --to-ns <b> --expect-rows <c> --mode facts-only --out
   /home/user/out/r1113/outputs/facts-<N>` (2023-10-03: `--from-ns 1696284000000000000 --to-ns 1696366800000000000 --expect-rows 878671`; 2023-10-17: `--from-ns
   1697493600000000000 --to-ns 1697576400000000000 --expect-rows 845246`), then `python3 -m tools.decider.real_time_compare --run /home/user/out/r1113/outputs/facts-<N>
   --stored /home/user/out/rows/<N> --out /home/user/out/r1113/outputs/compare-<N>`.
3. `tests/root_real_time/test_widening_1.py`, `test_widening_2.py`, `test_widening_3a.py`, `test_widening_3b.py`, `test_slices_1_2.py`, `test_slices_3_4.py`, `test_slice_5.py`.
4. `tests/agent_program/test_real_time_feed.py` (both locks), then `tests/agent_program/test_real_time_cut_tape.py`.
THE WHOLE SCRIPT IS ABOUT 70 TO 80 MINUTES. A step that ends red is read, mended ONCE where the cause is yours, and the script is run again from that step (a mend that
changes the package or a program runs every step again that reads it: say which you ran again and why); a check that fails twice for the same cause is handed back with
the cause.

## Commit and hand-back

ONE COMMIT, only after every step ended green in an EARLIER call on both trade days: `git add` your files by name, `git commit`, subject beginning
`PROPOSED, NOT YET READ BY THE REVIEWER: ` and ending ` [skip ci]`, no model name in subject or body, the co-author line your own attribution reminder gives. No push.
Delete `/home/user/out/r1113/scratch` at your end; leave the outputs.

Your hand-back's first line is exactly `# Builder run 1113`, written ONCE, only as the argument of the hand-back call. In this order: whether your context was compacted;
what is built, file by file; for each of the five families: the stored statement it repeats (file and numbered line), on which kinds of row it holds a word and what it
holds elsewhere, and its count of columns (the five add up to 250, or you say they were not reconciled); each check and run with its trade day, its counts and
differences, seconds and memory, and its output's path; the compare's counts on each trade day, its NOT MADE in each layer, and every difference whole; every value not
made because it cannot be known at its tick; what was never exercised; every changed assertion of an old check with its removed lines; anything in the plan or this brief
you found wrong; every read that came back cut, by file and lines; every departure from the head; `git show --stat` of the commit and the path of a file holding the diff
of the package and the two programs against the joined tip (`/home/user/out/r1113/outputs/diff-package-and-programs.diff`); your tool count, counted from your calls.
"""
NEW.joinpath("run-1113.md").write_text(brief_1113)

b1112 = NEW.joinpath("run-1112.md").read_text()
brief_1114 = f"""# Brief of performance auditor run 1114 (Sonnet): the fifty-first session's audit of builder run 1113 (the widening, W3b: the 250 members made from the forms of the count), then the main session since auditor run 1112's launch

THIS BRIEF IS THE BRIEF OF AUDITOR RUN 1112 (`run-1112.md` beside it: read it whole first, with what it tells you to read), WITH THESE CHANGES, WHICH HOLD OVER IT WHERE THEY
DIFFER:
- Where it says run 1111, read run 1113 (its plan `run-plans/run-1113.json`, its brief `run-plans/briefs-s51-20261229/run-1113.md`, its kept transcript
  `transcripts/run-1113.jsonl.gz`, its hand-back `builder-20261124/BUILDER_RUN_1113_*`, its outputs `/home/user/out/r1113/outputs/`); where it says run 1112 or
  `/home/user/out/a1112`, read 1114 and `/home/user/out/a1114`; where it says `aef7d72` as the tip the builder stands on, read THE JOINED TIP (the launch message gives its
  id and the builder's commit). The first line of your report is exactly `# Performance auditor run 1114`; the builder's block is headed `## Run 1113`.
- Its section (d), THE JOIN ITSELF, IS NOT YOURS. IN ITS PLACE, (d) THE 250 MEMBERS, from git and the outputs and no check: the names of the columns the builder's one
  constant makes (read the package's text; do not import and run it) and the `m__` columns its compare lists as made and as NOT MADE, held NAME BY NAME to the key
  `w3b_of_the_count` of `scratch-kept-s50-20261227/main-session/widening/members-split.json` (missing, extra); whether the five members made before keep their names and
  whether a form is made in two ways; whether the hand-back's five family counts add up to 250; whether the compare's NOT MADE is empty in all three layers on both trade
  days; for each family, whether the stored statement the hand-back names stands at the numbered line it gives.
- Its section (h) holds the hand-back's counts against the outputs as written; the NOT MADE names are (d)'s.
- THE MAIN SESSION's block is headed `## The main session since auditor run 1112's launch` and covers: whether the plans and briefs of runs 1113 and 1114 were in git
  before run 1113's first message, and whether run 1113 started only after builder run 1111's commit was kept and pushed; whether the main session wrote into
  `/home/user/Markets` while the builder ran and pushed its commit when the run ended; whether it ran a check, a test or a paper run or called an outside service, and which
  programs of ours it ran; what it read of the programs itself and whether the ledger says so (it searched `root/` once for the five families' names and read
  `root_real_time/members.py` whole at `aef7d72` while builder run 1111 ran: is that in the ledger); every message of the user since auditor run 1112's launch against the
  decisions file; whether what auditor run 1112 found was taken; whether anything is uncommitted in markets-data.
"""
NEW.joinpath("run-1114.md").write_text(brief_1114)
print("written", len(brief_1113.split(chr(10))), len(brief_1114.split(chr(10))))
