"""The plans and briefs of performance auditor runs 1093 (the ten trace scouts and the main session) and 1094 (the six history scouts).
Run once from research-union-current, before either auditor starts."""
import json
from pathlib import Path
P = Path("paper-trading-20261123/run-plans"); B = P / "briefs-s50-20261227"
RUP = "/home/user/markets-data/tasks/family-research-20261022/research-union-current"
def plan(run, task, calls, tokens, wall):
    (P / f"run-{run}.json").write_text(json.dumps({
        "run": run, "session": "session_017eY1WPr2UHKgRToGLGXR9K", "agent": "frankie-performance-auditor", "model": "sonnet (the auditor's agent file)", "task": task,
        "written_before_the_run_started": True, "max_model_calls": calls, "max_sub_agents": 0, "max_concurrent_workers": 1, "max_tool_calls": calls,
        "max_tokens": tokens, "max_wall_clock_s": wall, "max_retries": 0, "max_graph_writes": 0, "max_graph_writes_is": "writes into the real graph of markets-data",
        "max_tokens_is": "the transcript's sum (every model reply's usage record, cache reads included), by the rule of the forty-first session's audit",
        "on_reaching_a_limit": "each figure is reported against and the audit goes on to its end",
        "note": f"inspection commands only; never prints a transcript; nothing averaged or totalled across runs; its own scripts only count and search transcripts, read git or read text files (under 100 MB): no lock; its scratch files under /home/user/out/a{run} only, the folder deleted at its end",
        "tickets": ["03b"]}, indent=1) + "\n")
def head(run, blocks):
    return (f"Read first, whole: this brief; the common head `{RUP}/paper-trading-20261123/run-plans/briefs-s50-20261227/head.md`; then, of the standing brief "
        f"`{RUP}/paper-trading-20261123/BRIEF_STANDING_20261124.md`, the sections \"Every agent\" and \"The performance auditor\" and its LAST section. PAPER is that `paper-trading-20261123` folder. "
        "Inspection commands only. No AWS tool and no other outside service (RunPod, Render, Supabase, GitHub tools) is called: they are offered by the session and not used. Nothing of trade day "
        "2023-10-18 or 2023-10-16 is opened. `export GIT_OPTIONAL_LOCKS=0` is the first line of every command; your own scripts and inline python3 run under `/home/user/out/bin/peak` (copy this "
        "form: `/home/user/out/bin/peak python3 -I -c '...'`); A SCRIPT OF YOURS THAT ONLY COUNTS AND SEARCHES A TRANSCRIPT, READS GIT OR READS A TEXT FILE TAKES NO LOCK (no heavy run is on while "
        f"you read); your scratch files under `/home/user/out/a{run}` only; delete that folder at your end and nothing else. No command of yours fetches, pulls, pushes, commits or edits anything "
        "in a repository, and none writes the graph. Never print a transcript: read one only by a script that counts and searches. ONE SCRIPT THAT LOOPS OVER ALL THE RUNS' TRANSCRIPTS IS THE WAY "
        f"(a call a run would not fit your limit). THE FIRST LINE OF YOUR REPORT IS EXACTLY `# Performance auditor run {run}`; the audited runs' blocks start at column 0 with {blocks}; no other "
        f"heading begins with \"## Run\". Nothing is averaged or totalled across runs. Your limits: `run-plans/run-{run}.json`. Report your tool count from your calls, not \"about\". The whole "
        "report is inside your hand-back, written once, as the hand-back call's argument.\n\n")
EACH = ("FOR EACH RUN, IN ITS OWN BLOCK, against its own plan (`run-plans/run-NNNN.json`), its brief (`run-plans/briefs-s50-20261227/run-NNNN.md`), its line of `agent-runs.jsonl` (found by its "
        "`run`) and its kept transcript (`transcripts/run-NNNN.jsonl.gz`, with its `.json` beside, which holds the agent id and the sha256): (a) model replies, tool calls, tokens by the "
        "transcript's sum, wall clock, each against its limit, and whether the line's figures are the transcript's; (b) every tool it called, by name and count, and whether any was not Read, "
        "Grep or Glob; (c) every path it opened or searched, and whether any is one its brief closed (anything under `/home/user/Markets` or `/home/user/paper-trading-platform`, a packed file, "
        "anything of trade days 2023-10-18 or 2023-10-16, `architect-options-20261226/`); (d) whether its report was written once (count the replies that hold the report's first line) and "
        "whether the kept hand-back file below its added first lines equals the transcript's hand-back; (e) whether the kept transcript is byte-equal to the session's own "
        "(`/root/.claude/projects/-home-user/d3b1f6b3-6a38-53f4-865b-4bd70e070420/subagents/agent-<agent id>.jsonl`), by the sha256 in the `.json`. ")
END = ("\n\nEND WITH: \"What changes how we work\": the lines a later brief should carry, numbered, each one sentence; and your own figures (tool calls counted from your calls; what you left on "
       "the machine).\n")
# ---- 1093: the ten trace scouts, then the main session
runs_t = "1077, 1078, 1079, 1080, 1081, 1082, 1083, 1090, 1091 and 1092"
blocks_t = ", ".join(f"`## Run {r}`" for r in (1077, 1078, 1079, 1080, 1081, 1082, 1083, 1090, 1091, 1092))
(B / "run-1093.md").write_text(
    "# Brief of performance auditor run 1093 (Sonnet): the fiftieth session's audit of the trace of what the 42 pieces need: scout runs " + runs_t + ", each in its own block, then the main session around the whole of the looking up\n\n"
    + head(1093, blocks_t) +
    "TEN RUNS, all SCOUTS (Haiku), read only, each handed assigned lines of BYTE COPIES of the programs under `/home/user/out/s50/programs/` (the folders `root/`, `tools-decider/`, "
    "`crypto_ng/`, `paper_platform/`: copies of Markets `697d49e` and of the platform `7cf28a1`, made so that no Read falls under `/home/user/Markets`, where a Read attaches a 68,000-character "
    "file to every later reply). They were started after Greg's words of 2026-12-27 on entry N-28 (\"a real time version of root that only does necessary calcs ... a new list that starts from "
    "scratch\"). Plans and briefs: runs 1077 to 1080 committed at markets-data `474bf35b` (2026-12-27T05:09:30Z); 1081 to 1083 at `dc1957f9` (05:16:16Z); 1090 to 1092 at `e5a896b0` "
    "(05:23:44Z). Limits of each: 80 calls, 4,000,000 tokens, 2,400 seconds. Kept hand-backs: `scout-20261124/SCOUT_RUN_<run>_THE_TRACE_*.md` for 1077 to 1083; for 1090 to 1092 the files "
    "`scout-20261124/SCOUT_RUN_<run>_*.md` (find each by its run number).\n\n" + EACH +
    "(f) THE ASSIGNED LINES: hold the brief's \"YOUR ASSIGNED LINES\" against the offset and limit of its Read calls and name every assigned line range no Read covered (a Read that came back "
    "cut and was not gone back to counts as not covered); (g) THE POINTERS, the check that matters most here because a program is to be planned on them: by a script of yours, take from the "
    "kept hand-back every pointer of the form `<folder>/<file>.py:<line>` or `<file>.py:<line>` that has a quoted statement beside it (text between backticks or double quotes on the same "
    "line or the next), and hold EVERY SEVENTH such pointer (the 1st, 8th, 15th and so on, in the order of the file) against the byte copy: the quoted text, with runs of spaces made one, "
    "stands on that line or within two lines of it: count held and not held, and NAME EACH NOT HELD with the pointer, the quote and what the line holds. Say how many pointers the hand-back "
    "has and how many you held. (h) what the run says of itself under its gaps, in its own words, in one line.\n\n"
    "THEN THE MAIN SESSION AROUND THE WHOLE LOOKING UP (its own block after the ten, under a heading that does not begin \"## Run\"), from git and the session's record "
    "`/root/.claude/projects/-home-user/d3b1f6b3-6a38-53f4-865b-4bd70e070420.jsonl` (never printed: count and search only; it is long, and the session's context was summed up at least once: "
    "say how many times): (1) whether the plan and brief of each of the SIXTEEN scout runs 1077 to 1092 were in git before that run's first message (the commit's time against the transcript's "
    "first line's time), run by run; (2) whether more than four agents ran at once at any moment (from the sixteen transcripts' first and last times and yours): give the largest number that "
    "overlapped and when; (3) what the main session itself read or searched of what a scout was asked to find: it says it read `root/stack_layers.py` whole and parts of `root/fitting_walk.py` "
    "(lines 60 to 344 and 566 to 700), `root/swing_trades.py` (96 to 142) and `root/swing_fitting.py` (66 to 82) to write `the-real-time-calculations-s50/WHAT_THE_42_PIECES_READ_20261227.md` "
    "before the trace scouts were sent, and after them only the scouts' kept hand-backs: say whether that is what the record shows, and name any Read or Bash of the main session under "
    "`/home/user/Markets/root`, `/home/user/Markets/tools` or `/home/user/Markets/crypto_ng` after 2026-12-27T05:09:30Z; (4) whether what the scouts found was entered in "
    "`ALL_RESEARCH_IN_ONE_PLACE.md` or the decisions file BEFORE your report (auditor run 1076 found that slip once: the entry under N-28 was written before its audit; say whether any commit "
    "since `474bf35b` touches those two files and what it adds); (5) that no program of ours, check, test or paper run was made, nothing built, nothing placed on the daily files, nothing "
    "written into the graph, no fetch and no outside service called, since `15888192`; (6) each of the session's commits on markets-data since `15888192` with its time and whether any was made "
    "after the thing it records." + END)
plan(1093, "the fiftieth session's audit of the trace of what the 42 pieces need: scout runs " + runs_t + ", each in its own block against its own plan, a seventh of each one's quoted pointers held against the programs; then the main session around the sixteen scout runs 1077 to 1092", 140, 12000000, 5400)
# ---- 1094: the six history scouts
blocks_h = ", ".join(f"`## Run {r}`" for r in range(1084, 1090))
(B / "run-1094.md").write_text(
    "# Brief of performance auditor run 1094 (Sonnet): the fiftieth session's audit of the complete history: scout runs 1084, 1085, 1086, 1087, 1088 and 1089, each in its own block\n\n"
    + head(1094, blocks_h) +
    "SIX RUNS, all SCOUTS (Haiku), read only. Greg, 2026-12-27, after auditor run 1076 found that scout run 1074 had left long lines of the record unread: \"Get the complete history though. Get "
    "him back out to complete what he missed\". The main session then wrote, by `scratch-kept-s50-20261227/main-session/make_history_extract.py`, every place in the text files of the three "
    "working copies where a real-time word stands or Root stands beside a calculation word, UNCUT, as 1,657 numbered windows in 13 part files "
    f"(`{RUP}/the-real-time-calculations-s50/history-windows/part-01.md` to `part-13.md`, with `INDEX.json`), and gave each scout whole part files: 1084 parts 1 and 2 (W0001 to W0313), 1085 "
    "parts 3, 4 and 5 (W0314 to W0626), 1086 parts 6 and 7 (W0627 to W0760), 1087 parts 8 and 9 (W0761 to W0917), 1088 parts 10 and 11 (W0918 to W1304), 1089 parts 12 and 13 (W1305 to W1657). "
    "Each was to place EVERY window of its parts either under (B) ABOUT IT, with its words, or under (C) NOT ABOUT IT, by number; unsure goes under (B). Plans and briefs committed at "
    "markets-data `dc1957f9` (2026-12-27T05:16:16Z). Limits of each: 60 calls, 3,000,000 tokens, 2,400 seconds. Kept hand-backs: "
    "`scout-20261124/SCOUT_RUN_<run>_THE_COMPLETE_HISTORY_WINDOWS_W####_TO_W####.md`.\n\n" + EACH +
    "(f) THE PARTS READ WHOLE: from the Read calls (offset, limit, and the number of lines each returned), say for each of its part files whether every line was returned to it, and name any "
    "line range that was not; (g) EVERY WINDOW PLACED: by a script of yours, from the kept hand-back, the window numbers under (B) (each entry begins `W####`) and under (C) (numbers and "
    "ranges `W####-W####`), held against the windows of its parts in `INDEX.json`: how many under (B), how many under (C), any in both, any in neither (NAME EACH), any outside its parts; (h) "
    "THE WORDS UNDER (B): for EVERY TENTH entry under (B) (the 1st, 11th, 21st and so on), whether its quoted words, with runs of spaces made one, stand in that window's text in the part "
    "file: count held and not held and NAME EACH NOT HELD (an entry that says `the same words as W####` is held against that window's entry); (i) THE WINDOWS UNDER (C), the check that "
    "matters most here because the history is called complete on it: for EVERY FIFTEENTH window under (C) (the 1st, 16th, 31st and so on, in number order) read the window's text in the part "
    "file BY YOUR SCRIPT AND YOURSELF and say whether it speaks of who or what makes a calculation in real time, live, at the tick or as it arrives, of ROOT's job or role, or of a second or "
    "live version of ROOT: give each as `W#### | no` or `W#### | YES | <the words>`; a YES is a window the scout left out and is named so the main session reads it; (j) what the run says of "
    "itself under its gaps, in its own words, in one line. No block for the main session here: it is in auditor run 1093's report." + END)
plan(1094, "the fiftieth session's audit of the complete history: scout runs 1084, 1085, 1086, 1087, 1088 and 1089, each in its own block against its own plan: every window placed, a tenth of the quoted words held against the windows, a fifteenth of the windows called not about it read again", 110, 10000000, 4500)
print("written 1093 1094", len((B / "run-1093.md").read_text()), len((B / "run-1094.md").read_text()))
