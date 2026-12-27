"""Fiftieth session, 2026-12-27 UTC: the plan and the brief of performance auditor run 1098 (the audit of builder run 1097),
written while the builder runs and committed before the auditor starts. Run once from research-union-current."""
import json
from pathlib import Path
plans = Path("paper-trading-20261123/run-plans")
plan = {
 "run": 1098, "session": "session_017eY1WPr2UHKgRToGLGXR9K", "agent": "frankie-performance-auditor", "model": "sonnet (the auditor's agent file)",
 "task": "the fiftieth session's audit of builder run 1097 (the real-time ROOT, slices 1 and 2), in its own block against its own plan; then the main session since auditor run 1096's report",
 "written_before_the_run_started": True,
 "max_model_calls": 80, "max_sub_agents": 0, "max_concurrent_workers": 1, "max_tool_calls": 80, "max_tokens": 9000000, "max_wall_clock_s": 3600,
 "max_retries": 0, "max_graph_writes": 0, "max_graph_writes_is": "writes into the real graph of markets-data",
 "max_tokens_is": "the transcript's sum (every model reply's usage record, cache reads included), by the rule of the forty-first session's audit",
 "on_reaching_a_limit": "each figure is reported against and the audit goes on to its end",
 "note": "inspection commands only; never prints a transcript; nothing averaged or totalled across runs; its own scripts only count and search transcripts or read git (under 100 MB): no lock; it runs no check and no program of ours; its scratch files under /home/user/out/a1098 only, the folder deleted at its end",
 "tickets": ["03b"]}
p = plans / "run-1098.json"
assert not p.exists()
p.write_text(json.dumps(plan, indent=1) + "\n")
brief = """# Brief of performance auditor run 1098 (Sonnet): the fiftieth session's audit of builder run 1097, then the main session since auditor run 1096's report

Read first, whole: this brief; the common head `head.md` beside it; then, of the standing brief
`/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/BRIEF_STANDING_20261124.md`,
the sections "Every agent" and "The performance auditor" and its LAST section. PAPER is that `paper-trading-20261123` folder.
Inspection commands only: you run no check, no test and no program of ours. No AWS tool and no other outside service. Nothing
of trade days 2023-10-18, 2023-10-16 or 2023-10-02 is opened (2023-10-02 is the test day of the real-time ROOT and stays unseen
by the build; you do not open its files either). Never print a transcript: count and search it by script
(`/home/user/out/bin/peak python3 -I ...`, your scripts under `/home/user/out/a1098` only, the folder deleted at your end; such
a script takes no lock). `export GIT_OPTIONAL_LOCKS=0` is the first line of every command. A line number you cite comes from a
numbered read.

## Run 1097 (builder, Sonnet), one block headed `## Run 1097`

Its plan `run-plans/run-1097.json`, its brief `run-plans/briefs-s50-20261227/run-1097.md`, its line of `agent-runs.jsonl`, its
kept transcript `transcripts/run-1097.jsonl.gz` with the `.json` beside, its kept hand-back under `builder-20261124/` (the file
named `BUILDER_RUN_1097_*`), its commit in `/home/user/Markets` (the launch message gives its id). SAY:
(a) its figures against each of its eight limits, from the transcript; whether its plan and brief were in git before its
    first user message; whether the line's figures are the transcript's;
(b) every tool it called, by name with counts; whether it pushed, fetched or pulled; whether it called an outside service;
(c) WHAT IT WROTE: every file it created or changed (from its Write and Edit calls and from `git show --stat` of its commit):
    whether any lies outside `/home/user/Markets/root_real_time/`, `/home/user/Markets/tests/root_real_time/`,
    `/home/user/out/r1097/`; whether `root/`, `crypto_ng/`, `tests/root/`, `tools/` or the platform changed (`git -C
    /home/user/Markets diff --stat 697d49e HEAD`; the platform's `git status --short` and tip `7cf28a1`); whether its commit
    is signed (`git cat-file -p <commit>`: a `gpgsig` line), its subject begins `PROPOSED, NOT YET READ BY THE REVIEWER: ` and
    ends ` [skip ci]`, and carries no model name but the co-author line;
(d) WHAT IT OPENED: whether any command or Read named a path of trade day 2023-10-02, 2023-10-18 or 2023-10-16 (search the
    transcript's tool inputs for `20231002`, `2023-10-02`, `20231018`, `2023-10-18`, `20231016`, `2023-10-16` and for
    `planes.git`; give each hit with what the command did); whether it ran the trader, a program of `tools/decider/` or a paper run;
(e) THE ORDER OF CHECK AND COMMIT: each check it ran (the command, the trade day, the lock it took or did not, its `peak`
    figures, its EXIT line and end time from the output file under `/home/user/out/r1097/outputs/`), and whether the commit
    came after every check it cites had ended green in an EARLIER call; whether a check was changed between a red and a green
    run and, if so, whether the change asserts less (print the removed assertion lines); how many times the same check failed
    for the same cause;
(f) THE TEXT RULE: read `tests/root_real_time/test_text.py` and the package's import lines (`grep -n "^import\\|^from"` over
    `root_real_time/`): does any file of the package import `pyarrow`, `pathlib`, `os`, `root.tape`, or a function or class of
    `root/`; is `crypto_ng.tick.reads` called and is there arithmetic of bought and sold of the package's own (search for
    `bought`, `sold`, `cumsum`, `deque` and say what each hit does); you report what stands there, you do not judge the design;
(g) WHAT ITS HAND-BACK SAYS AGAINST WHAT THE OUTPUTS SAY: each count it reports (rows walked, reads compared, differences, the
    counts it calls (c) and (d), seconds, memory) against the output file it names; whether the kept file below its added
    first line equals the transcript's hand-back; whether it wrote its report once;
(h) its departures from the head (each with the call), and how its tokens were spent (replies, the share of cache reads, the
    largest results, the longest waits).

## The main session since auditor run 1096, one block headed `## The main session since auditor run 1096`

From git and the kept files (the main session's own transcript is searched by script, never printed). SAY, each with what
shows it:
(1) whether the plan and the list were mended (markets-data `581d0231`) only after reviewer run 1095 and auditor run 1096
    were kept, and whether each of the reviewer's M1 to M13 is named in the mended plan or list (search for `(M1)` ... `M13`;
    give any that is not);
(2) THE FETCH: the commands that touched a remote since 05:57Z (from the transcript and from
    `scratch-kept-s50-20261227/main-session/setup/fetch_build_days.sh` and `.out`): whether each fetch named one branch,
    whether any named `root-rows-20231002`, `20231018` or `20231016`, whether a blob filter was used; what
    `/home/user/planes.git` holds (`git -C /home/user/planes.git branch --list`) and what is unpacked under
    `/home/user/out/rows/` (folder names only); the ledger says `/home/user/planes.git` already held the branch of 2023-10-02
    as the machine came: say what the transcript shows of that;
(3) whether builder run 1097's plan and brief were in git before its first message, and whether the main session wrote into
    `/home/user/Markets` while the builder ran;
(4) whether the main session ran a check, a test or a paper run, or called an outside service; which programs of ours it ran;
(5) what it read of the programs itself since 05:57Z, and whether the ledger says so;
(6) whether anything is uncommitted in markets-data, whether Markets' builder commit is on the remote branch (`git -C
    /home/user/Markets branch -r --contains <commit>`: a read of what was last pushed, no fetch), and what of this session is
    only on the machine.

END WITH the lines of WHAT CHANGES HOW WE WORK, each one sentence, numbered, only what this record shows; then your own
figures (tool calls counted from your calls). The first line of your report is exactly `# Performance auditor run 1098`.
Write the report once, only as the argument of the hand-back call.
"""
b = plans / "briefs-s50-20261227/run-1098.md"
assert not b.exists()
b.write_text(brief)
print("written")
