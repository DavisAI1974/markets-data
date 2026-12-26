# Hand-back of reviewer run 1051

REVIEWER RUN 1051: one read of `root/look_ahead.py` and `tests/root/test_look_ahead.py` (entry N-24)

**Commits read to:** Markets `e2f7ed45de93345a03562c6385c7021814dc9237`; markets-data `25bc9045541bc7281f25c4cdd0e66b092bedf176`; paper-trading-platform `7cf28a1e` (not opened for this read). The program and its check file were unchanged from start to end. Two untracked files, not mine, appeared in Markets while I read: `root/swing_trades.py` and `tests/root/test_swing_trades.py`. The first imports `TENTHS, _tenths` from `look_ahead`.

**IN SHORT**
- No count and no cell differed in anything I counted again.
- Six things must be mended before the tables are placed. Five are words or labels that are not true of what the cells hold (M1 to M5). One is a count the head promises that is not made (M6).
- No cell of the two tables needs another value, unless you mend M1 or M2 by changing the count instead of the words.
- The receipt holds the column texts and labels, so it must be written again. The check that asserts the labels should gain the mended ones.

Below, "LA" is `root/look_ahead.py` and "T" is `tests/root/test_look_ahead.py`. Figures in threes are for 2023-10-02 / 10-03 / 10-17.

## THE MUSTS

**M1. `..._next_after_events` for a line reading** (LA 694, made at LA 502)
- The text says "the exchange events between the two (0: the move is in the very next event)". This is true for a book reading (LA 500).
- For a line reading made by a trade, the reading's own event ends at or after its nanosecond, so that event is counted.
- Shown, 2023-10-02, `line_20s_turn`, bid: the next bid move was in the very next event 944 times. The cell says 0 in 19 of them and 1 in 919. The other lines and trade days are alike.
- The two kinds of reading therefore cannot be laid side by side in this column or in its tenths in the receipt.
- Mend: say it for a line ("events ended from the read's moment on, the read's own among them"), or count it the book's way.

**M2. The prints columns count the print that made the reading** (LA 695, made at LA 507)
- `..._next_after_prints` says "the prints received between the two". For a line reading made by a trade it is never 0 on any trade day, because its own print is counted.
- The same span `[a, b)` is used in `_since_prints` (LA 455) and `stood_prints` (LA 484).
- Mend: say "from the reading's own moment on, its own print among them", or leave that print out.

**M3. `event_ended_received_ns` is said to be known "at the move's own tick"** (LA 656)
- For a print this is untrue. The event ended later than the print's own nanosecond in 9,840 of 9,845 / 10,568 of 10,572 / 9,867 of 9,873 print moves. The median is about 0.14 ms and the longest 5.6 ms.
- Mend: "at the end of the move's exchange event".

**M4. "Before" a print is not always before its exchange event**
- For a print, `begins` is the print's own nanosecond (LA 395). The column text at LA 654 says so.
- Three places say otherwise: the head (LA 41-42), the label `BEFORE_THE_MOVE` "nothing of the tape from that event on is in it" (LA 102), and the receipt's `together` (LA 776-778).
- 77 / 54 / 85 print moves have an earlier trade of the same event at an earlier nanosecond. A line's "before" may hold that trade.
- Mend: say in all three places that a print's "before" for a line is before the print's own nanosecond, and may hold an earlier print of the same event. A book reading does stand at the event before.

**M5. "Still stood" includes the case where the reading ended in the move's own event** (LA 697, made at LA 500 and 502)
- `<=` keeps "still stood" true when the reading changes in the very event of the move, or for a line at the nanosecond that event begins.
- "True where the reading still stood on this side when that move came" can be built two ways.
- Mend: "stood up to the move's own event; it may have changed inside it".

**M6. The slid counts are made for "before" only**
- The head promises "the same count AT EVERY DISTANCE READ before and after the move, beside the count with the moves SLID" (LA 45-46). LA 594-602 slides only "before", and "after" has no slid count beside it.
- N-24's own steps say the lag is slid both ways.
- Mend: make the slid count for "after" too, or say plainly that it is not made. Until then no sentence may say an "after" count stands out from anything.

## 1. ONE WAY ONLY AND TRUE TO ITS WORDS
- True as written:
  - a move of the settled bid or ask (LA 385-387) and of the print;
  - the book's "before" by event order (LA 439) and the line's "strictly earlier" (LA 441);
  - "together";
  - came with and after how long (LA 445-460);
  - how far it went, and undone (LA 343-367).
- MUST: M1, M2, M4, M5.
- Notes:
  - **Several print moves in one event** (235 / 248 / 300 events). `print_moved_together` takes the FIRST for a book reading (LA 489) and the last one begun for a line (LA 493). The first and last go opposite ways in 16 / 16 / 19 events. Say it in LA 688.
  - **Turned away inside the event.** A reading that stood with the move and turned away inside the move's event leaves no mark in the moves table (LA 448).
  - **The first event.** A reading already standing at the trade day's first event is written as "came over" there (LA 473), at most one line a reading.
  - **Same nanosecond.** 5,840 / 5,804 / 7,190 events begin at the nanosecond the event before ended. The book's "just before" goes by order. The distance counts go by the clock. The receipt says this.

## 2. NOTHING LATER THAN ITS TICK
- MUST: M3 and M4's label. I found no other column whose label is earlier than its data. `_came_with` is labelled rightly.
- The cut check is a real test of a leak from later EVENTS: it makes the whole program again on a cut tape and compares every column known at the move or the reading.
- What can leak past it:
  - anything inside one event, because the cut is always at an event's end (that is why M3 passes);
  - anything showing only at another place, because there is one cut a trade day;
  - a fault in the gate or the stored files, which both runs share.
- The plain walks (T 275 and 394) are the stronger guard for "before".

## 3. THE BOOK WALK
- No MUST.
- `put` (LA 151-161) handles a join, a leave, a shrink and a price change by the touched and left lines. A fill changes no line, which agrees with `root/book.py`. The no-side fill is held at LA 172-174. The cleared book is at LA 164.
- The size held before each touched or left line, and the totals, level counts, best price and best size, are held on every row.
- "The K best, all of them where fewer" is what the code holds. The "fewer" branch (LA 186) never runs in the trade day: the thinnest side at an event's end had 114 / 127 / 140 levels.
- **Crossed book:** no event's end inside the three trade days has a crossed, locked or empty quote, and none has a cleared row. The program has no rule for a crossed quote (LA 325 asks only that both sides stand). A note: one sentence with the measured zero.
- **My own count, 2023-10-02:** a separate walk, with the K best found afresh at all 609,484 events' ends, gave the same come-overs in moment, place and side for K = 2, 3, 5 and 10 (29,772 / 27,257 / 24,710 / 15,802). Not made on the other two trade days.

## 4. THE RULES
- No MUST.
- Every array the tables use is cut to the gated rows (LA 188-202), and the prints are held to be exactly the gated trade rows (LA 378). 887 / 826 / 912 outside rows seat the book only.
- The 20-second and 60-second lines equal the stored ones. The 300 seconds is "flow", and no output is called dipole or exhaustion.
- Only `reads` and `line` of the package are imported. No turn amount, wait or fee, no mid price, no cost, no pooling. I found no cut-off taken from an earlier count.
- Notes:
  - "An even ladder (1, 2, 5 of every size ... with 30 seconds)" (LA 81, 779) is not true above 10 seconds, where it runs 20, 30, 60, 120, 300, 600, 1800.
  - Three of its steps ARE the lines' own spans (20, 60, 300). See point 7: this makes a large count that is only arithmetic.

## 5. THE COUNTS AND THE SLID COUNTS
- MUST: M6.
- **A slide keeps** the number of moves, their bunching and their order, the reading's whole path, and the trade day's own tilt.
- **It breaks** the tie to the move AND the tie to busy times. A slid moment often lands in quiet: for `line_20s_side`, bid up, 2023-10-02, at 1 ms, 8,174 real moves had a reading against 3,483 to 7,060 slid. "With less against" lessens that but does not remove it.
- **In the readings table** the real "next move" starts after the reading's own event, often just after a move that came together with it. A slid moment has no such move behind it. A figure outside the slid counts there may be the bounce after a move.
- **`..._stands_outside_every_slid_count`** is not a verdict word, but it reads as one, and the receipt nowhere says what it is. Notes to add to the receipt:
  - It does not say which side. The whole book before a bid up (2023-10-02) reads 7,161 with less against and is flagged because it is BELOW every slid count (8,014 to 8,614).
  - My reasoning, not measured: with no tie at all, one count among 21 like ones lies at an end about 2 times in 21. There are 1,656 such flags a trade day, and neighbouring distances are not separate evidence.
- **At 1 second** the real count is above every slid count in 8 / 4 / 6 of 72 cells and below in 8 / 9 / 7.

## 6. THE CHECKS

**The ten, by method**

| Check | Its second method |
|---|---|
| Refusal of the test day | direct |
| Book pictures | truly another method (orders summed), but both come from the same book builder, and only at trades that open an event: 37,226 of 609,484 ends |
| Moves | plain walk and forward search: another method |
| Stood, since, came with | plain walks: another way of finding, the same definitions. K levels take the program's own depth (T 148); the 300-second turn takes the program's own values (T 158) |
| Line sides from the trades | truly another method |
| Readings table | plain walk, the same definitions |
| Receipt counts | from the written tables; tenths by another method |
| Slid next move | plain walk, slides 1 and 20 only |
| Columns and labels | asserts what the labels say, not that they are true (M3 passes) |
| Cut tape | the program against itself |

**The changes tried.** I read `mutate.py` whole, copied it, set its paths and added three changes (m18 to m20). The unchanged copy ran from `/home/user/out/r1051/mut/m00_unchanged/root/look_ahead.py` and was green, 10 passed. Its two tables have the same sha256 as those in `/home/user/out/look-ahead/20231002`, and its receipt differs only in `seconds`.

| Change | Caught by |
|---|---|
| m01 book "before" at the move's own event | stood/since/came-with check |
| m02 line at or earlier | stood check; line sides from the trades |
| m03 bids from the wrong end | the PROGRAM's own stop at LA 331 ("the walked size at the best quote is not the stored one"), so nine checks error in the fixture: caught, by the program, not by a check |
| m04 slide's turn changed | line sides; slid next move |
| **m05 middle slides wrong** | **none** |
| **m06 distance doubled for turns and K levels** | **none** |
| m07 still stood strict | readings table |
| m08 came-after from the event's begin | stood check |
| m09 turn carried over an empty line | stood check; readings table |
| m10 undone only beyond | moves check |
| m11 no stop at the halt | line sides |
| **m12 fewer than K levels** | **none** (never happens on the tape) |
| **m13 K levels wrong where no trade opens the next event** | **none** |
| **m14 the every-row book check removed** | **none** (the walk is right without it; no check shows the stop fires) |
| m15 300-second span made 299 | line sides |
| m16 print's event end = its own time | moves check |
| m17 line together only at the same nanosecond | readings table |
| m18 K levels from the wrong end, best one right | book pictures |
| **m19 at a distance, "strictly before" made "at or before"** | **none** (probably no such tie on that tape) |
| m20 since-events one more for a line | stood check |

**I closed m05 and m06 for these three receipts.** From the written tables alone I counted again every distance, before and after, all 20 slides, all 12 readings, and all 20 slides of the next move. That was 37,872 counts a trade day, 0 differing on each.

**Notes:** the check file should hold all 20 slides, the turns and K levels at every distance, and K levels at every event's end. My scripts `recount.py` and `kwalk.py` in `/home/user/out/r1051` show one way.

## 7. WHAT IT WILL BE READ FOR: not to be missed, not to be overstated

1. **Size at the best quote is mostly the quote emptying.**
   - Before a bid DOWN it stood with the move 7,939 against 413 / 8,547 against 464 / 8,905 against 475. Before a bid UP, 4,862 against 3,221 / 5,419 against 3,444 / 5,335 against 3,775. The ask mirrors it.
   - A best level that is about to empty is small by its nature.
   - The reading is young: median 12 ms, 11 events, before a bid down (2023-10-02). In 4,987 of the 7,939 it began at the end of an earlier quote move's own event.
   - Its lean before a bid down falls from 5,694 at 1 ms to 1,471 at 0.1 s and 717 at 1 s. At 1 s it is inside the slid counts on two of the three trade days.

2. **The quote and the print bounce.**
   - A bid move goes the opposite way to the one before it in 13,330 of 17,379 / 14,779 of 18,755 / 14,810 of 19,751. A print move does so in 6,118 of 9,845 / 6,906 of 10,572 / 5,659 of 9,873.
   - A best-size reading often comes up BECAUSE the bid just dropped to a larger level (4,969 of 17,317 came with a bid move against them). The next bid move is then up. "Next move with the reading" there may be only the return.

3. **Before a print's move the three turns lean AGAINST it**, both ways, all three trade days. At 1 ms, 20-second turn, print up: -891 / -1,313 / -868. This can be the print crossing the gap: the last trade was on the other side.

4. **Do not read the "after" count at a line's own span.**
   - At exactly 20 s the 20-second turn, at 60 s the 60-second turn, and at 300 s the 300-second turn all swing hard against the move. Bid down, 20-second turn at 20 s: -5,708 / -6,305 / -5,784, and near nothing at 10 and 30 s.
   - It is in every kind, way and trade day. What could explain it is that the move's own trades leave the span at that nanosecond. It is not price turning.

5. **The trade day's own tilt.**
   - The whole book stood on one side nearly all of 2023-10-03 (14 come-overs; before a bid up 9,415 with, 3 against; before a bid down 4 with, 9,333 against).
   - On 2023-10-17 the 300-second side reads +3,338 before a bid up and -3,153 before a bid down, and both are inside the slid counts.
   - Such a "since" of minutes or hours is how long the trade day leaned, not a time ahead of a move. Read up and down side by side always.

6. **What stands with both ways on all three trade days at 1 ms:** size at the best quote and the three turns, before moves of the bid and the ask. The turns are mostly back inside the slid counts by 0.02 to 0.1 s.
   - What could explain part of it is the quote following a trade already made. When the 20-second turn came up, the ask moved up together with it 1,875 times and the bid 207 times (2023-10-02). The next bid move was then with it 7,269 against 3,935.
   - That comes nearest to a reading that comes over before a quote moves. The moves of the other quote and the bounce must be laid on it before it is called that.

7. **No single "look-ahead time" stands in the receipts.** "Since when" is how long a reading had stood, and its tenths run from milliseconds to minutes. The distance counts fade and do not peak at a lag. A sentence giving one figure would say more than the tables hold.

8. **Many quote moves do not last.** On 2023-10-02, 4,555 of 8,658 bid moves up were undone within 0.1 s, and 5,296 within 1 s.

## WHAT I COULD NOT SHOW
- That m19 changes anything on real tape.
- That the program's stop on a wrong book row fires.
- The K levels at every event's end on 2023-10-03 and 2023-10-17.
- The explanations in point 7 are possible reasons, not shown causes, except where a count is given.

## SEEN ONLY IN PART
- `crypto_ng/tick.py` lines 1-150; `root/book.py` 60-232 and a word search; `root/leg_renders.py` 73-85, 112-139 and scattered lines; `root/tape.py` 201-261.
- `root/crypto_ng_tick.py` and `root/swing_lows.py` were not opened.
- N-24 was read whole.
- The receipts were read by script. My first print of one was cut at line 95; the later prints gave chosen distances only (1 ms, 20 ms, 0.1, 1 and 5 s before; 10 to 300 s after, for the turns and the 20-second side).

## MY OWN SLIPS
- `receipt.py`, copied from run 1050, stopped on an empty cell (exit 1). I changed it and ran it again. No unchanged command was run again after a failure.
- `r3.py` and one inline comparison of two receipts ran under `peak` without the lock on their first run.
- I read `why.txt` in a call before its completion notice was shown to me. It already carried `EXIT=0`. I also looked once for the outputs of the last two scripts before they had ended; they were empty.
- `kwalk.py` uses the repository's own gate and file list (`root.tape`), so it is separate from the program but not from the gate.

**Limits:** 36 tool calls of 110 by my own count, this one included. 0 retries, 0 sub-agents, 0 graph writes. No command was cut off. Nothing of trade day 2023-10-18 was opened. No AWS tool or other outside service was called. No edit was made in the repositories.
