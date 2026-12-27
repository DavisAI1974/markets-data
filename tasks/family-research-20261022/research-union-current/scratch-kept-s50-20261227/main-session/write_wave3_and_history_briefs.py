"""The plans and briefs of scout runs 1081 to 1083 (the lower programs of the trace of what the 42 pieces need) and 1084 to 1089 (the complete
history: every window of the uncut text made by make_history_extract.py). Run once from research-union-current; it runs no program of ours."""
import json
from pathlib import Path
P = Path("paper-trading-20261123/run-plans"); B = P / "briefs-s50-20261227"
RU = "/home/user/markets-data/tasks/family-research-20261022/research-union-current"
HEADP = f"{RU}/paper-trading-20261123/run-plans/briefs-s50-20261227/head.md"
COPIES = "/home/user/out/s50/programs/root"
old = (B / "run-1077.md").read_text()
COMMON = old[old.index("You are the scout."):old.index("\nYOUR ASSIGNED LINES")]
assert "# Scout run 1077: hand-back" in COMMON
def plan(run, task, note, calls=80, tokens=4000000, wall=2400):
    (P / f"run-{run}.json").write_text(json.dumps({
        "run": run, "session": "session_017eY1WPr2UHKgRToGLGXR9K", "agent": "scout", "model": "haiku (the scout's agent file)", "task": task,
        "written_before_the_run_started": True, "max_model_calls": calls, "max_sub_agents": 0, "max_concurrent_workers": 1, "max_tool_calls": calls,
        "max_tokens": tokens, "max_wall_clock_s": wall, "max_retries": 0,
        "max_retries_is": "the same search or read sent again after it failed; a search sent again with other words is not a retry",
        "max_graph_writes": 0, "max_graph_writes_is": "writes into the real graph of markets-data",
        "max_tokens_is": "the transcript's sum (every model reply's usage record, cache reads included), by the rule of the forty-first session's audit",
        "on_reaching_a_limit": "each figure is reported against and the looking up goes on to its end (Greg, 2026-11-30: a limit is gone through, not stopped at)",
        "note": note, "tickets": []}, indent=1) + "\n")
NOTE = ("read only, the scout's own tools (Read, Grep, Glob), on byte copies of Markets 697d49e under /home/user/out/s50/programs/root/ (no Read under /home/user/Markets); "
        "nothing of trade days 2023-10-18 and 2023-10-16; no packed file; no program run; the hand-back written once, as the hand-back call's argument")
FOUND = ("WHAT THE FIRST FOUR TRACE SCOUTS (runs 1077 to 1080) FOUND, so you know why your things are named: the three layers are written from the join table of `swing_trades.py`, and from the "
         "fitting's starts and calls tables of `swing_fitting.py`. A START is a line of the join table: it comes from a line of the LOWS table (`swing_trades.the_starts`, 310-329: a low gives "
         "up to five kinds of start, each with a start print and a bail level `low + <prefix>_bail_level_steps_from_the_low`), and its ways out are forward searches over the arrays "
         "`swing_lows.by_way` gives. A CALL is a row of the step-3 table of kind `a line came over`, joined to its hump of the step-2 humps table (`swing_fitting.the_calls`, 784-917). Two of "
         "the ten members are look-ahead readings of the book at the origin (`origin_size_at_the_best_quote`, `origin_size_of_the_best_3_levels`).")
JOBS = {
 1081: ("root/swing_lows.py, whole (lines 1 to 814)", "`swing_lows.py` lines 1 to 814", "swing_lows.py",
   "`stored_rows` (272-298: every file it opens and every array it gives, with the columns of `ROW_COLUMNS`); `held`; `by_way` (311-337: how each of `row`, `ends`, `end_of_print`, `n`, `q`, `own`, `other`, "
   "`own_size`, `other_size`, `after`, `next_other`, `end_rows` and any other key it gives is made); WHAT MAKES A PRINT A LOW (the rule in `lows`, 409-508, with `_line_at`, 397-408: every statement); "
   "`the_starts` (338-364) and `came` (365-396): what makes each of the three starts that wait (`above`, `higher`, `back`) GIVEN, and its print; of the LOWS table the columns `low_line`, `direction`, "
   "`print_number`, `low_price`, `touch`, `above_given`, `above_print_number`, `higher_given`, `higher_print_number`, `higher_low_steps_from_the_low`, `higher_first_rise_steps_from_the_low`, `back_given`, "
   "`back_print_number`, `back_deepest_steps_below_the_low`, and for each of the five prefixes of `SETS` the columns `<prefix>_bail_level_steps_from_the_low` and `<prefix>_print_bail_print_number`; "
   "`SETS`, `STARTS`, `START_WORDS`, `NO_LOW`, `NO_LOW_OPENING`; `families` (509-568: every column it writes into the second file `research-swing-lows-candidates-<day>.parquet`, and what each reads); "
   "`step_3` (726-729); and whether anything named reads the swing list of `price_swings` or a table of another program (say which, with the line)"),
 1082: ("root/swing_turns.py, whole (lines 1 to 441), and root/swing_candidates.py, whole (lines 1 to 496)", "`swing_turns.py` lines 1 to 441 and `swing_candidates.py` lines 1 to 496", "swing_turns.py",
   "IN `swing_turns.py`: `humps_of` (157-163: the whole function; it is what makes a HUMP of a line's reads); `by_tape_place` (168-190: every file it opens, every key it gives); `quote_rows`; `turns` (207-264) "
   "and what it takes from the swing list of `price_swings` (`FROM_THE_LIST`); `humps` (265-335): of the HUMPS table the columns `line`, `hump`, `direction`, `began_received_ns`, `began_by`, `came_from`, "
   "`value_at_the_beginning`, `other_side_most_one_sided_value`, and every column of `HUMP_COLUMNS` (105-152) whose name holds `low` or `price` (name each); whether `humps` reads the swing list or the output "
   "of `turns`; `LINES`; `AT_ITS_BEGINNING`. IN `swing_candidates.py`: `KINDS`; `LATER_THAN_ITS_TICK` (140-145, whole); `tick_layers`, `stored_rows`, `tape_trades` (every file each opens); `new_prices`, "
   "`_nearest`, `line_states`, `read_at`; `candidates` (281-395): HOW A ROW OF KIND `a line came over` IS MADE, every statement, and of the STEP-3 table the columns `candidate`, `line`, `hump`, `direction`, "
   "`began_received_ns`, `print_position_on_tape`, `seconds_fell`, `steps_fell`, `line20_stands`, `line60_stands`; and what `candidates` takes from `swings` (the swing list) and from `found` (the humps)"),
 1083: ("root/look_ahead.py, lines 1 to 350 and 739 to 770, and root/swing_fitting.py, lines 100 to 470", "`look_ahead.py` lines 1 to 350 and 739 to 770, and `swing_fitting.py` lines 100 to 470", "look_ahead.py",
   "IN `look_ahead.py`: `the_book` (122-212: every file and column it opens, how the book is walked level by level, what `upto` does, every key it gives); `_stands`, `_seat`; `the_lines` (272-313); "
   "`the_readings` (325-349); and of the readings `size_at_the_best_quote` and `size_of_the_best_3_levels` (the names of `BOOK_READINGS`, line 91): the statements that make each, what each reads, and what its "
   "values are (a number, a side, a word); `LEVELS`, `READINGS`, `make` (739-749). IN `swing_fitting.py` lines 100 to 470: `_look_ahead_columns` (about 154-163), `_look_ahead_at`, `_so_far`, `context` "
   "(379-400: every key of the dict it returns and where each comes from), `tape_sides` (370-376), `hold_state`; the declarations in `CALL_OWN` and `START_OWN` of `origin_size_at_the_best_quote`, "
   "`origin_size_of_the_best_3_levels`, `origin_line20`, `origin_line60`, `origin_last_call_line`, and of the four figures `old_stretch_prints`, `old_stretch_contracts_its_way`, "
   "`old_stretch_print_steps_its_way`, `old_stretch_fall_into_the_low_steps` (what each is said to be, quoted whole); and `KIN_COLUMNS`, `HUMP_COLUMNS`, `STEP_3_COLUMNS`, `JOIN_COLUMNS` (each list whole)"),
}
for run, (what, lines, first_file, named) in JOBS.items():
    c = COMMON.replace("# Scout run 1077: hand-back", f"# Scout run {run}: hand-back")
    (B / f"run-{run}.md").write_text(f"# Brief of scout run {run} (Haiku): THE TRACE OF WHAT THE 42 PIECES NEED, THE LOWER PROGRAMS: {what}\n\n" + c +
        f"\n{FOUND}\n\nYOUR ASSIGNED LINES: {lines}, in the copies under `{COPIES}/`.\n\nTHE NAMED THINGS: {named}.\n")
    plan(run, f"the trace of what the 42 pieces of the 86 stacks need, the lower programs (after scout runs 1077 to 1080): {what}: where each named thing is made, what it reads, and every statement that reads later than its own row; exact pointers, no interpretation", NOTE)

W = f"{RU}/the-real-time-calculations-s50/history-windows"
PARTS = {1084: (1, 2), 1085: (3, 4, 5), 1086: (6, 7), 1087: (8, 9), 1088: (10, 11), 1089: (12, 13)}
idx = json.loads(Path("the-real-time-calculations-s50/history-windows/INDEX.json").read_text())["index"]
for run, parts in PARTS.items():
    ws = [w["window"] for w in idx if w["part"] in parts]
    files = ", ".join(f"`{W}/part-{p:02d}.md`" for p in parts)
    (B / f"run-{run}.md").write_text(f"""# Brief of scout run {run} (Haiku): THE COMPLETE HISTORY OF WHAT WAS SAID ON WHO MAKES THE CALCULATIONS IN REAL TIME: windows W{ws[0]:04d} to W{ws[-1]:04d}

You are the scout. READ ONLY, with your own tool Read: no search is needed, no edit, no commit, no command, no sub-agent, no write into the graph. Read first, whole: this brief; then the common head `{HEADP}` (its rules hold for you; most speak of commands you do not have).

WHY: Greg said on 2026-12-27 of scout run 1074, which looked for what was said about Root (from the Frankie work) making the calculations in real time and left long lines unread because its searches cut them: "Get the complete history though. Get him back out to complete what he missed". A script has now written, UNCUT, every place in the text files of the three repositories where a real-time word stands, or where Root stands beside a calculation word: 1,657 WINDOWS in 13 part files. Each window has a head line `### W<number> | <repository>:<file> | line <n> | characters <a> to <b> of <c>` and under it the text of that place (700 characters each side of the word inside its own line; wrapped at 1,400 characters). MK is `/home/user/Markets`, MD is `/home/user/markets-data`, PTP is `/home/user/paper-trading-platform`.

YOUR PARTS: {files}: windows W{ws[0]:04d} to W{ws[-1]:04d}, {len(ws)} windows. READ EVERY LINE OF THEM, by Read with offset and limit in pieces of at most 250 lines, from line 1 to the last line of each file; if a Read comes back cut, read the cut part by offset and limit. Open nothing else: not the files the windows come from, nothing under `/home/user/Markets` (a Read there attaches a 68,000-character file to every later reply), nothing of trade days 2023-10-18 and 2023-10-16.

WHAT YOU ARE LOOKING FOR, in each window: words that say (a) WHO makes, will make or should make calculations IN REAL TIME, LIVE, AT THE TICK AS THE TAPE COMES IN, for paper trading or live trading (Root, ROOT, a second or live version of ROOT, Frankie, Granite, BOSS, an agent, a model, a pod, the platform, a program); (b) ROOT (in any of its meanings) TAKING OVER a job, or its ROLE in real time against its role in the build; (c) WHICH calculations have to be made in real time or at the tick when the work goes live, or that they will have to be. A window that only uses the word "root" for a folder, a root cause, a program path or the ROOT rebuild's stored tables, or "real time" for something else (a clock, a collector, a feed's name), with none of (a), (b), (c), is NOT ABOUT IT.

YOU DO NOT INTERPRET: you do not say what was meant, which statement stands, or what should be done. WHERE YOU ARE NOT SURE a window is about it, it goes under ABOUT IT with its words: nothing is left out because you were unsure, and nothing is ranked.

THE HAND-BACK IS WRITTEN ONCE, ONLY AS THE ARGUMENT OF THE HAND-BACK CALL (`SubagentHandback`); never write the report as plain text first. Its first line exactly `# Scout run {run}: hand-back`. Then, and nothing else:
(A) LINES READ: each part file and the line ranges your Reads covered (they must cover every line).
(B) ABOUT IT: one entry for each such window, in the windows' order: `W<number> | <repository>:<file>:<line> | <who speaks, if the window shows it: Greg's quoted words, the session, a document's own text> | <the date or session, if the window shows it>` and under it THE WORDS: the sentence or sentences that say it, quoted exactly and whole (where the window cuts a sentence at its start or its end, write `[cut by the window]` there). Where several windows hold the same words (a copy of one text in another file), give each its own entry, the words once and `the same words as W<number>` in the others.
(C) NOT ABOUT IT: every other window of your parts by number, as ranges (`W0001-W0007, W0009, ...`).
(D) THE COUNT: windows under (B), windows under (C), and their sum, which must be {len(ws)}.
(E) GAPS: any line of your parts you did not read, said plainly.
No count of your own calls or replies. No summary, no closing words.
""")
    plan(run, f"the complete history of what was said on who makes the calculations in real time (Greg, 2026-12-27: \"Get the complete history though. Get him back out to complete what he missed\"): every window W{ws[0]:04d} to W{ws[-1]:04d} of the uncut text (parts {', '.join(str(p) for p in parts)}; {len(ws)} windows) read whole: each window that speaks of it with its words, every other window by number; exact pointers, no interpretation",
         "read only (Read) on the part files of research-union-current/the-real-time-calculations-s50/history-windows/, made by scratch-kept-s50-20261227/main-session/make_history_extract.py; nothing else opened; nothing of trade days 2023-10-18 and 2023-10-16; the hand-back written once, as the hand-back call's argument", calls=60, tokens=3000000)
print("written", sorted(JOBS), sorted(PARTS), {r: sum(1 for w in idx if w["part"] in p) for r, p in PARTS.items()})
