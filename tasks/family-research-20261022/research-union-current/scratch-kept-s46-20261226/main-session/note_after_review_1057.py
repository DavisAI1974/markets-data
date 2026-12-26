"""Appends the second dated note of 2026-12-26 to the fitting's exact page (what reviewer run 1057 found and how each is mended)
and a line to the ledger. Run once."""
from pathlib import Path
base = Path("/home/user/markets-data/tasks/family-research-20261022/research-union-current")
page = base / "the-fitting-s46" / "THE_OPTIONS_OF_THE_FITTING_SAID_EXACTLY_20261226.md"
note = '''
## SECOND NOTE OF 2026-12-26 (forty-sixth session): WHAT THE REVIEWER'S READ AFTER THE BUILD FOUND, AND HOW EACH IS MENDED

Reviewer run 1057 read the two-table program and its check after the build (its hand-back, word for word:
`paper-trading-20261123/reviews-20261124/REVIEW_RUN_1057_THE_FITTINGS_TWO_TABLES_PROGRAM_BEFORE_ITS_TABLES_ARE_PLACED.md`). By its reading the values are
built as this page says and no stored value reads past its place on the tape. It named four things that MUST be mended before the tables are placed;
none asks for another value in a column that existed. Each is mended in the program and the check, the check is run again on the three research
trade days, and only then are the tables placed. Nothing above is changed; where this note says more, it says so.

**(F1) THE COUNT TURNING ON A CALL IS READ FROM THE COUNT AT THE CALL'S ORIGIN, AND THE CALL'S LINE NOW HOLDS THE KEY TO IT.** Several calls of a line
can share one tick, so the last call of the line at or before a call's origin can be a LATER call than the call itself, and its count can differ. The
table of calls gains ONE column, `origin_last_call_line` (known at the origin): the `call_line` of the last call of the same line whose tick is at or
before the origin. THE COUNT AT THE ORIGIN is that line's `flips_buying_less_selling_<form>`. Section 2's "the two are told apart by the count at the
origin, which is on the line" holds on the starts as written; ON THE CALLS the two empties of the count turning (not with the trade at the origin;
never turned) are told apart through that key, never through the call's own count. In the counts, a call has TWO members for the count:
`count_with_less_against_<form>` (at the call's own place, as section 2 writes it; laid under the ten ways out) and
`count_at_the_origin_with_less_against_<form>` (made from the key; laid under the ten, the count turning, the first of each of the ten and it). THE
FLIP ALONE's member "the count" is the one at the origin, since its ways out are read from the origin.

**(F2) KNOWN-AT WORDS THAT WERE TOO EARLY ON THE CALLS.** `later_extreme_so_far`, `start_earlier_highs_unbroken`,
`start_earlier_highs_unbroken_distinct_prices` and `start_steps_from_the_trade_days_first_print` are, ON A CALL, known "at the call's tick" (a call made
by trades leaving has its start print BEFORE the call: at that print's own tick there is no call). On a start they stay "at the start print's own
tick". The ten columns `<kind>_start_seconds_from_the_call` and `<kind>_start_ticks_from_the_call` are known "at the later of the call's tick and that
start's origin". Both are held by name in the check.

**(F3) THE CHECK NOW RECOUNTS, ON THE CALLS, WHAT ONLY THE STARTS HAD.** On every call: the quotes and their sizes at the origin from the gate's own
row, both quotes' steps from the bail level, the place in the trade day's range so far, and step 2's three copied columns made again from the line's
own reads. On the walked calls (one in ten of every line and way): every way-out column by the join table's own walk, line for line (the word, the
closing tick, the print standing and its steps, the event's end, both quotes' change and its group, the two lines, how long in four measures, for all
ten), the four bails' readings of the trade day so far, the guard's moves and steps, the ride's high and what came after, who spoke at J1 and J2.

**(F4) BAIL 2 BY THE CLOCK IS BUILT ON THE CALLS TOO** (`b2_by_the_clock_received_ns`, `b2_by_the_clock_seconds_before_the_tick`), by the join
program's own lines: the calls now hold EVERY way-out column of the join table, as section 2 says. It hangs on the way, the origin and the bail level
alone; the check holds it to the placed join table on every start, and on every call that stands at a start's origin, way and level.

**THE NOTES OF THAT READ, each taken or said.** TAKEN: `seen_at_its_tick` is false, not empty, where no tick follows (no such call on the three trade
days); the receipt names the program's own text by its sha256 and the commit this page was read at; the receipt says that the holds' columns answer
the placed join receipt's sentence that a hold at a repeated price "is counted NOWHERE"; `<kind>_start_trade_line` says the line named may itself be
no start; `back_of_is` says which of its words need the trade day's end; the count turning's empty case is held on the other-side quote too, and a
line that is no start on both lines' turnings; THE COUNTS show, beside the distinct closing ticks, THE DISTINCT ORIGINS of a group's lines (several
lines can stand at one origin: the kinds at one print, calls sharing a tick). SAID, NOT CHANGED: (a) every form of the count is counted anew from
every flip so far on ONE CALL IN 37 and on each line's last call (`every_flip` and the standings on every call): section 6's "every form by a plain
pass" is that sample; the count turning, the look-ahead, the trade day so far, the starts standing and the way back in are recounted on one line in
ten. (b) A call "seen at its tick" may not be the hump that stands there (a line that leaves and comes back inside one tick), and a call NOT seen at
its tick still enters the count of flips and can be a start's last call; a decider asked only at ticks never saw it, and THE COUNT TURNING MAY FALL AT
SUCH A CALL (to be read beside S10's counts). (c) In a sell's line "the low" is the trade day's high. (d) The cut tape's one cut cannot tell "at the
call's own place" from "at the origin" (every call begun by the cut has its origin by the cut); the plain recounts of the first check hold those
words. (e) The text of the look-ahead's `<reading>_stood` columns (Markets `9a114ad`, placed) still lacks the exception for a print's move that its
head and receipt carry; it is that program's, mended when that program is next changed.

**A CORRECTION OF THE FIRST NOTE'S OPENING.** It says no result of the two tables "had been counted, printed or read ... only how many lines and
columns each holds". The receipt and the runs' printouts also hold HOW MANY LINES FALL IN EACH WORD of `back_in_is` and `back_of_is`, how many starts
have a first going back, and the check's own tallies of how many count turnings turned. These are sizes of groups, some of them words of what CAME
("bail 2 never closed"); none is a way out's result, a quote's change or a hold's outcome. S7's claim was written before any of them was looked at
for what it says, and none has been read for that.

**ONE RULE OF THE COUNTS SAID EXACTLY (the counts' own check found the two methods apart on it).** Under "the first of a way out and the count
turning", a line counted apart (not with the trade at the origin; no start) HAS NO CLOSING TICK, as under the count turning alone; a line closed at
the origin or with no life at the quote closes at the way out's own tick.
'''
text = page.read_text()
assert "SECOND NOTE OF 2026-12-26" not in text
page.write_text(text.rstrip("\n") + "\n" + note)
ledger = base / "WHAT_IS_DONE_AND_IS_NOT_DONE_AGAIN.md"
line = ("- FORTY-SIXTH SESSION, REVIEWER RUN 1057 READ THE FITTING'S TWO-TABLE PROGRAM AND ITS CHECK AFTER THE BUILD (2026-12-26; Markets `ba552b6`; 33 tool calls of 110; its hand-back word for "
        "word: `paper-trading-20261123/reviews-20261124/REVIEW_RUN_1057_THE_FITTINGS_TWO_TABLES_PROGRAM_BEFORE_ITS_TABLES_ARE_PLACED.md`). IT ALSO READ THE TWO MENDS NO REVIEWER HAD READ "
        "(Markets `8cdb7ef`, `9a114ad`): nothing to mend in either, no figure entered or placed changed by them (job 1's reviewer read is DONE; not made again). By its reading no stored value "
        "of the fitting reads ahead; FOUR MUSTS, none changing a value that existed: F1 the key to the count at a call's origin (`origin_last_call_line`), F2 known-at words too early on 14 "
        "columns of the calls, F3 columns of the calls no test recounted, F4 bail 2 by the clock left out of the calls. Each is mended by the main session (the page's SECOND NOTE says how); the "
        "mended check's runs are in the next line of this ledger when they are made. BEFORE THE MENDS the first text had passed 12 of 12 on each trade day twice (the second time with the count "
        "turning's four measures: 413.3 s, 2,906 MB | 452.0 s, 3,083 MB | 256.4 s, 2,726 MB; Markets `ba552b6`). THE COUNTS PROGRAM (`root/fitting_counts.py`, uncommitted then) ran once to its "
        "end on 2023-10-02 (543 s, 2,965 MB; 873,164 and 403,443 rows of first lays; nothing of them read) and its own check stopped it on one rule (a line counted apart under 'the first of a "
        "way out and the count turning' has no closing tick), now said on the page. NOT YET DONE: the mended runs, the counts on three trade days, the placing, the audit of runs 1056 and 1057.\n")
t = ledger.read_text()
assert "REVIEWER RUN 1057 READ THE FITTING'S TWO-TABLE PROGRAM" not in t
ledger.write_text(t.rstrip("\n") + "\n" + line)
print("written", len(note))
