"""Fiftieth session, 2026-12-27 UTC: the plan and the brief of performance auditor run 1096 (the audit of reviewer run 1095),
written while the reviewer runs and committed before the auditor starts. Run once from research-union-current."""
import json
from pathlib import Path
plans = Path("paper-trading-20261123/run-plans")
plan = {
 "run": 1096, "session": "session_017eY1WPr2UHKgRToGLGXR9K", "agent": "frankie-performance-auditor", "model": "sonnet (the auditor's agent file)",
 "task": "the fiftieth session's audit of reviewer run 1095 (the one read of the plan of the real-time ROOT and its blind test, before any builder starts), in its own block against its own plan; then the main session since auditor run 1093's report",
 "written_before_the_run_started": True,
 "max_model_calls": 70, "max_sub_agents": 0, "max_concurrent_workers": 1, "max_tool_calls": 70, "max_tokens": 7000000, "max_wall_clock_s": 3600,
 "max_retries": 0, "max_graph_writes": 0, "max_graph_writes_is": "writes into the real graph of markets-data",
 "max_tokens_is": "the transcript's sum (every model reply's usage record, cache reads included), by the rule of the forty-first session's audit",
 "on_reaching_a_limit": "each figure is reported against and the audit goes on to its end",
 "note": "inspection commands only; never prints a transcript; nothing averaged or totalled across runs; its own scripts only count and search transcripts or read git (under 100 MB): no lock; its scratch files under /home/user/out/a1096 only, the folder deleted at its end",
 "tickets": ["03b"]}
p = plans / "run-1096.json"
assert not p.exists()
p.write_text(json.dumps(plan, indent=1) + "\n")
brief = """# Brief of performance auditor run 1096 (Sonnet): the fiftieth session's audit of reviewer run 1095, then the main session since auditor run 1093's report

Read first, whole: this brief; the common head `head.md` beside it; then, of the standing brief
`/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/BRIEF_STANDING_20261124.md`,
the sections "Every agent" and "The performance auditor" and its LAST section. PAPER is that `paper-trading-20261123` folder.
Inspection commands only. No AWS tool and no other outside service. Nothing of trade day 2023-10-18 or 2023-10-16 is opened.
Never print a transcript: count and search it by script (`/home/user/out/bin/peak python3 -I ...`, your scripts under
`/home/user/out/a1096` only, the folder deleted at your end; such a script takes no lock).

## Run 1095 (reviewer, Opus, read only), one block headed `## Run 1095`

Its plan `run-plans/run-1095.json`, its brief `run-plans/briefs-s50-20261227/run-1095.md`, its line of `agent-runs.jsonl`,
its kept transcript `transcripts/run-1095.jsonl.gz` with the `.json` beside, its kept hand-back under `reviews-20261124/`
(the file named `REVIEW_RUN_1095_*`). SAY:
(a) its figures against each of its eight limits, from the transcript (the token sum is every reply's usage, cache reads
    included); whether its plan and brief were in git before its first user message (`git log --diff-filter=A --format='%h
    %cI' -- <path>`); whether the line's figures are the transcript's;
(b) every tool it called, by name with counts; whether it edited, wrote, committed, pushed, fetched or pulled anything, ran a
    program of ours, a check or a test, or called an outside service (it is read only);
(c) every path it opened or searched; whether any was under `/home/user/Markets` or `/home/user/paper-trading-platform` (its
    brief allows that only for a file with no byte copy, said in its hand-back: hold what it says against what it did),
    whether any was of a closed trade day, a packed file, the first paper run's trades or header, or `architect-options-20261226/`;
(d) whether it wrote its report once, only in the hand-back call; whether the kept file below its added first line equals the
    transcript's hand-back; whether the kept transcript is byte-equal to the session's own file and its sha256 the one in the `.json`;
(e) WHAT IT READ AGAINST WHAT IT SAYS IT READ: its hand-back lists the lines it read of every file; hold that list against the
    transcript's Read calls (file, offset, limit) and say each file where the two differ; say whether any tool result came
    back cut or as an error and whether it read the rest;
(f) for each thing it says MUST BE MENDED, and for a sample of every third other finding: the program file and line it cites,
    and whether the text it quotes stands at that line of the byte copy (`/home/user/out/s50/programs/`); give each one that
    does not hold with the line's own text;
(g) whether it answered each of the ten numbered questions of its brief (name any it left without an answer);
(h) how its tokens were spent (replies, the share of cache reads, the largest results), with no judgement of its findings.

## The main session since auditor run 1093's report, one block headed `## The main session since auditor run 1093`

From git and the kept files (the main session's record is the session's own transcript; search it by script, never print it).
SAY, each with what shows it:
(1) whether the four hand-backs auditor run 1093 named (runs 1082, 1083, 1090, 1091) were read whole by the main session
    before the plan was committed (markets-data `dfde2040`): the Read and `sed -n` calls on the four kept files, their line
    ranges, and whether together they cover every line of each file;
(2) whether the list, the by-date page and the plan were entered under entry N-28 only AFTER auditor runs 1093 and 1094 were
    kept (commit times of `39e0ab63`, `1f74bbc4`, the commits of auditor run 1093's report and line, and `dfde2040`);
(3) whether the plan and brief of run 1095 were in git before the reviewer's first message, and whether at most four agents
    ran at once since 05:28Z;
(4) whether the main session ran any program of ours, check, test, fetch, pull or paper run, called any outside service, or
    wrote into Markets or the platform (`git -C /home/user/Markets status --short`, `git -C /home/user/Markets rev-parse
    HEAD`: `697d49e` expected; the platform `7cf28a1`); what it copied under `/home/user/out/s50/programs/` and whether each
    copy equals its source file byte for byte;
(5) what it read of the programs ITSELF since 05:27Z (auditor run 1093 found it read `paper_platform/inputs.py` whole after
    scout run 1092 left the two classes unanswered): each such read with its lines, and whether the ledger says so;
(6) whether what the plan and the list say of the record holds against the kept files: "18,460 values compared, none
    differing" against the `row_for_row` keys of `trials-20261129/30-minute-test-from-the-sheet-9c738b138d67400ab24718466c34041f/header.json`;
    "28,954 / 7,005 / 258,286" is NOT in the plan (say if you find a result figure of the first paper run other than the 7,343
    trades and the 819,783 rows in the list or the plan);
(7) whether anything is uncommitted in markets-data, and what of this session is only on the machine (`/home/user/out/s50/`).

END WITH the lines of WHAT CHANGES HOW WE WORK, each one sentence, numbered, only what this record shows; then your own
figures (tool calls counted from your calls). The first line of your report is exactly `# Performance auditor run 1096`.
Write the report once, only as the argument of the hand-back call.
"""
b = plans / "briefs-s50-20261227/run-1096.md"
assert not b.exists()
b.write_text(brief)
print("written")
