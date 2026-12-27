"""Fiftieth session, 2026-12-27 UTC, after builder run 1097 and auditor run 1098 were kept: enters the first builder run of the
real-time ROOT under entry N-28, the decisions file's line, the ledger's line (with the main session's own reads the auditor
found missing), the lines of auditor run 1098 in the common head, and corrects builder run 1099's brief BEFORE that run starts
(its reading list by function, each line number from a numbered read; what the audit found). Run once from research-union-current."""
from pathlib import Path
RU = Path(".")
B = "`paper-trading-20261123/builder-20261124/BUILDER_RUN_1097_THE_REAL_TIME_ROOT_SLICES_1_AND_2_THE_DOOR_THE_TWO_LINES_HUMPS_LOWS_AND_STARTS.md`"
A = "`paper-trading-20261123/audits-20261124/AUDIT_RUN_1098.md`"

joined = (
    "  JOINED 2026-12-27 UTC, FIFTIETH SESSION: THE FIRST BUILDER RUN OF THE REAL-TIME ROOT IS DONE AND AUDITED: SLICES 1 AND 2 (ANSWERED IN PART: two of six slices; no test, no "
    "paper run; trade day 2023-10-02 not opened). Builder run 1097, word for word with its diff: " + B + " (Markets `241ac87`, PROPOSED, NOT YET READ BY THE REVIEWER; audited by run "
    "1098: " + A + "). BUILT: the package `root_real_time/` beside `root/` (369 lines: the door `seat`, `outside`, `tick`, `end`; the trades with a side; the two lines; the lows and the "
    "five kinds of start) and its two check files. THE TWO LINES ARE MADE BY CALLING `crypto_ng.tick.reads` AND `line` THEMSELVES at the tick on the trades still inside the span; the "
    "package makes no sum of bought and sold of its own and opens nothing (the auditor's read of its import lines and of every hit of `bought` and `sold`). HELD ON THE REAL TAPE OF THE "
    "TWO BUILD DAYS, each trade day its own, every check green on its first run, NO DIFFERENCE IN ANY. TRADE DAY 2023-10-03: 878,671 rows handed one at a time (18.8 s; 902 MB at most "
    "for the whole check); 41,410 prints; reads 78,454 (the 20-second line) and 78,446 (the 60-second line), each equal read for read to one whole-day call of the stored function and "
    "to the stored line files; the value of each line at all 878,671 ticks equal to the stored columns `exhaustion_20s` and `dipole_60s`; humps 4,579 and 2,579; lows 10,572; 23,501 "
    "lines equal to the stored join table (10 columns) and to table 0 of the placed `stack-lines` (11 columns), EACH GIVEN BACK AT THE TICK OF ITS OWN ORIGIN; seven prefix rows (the "
    "package handed only the rows up to each gives the same as the whole walk gave up to it). TRADE DAY 2023-10-17: 845,246 rows (13.7 s; 855 MB); 33,703 prints; reads 61,425 and "
    "61,421; values at 845,246 ticks; humps 4,103 and 2,310; lows 9,873; 22,180 lines; seven prefix rows. THE LIST'S SECOND THING (trades leaving the span at the nanosecond of a later "
    "trade or print): BOTH ITS COUNTS ARE ZERO ON BOTH BUILD DAYS, so it never happened there and its branches were never run. NEVER EXERCISED ON THE BUILD DAYS (the builder's four and "
    "the auditor's two): those branches; the check's path that lists such differences; `end()` making a read (no read after the last tick on either day); `seat` (it only keeps what it "
    "is handed: the book is slice 4); the door's refusal of a price that is not a whole price step; `outside()`. WHAT THE AUDIT FOUND SHORT: the builder never read lines 101 to 151 of "
    "`tests/root/test_tape.py` (its output was cut; they hold the text test on calculations it was told to copy) and did not say so; the next builder reads them. NOT MADE YET: the "
    "hump's low, the calls, the standings, the count, the book and its readings, the ten members (slices 3 and 4: builder run 1099); the ways out, the feed, the compare (slices 5 and 6). "
    "SAID SO IT IS NOT READ FOR MORE: equal on two trade days is equal on those two; nothing here says a live feed is kept up with (a stored trade day was handed row by row); "
    "nothing here is a result in price."
)
research = RU / "ALL_RESEARCH_IN_ONE_PLACE.md"
text = research.read_text()
assert "THE FIRST BUILDER RUN OF THE REAL-TIME ROOT IS DONE AND AUDITED" not in text
lines = text.split("\n")
at = [i for i, l in enumerate(lines) if l.startswith("  JOINED 2026-12-27 UTC, FIFTIETH SESSION: THE REVIEWER HAS READ THE PLAN; THE LIST AND THE PLAN ARE MENDED")]
assert len(at) == 1 and lines[at[0] + 1] == "" and lines[at[0] + 2].startswith("## 9. OLDER BODIES OF RESEARCH"), at
lines.insert(at[0] + 1, joined)
research.write_text("\n".join(lines))

decisions = RU / "root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md"
d = decisions.read_text()
assert "AFTER THE FIRST BUILDER RUN OF THE REAL-TIME ROOT" not in d
decisions.write_text(d.rstrip("\n") + "\n\n- AFTER THE FIRST BUILDER RUN OF THE REAL-TIME ROOT (2026-12-27 UTC, fiftieth session; no new word of his; no test, no paper run, trade day 2023-10-02 "
    "not opened). What was built and how it held on the two build days is entered under entry N-28 of `ALL_RESEARCH_IN_ONE_PLACE.md` (its joined line \"THE FIRST BUILDER RUN OF THE "
    "REAL-TIME ROOT IS DONE AND AUDITED\") and not here. DECIDED BY THE MAIN SESSION, HIS TO CORRECT: the second builder run (slices 3 and 4) goes on in this session; the trade day's "
    "close is handed to the door by its caller, so the package writes nothing of the calendar again. STILL PUT TO HIM, NOT ANSWERED: the five points of the line above.\n")

ledger = RU / "WHAT_IS_DONE_AND_IS_NOT_DONE_AGAIN.md"
l = ledger.read_text()
assert "THE FIRST BUILDER RUN OF THE REAL-TIME ROOT IS DONE AND AUDITED" not in l
ledger.write_text(l.rstrip("\n") + "\n" +
    "- **FIFTIETH SESSION: THE FIRST BUILDER RUN OF THE REAL-TIME ROOT IS DONE AND AUDITED (2026-12-27 UTC).** NOT DONE AGAIN: builder run 1097 (slices 1 and 2; Markets `241ac87`, "
    "pushed; kept word for word with its diff, its transcript and its three check outputs under `scratch-kept-s50-20261227/main-session/checks-and-runs/builder-1097/`) and its audit, "
    "run 1098 (`paper-trading-20261123/audits-20261124/AUDIT_RUN_1098.md`). ITS CHECKS, done once on Markets `241ac87` and the daily files of 2023-10-03 (`b0c7be8`) and 2023-10-17 "
    "(`9a7fc2e`), run again only if the package, a check file or those daily files change: `tests/root_real_time/test_text.py` (3 passed, 1.0 s, 60 MB) and "
    "`tests/root_real_time/test_slices_1_2.py` with `RESEARCH_DAY=20231003` (9 passed, 34.8 s, 902 MB) and `RESEARCH_DAY=20231017` (9 passed, 25.8 s, 855 MB); what they gave is entered "
    "under N-28. CORRECTED FROM AUDITOR RUN 1098, each a fault of the main session's own record: (1) THE MAIN SESSION READ PROGRAMS ITSELF AT 06:03:24Z AND THE LEDGER DID NOT SAY SO: a "
    "search of the byte copies of `root/` for the stored files' names (eleven named) and lines 268 to 306 of `swing_lows.py`, both for the builder's brief; (2) six of its commands in "
    "that stretch lacked the head's first line; (3) the check output the ledger cited as kept on the machine (`auditor-called-after-1096.txt`) is now in git under "
    "`scratch-kept-s50-20261227/main-session/checks-and-runs/`; (4) builder run 1097's brief gave 135 lines for `crypto_ng/tick.py`, which has 240 by `wc -l`. READ BY THE MAIN SESSION "
    "ITSELF AFTER THE AUDIT, said here in the same commit: `wc -l` of nine byte copies and a search for the lines beginning `def` or `class` in `swing_fitting.py`, `fitting_counts.py`, "
    "`fitting_walk.py`, `look_ahead.py` and `stack_layers.py`, for `low_at`, `since` and `w` in `swing_turns.py` and for `dipole_with_at_the_origin` in `swing_trades.py` (no line of "
    "any body read): BECAUSE THE READING LIST OF BUILDER RUN 1099'S BRIEF (markets-data `9f3ff68f`) HAD BEEN WRITTEN WITH LINE RANGES NOT TAKEN FROM A NUMBERED READ, and several were "
    "wrong (`the_calls` begins at 758 not 784; `the_starts` at 922 not 940; the hump's low is at 287 to 323 of `swing_turns.py` not 295 to 315; `the_readings` at 325 not 320); the "
    "brief is corrected before that run starts: its reading list is now by function, each line number from that numbered search, and the lines inside a function are the builder's to "
    "find. AN AUDITOR'S OWN DEPARTURE, SAID BY ITSELF: run 1098 read the tip id and the commit date of the branch of trade day 2023-10-02 in `/home/user/planes.git`; no file and no "
    "listing of that trade day was opened; the head now says the branch is not looked at in any way. THE NEXT FREE RUN NUMBER IS 1101 (builder run 1099 and auditor run 1100 have their "
    "plans and briefs in git).\n")

head = RU / "paper-trading-20261123/run-plans/briefs-s50-20261227/head.md"
h = head.read_text()
assert "ADDED FROM AUDITOR RUN 1098" not in h
head.write_text(h.rstrip("\n") + "\n\n- ADDED FROM AUDITOR RUN 1098 (2026-12-27 UTC), EVERY RUN FROM NOW: (1) `export GIT_OPTIONAL_LOCKS=0` IS THE FIRST LINE OF EVERY COMMAND, THE VERY "
    "FIRST ONES TOO (three runs in a row left it off their first commands). (2) A RESULT THAT WAS CUT IS NOT A READ: after any command or Read whose result is long, or that prints more "
    "than one file, look for the words `truncated` or `Output too large` in the result; what was cut is read again by its parts (`sed -n 'A,Bp'`, one file a command), and anything "
    "left unread is said in the hand-back by file and lines (builder run 1097 lost lines 101 to 151 of `tests/root/test_tape.py` this way and did not say so). (3) A file's number of "
    "lines, wherever it is written, comes from `wc -l`. (4) EVERY python command of a build run sets `PYTHONDONTWRITEBYTECODE=1`, the text test's too (run 1097 left bytecode files "
    "under `root/` and `crypto_ng/`). (5) THE BRANCH OF TRADE DAY 2023-10-02 IN `/home/user/planes.git` IS NOT LOOKED AT IN ANY WAY: not its files, not a listing, not its tip id, not "
    "its date (`git branch`, `for-each-ref` and `log` are not run on `/home/user/planes.git` at all). (6) What a run says was \"never exercised\" names every branch, refusal and door "
    "method no check ran, found by reading its own checks against its own code.\n")

brief = RU / "paper-trading-20261123/run-plans/briefs-s50-20261227/run-1099.md"
b = brief.read_text()
a0 = b.index("## What to read before you write")
a1 = b.index("## Slice 3: the calls, the old stretch, the standings, the count")
reading = """## What to read before you write (Markets `697d49e` for `root/`; you change none of it)

CORRECTED 2026-12-27 UTC BEFORE THIS RUN STARTED (the first writing of this section, markets-data `9f3ff68f`, gave line ranges
that were not from a numbered read, and several were wrong). EVERY LINE NUMBER BELOW IS WHERE A FUNCTION BEGINS, from a
numbered search of the byte copies (`grep -n "^def \\|^class "`); a function runs to the line before the next one named with
it or the next `def`. THE LINES INSIDE A FUNCTION ARE YOURS TO FIND: every statement you port you read in the program
itself, with its line number from a numbered read, one file a command, and you look for `truncated` in every long result.
You may read any file of `root/` these statements lead to; say which in your hand-back. By `wc -l`: `swing_fitting.py` 1173,
`fitting_counts.py` 1004, `fitting_walk.py` 1030, `look_ahead.py` 859, `swing_trades.py` 812, `swing_turns.py` 441,
`stack_layers.py` 292, `crypto_ng/tick.py` 240, `tests/root/test_tape.py` 151.
- `root/swing_turns.py` 280 to 330: THE HUMP'S LOW (`since` at 287, `w` at 308 to 310, `low_at` at 312: the LAST print at
  that low; the row made at 318 to 323), and the program's column list (which columns of a hump are known at its beginning).
- `root/swing_fitting.py`: 1 to 114 and 208 to 369 (the words and the column lists: the call's own columns, the old
  stretch's four figures, which column is known at the call's tick and which at its ORIGIN); `context` 379; `standings` 403;
  `_so_far` 418; `_look_ahead_at` 433; `counted` 670, `_number` 704, `by_line` 709, `count_turnings` 725 (the forms, the mean
  of the four, the fractions); `the_calls` 758 to 921 (a call for each hump, its tick, `seen_at_its_tick`, every reason no
  way out is read, the call's number, `origin_last_call_line`); `the_starts` 922 to 1036 (the members of a start from the
  line's last call at or before its origin).
- `root/fitting_counts.py`: `sign_words` 152; `starts_table` 160 to 246 and `calls_table` 247 to 277 (`apart` of a start and
  of a call; `count_at_the_origin_...`); `count_form` 278; `members_of` 290 to 317.
- `root/fitting_walk.py`: 1 to 99 (the kinds' words, the word for a member a table does not hold); `lines_of` 121 to 162
  (`apart_free` of a call); `event_end` 163; `calls_by_line` 192, `count_sign` 205, `last_side` 210, `last_call` 216,
  `count_reading` 223, `came_over` 272, `one_of_the_ten` 312; the class `Day` 569 to 738 (how a member is laid by its words
  or its sign).
- `root/look_ahead.py`: 1 to 116 (`LEVELS`, `WALK_COLUMNS`); `the_book` 122 to 212 (its two seats: 152, by the reviewer's
  numbered read); `_stands` 213 to 222; `_seat` 223 to 252; `the_readings` 325 to 349 (the state at a level; the check that
  level 1 is the stored best sizes).
- `root/swing_trades.py` 205 and 481 (`dipole_with_at_the_origin`); `root/stack_layers.py` `lines_layer` 95 to 156 and
  `calls_layer` 157 to 190 (what the placed `stack-lines` and `stack-calls` hold).
- `tests/root/test_tape.py` 101 to 151, by a numbered read: BUILDER RUN 1097 NEVER READ THESE LINES (its output was cut; they
  hold the text test on calculations its brief told it to copy). Say in your hand-back whether `tests/root_real_time/test_text.py`
  holds everything that test holds for a calculation module, and add what it lacks.
- AS POINTERS ONLY (the program stands where they differ): `{RU}/paper-trading-20261123/scout-20261124/` `SCOUT_RUN_1078_*`
  and `SCOUT_RUN_1079_*` (`swing_fitting.py`), `SCOUT_RUN_1077_*` (`fitting_counts.py`), `SCOUT_RUN_1083_*` (`look_ahead.py`),
  `SCOUT_RUN_1082_*` (`swing_turns.py`).

## From auditor run 1098, before you start

- NOT EXERCISED BY ANY CHECK OF RUN 1097, beside what its hand-back names: the door's refusal of a price that is not a whole
  price step, and `outside()`. `outside()` is exercised by this run (the book takes every stored row). THE REFUSAL IS NOT
  EXERCISED WITH A MADE-UP PRICE (no made-up number, not in a check either): it stays on your list of what was never
  exercised unless a real stored row has such a price.
- Your list of what was never exercised names every branch, refusal and door method that no check ran: read your checks
  against your code before you write it.
- `PYTHONDONTWRITEBYTECODE=1` on every python command, the text test's too.

""".replace("{RU}", "/home/user/markets-data/tasks/family-research-20261022/research-union-current")
b = b[:a0] + reading + b[a1:]
brief.write_text(b)
print("entered; brief 1099:", len(b), "characters")
