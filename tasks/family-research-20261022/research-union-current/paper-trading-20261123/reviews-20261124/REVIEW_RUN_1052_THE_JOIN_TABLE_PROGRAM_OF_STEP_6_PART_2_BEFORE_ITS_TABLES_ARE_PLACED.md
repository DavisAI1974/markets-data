# Review run 1052: the join table program of step 6, part 2, read before its tables are placed

Reviewer (read-only), forty-fifth session, 2026-12-26. Its plan `run-plans/run-1052.json` and brief `run-plans/briefs-s45-20261226/run-1052.md` were in git (markets-data `901fcf1b`) before it started. It read Markets `50c3069`. The hand-back below is kept word for word.

---

# Hand-back of reviewer run 1052

**READ TO:** Markets `50c3069` (both files of the read are unchanged in the working copy). The page is as at markets-data `acd5f299`; the markets-data tip was `901fcf1b`.

**Names:**
- PROG = `/home/user/Markets/root/swing_trades.py`
- CHECK = `/home/user/Markets/tests/root/test_swing_trades.py`
- PAGE = `/home/user/markets-data/tasks/family-research-20261022/research-union-current/the-bigger-swings-step-6-part-2-s45/THE_OPTIONS_OF_STEP_6_PART_2_20261226.md`
- My scripts and outputs are under `/home/user/out/r1052`.
- "Kind" is one of the five starts and bail levels. "S3 low" and "S3 higher low" are S3 under the low and under the higher low.

**THE SHORT OF IT**
- I found nothing in the program that makes a table or a count untrue. No code change is needed before placing.
- **One MUST, in words (M1):** the page says H2's prints at a repeated price are "on the trades' own lines (the join table)". The join table has no H1 or H2 column, so they are nowhere.
- The unchanged copy was green (7 passed). I made 17 single changes: 14 were caught and 3 were not (point 6).

---

## 1. TRUE TO THE PAGE, ONE WAY ONLY

**MUST M1.**
- PAGE:186-187 says X2 at a repeated price or below the valley, "and H2 at a print at the same price", are "on the trades' own lines (the join table)". H2's claim file says the same.
- PROG:106-125 builds ten ways out and no hold. That agrees with PAGE:214-220, which lists none.
- PROG:722-724, the receipt's text, says it truly for the ride exit and is silent on H2.
- So the entry must say: H1 and H2 have a record only on the rides table, and H2 at a repeated price is counted nowhere. One clause in the receipt's text at PROG:722 would carry it. The page's sentence must not be copied.

**What agrees with the page:**

| Thing | PROG |
|---|---|
| A distinct start; the earliest low first | 306-325 |
| The origin | 419-420 |
| No start | 448-451, 480 |
| First seen | 424-437 |
| A8, at the start and at each bail | 328-342, 440-447, 500-504 |
| The tape's speed | 469-470 |
| What is written at a close | 484-499 |

- The lows table, step 3 and step 5 begin with the same lows in the same order on all three trade days. The join by line number stands. CHECK:154 uses the same join and does not test it.

**Notes:**
- **First seen for S3, two ways.** PAGE:77 says "the higher low's print". If the dip's lowest price printed twice, the program takes the first (PROG:430). The page says "first" for S4 only. The column text (PROG:164-166) could say it for S3.
- **X2's aftermath.** The page names three groups (PAGE:219-220). The program has a fourth, "the close itself stood below the bail level" (PROG:105, 550). It is clear and named, but PROG:7-8 says the program "adds nothing".

## 2. NOTHING LATER THAN ITS TICK

No MUST.
- I found no column made from something later than its label says. A8 uses a table of where each low broke, but compares it only up to the print read (PROG:331-332, 444).
- **The two lines at a tick** are the stored `calc-research_columns` values, joined by place on the tape (PROG:257-269). `standing` in `root/research_threads.py:157-169` lets in no trade later on the tape at the same nanosecond.
- **The origin row was never the start print's own row**, on any live line of the three trade days. Its reading is that row's own column value, so it is right there too.

**What the cut check can and cannot show (note).**
- It is a real test for a way out that closes, or stays open, across the cut.
- It is weak for short leaks. I read the origin's two lines ONE TICK LATER (change 14) and the cut check stayed green. Only the plain walk caught it.
- The reason: there is one cut, and a leak of a few ticks shows only on a start whose origin is that close to it.
- Step 3's values are not made again on the cut tape, and the two lines are the stored ones, cut (CHECK:597-598). So the cut does not test those inputs.
- The labels are not held. I said two origin columns were known "at the start" (change 16) and all seven checks stayed green. I read the present labels by eye and found none too early.

## 3. EACH WAY OUT

No MUST. Each is read on its own from the first tick after the origin, and the first close is the first. I found no tick skipped or counted twice.

- **B1, BQ** (508-516): these are the lows table's own, and the program stops if they differ.
- **B2** (518-520): strictly after the origin. The clock's moment beside it equals step 5's on EVERY line of all five kinds, all three trade days (21,653, 23,218 and 21,831 live lines).
- **B3** (531-538): equals step 5's on the same lines, held through each trade's own valley.
- **X1** (540-542): strictly after the origin.
- **X2** (345-358): the high runs from the start print. It needs a way up and "more than half".
- **X3, both forms** (361-397): events' ends between two prints, an event's own end, and events after the last print are all read, each against the right guard.
- **J1 and J2** (559-576): I made both again from the written columns on every live line of all three trade days. None differs.
- **The bail 3 tie:** bail 3 fell on the very tick the dipole came over on 2 lines of 2023-10-02 (7322 and 7323) and on none elsewhere. On both, "at or before" gives the same closing tick. Only the word for which piece spoke changes.
- **Note:** 777 to 792 starts a trade day have more prints in their own event. In none did that event move the guard. So "closed at the origin" for X3Q is the same set as BQ's "no life" on these trade days.

## 4. THE HOLDS AND THE RIDE EXIT

No MUST beyond M1.
- **The turn of the sides** (PROG:644-649) is right. My own join gave the same H1, H2 and X2 line counts.
- **"Back half or less"** (659) is right: `steps_up_so_far` is from the low to this print.
- **What followed a print** (656-658): the program is truer than the page's shorthand. By `after_the_peak` false alone, the peak itself would count as "a new high came". On 2023-10-02, up, that would turn 11,885 of 14,944 new highs into all 14,944. The receipt says the difference truly (PROG:724-726).
- The lower-only counts, the peaks of swings that never broke, and the spreads are there as the page says.
- **Note:** the receipt says a print is counted in each swing, but not how much that weighs. See point 7.

## 5. THE RULES

No MUST.
- Prices and quotes come through the gate. The stored tape trades and line columns are held to the gate's rows.
- No line is made here. No fee, fill or cost. No fixed count acts as a start, hold or exit. Nothing is pooled.
- A word search of the 2023-10-02 receipt found no verdict word. "Right", "wrong" and "better" stand only in Greg's own sentence.
- **Notes on `_result`:**
  - The own-side quote's change is called `_result` (PROG:220). The warning that it is not a trade's result stands on another column (216-218). Put it on `_result` too.
  - A line with "no life at the quote", or "closed at the origin", carries `_result` "unchanged". The receipt leaves those out. Someone counting the raw column would gain 1,384 "unchanged" in one cell (S1, up, 2023-10-02). One sentence in the column text mends it.

## 6. THE CHECKS

| Check | Is its second method another method? |
|---|---|
| Test day refused | Yes |
| Distinct starts | A plain pass over the same placed table. The grouping rule is the same, the code is not |
| Placed tables | Yes for B3 and the clock's B2. For B1 and BQ the program already stops on the same table, so little is added |
| Plain walk | Yes, truly another method. It stands alone for most of the table, on one line in ten |
| Counts | Counted again from the written table |
| Holds | Yes for the two lines' sides. The three things that follow are read by the same rule |
| Cut tape | The program's own code on less tape. See point 2 |

**The changes, trade day 2023-10-02, walk at one in ten:**

| # | One change | Caught by |
|---|---|---|
| 1 | X1 from the origin's own tick | walk |
| 2 | B2 "at or below" | placed tables, walk, cut |
| 3 | Guard moves without a dip | walk |
| **4** | **Handover "at or before"** | **NONE** |
| 5 | B3 from the print bail itself | placed tables, walk, cut |
| 6 | X2 "half or more" | walk |
| 7 | Holds' sides not turned | holds |
| 8 | A tie given to one piece | walk |
| 9 | Own-side quote at the closing tick | walk |
| 10 | X3Q not read at the origin | placed tables, walk |
| 11 | X3Q's guard before its event's prints | walk |
| 12 | X2 without a way up | walk |
| 13 | A8: a break at the print not counted | walk |
| 14 | Origin's lines one tick later | walk |
| **15** | **B2's clock moment wrong on the four kinds other than S1** | **NONE** |
| **16** | **Two origin columns said known at the start** | **NONE** |
| 17 | "A new high came" by the page's shorthand | holds |

**Statements with no check, or a thin one (notes):**
- **Change 4:** the only two lines it touches are not among the walked ones. Making J2 again from B2, B3, X1 and the dipole's first tick, on every line, takes under a second and would hold it.
- **Change 15:** holding every kind to step 5 through its valley's low closes this for B3 and the clock alike. I did it on all three trade days and nothing differs.
- **Change 16:** no check ties a label to what its column is made from.
- X1, X2, X3, both quotes and "how long" rest on the walked tenth only.

## 7. WHAT IT WILL BE READ FOR

All figures are from the tables and receipts. "Six cells" are the three trade days, each way.

1. **Many starts share one close.** S1 up, 2023-10-02: 4,803 starts closed by X1 at 1,188 distinct ticks, up to 134 on one. The starts are not separate happenings. Give the distinct closing ticks beside the counts.
2. **No life at the quote.**
   - Of the live S1 starts, 25 to 38 in 100 stand so (1,251 to 1,784 a cell). For S3 low there are none.
   - J1 and X1 still count them. Their own-side quote began below the level, so "above" there can be the level filling again.
   - S1 up, 2023-10-02, under J1: above 281, unchanged 703, below 399 with no life; 704, 886 and 1,834 with life. Lay the two apart.
3. **"Above" is not past the gap.** Under X1, S1 up, 2023-10-02: 1,468 closed above, 674 of them by more than the gap at the origin. The gap is mostly 1 or 2 steps, and 24 at the most that trade day.
4. **X1 where its state already stood.** It stood at the origin of 520 to 677 S1 starts a cell, and X1 closed at the very next tick on 511 to 678. That says what stood at the start more than what a hold did. Up to 41 a cell closed within the origin's own nanosecond.
5. **The bails end below by what they are.**
   - BQ never closed above or unchanged in any of the 30 cells.
   - Print bail closes that are "unchanged" (922 for S1 up, 2023-10-02) are mostly the quote already standing below at the origin (my reading, not counted).
6. **Under J1 the kinds differ.**
   - S1 closed below more often than above in all six cells.
   - S2 did so in five of six (2023-10-17 up: 1,031 above, 983 below).
   - S4 went both ways.
   - S3 closed above more often than below in all six cells, at both bail levels.
   - What could explain it: an S1 start stands on its bail level, an S3 start stands above it. The two S3 bail levels share most of their starts.
7. **"Closed" is nearly everyone.** X1 leaves at most 10 starts of a kind open, because the trade day goes on. The figure to read is where and when it closed.
8. **The trade day's tilt.** The print bail left 17 S1 starts open on the ups and 151 on the downs on 2023-10-02.
9. **J1 against J2.** On most trades they close at the same tick (4,359 of 4,805, S1 up, 2023-10-02). Say how few lines the difference rests on (446 later, 2 left open).
10. **X2.** On S1 up, 2023-10-02, 1,072 of its 4,713 closes stood below the bail level already.
11. **The holds' lines are not separate prints.**
    - H2 down, 2023-10-02: 336,111 lines come from 4,517 distinct prints, one print in up to 181 swings.
    - H2 up, 2023-10-03: 550,186 lines from 4,642 prints. A low that never broke early in the trade day is counted again at every later print.
    - Write the distinct prints beside the lines.
12. **What the holds' lines show against the claims.**
    - *H1:* of the new highs with both lines against the ride, 27 to 38 in 100 were the peak. With both lines with it, 8 to 19 in 100. That is the larger part, not the smaller one the claim names, in all six cells.
    - *X2:* fewer were followed by a new high than by the low breaking in five of six. On 2023-10-03 up it was 25,962 against 24,485, the other way.
    - *H2:* more were followed by a new high in all six, by lines.
    - What could explain part of this: the trade day's own way, and the long swings counted many times.
13. **The receipt does not hold every claim's count.** The size at S1's origin, the groups sorted by X1, "after the guard moved", and J2's close against J1's must be counted from the table, by a checked count.

## 8. RUN 1049'S THREE POINTS

- **R1, the guard at the origin: mended** (PAGE:136-139) and built so (PROG:375-381). No start of these trade days shows the difference.
- **R2, what the holds' record holds: mended** for the rides and for X2 (PAGE:184-191), and built so. Its clause on H2 is M1 above.
- **R3, "at or after": mended** on the page (PAGE:163) and in the claim file. Built so (PROG:452-453, 568).

---

## WHAT I COULD NOT SHOW
- X1, X2, X3 and both quotes were not walked by a second method on the other nine lines in ten.
- The changed copies were tried on 2023-10-02 only.
- I did not trace the two line columns to the platform's hand-over to a decider. One search of the platform's Python files found no use of them there. I rest on the page and run 1049.

## SEEN ONLY IN PART
- `swing_lows.py` 270-508; `swing_bails.py` 227-268 and 290-418; `swing_rides.py` 121-166 and searched lines; `swing_candidates.py` 233-280 and searched lines; `swing_turns.py` 157-205; `research_threads.py` 142-190; `research_columns.py` 95-115; `leg_renders.py` 118-150; `tape.py` 229-263; `look_ahead.py` 534-548.
- The claim files: their exact claims only, by a search that cut each at 1,400 characters.
- The receipts, by script. For 2023-10-03 and 2023-10-17 I printed chosen rows only and did not print B1, B2, B3 or X3's.
- Entries BS-04 to BS-06 and X-04, and run 1048's hand-back: not read.
- Read whole: the page, the program, the check file, run 1049's hand-back, the brief, the head, my limits.

## OWN SLIPS
- My first count of the holds' distinct prints let in step 3's "a line came over" lines and came out too high. I changed the script and ran it again; only the corrected figures are above.
- `export GIT_OPTIONAL_LOCKS=0` was missing as the first line of several later commands. The last of these ran two `git status` reads without it.
- Two small python edits ran without `peak`: a syntax-only script edit, and none that opened a data file.
- 0 retries, no sub-agent, no AWS or other outside service, nothing of 2023-10-18, no edit in a repository.

**TOOL CALLS:** about 34 of 110, this hand-back included. I cannot read my own token sum or wall clock.
