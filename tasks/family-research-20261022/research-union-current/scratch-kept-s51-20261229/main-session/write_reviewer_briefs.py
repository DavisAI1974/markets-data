"""Fifty-first session: writes the plans and briefs of reviewer run 1115 (one read of the whole diff of the widening) and auditor run 1116. Run once."""
import json, pathlib
U = pathlib.Path(__file__).resolve().parents[2]
PAPER = U / "paper-trading-20261123"
NEW = PAPER / "run-plans" / "briefs-s51-20261229"
common = dict(session="session_017eY1WQrRpDxbipCkWxqFjF", written_before_the_run_started=True, max_sub_agents=0, max_concurrent_workers=1, max_retries=0,
              max_retries_is="the same command run again after it failed", max_graph_writes=0, max_graph_writes_is="writes into the real graph of markets-data",
              max_tokens_is="the transcript's sum (every model reply's usage record, cache reads included), by the rule of the forty-first session's audit")
plan_1115 = dict(run=1115, agent="reviewer", model="opus (the reviewer's agent file)",
    task="One read of THE WHOLE DIFF of the widening of the real-time ROOT (entry N-28): the package root_real_time/, the run program tools/decider/real_time_feed.py, the compare tools/decider/real_time_compare.py and their checks, as five builder runs left them (Markets 4c37c5e to the tip the launch message names), against the plan of the widening, the stored programs they must equal and what reviewer run 1103 asked for; before the main session holds the widened version to trade day 2023-10-02",
    max_model_calls=300, max_tool_calls=300, max_tokens=80000000, max_wall_clock_s=14400,
    on_reaching_a_limit="each figure is reported against and the read goes on to its end (Greg, 2026-11-30: a limit is gone through, not stopped at)",
    note="read only: no edit, no commit, no fetch; it runs no program of ours, no check file, no test and no paper run; Read, Grep and Glob on the byte copies the launch message names (the new and changed files at the tip, the same files at 4c37c5e, the diff as one file, the stored programs) and on the named pages of markets-data; inspection commands only in Bash (wc, grep -n, sed -n on the copies and on the builders' check outputs); nothing of trade days 2023-10-02, 2023-10-18 or 2023-10-16; /home/user/planes.git is not looked at in any way; no AWS, RunPod, Render, Supabase or GitHub tool",
    tickets=["38", "48", "50"], **common)
plan_1116 = dict(run=1116, agent="frankie-performance-auditor", model="sonnet (the auditor's agent file)",
    task="the fifty-first session's audit of reviewer run 1115 (the whole diff of the widening), then the main session since the last auditor's report",
    max_model_calls=80, max_tool_calls=80, max_tokens=9000000, max_wall_clock_s=3600,
    on_reaching_a_limit="each figure is reported against and the audit goes on to its end",
    note="inspection commands only; never prints a transcript; its own scripts only count and search transcripts or read git (under 100 MB): no lock; it runs no check and no program of ours; its scratch files under /home/user/out/a1116 only, the folder deleted at its end",
    tickets=["03b"], **common)
for p in (plan_1115, plan_1116):
    (PAPER / "run-plans" / f"run-{p['run']}.json").write_text(json.dumps(p, indent=1, ensure_ascii=False) + "\n")

brief_1115 = """# Reviewer run 1115 (fifty-first session, 2026-12-29 UTC): the whole diff of the widening of the real-time ROOT, read once

Read `head.md` beside this brief first, whole (the common head of this session's briefs; its last lines among them). Then this
brief whole. RU = `/home/user/markets-data/tasks/family-research-20261022/research-union-current`. PAPER = `RU/paper-trading-20261123`.

## What you are asked

Greg, 2026-12-27: "no possible layer or strategy gets dropped. Everything should be available and the agents decide which to
chose"; "keep the pieces we're using in the stacks also as individual pieces too so a builder can create new different stacks if
needed or just to use as individual pieces"; "we don't need all of our depth if nothing uses it ... Now we only want to calc or
consume what we need"; and, on the real-time ROOT after its test, "go ahead with the widening". 2026-12-29: "Yes go ahead with
the join" and "And go for the rest too".

The real-time ROOT (`root_real_time/`, beside ROOT, never in its place) was built for what the 86 stacks of the first paper run
read, and you read that build whole as reviewer run 1103 (Markets `697d49e` to `4c37c5e`). IT HAS SINCE BEEN WIDENED to
everything the three stored stack layers hold: the ten ways out, every kind of line, the 51 forms of the count, and the 317
members. Five builder runs made the widening: 1105 (the ten ways out, every kind of line, your mends B1 to B10 and B12),
1107 (the 51 forms), 1109 (57 members not made from the count), 1111 (the join of those three, whose patches met in three
files each), 1113 (the 250 members made from the forms of the count). Every check they wrote is green on trade days
2023-10-03 and 2023-10-17 and each compare with the stored layers shows no difference (the hand-backs say so; the launch
message names the tip). NEXT, the main session holds the widened version to trade day 2023-10-02, which no builder of the
widening has opened: one run of the calculations alone and its compare. After that comes a run in which every piece is offered
and an agent chooses (it waits for his go). YOU ARE THE ONE READ OF THE WIDENING. Green checks on two trade days are not your
evidence: read the code against the stored programs and say what is wrong, what is thin, what was never run, and what the
checks cannot see. Agreement is worth nothing here. You are read-only: you run no check, no test, no program of ours.

## What to read

1. THE DIFF AND THE NEW CODE, on the byte copies the launch message names: a folder holding every new or changed file at the
   tip; a folder holding the same files as they stood at `4c37c5e` (what you read last time); and the whole diff
   `4c37c5e..<tip>` as one file. Do not Read, Grep or Glob under `/home/user/Markets` or `/home/user/paper-trading-platform`
   where a copy exists (a Read under Markets attaches about 70,000 characters to every later reply). Read every file of
   `root_real_time/` and the two programs of `tools/decider/` WHOLE at the tip (add your ranges up against `wc -l` before
   you write "read whole"); the check files as far as each question needs, and say which lines.
2. The plan of the widening, whole: `RU/the-real-time-calculations-s50/PLAN_THE_WIDENING_OF_THE_REAL_TIME_ROOT_20261227.md`.
   The split of the 317 members: `RU/scratch-kept-s50-20261227/main-session/widening/members-split.json`.
3. YOUR OWN EARLIER READ, for what you asked for then: `PAPER/reviews-20261124/REVIEW_RUN_1103_THE_WHOLE_DIFF_OF_THE_REAL_TIME_ROOT_BEFORE_ITS_TEST.md`
   (its section (B) and its closing list "what makes the widening harder").
4. THE STORED PROGRAMS the code must equal, on the byte copies the launch message names (Markets at the tip; `root/`,
   `crypto_ng/` and the existing files of `tools/decider/` are unchanged by the widening, and question 11 asks you to hold
   that): `root/swing_turns.py`, `swing_candidates.py`, `swing_lows.py`, `swing_trades.py`, `swing_fitting.py`,
   `fitting_counts.py`, `fitting_walk.py`, `look_ahead.py`, `stack_layers.py`, `crypto_ng_tick.py`, `tape.py`;
   `crypto_ng/tick.py`; `tools-decider/stack_trader.py`, `feed_rows.py`, `stack_compare.py`. A line number you cite comes
   from a numbered read of your own.
5. The five builders' hand-backs and the five audits, as what was claimed and what was found, not as authority:
   `PAPER/builder-20261124/BUILDER_RUN_1105_*`, `1107_*`, `1109_*`, `1111_*`, `1113_*` and `PAPER/audits-20261124/AUDIT_RUN_1106.md`,
   `1108`, `1110`, `1112`, `1114`; their check outputs under `RU/scratch-kept-s50-20261227/main-session/checks-and-runs/builder-1105/`,
   `builder-1107/`, `builder-1109/` and `RU/scratch-kept-s51-20261229/main-session/checks-and-runs/builder-1111/`, `builder-1113/`.
NOTHING OF TRADE DAY 2023-10-02 IS OPENED BY YOU (not its daily files, not `/home/user/planes.git` in any way, not the folders
of the paper runs under markets-data `paper-trading/`), nor of 2023-10-18 or 2023-10-16.

## The questions, each answered by its number

1. KNOWN AT THE TICK, FOR EVERYTHING THE WIDENING ADDED. Is there any value the package gives back at a tick, or keeps and
   later uses, that depends on a row handed later? Go through: each of the five ways out that are new (`b1`, `bq`, `x3q`,
   `j1`, `j2`), `bq` and `x3q` at the origin's own tick among them (you wrote that the door settled closes before it added
   lines and that the `at_the_origin__` columns were fixed empty: what does it do now); the lines and ways of line20's
   flips; each of the 51 forms of the count (`forms.py`); each family of members (`members.py`, `wide.py`, and what run
   1113 added): the last call "at or before" an origin, the call at the origin's own tick, `Starts.earliest`, the flow
   line, the turn. Name each place by file and line and say what it waits on.
2. A VALUE NOT KNOWABLE AT ITS TICK. You wrote: "Members laid by thirds or tenths use the whole trade day (stored
   `root/fitting_walk.py:584-587`). They cannot be handed at a tick as they are." His rule: a value a builder names as not
   knowable at its tick is PUT TO HIM, never made another way without his word. Is any column of the three layers whose
   stored value depends on rows after its own row (a third, a tenth, a rank, a share of the trade day's whole, the trade
   day's last row) now made by the package? For each: which column, how the package makes it, whether what it hands at
   the tick is the stored value or only becomes it later, and whether a builder's hand-back names it.
3. THE 51 FORMS AND THE 250 MEMBERS. `forms.py` against stored `root/swing_fitting.py` (`FORMS`, `_count_form_said`, the
   count's statements) and `root/fitting_counts.py`: is each form the stored form (its weights, its cut, its standing),
   made once and read by every member that names it? The five families of run 1113 are each a member the package already
   made for ONE form, now over every form: is each family the stored statement for every form, and are the forms a family
   does not have (50 and 48 of 51) left out for the stored program's own reason?
4. THE 57 MEMBERS (`wide.py`). Each kind against the stored statement it repeats (`root/fitting_walk.py`,
   `root/stack_layers.py` `lines_layer`, `root/fitting_counts.py`): the same value, on the same rows, empty where the
   stored one is empty.
5. THE JOIN (run 1111). Three builders worked side by side and two of their patches met the first in three files each.
   Read the joined files against the three hand-backs: is each builder's intent whole in the joined code, was anything
   written at the join that none of the three wrote, and is any statement now made twice or not at all?
6. YOUR MENDS. B1 to B10 and B12 were taken by run 1105; B11 was not. For each: is the mend what you asked, is it right,
   and does a check hold it? B7 (the trades compare, each stack's counts) was written and never run: read it.
7. NEVER EXERCISED. From the five hand-backs' lists and your own read: every branch, refusal, mode and door method that
   no check ran after the widening. For each: could it run on 2023-10-02, and if it is wrong, would the run of the
   calculations alone and its compare show it or hide it?
8. THE CHECKS AND THE COMPARE. Does a check hold EVERY column of `stack-lines` (338), `stack-calls` (65) and `stack-closes`
   on EVERY stored row, or a subset of rows or columns anywhere (say where)? Is any check comparing the package with
   itself, or reading a table so that the compare is empty (a join that drops the rows that differ, a zip that stops at
   the shorter, a column list that is literal and misses a column)? The compare's list of what is NOT MADE: after run 1113
   it should name nothing; can the compare report "no difference" while a stored column is neither compared nor named as
   not made? Which assertions were changed or taken out between the five runs (the audits print them): is anything now
   held by no check?
9. THE TRADER'S MODE AFTER THE WIDENING (`real_time_feed.py`). It was not run by the widening's builders. Read it against
   `stack_trader.py` `tick`, `_call`, `read`, `_offer`, `_close`: handed the widened ticks (line20's rows with their `flips_`
   columns, ten ways out, every member), would the trader of the 86 stacks read what it read before the widening? Is
   `tools/decider/stack_trader.py` unchanged? Can the program, as widened, open an old calculation, run on a trade day
   other than the two build days without a go, or run more times than its go allows?
10. EVERY PIECE APART, AND THE LINE IS USE. For the run in which an agent chooses, a piece must be usable singly and in a
    new stack. What in the widened code still stands in the way (you named: fixed lists, call keys of line20 that overlap
    start numbers, count forms fixed per line)? And the other side of his rule: does the package now make anything at the
    tick that no column of the three layers holds, or leave out a column they do hold? Give counts by layer from the code's
    own lists.
11. HIS STANDING RULES, in the widened code: no fee, fill, slippage, cost or mid price anywhere; trade day never clock day;
    rows outside the trade day used only to seat the book; nothing made up, in a check either; `root/`, `crypto_ng/`,
    `tests/root/` and the files of `tools/` that existed at `697d49e` unchanged (the launch message gives how the main
    session held that; say what you could hold yourself); nothing of `crypto_ng/` used but `tick.reads` and `tick.line`;
    nothing ranked, averaged or pooled; no fixed count of ticks, tape trades or seconds made a start, a hold or an exit by
    the new code (the stored ways out are repeated as they are: say which of them carry such a figure, as a fact).
12. WHAT THE RUN ON 2023-10-02 CAN AND CANNOT SHOW (one run of mode `facts-only` and its compare with the three stored
    layers, no trader, no trade), said so the result is not read for more than it is.

## Your report

First line exactly `# Reviewer run 1115`. Then: (A) MUST BE MENDED BEFORE THE RUN ON 2023-10-02, numbered, each with file and
line, what is wrong, and what the mend is; (B) SHOULD BE MENDED, numbered the same way; (C) the twelve answers by number; (D)
what you could not determine and why; (E) what you read, file by file with the lines, added up against `wc -l`; your tool
count by name, counted from your calls. If nothing must be mended, say so in one line and say what makes you sure. No verdict
on a piece, a way out or a member (there is only why and how); nothing set over another. Write the report once, only as the
argument of the hand-back call.
"""
NEW.joinpath("run-1115.md").write_text(brief_1115)

old = (PAPER / "run-plans" / "briefs-s50-20261227" / "run-1104.md").read_text()
t = old
reps = [
 ("# Brief of performance auditor run 1104 (Sonnet): the fiftieth session's audit of reviewer run 1103, then the main session since auditor run 1102's report",
  "# Brief of performance auditor run 1116 (Sonnet): the fifty-first session's audit of reviewer run 1115, then the main session since auditor run 1114's report"),
 ("/home/user/out/a1104", "/home/user/out/a1116"),
 ("## Run 1103 (reviewer, Opus, read only), one block headed `## Run 1103`", "## Run 1115 (reviewer, Opus, read only), one block headed `## Run 1115`"),
 ("run-plans/run-1103.json", "run-plans/run-1115.json"), ("run-plans/briefs-s50-20261227/run-1103.md", "run-plans/briefs-s51-20261229/run-1115.md"),
 ("transcripts/run-1103.jsonl.gz", "transcripts/run-1115.jsonl.gz"), ("REVIEW_RUN_1103_*", "REVIEW_RUN_1115_*"),
 ("## The main session since auditor run 1102, one block headed `## The main session since auditor run 1102`", "## The main session since auditor run 1114, one block headed `## The main session since auditor run 1114`"),
 ("(1) whether reviewer run 1103 started only after builder run 1101 and auditor run 1102 were kept", "(1) whether reviewer run 1115 started only after builder run 1113 and auditor run 1114 were kept"),
 ("`git -C /home/user/Markets diff 697d49e <tip>`", "`git -C /home/user/Markets diff 4c37c5e <tip>`; whether each file of the folder of the files as they stood at `4c37c5e` equals `git show 4c37c5e:<path>`"),
 ("since builder run 1101 ended", "since builder run 1113 ended"), ("since auditor run 1102's report", "since auditor run 1114's report"),
 ("(6) whether what auditor run 1102 found was taken", "(6) whether what auditor runs 1112 and 1114 found was taken"),
 ("`# Performance auditor run 1104`", "`# Performance auditor run 1116`"),
]
for a, b in reps:
    assert a in t, a[:60]
    t = t.replace(a, b)
assert "1103" not in t and "1104" not in t and "1102" not in t and "1101" not in t, [l for l in t.split("\n") if any(x in l for x in ("1101","1102","1103","1104"))]
t = t.replace("Nothing\nof trade days 2023-10-02, 2023-10-18 or 2023-10-16 is opened.", "Nothing\nof trade days 2023-10-02, 2023-10-18 or 2023-10-16 is opened (the main session may by then have fetched and unpacked trade day 2023-10-02 for its own run: say from git and its transcript whether it did so before the reviewer's report was back, and open nothing of it yourself).")
t = t.replace("(g) whether it answered each of the twelve numbered questions of its brief (name any it left without an answer);", "(g) whether it answered each of the twelve numbered questions of its brief (name any it left without an answer); whether it gave a verdict on a piece, a way out or a member, or set one over another;")
NEW.joinpath("run-1116.md").write_text(t)
print(len(brief_1115.split("\n")), len(t.split("\n")))
