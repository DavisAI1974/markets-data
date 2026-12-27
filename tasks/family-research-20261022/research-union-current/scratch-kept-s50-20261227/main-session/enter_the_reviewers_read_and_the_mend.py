"""Fiftieth session, 2026-12-27 UTC, after reviewer run 1095 and auditor run 1096 were kept: enters the reviewer's read and the
mend of the list and the plan under entry N-28, the decisions file's line, the ledger's correcting line, the lines of auditor
run 1096 in the common head, and the line the reviewer asked for in the table of the 42 pieces. Run once from research-union-current."""
from pathlib import Path
RU = Path(".")
S50 = "the-real-time-calculations-s50"
LIST = f"`{S50}/THE_NEW_LIST_FROM_SCRATCH_WHAT_THE_REAL_TIME_ROOT_MAKES_20261227.md`"
PLAN = f"`{S50}/PLAN_THE_REAL_TIME_ROOT_AND_ITS_BLIND_TEST_20261227.md`"
REV = "`paper-trading-20261123/reviews-20261124/REVIEW_RUN_1095_THE_PLAN_OF_THE_REAL_TIME_ROOT_AND_ITS_BLIND_TEST_BEFORE_ANY_BUILDER_STARTS.md`"

joined = (
    "  JOINED 2026-12-27 UTC, FIFTIETH SESSION: THE REVIEWER HAS READ THE PLAN; THE LIST AND THE PLAN ARE MENDED FROM ITS READ (ANSWERED IN PART: nothing is built, fetched or run). "
    "Reviewer run 1095, word for word: " + REV + " (audited by run 1096, which corrected eight of its line numbers: `paper-trading-20261123/audits-20261124/AUDIT_RUN_1096.md`). "
    "THIRTEEN THINGS TO MEND BEFORE A BUILDER STARTS, all taken into " + LIST + " and " + PLAN + " (the first writings are in git at markets-data `dfde2040`; the joined line above stays "
    "as written, and where it differs from this one this one says what stands). WHAT CHANGED, in the reviewer's order: (M1) the stored rows of trade day 2023-10-02 begin at the "
    "exchange's Sunday start-up with the cleared book, the two build days' rows begin from a book picture, so the seat at the cleared book is first met on the test day: both seats "
    "are written, and the test has a step 0 that walks the book alone and holds it to each row's own totals; (M2) four more row columns for the book's seat and check; (M3) the run is "
    "given a folder that holds the rows and the book picture and nothing else, which is the wall (the walk asked for nothing hands every layer but the stack layers; it is asked with "
    "an empty list); (M4) from `root/` the package takes only named constants and words, held by a test of its import lines; (M5, M6) A TABLE OF EXACTLY WHAT IS MADE, layer by layer, "
    "is in the list, and the compare holds everything made to the stored tables that hold it, handed or not, and lists what the stored layers hold that is not made; (M7) THE SECOND OF "
    "THE THREE THINGS IS LARGER THAN FIRST WRITTEN: where trades leave the span at the nanosecond of a later trade and the line crosses zero and comes back, a forward program makes two "
    "more humps and two more calls than the stored line, and from there every later standing and count of that line, and so members, exits and trades, can differ to the trade day's "
    "end; calls are matched by line, tick and way, the first difference of each line named; (M8) a call's `no_way_out_read`, `apart` and `apart_free` are known at its ORIGIN, not its "
    "tick; (M9) a close is made only for a line that is not apart; (M10) the count member is empty on a call for which no way out is read, and members are handed as words; (M11) the "
    "run program has its own go, which names it, and holds the go to its number of runs itself; (M12) a facts-only mode that never builds the trader; (M13) IT IS A SECOND WRITING: the "
    "two lines are made by the stored functions called as they are, everything above them is written again, forward, and shown equal on the trade days compared and on no other, which "
    "differs from the sentence of 2026-11-23 (\"uses ROOT's own calculation code\"): put to him. TAKEN FROM ITS THIRTEEN \"SHOULD\": `crypto_ng.tick.reads` is called itself at the tick "
    "on the trades still inside the span (nothing of it written again); LESS IS MADE: the lines, members and closes of a call are made only for the flips of line60, the one kind of "
    "call a stack starts from; the 30-minute test of 2026-11-29 does NOT show the forward rule right (it held values at ticks, not reads, and was on 2023-10-02 itself); exact "
    "fractions; the leakage gate as the stored rows cut in the file, because `odcore/leakage.py` shuffles later prices and sizes and wants whole arrays (a substitution, told to him). "
    "THE TEST IS NOW THREE STEPS under one go: the book alone; the facts, blind, and their compare (the test he asked for); the stack trader, which with the same facts must make the "
    "same 7,343 lines. SAID SO IT IS NOT READ FOR MORE: a match repeats a known result on the trade day the stacks were fitted to; 7,343 is lines over 86 stacks side by side, not "
    "different trades; it does not show a live feed is kept up with. FOUND BY THE REVIEWER AND PUT TO HIM: nothing in the stack trader or the walk excludes the settlement window "
    "(his standing rule: every backtest excludes it); the first paper run did not either. PUT TO HIM, NOT ANSWERED: the second writing; the test's trade day and its three steps; the "
    "package beside `root/` and not under `root/calcs/`; the cut tape in place of `odcore/leakage.py`; the settlement window."
)
research = RU / "ALL_RESEARCH_IN_ONE_PLACE.md"
text = research.read_text()
assert "THE REVIEWER HAS READ THE PLAN; THE LIST AND THE PLAN ARE MENDED" not in text
lines = text.split("\n")
at = [i for i, l in enumerate(lines) if l.startswith("  JOINED 2026-12-27 UTC, FIFTIETH SESSION: THE COMPLETE HISTORY, THE NEW LIST FROM SCRATCH")]
assert len(at) == 1 and lines[at[0] + 1] == "" and lines[at[0] + 2].startswith("## 9. OLDER BODIES OF RESEARCH"), at
lines.insert(at[0] + 1, joined)
research.write_text("\n".join(lines))

decisions = RU / "root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md"
d = decisions.read_text()
assert "AFTER THE REVIEWER'S READ OF THE PLAN" not in d
decisions.write_text(d.rstrip("\n") + "\n\n- AFTER THE REVIEWER'S READ OF THE PLAN OF THE REAL-TIME ROOT (2026-12-27 UTC, fiftieth session; no new word of his; nothing built, fetched or run). "
    "What the read found and how the list and the plan were mended is entered under entry N-28 of `ALL_RESEARCH_IN_ONE_PLACE.md` (its joined line \"THE REVIEWER HAS READ THE PLAN; THE "
    "LIST AND THE PLAN ARE MENDED FROM ITS READ\") and not here. DECIDED BY THE MAIN SESSION, HIS TO CORRECT: the thirteen things are all taken; less is made than first listed (a call's "
    "line only for the flips of line60); the test is three steps under one go (the book alone, the facts blind, the stack trader). PUT TO HIM, NOT ANSWERED, none of which blocks the "
    "first builder run: that everything above the two lines is a second writing held equal to the stored tables, where the record of 2026-11-23 says \"uses ROOT's own calculation "
    "code\"; which trade day is the test; the package beside `root/` and not under `root/calcs/`, and `crypto_ng.tick.reads` and `line` called from it; the cut tape in place of "
    "`odcore/leakage.py` for the leakage gate; that nothing in the stack trader excludes the settlement window.\n")

ledger = RU / "WHAT_IS_DONE_AND_IS_NOT_DONE_AGAIN.md"
l = ledger.read_text()
assert "THE REVIEWER'S READ OF THE PLAN IS DONE AND AUDITED" not in l
ledger.write_text(l.rstrip("\n") + "\n" +
    "- **FIFTIETH SESSION: THE REVIEWER'S READ OF THE PLAN IS DONE AND AUDITED; THE LIST AND THE PLAN ARE MENDED; TWO THINGS OF THE LINE ABOVE ARE CORRECTED (2026-12-27 UTC).** "
    "CORRECTED, by auditor run 1096 (`paper-trading-20261123/audits-20261124/AUDIT_RUN_1096.md`): (1) the line above says \"ALL FOUR ARE NOW READ WHOLE\" and gives scout run 1090's "
    "kept hand-back as \"56 to 287 read before\": THAT WAS NOT SO WHEN IT WAS WRITTEN. Its lines 176 to 215 (the end of `branches`, and the blocks `pieces`, `run`, `read_go_for` and "
    "`main`) had never been read. THEY ARE READ NOW (after the audit, from the kept file, uncut), so the hand-back of run 1090 is read whole: 1 to 55, 56 to 175, 176 to 215, 216 to "
    "287, 288 to 330 of 330. The rule taken: the ranges read are added up against the file's line count before \"read whole\" is written. (2) The line above says \"NO PROGRAM OF OURS "
    "... WAS MADE\": ONE WAS RUN, `python3 -m tools.kgraph.auditor_called` (the rule's own check, three times this session by now); no other program of ours, no check file, no test, "
    "no fetch and no paper run. DONE ONCE, not done again unless the plan, the list or a program named in them changes: REVIEWER RUN 1095 (Opus; read only; 1,969,341 tokens of "
    "24,000,000; 308.6 s) on " + PLAN + " and " + LIST + " as first written (markets-data `dfde2040`) against the byte copies of Markets `697d49e`: thirteen things to mend before a "
    "builder starts, thirteen \"should\", four notes, ten answers; kept word for word: " + REV + ". AUDITOR RUN 1096 on it and on the main session: the reviewer inside every limit and "
    "read only; EIGHT OF ITS LINE NUMBERS DO NOT HOLD (files it read by a plain `sed` range) and are corrected in the mended pages and on its line (`tests-root/test_tape.py` 44 is 40, "
    "66 is 59, 67 to 72 do not state it; `feed_rows.py` 290 is 294 and 456 is 458; `rows.py` 240 and 238 to 239: 56 holds, `event_start = pos` is at 235, written at 349; "
    "`fitting_walk.py` 204 is an empty line); its tool count by name was wrong (21 Read and 16 Bash, not 22 and 15); what it says of the programs does not depend on the wrong numbers. "
    "`python3 -m tools.kgraph.auditor_called` after it: `runs=1006 not_audited=0 no_report=0`, EXIT=0 (kept on the machine: `/home/user/out/s50/auditor-called-after-1096.txt`). THE "
    "MEND: the list and the plan are written again with every one of the thirteen taken (what changed: entry N-28's joined line \"THE REVIEWER HAS READ THE PLAN\"); the table of the 42 "
    "pieces has the line the reviewer asked for (the columns the trader reads that are not a piece's). READ BY THE MAIN SESSION ITSELF FOR THE MEND, on the byte copies (said here by "
    "the rule of auditor run 1093): `tools-decider/stack_trader.py` 84 to 146, 180 to 192 and 262 to 272; `root/stack_layers.py` 92 to 224; and searches of five `root/` copies for the "
    "ten members' names (which of the two tables holds each). NOT YET DONE: the build (three builder runs; the daily files of trade days 2023-10-03 and 2023-10-17 fetched by name "
    "first; the reviewer on the final diff); the test (three steps under one go file that holds his words). Markets stands at `697d49e` and the platform at `7cf28a1`, both unchanged. "
    "THE NEXT FREE RUN NUMBER IS 1097.\n")

head = RU / "paper-trading-20261123/run-plans/briefs-s50-20261227/head.md"
h = head.read_text()
assert "ADDED FROM AUDITOR RUN 1096" not in h
head.write_text(h.rstrip("\n") + "\n\n- ADDED FROM AUDITOR RUN 1096 (2026-12-27), THE FIVE LINES, for every brief after it: (1) [the main session read lines 176 to 215 of scout run "
    "1090's kept hand-back and corrected the ledger: done, not a rule for a brief]; (2) before \"read whole\" is written, the line ranges read are added up against `wc -l`; (3) A RUN "
    "THAT CITES A LINE takes the number from a numbered read (Read, `grep -n`, `cat -n` or `awk` with `NR`), never from a plain `sed -n` range; (4) [the reviewer's corrected line "
    "numbers are taken into the mended plan and list: done]; (5) a tool count by name in a hand-back is counted from the calls, and a run's line says where its own count differs.\n")

pieces = RU / S50 / "WHAT_THE_42_PIECES_READ_20261227.md"
p = pieces.read_text()
assert "ADDED 2026-12-27 UTC, after reviewer run 1095" not in p
pieces.write_text(p.rstrip("\n") + "\n\nADDED 2026-12-27 UTC, after reviewer run 1095 (its S13): WHAT THE TRADER READS THAT IS NOT A PIECE'S OWN COLUMN, and so is not among the 37. From "
    "a handed row of `stack-lines`: `table`, `key`, `origin_position_on_tape`, `origin_own_quote_steps`, `origin_other_quote_steps` (`tools/decider/stack_trader.py` 186, 248 to 252, "
    "292). From the stored row of the tick: `position_on_tape`, `received_time_ns`, `action`, `price`, `exchange_event`, `ends_exchange_event` (197 to 201, 242). THE LINE ABOVE THAT "
    "BEGINS \"NOT YET KNOWN\" IS ANSWERED: the trace is done and audited; what stands on what is in `THE_NEW_LIST_FROM_SCRATCH_WHAT_THE_REAL_TIME_ROOT_MAKES_20261227.md` beside this page.\n")
print("entered")
