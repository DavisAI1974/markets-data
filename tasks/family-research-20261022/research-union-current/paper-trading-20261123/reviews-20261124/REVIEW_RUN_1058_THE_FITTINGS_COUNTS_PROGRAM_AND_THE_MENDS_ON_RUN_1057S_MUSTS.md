# Hand-back of reviewer run 1058, word for word (forty-sixth session, 2026-12-26; plan `run-plans/run-1058.json`, brief `run-plans/briefs-s46-20261226/run-1058.md`; it read Markets `8e172b0` and markets-data `bbd85ee9`)

# Reviewer run 1058: the counts program of the fitting and its check, and the mends on run 1057's four musts

**READ TO:** Markets `8e172b0` (still the tip when I ended); markets-data `bbd85ee9`. Nothing was edited, committed, fetched or written to the graph. No count of what came was printed, summed or compared. One group size I printed is itself a word of what came; it is named in my slips.

**Names**
- PROG = `/home/user/Markets/root/fitting_counts.py`
- CHECK = `/home/user/Markets/tests/root/test_fitting_counts.py`
- FIT = `/home/user/Markets/root/swing_fitting.py`
- PAGE = `/home/user/markets-data/tasks/family-research-20261022/research-union-current/the-fitting-s46/THE_OPTIONS_OF_THE_FITTING_SAID_EXACTLY_20261226.md`

Figures in threes are 2023-10-02 | 2023-10-03 | 2023-10-17.

## IN SHORT
**Six things must be mended before the counts are placed and read.** Everything else I read does what the page and its notes say.

- **M1.** Two of the five standings are laid by their sign, not their third. In the sets of two they say nearly nothing.
- **M2.** From a later tick, a line that closed inside that tick's own event is counted "unchanged" instead of apart.
- **M3.** S10's claim compares each start with itself under two ways out. No lay does that.
- **M4.** S1's and S7's claim groups are split by what came later.
- **M5.** Half of S3's claim (the quote bail at the first event's end) is counted nowhere.
- **M6.** The page says every count can be read beside its slid counts. In several lays it cannot.

The mends of run 1057's four musts are sound. No written lay is missing on 2023-10-03 and 2023-10-17.

---

## 1. THE COUNTS PROGRAM AGAINST SECTION 5 AND THE NOTES

### (a) The members
- **Every column is laid or named not laid.** I read the lists of 2023-10-03 and compared 2023-10-17 with them. They are the same, and so are the stacks. The reasons are true. One is loose: `no_start` and `no_way_out_read` say "the cell's own word", but they are what sets a line apart.
- **The tenth and the third** (PROG:120-132) are the page's formula in whole numbers. They are made among the lines of the line's own cell that hold the number (PROG:289-304).
- **The named readings** come from stored columns only and say what the note says.

**M1 (MUST). A standing is laid by its sign.**
- *Page:* section 5 names "a standing" as a number that cannot stand on both sides of zero, laid by its THIRD.
- *Code:* `BOTH_SIDES` (PROG:70-74) matches by a piece of a name. `old_stretch_contracts_its_way` and `old_stretch_print_steps_its_way` also match `..._contracts_its_way_standing` and `..._print_steps_its_way_standing`. The guard at PROG:274-279 looks only the other way: a number laid by thirds that stands below zero.
- *Where:* the last call's, the next call's and the "with the trade" standings on both lines, and the calls' own standings.
- *What it does.* Two examples over the last two trade days together:

| Member | above zero | zero | empty |
|---|---|---|---|
| line60 last call, contracts standing | 45,211 | 449 | 21 |
| calls, print-steps standing | 13,538 | 19 | 14 |

- So one group holds nearly every line. This touches S1, S2, S7, S8 and THE FLIP ALONE:

| | 2023-10-03 | 2023-10-17 |
|---|---|---|
| Rows of B, starts | 38,914 of 280,294 | 38,292 of 276,572 |
| Rows of B, calls | 18,461 of 221,344 | 19,381 of 223,597 |
| Profiled sets, starts | 1,600 | 1,600 |
| Profiled sets, calls | 5,808 | 5,808 |

- The groups tables also lack these standings' thirds. The tenths, and so the claim sets, are right.
- *Three more numbers that cannot stand below zero are laid by sign:*
  - `back_of_print_steps_from_bail_2` (in S7). It is above zero on every line that holds it, because bail 2 stands below the level and the back start above it.
  - `first_going_back_highest_print_steps_from_the_bail_level`.
  - `start_steps_from_the_bail_level`.
- *Mend:*
  - In `both_sides`, answer False first for a name ending in `_standing` or `_standing_mean_of_the_four`, and for those three names.
  - In CHECK, write the list of members that may be laid by sign, and assert every standing is "third". Today CHECK:361-380 takes `how` from the receipt, so this build passed.

### (b) The cells
As the page says. The order of the calls is by hump. The smallest cell has 42 lines or more on 2023-10-03 and 2023-10-17, so all 20 slides are made on whole cells there. The people of a stack can be fewer.

### (c) The ways out
- **The ten:** right, with "closed at the origin" and "no life" apart.
- **The count turning:** read from the count at the origin; on a call, through `origin_last_call_line` (PROG:223-232, 243-252). Right.
- **The first of a way out and the count turning:** a tie goes to the way out. No start, not with the trade, no life and closed at the origin are ordered as the note says, on every branch.
- **What came after the first going back:** right.
- **A way out less x1, line by line:** right. Only lines where both closed with a quote are compared. A line whose guard never closed is "open", so the longest runs are in no comparison. Say this beside S8.
- **Bail 2, the way back in, then the count turning:** right on every branch. That covers in again, in again and never turned, back too late, bail 2 only, turned first, and a back line that is no start.
- **A member known at a later tick:** right but for M2.

**M2 (MUST). A close inside the later tick's own event.**
- *Page (M14):* what came is read from the END of that tick's event to the close. Lines closed "at or before it" are apart.
- *Code:* PROG:396 sets a line apart only where the closing tick is at or before the TICK. A line that closes after the tick but inside the same event gets the event's end less itself, which is 0. It is counted "unchanged", as closed with a quote, and enters the spreads. It had closed before the reading began.
- *How many*, from the first going back:

| Way out | Closed inside that event | Of the lines closed after the tick |
|---|---|---|
| x3q | 559, 629, 408 | 6,698, 6,919, 5,608 |
| bq | 523, 591, 377 | 7,772, 7,743, 6,761 |
| b1 | 70, 90, 71 | 10,929, 11,193, 10,423 |

- b2, b3, x2, x3p and j1 hold 17 to 101 each. x1 and j2 hold none. From the next call it is 0 to 24 lines a way.
- The check cannot see it: CHECK:198 uses the same rule.
- *Mend:*
  - PROG:396: `w["exchange_events"] <= t["exchange_events"]`. Both are counted from the origin.
  - CHECK:198: the same rule, made from the stored event columns.
  - The category's words: "apart: closed by the end of that tick's own exchange event". One line in the page's note.

### (d) What a count holds
- The lines, above by more than the gap, distinct closing ticks, distinct origins and runs are right.
- The spreads hold the lines that closed after the origin. The value at each tenth is one of the lines' own values, never a mean.
- `side_...` says above, below or inside. It is not worded as a verdict.

### (e) The slid count
- The shift is k times n over 21, a half rounded up. A shift of 0 is not made. Each line's group is laid beside what came of line i + shift. No line can meet its own result.
- **Note:** where a stack has fewer than 21 lines in a cell, two slides can have the same shift (11 lines give only 10 different shifts). `slides_made` counts both. Say so, or count the different shifts.

### (f) The stacks and their claim sets

| Stack | Does its claim set lay what the claim and its NOT SO need? |
|---|---|
| S1 | Not as one group: **M4**. The flips with no start standing (2, 2, 3 lines a trade day) lie inside a tenth with other calls and cannot be seen alone (note) |
| S2 | Yes |
| S3 | Half: **M5**. On the CALLS the size at the best quote with the best 2 and 3 levels, and the two turns, are not laid as sets, though the page says "and on the calls". Each reading alone is in A (note) |
| S4 | Yes, from A. No line of the first second holds a count on any of the three trade days, so none stands with or against. In A those lines (3, 5, 8 a trade day) still stand among the other members' groups and tenths, though his choice 3 says no other group: say it. The trade day's own net way, which the page says is read "when the counts are made", is written nowhere: it must be read when S4 is read (notes) |
| S5 | Yes |
| S6 | Yes; the kinds are read cell beside cell |
| S7 | Yes, but see **M4** |
| S8 | The last call: yes. The next call's standing under "less x1" is not laid (note) |
| S10 | No: **M3**. The receipt's list of stacks does not name S10. Say there that it is read from A (note) |
| THE FLIP ALONE | Yes |

**M3 (MUST). S10's claim is line by line and nothing is laid line by line.**
- *Page:* a start closed at the first of a bail and the turning stands LOWER "than the same start held to the count turning alone on more lines than it stands higher". And "a way back in after bail 2 gives part of it back".
- *Written:* each way out's own count against the ORIGIN. Two such counts do not say on how many lines one stood above the other. Only S8 has a way of this kind (PROG:419-432, 598).
- *Mend:* make `against_x1` general, and write for every form of the count on the starts:
  - each of the ten "the first of <way out> and the count turning, less the count turning, line by line";
  - "bail 2, the way back in, then the count turning, less the first of b2 and the count turning, line by line".
  - Open where either is open; apart as S8 does it.
  - A second-method recount of each. The page's note names them.

**M4 (MUST). Two claim groups are split by what came later.**
- *S1:* the claim reads "the starts where the call came before the level broke", from the call's event's end. The lay has two words for them (PROG:177-185): "the call first" (the level broke LATER) and "the call came, the level never broke".
  - At the call nobody knows which it is. Taking "the call first" alone leaves out exactly the starts whose level never broke: 302, 448, 388 lines, beside 5,497, 5,663, 5,048.
  - The receipt says "only afterwards", but the row says it is read from the call's event's end.
- *S7:* "the back starts with no bail 2 before them" are split into "it had not closed" (966, 1,062, 1,094) and "it never closed" (21, 23, 26) in the same way.
- *Can the reader add them up?* The counts and slid counts, yes. The spreads, distinct ticks, distinct origins, runs and `side_...`, no.
- *Mend:* add named readings and lay the claim sets with them, keeping the present ones beside.
  - `<line>_next_call_with_before_the_level_broke`: "the call came before the level broke", "at one tick", "the level broke before it". Known at the call's tick; empty where no call came.
  - `back_of_is_at_the_origin`: S7's last two words joined. Known at the back start's origin.

**M5 (MUST). S3's second half is counted nowhere.**
- *Page:* "more starts have no life at the quote, or are closed by the quote bail at the first event's end after the origin". The NOT SO needs both.
- *Written:* no life has its own column. The first-event quote bail has none. The spread in exchange events shows it only to a tenth. There are 408, 424, 545 such lines.
- *Mend:* a named reading `the_quote_bail_at_the_origin_or_the_first_event`: "no life at the quote", "closed at the first event's end after the origin" (`bq_exchange_events_from_the_origin` = 1), "later or never". Known one event later. Lay it with the size at the best quote as a claim set.

### (g) What is written at once
- I built the full list of A, B and C from the receipts' members, forms and claim sets, and compared it with the files:

| | Lays wanted | Lays found | Missing | Extra | Lays whose groups do not hold every line |
|---|---|---|---|---|---|
| 2023-10-03 starts | 120,764 | 120,764 | 0 | 0 | 0 |
| 2023-10-03 calls | 72,128 | 72,128 | 0 | 0 | 0 |
| 2023-10-17 starts | 120,796 | 120,796 | 0 | 0 | 0 |
| 2023-10-17 calls | 72,128 | 72,128 | 0 | 0 | 0 |

- 2023-10-02 was being made again, so I did not compare it.
- I found nothing written that the note does not say.

---

## 2. KNOWING AHEAD IN THE LAYING
- **No member known only later than the origin is laid as if known at the origin.** Each says its word, and those tied to a tick are laid from that tick too. The words that need the trade day's end are M4's, `back_in_is`, and "none by the trade day's end".
- **The result from a later tick** is truly the difference from that tick's event's end, but for M2.
- **No tenth, third or cell is made from a result.** Five groupings are tied to a way out by what they are: life at the quote (bq), the exit state at the next tick (x1), which came first (b1), `back_in_is` (b2), and the count (the turning).
- **The tenths and thirds hold the whole trade day.** That is a research laying. PROG:3-4, the receipt's `research_only` and the page's section 4 say so.
- **One wording could mislead (note).** `members_laid[...]["known"]` in the receipt says "at the origin" for a number. That is when the VALUE is known, not its tenth. Add to the receipt: "`known` is when the value is known; its third and its tenth are known only at the trade day's end".

---

## 3. THE CHECK FILE

| Test | Second method? |
|---|---|
| Test day refused | Direct |
| Every line's group | Yes: plain sort, fractions, the named readings made again. Leans on the receipt for `how` (M1 passed so) |
| One row in so many | Yes: every way out said again line by line, a plain loop, the slid order built. The labels come from the groups file, which the test above holds |
| The profile | Yes. That every set is there is also counted |
| The receipt | Direct |

**What could hide a fault shared by both**
- *A rule written the same way twice.* `later` (CHECK:191-206) is the program's rule said again: M2 passed.
- *Words taken from the receipt:* `how`, `later_tick`, `known`.
- *Words taken from the program or the stored tables' programs:* the numbers and order of the categories, `SF.FORMS`, `STR.RESULTS`, `SF.BACK_IN[0]`, `STR.KINDS`, `FC.EARLY`, `FC.STACK_NAMED`.

**What is not held (notes, but the first is cheap and worth having)**
- **That every lay of A, B and C is there, with every line in it.** CHECK:400 compares only the number of rows with the receipt's own number. A lay the program forgot would pass. My comparison in 1(g) can be written as a test.
- The column `on` has no assertion.
- `slid`, `slides_made` and `side_...` are held on every third sampled row.
- A sampled row recounts the group's lines, so rare branches are mostly reached. The test does not count which branches it reached, only that each way out was sampled at least once.

**The guard on a folder made before is enough when the whole file is run.** The program's sha256 is checked before anything is read. The three tables' sha256 are checked only in the last test (CHECK:517-518). Move that into the fixture, so one test run alone cannot read counts of other tables. The trade day is in every file name and every sampled row.

---

## 4. THE MENDS ON RUN 1057'S MUSTS
- **F1: mended.** The key is the last call of the line at or before the origin (FIT:911-915). A plain walk holds it on every call with a way out. It names another call on 194, 203, 156 lines and never an earlier one. The counts read through it.
- **F2: mended.** No column of the calls says "at the start print's own tick" any more. The ten `_from_the_call` columns say the later of the two. Both are pinned by name, and `governed_by` now takes the later place.
- **F3: mended.** Every column that run listed is now compared: the origin's, the range and step 2's copies on every call; the way-out columns, bails' readings, guards, ride high and who spoke on the walked ones. All are second-method, from the gate's rows and the reads.
- **F4: mended.** The lines are the join program's own, word for word (FIT:513-522 against `swing_trades.py:525-533`). On a call, only those standing at a start's origin, way and level are held to the placed table. The others have only "after the origin" and the difference of two times. That is enough, since the function hangs on those three alone and is held on every start (note).
- **Values:** no existing column's value changes, but for `seen_at_its_tick` where no tick follows (empty to false), and there is no such call. The calls gain three columns.

**A wholly empty column stored with no type: my answer.** No value is untrue, so it is not a must. I would mend it before the tables are placed.
- *Why:* the same column is a number on one trade day and has no type on another (0, 7, 35 columns, all on the starts). Any program that joins the three trade days or expects a number can stop, as this one did.
- *How:* give the written table its declared types (FIT:1131).
- *Cost:* the tables' sha256 change, so the counts must be made again. M1 to M5 ask for that anyway.
- If it is left, the READ-FIRST must name it.

---

## 5. THE RULES
Nothing found that pools, averages, ranks, costs, uses a mid price, draws a cut-off or makes a number up. Nothing of a crypto market is used. No count of ticks, trades or seconds is a start, hold or exit; "the first second" is Greg's own choice 3. 2023-10-18 is refused before a path is built (PROG:802, CHECK:34).

---

## 6. WHAT WOULD MISLEAD WHEN THE COUNTS ARE READ

**M6 (MUST, words). The slid counts beside a way out that depends on the member.**

I agree with the main session. Under the count turning, a line not with the trade can never be above. The group "above zero" holds no such line, and its slid copies do. It stands above its slid counts whatever the market did. PAGE's "A count is said by its side beside its slid counts" is not true there.

*The same holds in these lays:*
1. Every count form laid by its sign OR its tenth under the count turning, the first of a way out and it, and bail 2 with the way back in (starts and calls). Also a count laid with another member.
2. Every next-call and first-going-back member read from its own tick: a line is "that tick never came" exactly where the member is empty. Lines closed by then are apart too, and how late the tick came decides much of that.
3. "What came after the first going back", for the same reason.
4. Life at the quote under bq; the exit state at the next tick under x1; which came first under b1; `back_in_is` under b2.
5. More weakly, a next call read from the ORIGIN: a trade that lives long has more time for the call to come. The page says that reading is partly decided by the grouping.
6. A little, every member that is empty on a line that is no start (279 to 349 lines a trade day, nearly all "at the low").

*What would be fair:*
- **Cases 2 and 3, and a tenth of the count under the turning:** slide only among the lines that can be read under that way out. Leave out no start, not with the trade, never came, and closed by then. A tenth of the count is then read among the lines with the count.
- **The sign "above zero" under its own turning:** no slide helps, since every readable line is in the group. Fair there is the same line under two ways out (M3), and the count's groups under the ten ways out, which do not depend on the count.
- **Case 4:** none. Read the member under the OTHER ways out.

*Words for the page:* "Beside a way out that itself depends on the member laid (the six cases above), the side beside the slid counts says nothing and is not read." And one line in the receipt. Since the program must run again, a second slide among the readable lines, in its own columns, would make cases 1 (tenths), 2 and 3 readable. That is a proposal, not part of the must.

**What each row should be read beside (notes)**
- **Above is not a trade's result.** It is the own-side quote against itself. `above_by_more_than_the_gap` is the one that crosses the quote both ways.
- **One happening seen many times.** Kinds share a print and calls share a tick or origin. Under the count turning, very many lines share one closing tick. Read the distinct ticks, distinct origins and runs first.
- **Twenty slides are a coarse look.** By turning alone, a count falls above all twenty about one time in 21, and below about one in 21. There are over 800,000 rows for the starts and 500,000 for the calls, so many stand outside with nothing behind them.
- **`every_flip` turned to a call's way** is never below zero on the two trade days I read. Flips alternate, so it is only 0 or above. Its turning is little more than the next flip the other way.
- **Open lines** are in no spread, so a way out that waits looks shorter than it is.
- **How long from a later tick** starts at the tick; the quotes start at that tick's event's end.
- **The seconds under bail 2 with the way back in** run from the origin to the last close, the time out of the trade with them.

---

## WHAT MUST BE MENDED BEFORE THE COUNTS ARE PLACED AND READ
- **M1.** Standings, and the three named numbers, laid by third; the check says which members may be laid by sign.
- **M2.** Closed inside the later tick's own event is apart, by the event count, in both files.
- **M3.** S10's line-by-line ways out.
- **M4.** S1's and S7's groups in words known at the tick.
- **M5.** The quote bail at the first event's end.
- **M6.** Where the slid counts say nothing: the page and the receipt.

M1 to M5 need the counts made again on all three trade days. The claims need no change. The main session has already looked at S10 and S1 on 2023-10-02. M3 and M4 come from the claims as written before that look, and I was given no figure from it; say so on the page.

## WHAT I COULD NOT SHOW
- That each mend passes: I made none.
- That 2023-10-02's remade counts are whole.
- Any result. I looked at none.

## SEEN ONLY IN PART
- **Whole:** PROG 1-851, CHECK 1-531, run 1057's hand-back, the brief, the head, my limits, both diffs.
- **PAGE:** lines 50-525. Lines 1-49 not read.
- **FIT:** the diff, lines 690-760, and search hits cut at 230 to 260 characters.
- **`swing_trades.py`:** 147-209 (cut at 210 characters), 500-540, and search hits, also cut. `look_ahead.py` was not opened.
- **The receipts:** members, not-laid lists, cells and counts of rows by script, with known-at words cut at 60 characters. Stacks compared for equality, not printed.
- **The check outputs:** the last 12 lines of 2023-10-03 only.

## MY OWN SLIPS
- I looked at two of my output files, and at the check output of 2023-10-02, before their notices had come. All were empty or unfinished, and nothing was taken from them.
- Each script was written and started in one command.
- My second script printed how many of S1's lines had a level that never broke. That is a group size of M4, and also a word of what came.

**Scripts:** three, each once, under the heavy lock and `peak`, in the background: 0.0 s, 15 MB; 34.5 s, 1,393 MB; 10.4 s, 300 MB. `/home/user/out/r1058/` is deleted; nothing is left.

**Tool calls:** 26 with this one, against 120. No retry, no sub-agent, no graph write. No outside service was called, and nothing of trade day 2023-10-18 was opened.
