"""The fiftieth session's close of the three builder runs of the widening: auditor run 1110's line, a correcting line for builder run 1109, the joined line of entry N-28,
the ledger's lines and the decisions file's entry. Run once, from research-union-current, after auditor run 1110's report is committed (its commit id is the argument)."""
import json, subprocess, sys
from pathlib import Path
RU = Path("."); S = RU / "scratch-kept-s50-20261227/main-session"; commit = sys.argv[1]
g = json.load(open("/home/user/out/s50/figures-1110.json"))
f = {"agent_id": "a68b9cc8734e3c246", "agent_type": "frankie-performance-auditor", "stage": "the fiftieth session's audit of the widening's third builder run", "role": "frankie-performance-auditor",
 "task": "builder run 1109 (the widening of the real-time ROOT, W3a, in its side working copy), in its own block against its own plan; then the main session since auditor run 1108's report",
 "tokens_reported": 206601, "tool_calls": g["tool_calls"] - 1, "tool_calls_note": "32 without the hand-back (Read 3, Bash 29, by its own report; the transcript's count is 33, the hand-back among them; the harness reported 32 tool uses)",
 "budget_tokens": 10000000, "budget_note": "limits written before it started in run-plans/run-1110.json (markets-data 55a5b277); the run's first message 2026-12-27T09:13:12Z",
 "outcome": (f"INSIDE ALL ITS LIMITS ({g['model_replies']} model replies and {g['tool_calls']-1} tool calls of 90; {g['input_tokens']+g['output_tokens']:,} tokens by the transcript of 10,000,000; {g['wall_clock_ms']/1000:.1f} s of 3,600). "
   "BUILDER RUN 1109: inside all eight limits; plan and brief in git 21 s before its first message; no assertion of an old check weakened (the allow-list of test_text.py permits 12 more constant names of root/); nothing of 2023-10-02, -16 or -18 opened; "
   "the kept patch equals `git format-patch -1 ac9d486 --stdout` byte for byte; the hand-back's figures equal its outputs. THE 57 MEMBERS: the constant WIDE of the committed wide.py holds 57 distinct names, none missing and none extra against the split's list; "
   "the groups are 26 starts only, 13 calls only, 18 both (the hand-back's listed names are those; only its heading figures were wrong). FOUND: test_slices_1_2 failed once on each trade day for one cause before its assertion was widened (twice by the letter of the head's rule); "
   "the first red, at 08:31Z, was inside a chain of checks under one notice and was not seen until 09:07Z; three departures it did not say. THE MAIN SESSION since run 1108's report: no write into a working copy while a builder ran; nothing else found. "
   "FOUR LINES ON HOW WE WORK, taken into the record for the fifty-first session."),
 "code_commit": None, "tickets": ["03b"], "audits": [1109],
 "audit_report": {"repo": "markets-data", "path": "tasks/family-research-20261022/research-union-current/paper-trading-20261123/audits-20261124/AUDIT_RUN_1110.md", "commit": "PENDING"}}
json.dump(f, open("/home/user/out/s50/fields-1110.json", "w"))
for a in (["/home/user/out/s50/figures-1110.json", "/home/user/out/s50/fields-1110.json"], ["--commit", commit]):
    print(subprocess.run([sys.executable, str(S / "line_run.py"), "1110", *a], capture_output=True, text=True, check=True).stdout.strip())
runs = RU / "paper-trading-20261123/agent-runs.jsonl"; ls = runs.read_text().split("\n"); assert ls[-1] == ""
d = json.loads([l for l in ls if l and json.loads(l)["run"] == 1109][-1]); assert "corrects" not in d
d["corrects"] = ("the line before it for run 1109, from auditor run 1110: THE NAMES THE HAND-BACK LISTS DO ADD UP: 26 starts only, 13 calls only, 18 both, 57 in all, and the constant WIDE of the committed wide.py is exactly the 57 names of the split "
                 "(only the hand-back's heading figures were wrong; the line before said they did not add up by eye); test_slices_1_2's failure was once on EACH trade day, twice by the letter of the head's rule, for one cause; "
                 "three departures it did not say (an inline python3 without the lock; three calls without the bytecode setting; one read of ways.py cut by `head`); nothing else changes")
d["outcome"] = d["outcome"].replace("ITS HEADINGS OF THE MEMBERS DO NOT ADD UP BY EYE (31 + 13 + 18 named under headings against 57): it says so and points to the tuples in wide.py.",
    "THE MEMBERS BY NAME: 26 starts only, 13 calls only, 18 both, 57 in all, held by auditor run 1110 to the split's list name by name (the hand-back's heading figures were wrong, its names right).")
assert "held by auditor run 1110" in d["outcome"]
runs.write_text("\n".join(ls[:-1] + [json.dumps(d, ensure_ascii=False), ""]))

W = ("THE WIDENING OF THE REAL-TIME ROOT (the plan: `the-real-time-calculations-s50/PLAN_THE_WIDENING_OF_THE_REAL_TIME_ROOT_20261227.md`): THREE BUILDER RUNS, SIDE BY SIDE, EACH DONE AND AUDITED; "
     "EACH EQUAL TO THE STORED LAYERS ON BOTH BUILD DAYS FOR WHAT IT MAKES; THE THREE ARE NOT JOINED, NOT READ BY THE REVIEWER, NOT HELD TO TRADE DAY 2023-10-02. Counts are rows and differences only; no trade was made and no result figure exists. "
     "Each cell reads trade day 2023-10-03 | 2023-10-17. "
     "W1 (builder run 1105, Markets `aef7d72`, PUSHED; auditor run 1106): all ten ways out for every kind of line; a row of `stack-lines` for every kind of call of both lines; `at_the_origin__` of all ten ways; the five plain columns of `stack-calls`; "
     "the reviewer's mends B1 to B10 and B12. The compare, made equal to stored: `stack-calls` 7,158 | 6,413 rows; `stack-lines` 30,659 | 28,593 rows (every stored row); `stack-closes` 273,065 | 253,846 rows (every stored row); 0 differences | 0. "
     "No value found that cannot be known at its tick. "
     "W2 (builder run 1107, commit `6e02c02`, KEPT AS A PATCH FILE; auditor run 1108): all 51 forms of the count on every row of `stack-calls` of both lines: 393,690 | 352,715 values held, 0 differences | 0; no form found that cannot be known at its tick. "
     "W3a (builder run 1109, commit `ac9d486`, KEPT AS A PATCH FILE; auditor run 1110): the 57 members of `stack-lines` that are not made from the forms of the count (26 on starts only, 13 on calls only, 18 on both), on the rows made today: "
     "1,451,619 | 1,365,606 values held, 0 differences | 0; the same members' words for every call of every kind: 221,898 | 198,803 values, 0 differences | 0; none found that reads a later row, the trade day's end or a whole-day sort. "
     "WHAT IS NOT MADE YET: the 250 members made from the forms of the count (W3b; every name holding `flips_` or `count_`); the ten older members and the 57 on the rows of the new kinds of line (W3a made the 57's words for them; laying them on the rows waits for the join). "
     "WHY THEY ARE NOT JOINED: W2 and W3a each conflict with W1 in three files (W2: `root_real_time/calls.py`, the two programs; W3a: `root_real_time/door.py`, `tests/root_real_time/test_text.py`, the feed program) and with each other in the feed program; "
     "his word before he stepped away: \"Any fixes will go on new session\". The two patch files: `scratch-kept-s50-20261227/main-session/widening/not-yet-joined/` (each held to its commit byte for byte by its auditor). "
     "MEASURED: a whole trade day of the calculations alone is 152 to 165 s and 1,626 to 1,670 MB with W1, 164 to 191 s and 1,763 to 1,799 MB with W3a's members (before: 123 to 135 s, 1,596 MB at most); the joined figure is not measured. "
     "NEVER EXERCISED: the trader on the widened version; the compare's trades part (B7); the second-thing cases (c) and (d), 0 on both days; a book side empty. "
     "FOUND AND LEFT FOR THE FIFTY-FIRST SESSION, NOT MENDED: on W1 alone the compare's NOT MADE count leaves out the two `flips_` columns line20's rows lack (W2 takes that exclusion out); `tests/agent_program/test_real_time_feed.py` lines 206-207 still leave the "
     "`flips_` columns out for line20's rows; B11 (the wall checks names only). The hand-backs, lines and audits: `paper-trading-20261123/builder-20261124/BUILDER_RUN_1105_*`, `1107_*`, `1109_*`; `audits-20261124/AUDIT_RUN_1106.md`, `1108`, `1110`.")
a = RU / "ALL_RESEARCH_IN_ONE_PLACE.md"; t = a.read_text(); assert t.count("\n- N-29, ") == 1 and "THREE BUILDER RUNS, SIDE BY SIDE" not in t
a.write_text(t.replace("\n- N-29, ", "\n  JOINED 2026-12-27 UTC, FIFTIETH SESSION (ANSWERED IN PART: built in three parts, not joined): " + W + "\n- N-29, "))

L = RU / "WHAT_IS_DONE_AND_IS_NOT_DONE_AGAIN.md"; t = L.read_text(); assert "THE WIDENING'S THREE BUILDER RUNS" not in t
L.write_text(t.rstrip("\n") + "\n- **FIFTIETH SESSION: THE WIDENING'S THREE BUILDER RUNS AND THEIR THREE AUDITS: DONE, NOT DONE AGAIN; THE JOIN IS NOT DONE (2026-12-27 UTC).** "
    "Builder runs 1105 (W1, `/home/user/Markets`, Markets `aef7d72`, pushed), 1107 (W2, side working copy `/home/user/Markets-w2`, local branch `w2-s50-forms-of-the-count`, commit `6e02c02`) and 1109 (W3a, side working copy "
    "`/home/user/Markets-w3`, local branch `w3-s50-members`, commit `ac9d486`), all three on Markets `1921307`; auditor runs 1106, 1108, 1110. THE TWO SIDE WORKING COPIES AND THEIR BRANCHES LIVE ONLY ON THIS SESSION'S MACHINE: "
    "their commits are in git as patch files (`scratch-kept-s50-20261227/main-session/widening/not-yet-joined/`; `git am` of a file on `1921307` gives its commit back). "
    "CHECKS RUN BY THE BUILDERS, each green on its own tip on trade days 2023-10-03 and 2023-10-17, NOT RUN AGAIN on those tips; THEY ARE RUN AGAIN ONLY ON THE JOINED TIP: "
    "on `aef7d72`: `tests/root_real_time/test_text.py` (0.7 s, 61 MB), `test_widening_1.py` (59 to 68 s, 1,883 MB at most), `test_slices_1_2.py`, `test_slices_3_4.py`, `test_slice_5.py` (61 to 81 s, 1,817 MB at most), "
    "`tests/agent_program/test_real_time_feed.py` (638 to 673 s, 4,503 to 4,806 MB: BOTH LOCKS FROM NOW), `test_real_time_cut_tape.py` (520 s, 2,323 MB at most); on `6e02c02`: `test_widening_2.py` (52 to 62 s, 1,390 MB at most) and the same old files "
    "(`test_real_time_feed.py` there 280 to 305 s, 2,605 MB); on `ac9d486`: `test_widening_3a.py` (85 to 107 s, 2,033 MB at most) and the same old files (`test_real_time_feed.py` there 296 to 341 s, 2,725 MB). "
    "Each builder made one whole-day run of the calculations alone and its compare on each build day (outputs kept: `scratch-kept-s50-20261227/main-session/checks-and-runs/builder-1105/`, `builder-1107/`, `builder-1109/`). "
    "THE MAIN SESSION RAN NO CHECK AND NO PROGRAM OF OURS in this stretch but the keeping scripts and `git merge-tree --write-tree` (read only: which files conflict). "
    "THE LOCK: from 08:21Z the three builders' checks ran side by side, runs 1107 and 1109 each on a lock of its own (`/home/user/tmp-pytest/heavy-1107.lock`, `heavy-1109.lock`), on the main session's note; it departs from the one heavy lock and is his to keep or reverse. "
    "THE MAIN SESSION'S CONTEXT WAS COMPACTED at 08:10Z. THE SCRIPTS: `split` of the members in `widening/members-split.json`; `close_the_widening_runs.py`; `write_drop_in_fifty_first.py` with `drop-in-state.json`. "
    "THE COMMON HEAD DOES NOT YET HOLD the lines of auditor runs 1106, 1108 and 1110 (their sections WHAT CHANGES HOW WE WORK): they go in before the fifty-first session's first brief.\n")

D = RU / "root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md"; t = D.read_text(); assert "BUILDER RUN 1109 (W3a) IS DONE" not in t
D.write_text(t.rstrip("\n") + "\n\n- BUILDER RUN 1109 (W3a) IS DONE, KEPT AND AUDITED; THE THREE BUILDERS OF THE WIDENING HAVE ALL HANDED BACK; NOTHING MORE IS BUILT IN THIS SESSION (2026-12-27 UTC, fiftieth session). "
    "The builder: commit `ac9d486` on a local branch of its side working copy; the 57 members made at the line's origin, the compare 0 differences on both build days; kept as a patch file like W2's (it conflicts with W1 in three files "
    "and with W2 in one). Auditor run 1110 held the 57 names to the split's list, name by name: none missing, none extra. THE RESULT IS ENTERED ONCE: the research file, entry N-28, its joined line \"THE WIDENING OF THE REAL-TIME ROOT ... THREE "
    "BUILDER RUNS\". ON HIS WORD BEFORE HE STEPPED AWAY the session stops here: the records and the drop-in page are brought up to date, committed, pushed, and the page is printed to him. NOT STARTED, each the fifty-first session's: the join "
    "(a builder's short run, then the check files once on the joined tip); W3b; the reviewer's read of the whole widening; the widened version held to trade day 2023-10-02; every line of auditor runs 1106, 1108 and 1110 on how we work.\n")
print("closed")
