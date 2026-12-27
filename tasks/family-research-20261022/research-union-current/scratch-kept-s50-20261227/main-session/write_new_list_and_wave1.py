"""After his words on entry N-28 (2026-12-27, fiftieth session): (1) the ready table of what the 42 pieces of the 86 stacks read, from the first
paper run's own `stack-pieces.json`; (2) the plans and briefs of scout runs 1077 to 1080, the top of the trace of what those columns stand on.
Run once from research-union-current; it runs no program of ours and opens no daily file."""
import collections, json
from pathlib import Path
P = Path("paper-trading-20261123/run-plans"); B = P / "briefs-s50-20261227"; OUT = Path("the-real-time-calculations-s50")
PIECES = Path("/home/user/markets-data/paper-trading/first-paper-run-the-stacks-by-the-feed-alone-20261227/run-1/stack-pieces.json")
d = json.loads(PIECES.read_text())
cols = collections.OrderedDict()
for p in d:
    for r in p["reads"]:
        c = cols.setdefault((r["layer"], r["column"]), dict(pieces=[], stacks=set(), at=set()))
        c["pieces"].append(p["piece"]); c["stacks"].update(p["stacks"]); c["at"].add((r["known_at"]["time"], r["known_at"]["pos"]))
stacks = set(s for p in d for s in p["stacks"])
L = ["# What the 42 pieces of the 86 stacks read, column by column (2026-12-27 UTC, fiftieth session)", "",
     "Made by `scratch-kept-s50-20261227/main-session/write_new_list_and_wave1.py` from the first paper run's own file "
     "`paper-trading/first-paper-run-the-stacks-by-the-feed-alone-20261227/run-1/stack-pieces.json` (written by `tools/decider/stack_trader.py`, "
     "Markets `697d49e`). No program of ours was run and no daily file opened. Nothing here is ranked; the counts say how many pieces and stacks read a column, nothing more.", "",
     f"**{len(d)} pieces** ({sum(p['kind']=='entry' for p in d)} entry, {sum(p['kind']=='exit' for p in d)} exit) of **{len(stacks)} stacks** read "
     f"**{len(cols)} columns**: " + ", ".join(f"{n} of `{l}`" for l, n in collections.Counter(l for l, _ in cols).items()) + ".", ""]
for layer in dict.fromkeys(l for l, _ in cols):
    L += [f"## `{layer}`", "", "| column | pieces that read it | stacks | known at |", "|---|---|---|---|"]
    for (l, c), v in cols.items():
        if l == layer:
            L.append(f"| `{c}` | {len(v['pieces'])} | {len(v['stacks'])} | {'; '.join(sorted(a for a, _ in v['at']))} |")
    L.append("")
L += ["## The 42 pieces, each with the columns it reads", "", "| kind | piece | stacks | read by | columns |", "|---|---|---|---|---|"]
for p in d:
    L.append(f"| {p['kind']} | {p['piece']} | {len(p['stacks'])} | `{p['code'].split()[-1]}` | " + ", ".join(f"`{c}`" for c in sorted(set(r['column'] for r in p['reads']))) + " |")
L += ["", "## One level down: what those columns are made from, as `root/stack_layers.py` and `root/fitting_walk.py` say it (read by the main session, Markets `697d49e`)", "",
"The three layers are written from THREE STORED TABLES and the stored rows (`fitting_walk.read`, lines 100-111): the join table of `root/swing_trades.py`, "
"and the fitting's two tables `research-fitting-starts-<day>.parquet` and `research-fitting-calls-<day>.parquet` of `root/swing_fitting.py`, taken through "
"`fitting_counts.starts_table` and `fitting_counts.calls_table`.", "",
"| layer column | made from | where |", "|---|---|---|",
"| `stack-lines.kind` | starts table: `kind` (the join table's five kinds of start: at the low; above; higher, under the low; higher, under the higher low; back). Calls table: `line` and `is_a_flip` (the flips of a line; the calls of a line that are not flips) | `fitting_walk.py` 68-72, 131-133; `stack_layers.py` 114-115 |",
"| `stack-lines.side` | `direction` of either table | `fitting_walk.py` 129 |",
"| `stack-lines.apart` | the table's own `apart` (starts: `no_start`; calls: `no_way_out_read`), made in `fitting_counts` | `stack_layers.py` 117 |",
"| `stack-lines.apart_free` | starts: the same; calls: not (seen at its tick, and `no_way_out_read` empty or one of the two bail reasons, and it has a tick) | `fitting_walk.py` 131-135 |",
"| `stack-lines.dipole_at_the_origin` | `origin_line60` of either table | `fitting_walk.py` 139 |",
"| `stack-lines.at_the_origin__b3`, `__b2`, `__x2`, `__x3p`, `__x1` | ALWAYS EMPTY: the program refuses a filled cell for any way out but `bq` and `x3q` | `stack_layers.py` 49, 127-141 |",
"| `stack-lines.m__<member>` (ten of them) | the table's own column of that name, laid by its words or its sign | `fitting_walk.py` 584-601 |",
"| the origin of a line | `origin_position_on_tape`; it must be the last row of its exchange event, and its quotes must be the stored row's | `fitting_walk.py` 136-150 |",
"| `stack-calls.*` (11 read) | the calls table's own columns: `call_line`, `line`, `direction`, `is_a_flip`, `tick_position_on_tape`, four standing columns of the five (`old_stretch_prints_standing`, `old_stretch_print_steps_its_way_standing`, `old_stretch_fall_into_the_low_steps_standing`, `old_stretch_standing_mean_of_the_four`), two of the count's 51 forms (`flips_buying_less_selling_the_mean_of_the_four_at_0_9`, `..._fall_into_the_low_at_0_8`) | `stack_layers.py` 157-188; `swing_fitting.py` 74-81 |",
"| `stack-closes.*` | for a way out `x`: the two tables' columns `<x>`, `<x>_position_on_tape` (and `<x>_result`) through `fitting_counts.base_way`; the pieces read five of the ten: `b2`, `b3`, `x1`, `x2`, `x3p` | `fitting_walk.py` 312-320; `stack_layers.py` 191-224 |",
"| `rows.best_bid`, `rows.best_ask` | the stored rows (already made one tick at a time) | |", "",
"WHAT NO PIECE READS, of what the layers and the tables hold: 307 of the 317 members; the ways out `b1`, `bq`, `x3q`, `j1`, `j2` as a close (b3 is defined after b1: the trace says whether b1 is still needed under it); "
"the standing of `contracts`; 49 of the count's 51 forms; `began_by`, `hump`, `seen_at_its_tick` as a stack-calls column (the last is read under `apart_free`); the origin's two quote columns of the lines; a third, a tenth; the trade day's net way.", "",
"NOT YET KNOWN (the trace of scout runs 1077 to 1080 and the runs after them): which statements of `fitting_counts.py`, `swing_fitting.py`, `swing_trades.py` and the programs under them "
"(the lows, the candidates, the bails, the rides, the turns, price's swings, the look-ahead readings) the columns above stand on, and which of those read a row later than the one they fill.", ""]
(OUT / "WHAT_THE_42_PIECES_READ_20261227.md").write_text("\n".join(L))

HEADP = "/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/run-plans/briefs-s50-20261227/head.md"
COPIES = "/home/user/out/s50/programs/root"
TABLE = "/home/user/markets-data/tasks/family-research-20261022/research-union-current/the-real-time-calculations-s50/WHAT_THE_42_PIECES_READ_20261227.md"
MEMBERS = ["line60_last_call_low_steps_from_the_bail_level", "origin_line20_flips_with_less_against_the_mean_of_the_four_weighted", "origin_size_of_the_best_3_levels",
           "origin_size_at_the_best_quote", "dipole_with_at_the_origin", "origin_line20", "origin_line20_flips_with_less_against_print_steps_weighted",
           "origin_line20_flips_with_less_against_print_steps_at_0_3", "count_at_the_origin_with_less_against_the_mean_of_the_four_at_0_9",
           "origin_line60_flips_with_less_against_the_mean_of_the_four_at_0_9"]
MEMB = "; ".join(f"`{m}`" for m in MEMBERS)
def common(run):
    return f"""You are the scout. READ ONLY, with your own tools (Read, Grep, Glob): no edit, no commit, no command, no sub-agent, no write into the graph. Read first, whole: this brief; then the common head `{HEADP}` (its rules hold for you; most speak of commands you do not have).

WHY (Greg, 2026-12-27): "We have to pare down what is actually needed first and not just dump a lot of unnecessary calcs on him. Do we know exactly what we need for all of our stack pieces?" and "a real time version of root that only does necessary calcs and not the full list that he did before. This would be a new list that starts from scratch." The 42 pieces of the 86 stacks read 37 columns of three layers; the table `{TABLE}` (read it whole: it is short) names them and what they are made from one level down. YOUR JOB is one program of the next level down: for the things this brief NAMES, where each is made, what it reads, and every statement in its making that reads later on the tape than the row it fills.

WHERE YOU READ: BYTE COPIES of the programs of Markets `697d49e`, under `{COPIES}/` (same file names, same line numbers as `/home/user/Markets/root/`). READ THE COPIES. DO NOT Read, Grep or Glob anything under `/home/user/Markets`: a Read there attaches a 68,000-character file to every later reply of yours and your token limit does not carry it. Write your pointers as `root/<file>.py:<line>`.

HOW YOU READ: the lines this brief assigns are read WHOLE, every line, by Read with offset and limit in pieces of at most 350 lines; a search is no reading. If a Read comes back cut, read the cut part by offset and limit. Nothing of trade days 2023-10-18 and 2023-10-16 is opened; your searches carry the exclusions `!**/*20231018*` and `!**/*20231016*`; no `*.parquet`, no packed file, nothing under an `architect-options-20261226/` folder. No program is run.

YOU DO NOT INTERPRET. You do not say whether a thing could be made at the tick, what should be built, or what matters. You give pointers and the program's own statements, quoted exactly with their line numbers.

THE HAND-BACK IS WRITTEN ONCE, ONLY AS THE ARGUMENT OF THE HAND-BACK CALL (`SubagentHandback`); never write the report as plain text first. Its first line exactly `# Scout run {run}: hand-back`. Then, and nothing else:
(A) LINES READ: the file and the line ranges your Reads covered (they must cover every assigned line; say so if they do not).
(B) INPUTS OPENED: every statement in the assigned lines that opens or takes a stored file or a table (a parquet, a json, a folder of the daily files, another module's reader): the line, the statement, the file's name pattern, the columns taken where the text names them.
(C) ONE BLOCK FOR EACH NAMED THING, headed `### <its name>`, with five lines: MADE AT (function, lines); THE STATEMENTS that assign it, quoted whole with line numbers (all of them); READS (every column, array, table and other function it reads, by name, with the line); LATER THAN ITS OWN ROW (every statement in its making that reads a row after the one being filled, or the whole table or trade day at once: a sort, a `searchsorted` over the table, a `shift`, a `diff`, a cumulative made from the end, a max, min, rank, third or tenth over the table, the trade day's last row or end: quoted with its line; or the words `none found in lines X to Y`); KNOWN-AT WORD (what the program's own text says of when it is known, quoted, with the line; or `none said`).
(D) NAMED THINGS NOT FOUND in the assigned lines, each by name.
(E) OTHER PROGRAMS CALLED in the making of a named thing: `module.function`, the calling line.
(F) GAPS: anything assigned that you did not read, said plainly.
No count of your own calls or replies (the transcript counts them). No summary, no essay, no closing words.
"""
def plan(run, task, note):
    (P / f"run-{run}.json").write_text(json.dumps({
        "run": run, "session": "session_017eY1WPr2UHKgRToGLGXR9K", "agent": "scout", "model": "haiku (the scout's agent file)", "task": task,
        "written_before_the_run_started": True, "max_model_calls": 80, "max_sub_agents": 0, "max_concurrent_workers": 1, "max_tool_calls": 80,
        "max_tokens": 4000000, "max_wall_clock_s": 2400, "max_retries": 0,
        "max_retries_is": "the same search or read sent again after it failed; a search sent again with other words is not a retry",
        "max_graph_writes": 0, "max_graph_writes_is": "writes into the real graph of markets-data",
        "max_tokens_is": "the transcript's sum (every model reply's usage record, cache reads included), by the rule of the forty-first session's audit",
        "on_reaching_a_limit": "each figure is reported against and the looking up goes on to its end (Greg, 2026-11-30: a limit is gone through, not stopped at)",
        "note": note, "tickets": []}, indent=1) + "\n")
NOTE = ("read only, the scout's own tools (Read, Grep, Glob), on byte copies of Markets 697d49e under /home/user/out/s50/programs/root/ (no Read under /home/user/Markets: "
        "auditor run 1076's line 4); nothing of trade days 2023-10-18 and 2023-10-16; no packed file; no program run; the hand-back written once, as the hand-back call's argument")
JOBS = {
 1077: ("root/fitting_counts.py, whole (lines 1 to 1004)", "`fitting_counts.py` lines 1 to 1004",
   "the functions `calls_table` and `starts_table` (every column each takes and from which file; how each makes the table's `apart`, `key`, `N`, `name`, `known` and the column `_gap`); "
   "`base_way` (for a way out `x`: every column it reads, and how its `cat`, `pos`, `own`, `other` and `seconds` are made); the names `CLOSED_LATER`, `AT_ORIGIN`, `NO_LIFE`, `APART`, `NOT_WITH`, `EARLY`, `TURNING`, `EMPTY`; "
   "`members_of` (how a member's `how`, `known` and `later` are decided); `sign_words`; `by_change`; `net_way`; and EACH OF THE TEN MEMBERS, by every line that names it or makes its name from parts: " + MEMB),
 1078: ("root/swing_fitting.py, lines 1 to 620", "`swing_fitting.py` lines 1 to 620",
   "of the STARTS table (`research-fitting-starts-<day>.parquet`) the columns `kind`, `direction`, `no_start`, `trade_line`, `origin_position_on_tape`, `origin_received_ns`, `origin_best_bid`, `origin_best_ask`, `origin_line60`, `origin_line20`; "
   "of the CALLS table (`research-fitting-calls-<day>.parquet`) the columns `call_line`, `line`, `hump`, `began_by`, `direction`, `is_a_flip`, `seen_at_its_tick`, `no_way_out_read`, `tick_position_on_tape`, `tick_received_ns`, the four standing columns `old_stretch_prints_standing`, `old_stretch_print_steps_its_way_standing`, `old_stretch_fall_into_the_low_steps_standing`, `old_stretch_standing_mean_of_the_four`, the two count columns `flips_buying_less_selling_the_mean_of_the_four_at_0_9` and `flips_buying_less_selling_fall_into_the_low_at_0_8` (and the code that makes every `flips_buying_less_selling_<form>`), and on the calls table the ways out `b2`, `b3`, `x1`, `x2`, `x3p` with `<x>_position_on_tape` and `<x>_result`; "
   "the function `placed`; where each of the two files is written and from which inputs; and EACH OF THE TEN MEMBERS: " + MEMB + ". A named thing made in lines 621 to 1173 goes under (D) with the words `not in my lines`: scout run 1079 reads those"),
 1079: ("root/swing_fitting.py, lines 580 to 1173", "`swing_fitting.py` lines 580 to 1173",
   "the same named things as scout run 1078 (which reads lines 1 to 620 of the same file): of the STARTS table the columns `kind`, `direction`, `no_start`, `trade_line`, `origin_position_on_tape`, `origin_received_ns`, `origin_best_bid`, `origin_best_ask`, `origin_line60`, `origin_line20`; "
   "of the CALLS table the columns `call_line`, `line`, `hump`, `began_by`, `direction`, `is_a_flip`, `seen_at_its_tick`, `no_way_out_read`, `tick_position_on_tape`, `tick_received_ns`, the four standing columns `old_stretch_prints_standing`, `old_stretch_print_steps_its_way_standing`, `old_stretch_fall_into_the_low_steps_standing`, `old_stretch_standing_mean_of_the_four`, the two count columns `flips_buying_less_selling_the_mean_of_the_four_at_0_9` and `flips_buying_less_selling_fall_into_the_low_at_0_8` (and the code that makes every `flips_buying_less_selling_<form>`), and on the calls table the ways out `b2`, `b3`, `x1`, `x2`, `x3p` with `<x>_position_on_tape` and `<x>_result`; "
   "where each of the two files is written and from which inputs; and EACH OF THE TEN MEMBERS: " + MEMB + ". A named thing made in lines 1 to 579 goes under (D) with the words `not in my lines`"),
 1080: ("root/swing_trades.py, whole (lines 1 to 812)", "`swing_trades.py` lines 1 to 812",
   "of the JOIN TABLE the columns `trade_line`, `kind`, `direction`, `no_start`, `origin_position_on_tape`, `origin_received_ns`, `origin_best_bid`, `origin_best_ask`, and the start print's own columns; THE BAIL LEVEL of a line (where it comes from, for each of the five kinds of start); "
   "the ways out `b2`, `b3`, `x1`, `x2`, `x3p`, and `b1` because bail 3 is said to come after the print bail: for each, the code that finds its closing tick (`<x>`, `<x>_position_on_tape`, `<x>_result`), with the guard of `x3p` and the trade's highest print of `x2`; "
   "and which columns of `LOWS_COLUMNS`, `STEP_3_COLUMNS` and `RIDES_COLUMNS` (lines 128 to 137) the named things read, each with the line that reads it"),
}
for run, (what, lines, named) in JOBS.items():
    (B / f"run-{run}.md").write_text(f"# Brief of scout run {run} (Haiku): THE TRACE OF WHAT THE 42 PIECES NEED, ONE PROGRAM: {what}\n\n" + common(run) +
        f"\nYOUR ASSIGNED LINES: {lines}, in the copy `{COPIES}/{what.split(',')[0].split('/')[1]}`.\n\nTHE NAMED THINGS: {named}.\n")
    plan(run, f"the trace of what the 42 pieces of the 86 stacks need, after Greg's words of 2026-12-27 on entry N-28 (a real-time ROOT that makes only the necessary calculations; a new list from scratch): {what}: where each named column is made, what it reads, and every statement that reads later than its own row; exact pointers, no interpretation", NOTE)
head = B / "head.md"
t = head.read_text().rstrip("\n")
add = ("- ADDED 2026-12-27 UTC, AFTER HIS WORDS ON ENTRY N-28, for the runs from 1077 on: `/home/user/out/bin/peak` IS MADE (the kept copy of the forty-fifth session's). BYTE COPIES of the programs of "
       "Markets `697d49e` `root/*.py` are under `/home/user/out/s50/programs/root/` (same names, same line numbers): A SCOUT READS THE COPIES and does not Read, Grep or Glob under `/home/user/Markets` "
       "(a Read there attaches `CLAUDE.md`, about 68,000 characters, to every later reply: auditor run 1076). The ready table of what the 42 pieces read: "
       "`research-union-current/the-real-time-calculations-s50/WHAT_THE_42_PIECES_READ_20261227.md`.")
if "AFTER HIS WORDS ON ENTRY N-28" not in t:
    head.write_text(t + "\n\n" + add + "\n")
print("pieces", len(d), "columns", len(cols), "briefs", sorted(JOBS))
