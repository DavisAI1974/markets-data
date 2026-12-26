# Reviewer run 1039: the bigger swings, step 4 (the ride) and the mend of step 3; then a second short read after the mend

Kept word for word from the run's own two hand-backs (the inputs of its two hand-back calls in its transcript, `transcripts/run-1039.jsonl.gz`). Plan: `run-plans/run-1039.json`; brief: `run-plans/briefs-s42-20261226/run-1039.md`; the second read was asked for by a message of the main session to the same agent (in the transcript). FIRST READ: to Markets `5c614dd`. SECOND READ: to Markets `876e5a2`. Nothing below this line is the main session's.

---

# Reviewer run 1039: the bigger swings, step 4 (the ride), and the mend of step 3

READ TO: Markets `5c614dd` (the tip before and after the read, tree clean). Nothing was edited, committed, fetched or pulled. Nothing of trade day 2023-10-18 was opened. No AWS tool was called.

**SHORT ANSWER.**
- Every figure I counted again agreed, and no VALUE in a `RIDING` column uses a later print.
- One thing MUST BE MENDED BEFORE THE TABLES ARE PLACED, and it is wording, not numbers: **whether a line exists at all looks ahead**, except on the new-high lines. The text says the opposite.
- Nothing in the mend of step 3 must be mended before placing.

---

## MUST BE MENDED BEFORE THE TABLES ARE PLACED (one)

**A. A line where `new_high_of_the_ride` is false is in the table only because the ride later went higher.** `root/swing_rides.py:98` cuts the ride at its peak and `:104` makes lines only up to there. `:14-15`, `:20` and `:49` say a line is "the print where one who rides the swing asks whether this is the peak", with "nothing of the tape later than this print" in it.

- **What follows.** A print below the ride's high so far, or back at that high, is never the peak, by construction. Its `steps_still_to_come` is always more than its `steps_below_the_high_so_far`.
- **What is missing.** A rider also meets rising prints AFTER the peak while the low still holds. At the tick they look the same as the lines kept, and they have no line.

| trade day | lines | new-high lines | not new high | of those, the peak | rising prints after the peak, before the low broke, with no line | rides that have such prints |
|---|---|---|---|---|---|---|
| 2023-10-02 | 432,523 | 36,346 | 396,177 | 0 | 144,423 | 4,258 of 6,119 |
| 2023-10-03 | 620,069 | 42,627 | 577,442 | 0 | 140,456 | 4,958 of 6,907 |
| 2023-10-17 | 264,672 | 38,440 | 226,232 | 0 | 201,289 | 3,662 of 5,660 |

- **Shown by cutting the tape.** I ran the program's own `rides` on the tape cut at 12 prints a trade day (36 cuts).
  - At every cut, the lines at that print were exactly the whole table's new-high lines, and every `RIDING` figure on them was the same.
  - The other lines at those prints (341, 650 and 158) exist only with the later tape.
- **The failing case.** Step 4 asks what tells a dip inside the ride from the peak. Read over all lines, "it stands below its high so far", "a long time since the high" or "a deep dip so far" would seem to say "the ride goes on" every time. That is how the lines were chosen, not the market.
- **The new-high lines are sound.** Every new high of every low still unbroken is there, and none is chosen by what came later.
- **What I would have it say**, in the head, in `RIDING`, at `new_high_of_the_ride` and in the receipt: "The figures hold nothing later than the print. THAT THE LINE IS HERE does, except at a new high of the ride: a print below or back at the high so far has a line only because the ride later went higher; the same kind of print after the peak has none. The peak is asked about on the lines where `new_high_of_the_ride` is true; the other lines describe the inside of a ride known only afterwards."
- **Another way**, the main session's to choose: also lay the rising prints after the peak up to the break, marked as such. Then the lines are chosen by nothing later.

---

## The points

**1. THE RIDE AND ITS LINES.**
- The ride runs from the last print at the low to the first print at the furthest (`:96-98`). There is a line for every rise inside it, none left out and none twice (0 doubled on each trade day). The peak is always the last line. No finding on the making.
- **SHOULD BE MENDED, B: a reader counting lines is misled** (`:124-135`, `:165-167`). The receipt says a print has a line in every ride it is inside, but gives no count of distinct prints.

| trade day | lines | distinct prints | most lines for one print | peak lines | distinct peak prints |
|---|---|---|---|---|---|
| 2023-10-02 | 432,523 | 9,845 | 181 | 6,119 | 3,263 |
| 2023-10-03 | 620,069 | 10,572 | 260 | 6,907 | 3,662 |
| 2023-10-17 | 264,672 | 9,873 | 127 | 5,660 | 3,051 |

  - The rides of a low's later touches lie inside the ride of its first touch and end at the same peak, so one low is counted several times. `:165-166` does not say this.
  - One print can be the peak of one ride and not of another (2,233, 2,379 and 1,949 prints). `the_peak` and `new_high_of_the_ride` belong to the RIDE. `dip_that_followed`, `printed_above_again` and `seconds_to_above_again` belong to the PRINT and repeat on all its lines.
  - The mend: put the distinct prints and distinct peaks beside each cell of `counts`, and say in one sentence which columns are the print's and which the ride's.
- *A note* (`:70-71`): "(0 at a new high)" is also 0 where price is back AT the high and it is not a new high (52,618, 74,783 and 34,889 lines). `new_high_of_the_ride` separates them; the text should say so.

**2. KNOWN TO THE RIDER.**
- **The values.** All the columns you name are made from prints at or before the line's print (`:99-103`, `:112-116`). `dip[i - 1]` is right: this print is a rise, so it cannot deepen the dip. The 36 cuts found no `RIDING` figure that differs.
- **The low is known sooner than the brief supposes.** Step 1 says it itself (`price_swings.py:152-153`, `AT_THE_LEAVING`): an origin is known to be a low at the first print that leaves it. That print is the ride's first line. So at every line, "price stood at this low, left it, and has not broken it" is known at the tick. `low_price` and `low_last_position_on_tape` may stay `RIDING`.
- **What is not known there:** how far this low's swing goes, and (finding A) that a line not at a new high will be in the ride.
- **SHOULD BE MENDED, C: the wording of `RIDING`** (`:49`). I would have it say: "at the tick, to one who took this low as his start: the low is known as a low from the first print away from it, never at the low itself. Many unbroken lows stand at once and each has its own line; nothing at the tick says which of them is the bigger swing's." Add finding A's sentence and "this table is in `afterwards/` and is never handed to a decider".
- *A note:* `swing` and `swing_touch` are marked `AFTERWARDS` here (`:57-58`), while step 1 places them at the leaving. This is the careful side and does no harm.

**3. WHAT CAME.**
- **The join, counted on all three trade days, not one:** every line finds exactly one step 3 line (0 exceptions in 432,523, 620,069 and 264,672).
  - `dip_that_followed` equals `steps_still_to_go` on every line.
  - `printed_above_again` equals `low_broken`, the seconds agree, and the received time agrees: 0 differ.
  - Every step 3 "a new price" line is in at least one ride.
- **SHOULD BE MENDED, D: one `AFTERWARDS` text for three different moments** (`:50`).
  - `the_peak`, `steps_still_to_come`, `seconds_to_the_peak` and `swing_steps` are settled at the swing's end.
  - `dip_that_followed`, `printed_above_again` and `seconds_to_above_again` are settled only at the first print above THIS print, or the trade day's end. At a peak that is after the swing is already over.
  - The "or" lets a reader take the peak's dip as known at the break.
  - `dip_went_below_the_low` is settled at the break or at the print above, whichever comes first.

**4. WHAT IS READ, THE REFUSAL, FIXED SIZES.**
- Trade day 2023-10-18 is refused at `:142`, before a path is built.
- No fixed count of ticks, trades or seconds. Nothing is cut, pooled, averaged or ranked. No line is drawn and nothing is called right or wrong in the program, the receipt or the check.
- *A note* (`:48`, `:147`): `LR.stored` also opens the two stored line files (`leg_renders.py:127-132`). They are not used here. `SOURCE` names the trades only.
- *A note:* `GROUPS` (`:52`) are fixed bands of price steps in the receipt's count only; the table keeps every size.

**5. THE CHECK OF THE RIDES.** I ran it once on 2023-10-03: 5 passed, 12.8 s, 1,244 MB.
- The plain walk (`test:50-88`) and the dip held to step 1's list (`test:91-120`) are true second methods.
- What both share:
  - the swing list of `PS.swings`, which is step 1's own check to hold;
  - the CHOICE of lines: both stop at `top` (program `:98`, `test:60`), so finding A is in both.
- **SHOULD BE MENDED, E: what no test covers.**
  - The join with step 3, which the head and the receipt promise.
  - The "known at the tick" promise, by a run on the cut tape.
  - Which cell of `counts` a swing falls in, and each cell's own figures: only sums over all cells are held (`test:151-155`).

**6. THE MEND OF STEP 3.** I ran the check once on 2023-10-03: 11 passed, 32.9 s, 2,234 MB, under the heavy lock.
- **A: done.** The column is in none of the three receipts' laid layers (11 columns from that layer) and the check names it.
  - Leaving the known-at table as it is harms nothing in THIS step. By name, only `swing_candidates.py` and its test touch the column, besides its writer and the list at `tools/kgraph/known_at.py:595`. Code that takes a whole layer through the table would not show in that search. It stays owed before any run.
  - **SHOULD BE MENDED, F:** two sentences are now untrue by that one column. The head (`root/swing_candidates.py:27-28`) says every column the table places at the tick is laid, "none is left out". `at_columns` in the receipt says the same of the known-at table's word. Add "but the one named in `LATER_THAN_ITS_TICK`".
- **B: done, with one sentence too strong. SHOULD BE MENDED, G** (`:19-26`): "at a new low the best bid, its size and its orders are those the trade met" does not hold on every line. "A new price" candidates, up:

| trade day | lines | printed at the row's best bid | below it | at the best ask | between |
|---|---|---|---|---|---|
| 2023-10-02 | 5,000 | 4,374 | 348 | 253 | 25 |
| 2023-10-03 | 5,229 | 4,734 | 262 | 210 | 23 |
| 2023-10-17 | 4,977 | 4,384 | 318 | 225 | 50 |

  - The down side is alike: above the best ask on 252, 333 and 359.
  - Where the print is below the bid, the row still shows a better level than the one that traded. My reading, not shown: one order ran through several levels.
  - Say: "where the print is at the best bid; `print_price` against `at.rows.best_bid` tells which".
- **C: done and right** (`since == 0`). True on 18 and 41 lines, 4 and 4, 4 and 4 (20-second, 60-second line): the figures of run 1038.
- **D: done.** Each thing run 1038 listed is now there, and the two wrong statements are put right.
- **E, F: done.**
- **The hump search: done.** `d["humps"][f["hump"]]` takes the hump by its own number and still holds it to its moment and side. The case of two humps in one nanosecond is gone.
- **G: done; every column run 1038 listed is now held** (I read this from the diff, not column by column in the run).
  - `book_over` is a second writing of the same rule, not a second method. It reads the same stored totals and takes the candidate's row from the table (that row is held elsewhere in the check). It would catch a wrong column, row or sign. It would not catch a wrong idea of which row comes before the stretch.
  - `row0` is right where trades leaving took the line off. No read of trades leaving shares a nanosecond with any stored row on the three trade days (0 of 35,323 and 35,307; 38,914 and 38,906; 30,369 and 30,365), so "the last row received up to that moment" has one meaning.

**7. MY OWN SPOT COUNT.** Trade day 2023-10-03, `/home/user/out/r1039/b.py`: masks on the stored tape trades, no code of the program or of step 1.
- **Peaks:** line 522124 (32 steps, its low never broke) and line 506064 (a ride of one step).
- **Up, new high, not the peak:** 127093, 532473, 48765, 12906.
- **Up, below the high:** 143131, 543562, 488164. **Up, back at the high:** 289078.
- **Down, new high, not the peak:** 568746, 571643, 571941, 559302.
- **Down, below the high:** 577648, 563427, 569621. **Down, back at the high:** 584816.
- **The same print as line 127093, in two other rides:** 27069 and 178747.
- **26 columns on 20 lines, 520 figures: 520 agreed, 0 differed.** `trade_day`, `direction`, `swing` and the print's place name the line and were taken from it, so 440 were counted anew, the swing's touch and size among them.

---

## In one list
- **MUST BE MENDED BEFORE THE TABLES ARE PLACED:** A (the words, or the missing lines).
- **Should be mended:** B (distinct prints and peaks in `counts`; which columns are the print's), C (`RIDING`), D (`AFTERWARDS` by column), E (the check's cover), F and G (two texts of step 3).
- **Notes:** 0 below the high is not always a new high; `swing` and `swing_touch` are known sooner than marked; the two line files are read and not used; the bands of `GROUPS`.
- B, C and D travel in the same receipt as A, so one making would settle them together.

## What I could not show
- That the known-at column reaches no decider by a whole-layer path: I searched for its name only.
- The cause of the prints below the best bid.
- I ran each check on 2023-10-03 only. The red run is the main session's word.
- I did not run either program again to compare the files byte for byte. The three rides files match their receipts' sha256; I did not hash the candidates files.
- The cut-tape count is 12 prints a trade day, not every print. The table's "not new high, of those the peak: 0" is over every line.

## Against the limits
- Tool calls: 20 of 60, this hand-back included. Sub-agents 0, retries 0, graph writes 0. I cannot read tokens or wall clock from here.
- My scripts: `a.py` 4.9 s, 782 MB; `b.py` 1.1 s, 514 MB; `c.py` 59.9 s, 1,995 MB; each under the heavy lock.
- **MY OWN SLIPS:**
  - `c.py` ran in the foreground and took 59.9 s; not knowing its time, I should have started it in the background.
  - A few small shell steps (`mkdir`, `cat` of my own outputs, `head`, writing the scripts) ran without `peak`.
- My scripts and outputs are in `/home/user/out/r1039` (`a.py` to `d.py`, `a.txt` to `c.txt`, `t1.txt`, `t2.txt`).

---

# Reviewer run 1039, SECOND SHORT READ: the ride after the mend

READ TO: Markets `876e5a2` (the tip before and after, tree clean). Nothing was edited, committed, fetched or pulled. Nothing of trade day 2023-10-18 was opened. No AWS tool was called.

**SHORT ANSWER.**
- POINT A IS SETTLED.
- I found NOTHING THAT MUST BE MENDED BEFORE THE TABLES ARE PLACED.
- No figure I counted again differed. Four texts and one part of the check should be mended. The texts travel in the receipt, so they are cheapest to mend before placing.

---

## 1. POINT A

**Settled, for every line and not only at cuts.** I named every line again by a walk that never looks past its own print: at each print at a new price, every low already left and not yet broken gets a line (`/home/user/out/r1039/e.py`). The walk's lines and the table's are the same set.

| trade day | up lines | down lines | the same |
|---|---|---|---|
| 2023-10-02 | 252,364 | 892,712 | yes, both ways |
| 2023-10-03 | 1,272,905 | 234,625 | yes, both ways |
| 2023-10-17 | 415,546 | 511,890 | yes, both ways |

**What the cut-tape test shows** (`tests/root/test_swing_rides.py:231-250`): a true test. It would catch a line that needs the swing's peak, its break or its end. The name it compares by is held to be one line (`:247-248`).

**SHOULD BE MENDED, H: it could still pass on a small look-ahead.** A line or column that used only the NEXT print would differ only at the cut print itself. The cut is a print at a new price at 5, 5 and 2 of the 13 cuts. For all earlier prints the next print is on both tapes. Cut at more prints at a new price, or add a forward walk like mine, which holds every line at once.

## 2. THE LOWER PRINTS AND THE LINES AFTER THE PEAK

No finding on the making (`root/swing_rides.py:138-156`).

- **The join, counted on all three trade days.** Every line finds exactly one step 3 "a new price" line, with the same received time and price: 0 exceptions.

| trade day | lower lines | of them, step 3's direction is the swing's own way | higher lines |
|---|---|---|---|
| 2023-10-02 | 568,130 | 568,130 | 576,946 |
| 2023-10-03 | 747,005 | 747,005 | 760,525 |
| 2023-10-17 | 461,475 | 461,475 | 465,961 |

- **On the higher lines** the dip, whether price printed above again, and the seconds all equal step 3's: 0 differ.
- **`after_the_peak` and `steps_still_to_come`:** empty exactly on the lines after the peak (317,131, 311,127 and 433,782). No new high comes after a peak.
- **`dip_that_followed` for a lower print, `dip_went_below_the_low` and `seconds_to_the_low_breaking`:** right in the code and in my spot count. No swing whose low never broke has a dip below its low.
- **`deepest_dip_so_far` = `dip[i - 1]` is right** for a lower print too, and the text says it: "before this print". The dip the print itself makes stands in `steps_below_the_high_so_far`. *A note:* one more sentence there would help, since at a lower print the deepest dip up to and including it is the larger of the two.

## 3. THE LIFE'S END

- `end` is the place of the print that breaks the low (`:129`), and the array stops before it (`:130`). That print has no line in this swing.
- It enters only later-known columns: its time in `seconds_to_the_low_breaking`, and its price where the dip runs through it. Nothing of it is in a `RIDING` column.
- The need at `:131-132` holds what it says: the peak lies inside the life, the size agrees, and nothing in the life is below the low.
- *A note:* on 604,382, 1,063,485 and 463,813 lines the low never broke. "The peak" there is only the furthest by the trade day's end. The text at `:100` says so. The mark is that `seconds_to_the_low_breaking` is empty; say that in the text of `the_peak` too.

## 4. B, C, D, E AS MENDED

No `RIDING` column is wrongly marked for a lower print or a line after the peak.

- **SHOULD BE MENDED, I: "repeat on every line of that print" is not true across the two ways** (`:35-36`, `:70`, and the receipt's `whose_a_column_is`).
  - A print has lines in up swings AND in down swings, and there the columns are mirrored. `dip_that_followed` differs between the ways on 9,745 of 9,746 such prints on 2023-10-02, 10,426 of 10,427 on 2023-10-03, and 9,760 of 9,761 on 2023-10-17.
  - The test compares within a way (`test:222-223`), so it is right and the text is not. Say "on every line of that print of the same `direction`".
  - "All the others are the swing's" is also too wide: the print's place, time, price, `print_is` and `step_3_direction` are the print's too.
- **SHOULD BE MENDED, J: the name `higher_prints_below_the_high_so_far_before_the_peak`** (`:177`) also counts the prints back AT the high so far: 52,618 of 396,177, 74,783 of 577,442 and 34,889 of 226,232. Name it "not a new high", or count the two apart.
- **SHOULD BE MENDED, K: `WHICHEVER_FIRST`** (`:68`) leaves out the trade day's end. On 3,392, 13,601 and 10,731 lines neither print ever came, so the `false` is settled only then. Add "or when the trade day has ended".
- **SHOULD BE MENDED, L: say what the empty cell of `steps_still_to_come` means** (`:101`). After the peak nothing further came. A reader who drops the empty cells takes out exactly the lines after the peak and so makes point A again. Add: "empty means the ride went no further; these lines are kept beside the others in any count".
- **B otherwise:** the distinct prints and distinct peak prints are there, and the check holds them. *A note* (`:215-216`): "the counts below are counts of lines, not of prints" stands above cells that now hold both.
- **C and D otherwise:** they say what was asked.
- **E:** each cell's figures are held. Of the six kinds of line, two are held only as sums over all cells, and one, the count of J, only by the six adding up to the cell's lines (`test:192`, `:203-207`).
- **F and G of `root/swing_candidates.py`:** both texts are right now, and all three candidates receipts on disk carry the new `at_columns` text.

## 5. MY OWN SPOT COUNT

Trade day 2023-10-17, `/home/user/out/r1039/f.py`: masks on the stored tape trades, no code of the program or of step 1.

| | up | down |
|---|---|---|
| lower, before the peak | 279037, 346794, 10736 | 638587, 550604, 609530 |
| lower, after the peak | 410068, 72779, 331200 | 839627, 866032, 647268 |
| higher, after the peak | 68744, 92890 | 846165, 684790 |
| the peak | 371284 | 836652 |

Two more: 469958 (lower, after the peak, the low never broke) and 58223 (higher, a new high, the 13th touch of its low).

That is 13 lower prints (6 before the peak, 7 after) and 4 higher prints after the peak.

**29 columns on 20 lines, 580 figures: 580 agreed, 0 differed.** `trade_day`, `direction`, `swing` and the print's place name the line and were taken from it, so 500 were counted anew.

---

## In one list
- **MUST BE MENDED BEFORE THE TABLES ARE PLACED:** none.
- **Should be mended:** H (more cuts at prints at a new price), I (the same `direction`), J (the count's name), K (the trade day's end), L (what the empty cell means).
- **Notes:** the deepest dip at a lower print; the peak of a swing whose low never broke; the sentence above the counts.

## What I could not show
- I did not run the check file or the program at `876e5a2`. "8 of 8", the red run and the measured figures are the main session's word. The three rides tables match their receipts' sha256.
- I did not run the cut-tape test with a planted next-print mistake. H is from reading it and from counting the cuts.
- My walk holds which lines exist, on every line. The `RIDING` figures I counted again on the twenty lines only; for the rest I stand on the code and the check.

## My slips and the limit
- Tool calls of this second read: 7, this hand-back included. With the first read's 20 that is 27 of 60. Sub-agents 0, retries 0, graph writes 0. I cannot read tokens or wall clock from here.
- My scripts, each under the heavy lock: `e.py` 2.8 s, 1,101 MB; `f.py` 0.8 s, 601 MB; `g.py` 0.4 s, 128 MB. The first two ran in the background and were read only after their notice came.
- **SLIP:** the small shell steps that wrote my script files ran without `peak`.
- My scripts and outputs are in `/home/user/out/r1039` (`e.py`, `f.py`, `g.py`, `e.txt`, `f.txt`, `done2.txt`).
