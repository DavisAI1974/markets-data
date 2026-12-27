"""The plans and briefs of scout runs 1090 to 1092: the top and the bottom of the real-time ROOT's job (what the stack trader takes from the feed at a
tick; how the feed hands the three layers; how the two lines are made read by read and at the tick). Run once from research-union-current."""
import json
from pathlib import Path
P = Path("paper-trading-20261123/run-plans"); B = P / "briefs-s50-20261227"
old = (B / "run-1077.md").read_text()
COMMON = old[old.index("You are the scout."):old.index("\nYOUR ASSIGNED LINES")]
a, b = COMMON.index("WHERE YOU READ:"), COMMON.index("HOW YOU READ:")
HEAD, TAIL = COMMON[:a], COMMON[b:]
WHERE = ("WHERE YOU READ: BYTE COPIES of the programs of Markets `697d49e` and of the platform `7cf28a1`, under `/home/user/out/s50/programs/` (the folders `root/`, `tools-decider/` "
         "(the files of Markets `tools/decider/`), `crypto_ng/`, `paper_platform/`; same file names, same line numbers). READ THE COPIES. DO NOT Read, Grep or Glob anything under "
         "`/home/user/Markets` or `/home/user/paper-trading-platform`: a Read under Markets attaches a 68,000-character file to every later reply of yours and your token limit does not carry it. "
         "Write your pointers as `<folder>/<file>.py:<line>` with the folder as it is in the repository (`tools/decider/`, `root/`, `crypto_ng/`, `paper_platform/`).\n\n")
FOUND = ("WHAT THE TRACE HAS FOUND SO FAR (scout runs 1077 to 1083), so you know why your things are named: the three layers `stack-lines`, `stack-calls` and `stack-closes` were written "
         "AFTERWARDS from whole-trade-day tables. A real-time maker has to hand the trader the same things at the same ticks from the tape alone. Two keys of those tables are numbered "
         "over the whole trade day: `call_line` (all the calls of the 20-second line first, then all of the 60-second line) and `trade_line` (the starts in the order of their start "
         "prints). The lines' READS are of two kinds: a read made by a trade, and a read made by TRADES LEAVING the span (no trade at that moment).")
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
NOTE = ("read only, the scout's own tools (Read, Grep, Glob), on byte copies of Markets 697d49e and platform 7cf28a1 under /home/user/out/s50/programs/ (no Read under /home/user/Markets or "
        "/home/user/paper-trading-platform); nothing of trade days 2023-10-18 and 2023-10-16; no packed file; no program run; the hand-back written once, as the hand-back call's argument")
JOBS = {
 1090: ("WHAT THE STACK TRADER TAKES AT A TICK: tools/decider/stack_trader.py, whole (lines 1 to 524), and tools/decider/stack_compare.py, whole (lines 1 to 156)",
   "`tools-decider/stack_trader.py` lines 1 to 524 and `tools-decider/stack_compare.py` lines 1 to 156",
   "IN `stack_trader.py`: `refuse_afterwards`, `load_stacks`, `day_end_ns`; the class `Trader`: `__init__` (every thing it keeps between ticks, by name), `steps`, `aligned`, `_call`, `at_or_above`, "
   "`read`, `tick`, `_offer`, `_named`, `_close`, `finish`; `branches`, `pieces`, `run`, `read_go_for`, `main`. FOR `tick` AND `run`: what a `tick` object is (every attribute or key of it that the "
   "trader reads, each with its line), what `walk` is and who makes it, and THE ORDER inside one tick in which the trader takes the rows of `stack-closes`, of `stack-calls`, of `stack-lines` and the "
   "quotes of `rows`. FOR EVERY COLUMN the trader reads of a row of `stack-lines`, of `stack-calls`, of `stack-closes` and of `rows`: the statement that reads it, quoted, and what is done with it. "
   "FOR THE KEYS `call_line`, `key`, `table`, `line`, `call_line` again where a start names its call, `tick_position_on_tape`, `close_position_on_tape`, and any line number of a start: say for each "
   "statement that uses it whether the value is LOOKED UP OR COMPARED FOR EQUALITY ONLY, or is USED AS A NUMBER (compared by order, added, subtracted, sorted by, written into the trade's own line); "
   "quote the statement. WHAT IT WRITES: every field of a trade's line and of the receipt, and where each comes from. IN `stack_compare.py`: what two things it compares, the files it opens, the keys "
   "it joins by, and what it writes. In place of the line LATER THAN ITS OWN ROW give, for each function, the line HELD BETWEEN TICKS (what of an earlier tick it reads)"),
 1091: ("HOW THE FEED HANDS THE ROWS AND THE THREE LAYERS FORWARD: tools/decider/feed_rows.py, whole (lines 1 to 985)",
   "`tools-decider/feed_rows.py` lines 1 to 985",
   "every function and class of the file (its line range, its signature, the first line of its docstring); THE WALK: the function that gives the ticks one after another, what one tick holds (every "
   "attribute or key, each with the statement that sets it), and what a consumer is handed for a layer at a tick (a row as a dict? a list of rows? by what name); HOW A ROW OF A LAYER IS PLACED AT A "
   "TICK: for each of the layers `rows`, `stack-lines`, `stack-calls`, `stack-closes` (and the general rule for a layer), which column of the layer says the tick it is handed at, where that rule is "
   "read from (a table, a file, `tools.kgraph.known_at`: quote the statements), and the order of several rows of one layer at one tick; the reading forward in pieces (rows in parts, per-tick layers "
   "by windows, facts in key order by batches): the statements; every file or folder pattern it opens; every statement that refuses or passes over `afterwards/`; what it does at the trade day's "
   "first and last tick; and every statement that reads a row later than the tick being handed (or the words `none found in lines X to Y`)"),
 1092: ("HOW THE TWO LINES ARE MADE, READ BY READ AND AT THE TICK: crypto_ng/tick.py lines 1 to 135, root/crypto_ng_tick.py whole (1 to 833), root/leg_renders.py whole (1 to 388), paper_platform/inputs.py whole (1 to 102), and the statements of root/ that assign `exhaustion_20s` and `dipole_60s`",
   "`crypto_ng/tick.py` lines 1 to 135; `root/crypto_ng_tick.py` lines 1 to 833; `root/leg_renders.py` lines 1 to 388; `paper_platform/inputs.py` lines 1 to 102; and, found by a Grep for "
   "`exhaustion_20s` and for `dipole_60s` over `/home/user/out/s50/programs/root/` (give every hit, file and line), the whole function around each statement that ASSIGNS one of the two (not one that only reads it)",
   "IN `crypto_ng/tick.py`: `reads` (77-112: every statement; what a READ is, when a read is made by a trade and when by trades leaving, the moment of each, what `until_ns` does, every key of the "
   "dict it returns), `line` (115-122: every statement; what `quiet`/nothing-traded is), `recount`. IN `root/crypto_ng_tick.py`: `sides_of` (every statement: what side a read has when the line is "
   "zero or empty); the function that writes `crypto-ng-tick-tape-trades-<day>.parquet` (its columns and what a `side` of `None` is), the functions that write the two stored line files (their "
   "names and columns: `moment_received_ns`, `position_on_tape`, `bought`, `sold`, `nothing_traded` and any other), and which trades enter a line (sided only?). IN `root/leg_renders.py`: `LINES`, "
   "`PRICE_UNIT`, `table`, `stored` (every file it opens and every key it gives, in particular `position`, `time`, `price`, `exhaustion`, `exhaustion_at`, `dipole`, `dipole_at`). THE TWO PER-TICK "
   "COLUMNS `exhaustion_20s` and `dipole_60s` of the layer `calc-research_columns`: the statements that assign them and WHICH READ a tick takes (the last read at or before the tick's nanosecond? "
   "the last read at or before the tick's place on the tape? what of a read made by a later trade of the same nanosecond, and of a read of trades leaving at the tick's own nanosecond): quote. IN "
   "`paper_platform/inputs.py`: the classes `Flow` and `StrategyInputs`, every statement: what `Flow.add`, `Flow.expire`, `Flow.change`, `Flow.next_expiry_ns` do, what `StrategyInputs.at(message)` "
   "returns for a tape message, which functions of `root` or `crypto_ng` it calls, and whether it makes a read when trades leave the span between two messages"),
}
for run, (what, lines, named) in JOBS.items():
    c = (HEAD + WHERE + TAIL).replace("# Scout run 1077: hand-back", f"# Scout run {run}: hand-back")
    (B / f"run-{run}.md").write_text(f"# Brief of scout run {run} (Haiku): THE REAL-TIME ROOT'S JOB, ITS TOP AND ITS BOTTOM: {what}\n\n" + c +
        f"\n{FOUND}\n\nYOUR ASSIGNED LINES: {lines}.\n\nTHE NAMED THINGS: {named}.\n")
    plan(run, f"before the plan of the real-time ROOT (after scout runs 1077 to 1083): {what}: where each named thing is made, what it reads, what it hands on; exact pointers, no interpretation", NOTE)
print("written", sorted(JOBS))
