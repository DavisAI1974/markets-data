# Reviewer run 1040: two short reads of the bigger swings, step 5 (the way out when wrong: the three bails): Markets `9dc8a24`, then the mend `6bfe94d`

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 2

# Reviewer run 1040: root/swing_bails.py, step 5

**READ TO:** Markets `9dc8a24` (the tip; working tree clean before and after).
- **Read whole:** `root/swing_bails.py`, `tests/root/test_swing_bails.py`, the gameplan, the brief, the head, the limits.
- **Read in part:**
  - `root/swing_turns.py` 100-110, 157-206, 265-335
  - `root/swing_candidates.py` 1-60, 75-102, 171-174, 218-395
  - `root/price_swings.py` 136-146
  - `root/leg_renders.py` 112-133
  - `root/crypto_ng_tick.py` 231-239
  - `root/tape.py` 221-263
  - the decisions file: the lines a search found, and its last lines
- Nothing of 2023-10-18 was opened. No AWS tool was called.

**IN SHORT:** I found no wrong figure in the parquet tables.
- My own count of 20 lines on 20231003 gave 2,040 figures agreed, 0 differed.
- The check, run once on 20231003, gave 7 passed. The table it made has the same sha256 as the one to be placed (`039bcd0f...`).
- Two things MUST BE MENDED BEFORE THE TABLES ARE PLACED. Both are in the receipt (one count, one known-at label), not in any bail's figure. The mends should leave the parquet bytes as they are; compare the sha256 after.

## 1. THE TRADES
- The table is step 3's, line for line. `the_candidates` (226-243) uses step 3's order and functions. The check (119-127) holds eleven columns, plus bail 1 against step 3's `low_broken` and `seconds_to_the_break`. It also shows that six of those columns name each line uniquely (465-467), so a line cannot be another candidate's and still pass.
- The entry is right for both kinds and both ways, trades leaving included (240).
- `low_price` is right: for "a new price" it is the entry print itself; for "a line came over" it is step 2's low. Line 270 stops the program if that low is not the lowest print from the low to the entry.
- **MUST BE MENDED BEFORE THE TABLES ARE PLACED: `candidate_line` is marked known at the entry, and it is not** (86-87, `AT_THE_ENTRY`, "nothing of the tape later than the candidate is in it").
  - Every "a new price" of the whole trade day is numbered first (232-233). So the number of every "a line came over" line holds the whole trade day's count of new prices.
  - Case: on 20231003 the first such line has its entry at 18:00:00.36 ET, the trade day's first second, and carries 10572, the number of new prices of the whole trade day.
  - The check knows it: line 472 leaves the column out of the cut-tape test ("a line's number is its place in the WHOLE table").
  - The mend is the label: a key to step 3's table, known only when the trade day is over.

## 2. BAIL 1
- Right. `after[c["low"]]` (302) is the first print below the low after the low's print. With line 270 it cannot lie at or before the entry, and line 303 stops the program if it did. It holds where the low's print and the entry's print differ.
- No finding.

## 3. BAIL 2
- **Places (194-223):** every print and every leaving moment of both lines is there. Two lines leaving at one moment are one place (204). The order is by place among the prints, then by moment (207). Leaving reads after the last print are kept.
- **State:** it is the last read at or before the place (219), never a later one.
- **Firing:** it cannot fire before bail 1 (311 starts at bail 1's place). It cannot fire with the print standing at or above the low (`v < low`).
- **Readings (2) and (3):** no departure in the code. The 20-second line must be strictly on the sellers' side; the 60-second line must not be on the buyers' side (257).
- `bail2_by`, `bail2_received_ns` and the prints counted as "before" for trades leaving (281, 345) are right.
- **Should be mended: line 26 says less than the code does.** It says bail 2 can fire "or later while price is still under the low". It also fires in a LATER stay, after price had been back at or above the low.
  - That is 3,457 | 3,873 | 3,299 lines of the 16,374 | 17,145 | 15,884 where it fired (20231002 | 20231003 | 20231017).
  - It is within reading (3) as approved. But bail 2 is then no longer about the first break, and a reader should be told so in the head and the receipt.
- **A note:** no stored read lies at or after 17:00 ET on the three trade days (0 on each). Line 437 holds only the prints inside the trade day, not the reads. A bail 2 made by trades leaving in the halt would not be stopped if such reads were ever stored. One `checks.need` would cover it.

## 4. BAIL 3
- Right. Prints from bail 1 to the first rising print never rise, so the print before that rise (317) is both the lowest so far and the LAST print at that price. `bail3_new_low_position_on_tape` is as described.
- `bail3_bounce_steps` and `bail3_bounce_reached_the_low` are right.
- **A note, for how it is read:** the bounce often went all the way back.
  - It reached the low we bought in 13,086 of 15,994 | 13,532 of 16,463 | 12,078 of 15,532.
  - It was one step in 5,732 | 6,387 | 5,578.

## 5. KNOWN AT THE BAIL'S OWN TICK
- Apart from `candidate_line` (point 1), I found no column marked at the entry or at the bail that holds anything later than its place. `AT_THE_LATER_BAIL`, `WHEN_THE_STAY_ENDS` and `AFTERWARDS` are true of the columns that carry them.
- **Should be mended: "an empty cell says it did not fire" (75) is not true of every column that carries it.** Cells that are empty although the bail FIRED (20231002 | 20231003 | 20231017):

| Column | Empty though fired |
|---|---|
| `bail1_best_steps_before`, `bail1_worst_steps_before` | 1,910 / 1,824 / 2,097 |
| `bail2_best_steps_before`, `bail2_worst_steps_before` | 994 / 937 / 1,056 |
| `bail1_line20_value` | 74 / 29 / 108 |
| `bail1_line60_value` | 11 / 9 / 15 |
| `bail3_line20_value` | 67 / 12 / 107 |
| `bail3_line60_value` | 0 / 12 / 15 |

  Only `bail<n>_fired` says whether it fired.
- **The quote:** the code (260-262, 280) is right and consistent with steps 2 and 3. At a print it is that tick's row; for trades leaving it is the last row received by that moment. On 20231003 none of the 254 distinct leaving moments had the standing print's own row as its last row.
- **Should be mended: the receipt does not say which book this is.** The head says the row shows the book BEFORE the trade took from it (40). The words of `best_bid` (106) and the receipt do not, and the head does not travel with the placed table. The difference matters:
  - At bail 1 the print stands beyond the quote the trade would close at (below the bid for a buy, above the ask for a short) in 1,791 | 1,797 | 1,542 lines.
  - It stands inside that quote in 424 | 264 | 451 lines.
- **Should be mended (words): every `steps` column is from print to print, not at the quote.** The gameplan says "Results are read at the quote, gross." The bail's quote is here and the entry's is in step 3's table, but no column joins them and the receipt does not say so.
- **A note:** plain `pandas.read_parquet` turns `bail1_received_ns`, `bail2_received_ns` and `bail3_received_ns` into floats, because of their empty cells, and the nanoseconds are rounded. The stored values are whole. Worth a line in the READ-FIRST.

## 6. THE FIRST STAY AND WHAT CAME
- `below_*`, `went_on_*`, `steps_came_back`, `before_it_went_on` and the end columns are right as described. The read standing at bail 1's print is included, and the mirror for a down candidate is right (334-340).
- **A note:** where the trade day ends inside the stay and no print rises above the deepest, the "went on" print IS the deepest print. That is 0 | 3 | 4 lines. The three on 20231003 (lines 10567, 10569, 10570) are written `bail2_before_it_went_on = true`, though price never went on.

## 7. THE COUNTS OF THE RECEIPT
- They count the table's own lines: 16,850 | 17,730 | 16,286 across the cells. Kind, line and way stay apart. Nothing is averaged or ranked.
- **MUST BE MENDED BEFORE THE TABLES ARE PLACED: lines fall out of `the_low_never_broke` without a word (393-394).** A candidate whose entry stands at the trade day's last print has no `best_steps_to_the_end`. It is counted in `candidates` and in no group.
  - 20231002: "a new price, up", 16 of 17; "a line came over, line60, up", 8 of 9.
  - 20231017: "a new price, down", 96 of 97; "a line came over, line20, up", 41 of 42.
  - 20231003: none.
  - The check skips them the same way (402) and never asks that the groups add up to `candidates`, as it does for the lows that broke (436, 441). A group such as "no print after the entry", and that sum in the check, mends it.
- **The same place, a latent stop, to be mended in the same edit:** if a "line came over" trade's low never broke and every later print stood below its entry, `_group` gives "not back to the entry". That is not a key of this dictionary (381), so the program ends in a KeyError. It did not occur on the three trade days (lowest value 0).
- **Should be mended: the receipt does not explain the names it counts by.** `kept_through`, `closed_before_it_went_on` and the step groups are explained only in the program's docstring (369-375), "grouped only to be read" included. None of it is in the receipt.
- **Should be mended: three words say more than was counted.**
  - `kept_through` (409) means only "neither bail had fired by the went-on print".
    - Of 2,843 | 3,272 | 2,921 such lines, 2,750 | 3,193 | 2,871 were closed later. Every one of those closes stands below the entry, as it must, since a bail fires only below the low.
    - 93 | 79 | 50 were never closed.
    - "not closed by the print it went on to" says what it is.
  - `closed_before_it_went_on` also counts 1,116 | 1,144 | 984 lines where price never came back to the entry.
  - "THE COUNT THAT SETTLES IT" (369) is the gameplan's phrase, but it reads as a verdict beside his words of 2026-12-26.
- **A note on other words:** "cost or gave" (123, 126) names an amount and draws no line, though "steps past bail 1" alone would do. "Best" and "worst" are used for highest and lowest; the decisions file records "better" (goes further) as the only word of degree.
- **Not separate trades:** it is said plainly in the receipt (466-468), but without a number, and `main` (481) prints the counts without it. The number would help: the lines whose low broke stand on 4,579 | 4,581 | 4,960 distinct bail 1 prints, against 16,467 | 17,229 | 15,942 lines. A note.

## 8. WHAT IT READS
- Only through `LR.stored`, `ST.by_tape_place` and `ST.quote_rows` (435-439). The other calls work on what those hand over.
- 2023-10-18 is refused (430) before any path of it is built or read.
- No fixed count of ticks, trades or seconds decides anything. The 64 in `_first` (185) is only how much is searched at a time. The step groups (80) are for the receipt's reading only.
- No order, fill, fee or cost. No AWS dependency. No new line under the names dipole or exhaustion.

## 9. THE CHECK
- The bails, the stay, what came and the quotes are each counted a second way, truly apart from the program. The plain walk covers every line, not a sample.
- **What both share, so one mistake could be in both:**
  - the stored line files
  - that a read with no tape position is one of trades leaving
  - the price step
  - THE LOW: `entry_of` (133) takes it from the table itself, and it is held only to step 3's placed table, which the same functions made. The low of "a line came over" rests on step 2's and step 3's checks.
- **The cut tape (450-502):**
  - It shows the program gives the same bail columns when the later tape is absent. It does not show the columns are right, since it is the program both times.
  - A look ahead of a few places would show only for bails close to a cut. "More than 20,000 by the cut" is therefore not 20,000 separate proofs.
  - Bails firing exactly at the six cuts: bail 1, 5 | 11 | 10; bail 3, 0 | 7 | 19. All cuts are taken at bail 2. **A note:** one cut at a bail 3 and one at a bail 1 would make it say the same of all three.
  - The plain walk covers that gap, because it knows nothing later than the place.
- **Not shown red:** the bail 3 mistake was stopped by the program's own `checks`, so the check's own walk of bail 3 has not been seen to fail. A note.
- **Not covered:**
  - the sum of the never-broke groups (point 7)
  - whether the "known" words are true of an empty cell (point 5)
  - `candidate_line` on the cut tape (point 1)
  - the "known when the stay ends" columns on a tape cut there (they are counted by the plain walk only)
- Line 332 of the check does nothing. A note.

## 10. MY OWN SPOT COUNT, TRADE DAY 20231003
**Method:** one table of events sorted by moment and tape position, with the reads carried forward. Masks were laid over it, and the stored rows files were read directly. Nothing of the program was imported. Lines were drawn at random within each group.

| Group | Lines of the table |
|---|---|
| Bail 2 at bail 1's own print | 3231, 8792, 11006, 14055, 15988, 16833 |
| Bail 2 later, at a print | 826, 7210, 13576, 16096, 16442 |
| Bail 2 by trades leaving | 13802, 17605, 14571 |
| Closed by bail 3 (13802 and 17605 above are too) | 4425, 12974 |
| The low never broke | 12005, 15016 |
| Bail 1 fired, bail 2 never | 13428, 14955 |

**Result:** 20 lines x 102 columns = 2,040 figures; 2,040 agreed, 0 differed. Every column was filled in at least one line. The identity columns and the low were taken from step 3's placed table; the rest was counted again from the tape, the two line files and the rows.

**Extra:** at the 49 bails of these lines I made both lines' values again from the tape trades' own side and size. 98 of 98 agreed.

## WHAT I COULD NOT SHOW
- The spot count and the check were run on 20231003 only. For the other two trade days I read the outputs and counted columns; I did not make them again.
- I did not count the low of "a line came over" again from the lines.
- I did not make a deliberate mistake in the program to see the check's bail 3 walk fail.

## MY OWN SLIPS
- My first spot count read the table with plain pandas, which rounded the three `received_ns` columns. It showed 46 differences, all of them mine. It also drew 19 lines, not 20. It was made again with whole numbers; that second run is the one reported.
- One empty inline python3 ran without `peak`; it did nothing.
- I printed far more of the receipt than I needed.

## AGAINST THE LIMITS
- Tool calls: 18 of 60, this hand-back among them. Sub-agents 0, retries 0, graph writes 0.
- I cannot read my own token sum or wall clock from here.
- My scripts took the heavy lock and peaked at 425 MB at most. The check took 32 s and 608 MB, no lock.
- Scripts and the check's output are in `/home/user/out/r1040/`: `scan.py`, `spot.py`, `spot2.py`, `more.py`, `check-20231003.txt`.

## Hand-back 2 of 2

# Reviewer run 1040, second short read: the mend of step 5

**READ TO:** Markets `6bfe94d` (the tip; working tree clean). I read the whole diff `9dc8a24..6bfe94d` of both files, and nothing of either file beyond the diff and its context lines. A search also printed single lines of `root/swing_bails.py` (48, 80-176, 199, 322-449, 540). Nothing of 2023-10-18 was opened, and no AWS tool was called.

**IN SHORT:** Nothing I found must be mended before the tables are placed. Both MUST points are truly mended. No figure is wrong: the 102 old columns are unchanged, and my count of the ten new ones gave 100 agreed, 0 differed. Two sentences of the receipt say something that is not so. They are words only, and best put right before placing, because the receipt is placed with the table.

## A. IS EACH POINT MENDED
- **Point 1 (MUST): mended.** `candidate_line` carries `A_KEY` (81-82, 117), and the check holds it.
- **Point 7 (MUST): mended.** The groups add up to `candidates` in every cell on all three trade days. "No print after the entry" holds 2 | 0 | 2 lines. The KeyError is gone, because "not back to the entry" is now a key (434, 449).
- **Points 3, 5, 6, 9 and the other should-points of 7:** mended as you said, except for these:
  - **Should be mended: the reason given for an empty line cell is not the true one (80).** `AT_THE_BAIL` says "a line had no read yet". In every case I counted (bails 1 and 3, both lines, three trade days) the line HAD a read, and that read is itself empty.
    - Bail 1, 20-second line: 74 | 29 | 108. Bail 1, 60-second line: 11 | 9 | 15.
    - "No read yet": 0 everywhere.
    - Say instead: "the line's last read is itself empty".
  - **Should be mended: "price never came back to the entry after it" is not so (105-106, in the receipt).** The count stops when price prints below the stay's deepest print, not at the trade day's end.
    - Of the 1,243 | 1,266 | 1,104 lines in that group, 921 | 918 | 835 did print at or beyond the entry LATER in the trade day.
    - Say instead: "not before it printed below that deepest print".
    - The same goes for line 199 ("it never came back to the entry"), which was there before and which I missed the first time. The same goes for the end of line 176 ("price never went on").
  - **A note:** the docstring of `counts_of` (425) still says "kept through it". It is not in the receipt.

**A correction to my first hand-back:** I gave bail 2 in a later stay as 3,457 | 3,873 | 3,299. The right figures are yours: 3,456 | 3,873 | 3,297. I had compared by the nanosecond. In three lines (337 on 20231002; 1820 and 1822 on 20231017) bail 2 fired at bail 1's own print, and the print back came in the same nanosecond. By place on the tape they are in the first stay, as the table says.

## B. THE NEW COLUMNS
- **`bail<n>_in_the_first_stay` (362-363, 400): right.** It compares places on the tape. A bail made by trades leaving just before the print back counts as in the first stay. It is known at the bail's own tick, since whether price had already been back is settled by then.
- **The entry's quote (319-321): right.** It is read the same way as at a bail, trades leaving included.
- **The bid's and ask's change (340-342): right for both ways.** It is empty where either quote is missing, which never happens on the three trade days.
- **"No fill is assumed" holds.** Each side is compared only with itself. No fee, slippage or other cost is in the program; the only "cost" words are the statement that there is none (48) and the "cost or gave" wording (166-167).
- **A note:** neither column is the trade's result at the quote. A buy opened at the ask and closed at the bid differs from "the bid's change" by the spread at the entry. The head says "which side a trade would be opened or closed at is not said here" (43-45), but the receipt does not carry that sentence. One line in the receipt or the READ-FIRST would keep someone from reading the bid's change as the result.

## C. DID THE MEND CHANGE ANYTHING ELSE
- **No.** On 20231017, by my own script: 16,286 lines in both tables, and all 102 old columns are the same in value and type. Ten columns are added.
- The sha256 in each of the three receipts matches its table.
- The lines whose low broke and their distinct breaks are 16,467 on 4,579 | 17,229 on 4,581 | 15,942 on 4,960.

## D. MY OWN SPOT COUNT, TRADE DAY 20231017
Ten lines, the ten new columns, counted from the stored rows and tape trades with nothing of the program imported. Where each bail fired was taken from the table, not counted again.

| Case | Lines |
|---|---|
| Bail 2 in a later stay | 8935, 10220, 14682 (by trades leaving), 11314 |
| Bail 2 in the first stay, bail 3 later | 10843, 1445 (bail 2 by trades leaving) |
| Both in the first stay | 16015, 11619 (bail 2 by trades leaving) |
| Entry by trades leaving | 16015, 11314, 11619, 16285 |
| No bail fired | 3745 |
| Bail 1 only | 16285 |

**100 figures agreed, 0 differed.**

## WHAT I DID NOT DO
- I did not run the check again; its "7 passed" on each trade day is your figure.
- I did not repeat the three deliberate mistakes.
- The comparison in C is for one trade day only.

## AGAINST THE LIMITS
- This read took 6 tool calls, this hand-back among them. With the first read's 18 that is 24 of 60. Sub-agents 0, graph writes 0.
- I cannot read my token sum or wall clock from here.
- My two scripts, `second.py` and `third.py` in `/home/user/out/r1040/`, took the heavy lock and peaked at 456 MB.
