# Reviewer run 1046: one short read of the mend of the bigger swings, step 6, part 1, after run 1045 (Markets d02cb62 to 6896dcc), kept word for word

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Reviewer run 1046: hand-back

**Read to:** Markets `6896dcce2c9569178d122cc77b462b83718f5fb4` (HEAD). `git status` showed nothing changed, before and after.

**What I saw**
- The whole diff of both files.
- `root/swing_lows.py` lines 1 to 800, which is more than the lines around the diff.
- `tests/root/test_swing_lows.py` lines 1 to 210, 330 to 432 and 490 to 640. Of lines 211 to 329 and 433 to 489 I saw only what the diff shows.
- Run 1045's hand-back whole, the paragraph "HOW GREG WANTS IT READ" with the lines after it, and entry BS-03 to its point (4).
- The receipts by key with a script: their counts and file hashes on all three trade days, their other keys on 2023-10-03 only. I read their words in the program that writes them.

**In one line:** every point is done. One column's words were left behind by the mend of 3a (`swing_lows.py:164`), and one phrase of 4a says more than the count holds. No figure is wrong in what I counted.

## The points

**6a. DONE AND TRUE.** `swing_lows.py:110-111`.
- The six columns are now known at the next print's own tick, and the check uses that same place (`known_by`, `AT_THE_NEXT_PRINT`).
- Note: "(empty: none)" on `next_print_position_on_tape` is known only at the trade day's end. The word does not say so. It touches only lows with no print after their event.

**2. DONE AND TRUE.** Lines 19-23 (head), 149 (`print_stood`), 762 on (`the_settled_quote`), 715 (the first look's size).

**3a. DONE AND TRUE in the program; one column's words were left behind.**
- `LEVEL_WORDS` line 91, `on_own_side` line 441, the choice at lines 460-461.
- Every index is right: 0 broke inside, 4 no own-side quote, 1 still standing, 2 level gone, 3 no own-side level at the print. No other place in the program uses an index of it.
- All twelve figures you gave agree with my count from the tables.
- On all six, the fifth word holds only prints inside the gap or at the other-side quote. 'Level gone' holds only prints at or beyond the own-side quote. No low printed beyond the other-side quote or against an empty side, so the wider `else` at 461 catches nothing it does not name.
- **LEFT BEHIND: line 164**, the words of `settled_own_quote_steps_from_the_low`. They still say "below zero: the level is gone". On the 491 lows of 2023-10-03 that carry the fifth word this column is below zero, and the next column but one says there was no such level. Words that would do: "below zero: it stands below the low; see `level_at_the_event_end`".
- Note: for a print BEYOND the own-side quote (41 to 98 'level gone' lows a way), the comments at 441 and test 295 call the low's price "an own-side level". The table reads only the best line, so it does not show that anything stood at that deeper price. The column's own words say only where the word is used, and that is true.

**3c. DONE AND TRUE.** Line 156 on, and line 775 on.

**4a. DONE AND TRUE in the count; one phrase says too much.** `_readings` 573, `_record` 600, the key 609-610.
- **The earliest can stand for all.** `came` takes only the way, the start print and the bail price. The low enters it only as a subtraction, and that cancels in the room and in the distance from the start. I tested it on every shared start of all five start and bail-level pairs, both ways, all three trade days. The room, the distance by the print, both quote distances and both bails' places were alike in every family: 0 not alike.
- **The key is right.** Mirrored low plus the bail level in steps from the low is the bail's mirrored price. Each record holds one way only.
- **Your figures agree.** `back` 1,897, 1,833, 1,815, 1,882, 2,142, 2,101. On 10-03 up, `higher_under_the_low`, at least 20 steps: 131 beside 129.4.
- **The difference of 1 and 2 is the bail level, not a slip:**

| trade day, down | start print | line, low | deepest of its stay | line, low | deepest of its stay |
|---|---|---|---|---|---|
| 10-02 | 8001 | 183, 2.910 | 9 steps | 201, 2.912 | 1 step |
| 10-17 | 952906 | 46, 3.119 | 8 steps | 84, 3.121 | 2 steps |
| 10-17 | 977552 | 335, 3.100 | 7 steps | 370, 3.102 | 1 step |

- **The phrase, line 690 on:** "the other what the distinct moments gave". For `higher` the pairs are more than the moments, because one print can carry several bail levels:

| | 10-02 up | 10-02 down | 10-03 up | 10-03 down | 10-17 up | 10-17 down |
|---|---|---|---|---|---|---|
| distinct start prints | 472 | 508 | 537 | 475 | 534 | 535 |
| pairs, under the first low | 567 | 600 | 648 | 556 | 614 | 622 |
| pairs, under the higher low | 526 | 563 | 596 | 526 | 583 | 586 |

- The cell's own name and the rest of the text do say "start print and bail level". Words that would do: "what the distinct start prints and bail levels gave (one print with two bail levels is counted under each)".

**6b. DONE AND TRUE.** Lines 112-115.

**6c. DONE AND TRUE.** Line 124. The lows' places on the tape rise strictly with the line number on all three trade days. It now agrees with `level_line` and with the second table's `low_line`.

**7. DONE AND TRUE.** Lines 106 and 543. Two candidates a trade day carry it, on all three.

**8a. DONE AND TRUE.** Line 683 on.
- By the tables, for the start at the low, first breaks reach 4 steps below the low at most. The quote bail reaches 11, on 10-02 up; run 1045 had said as deep as 6.
- Note: the head's own sentence (lines 45-47) still says only "steps up and down alike".

**8b. DONE AND TRUE.** Lines 587-597 and 703 on. "The same starts as the quote-bail record's" would fail if a print bail fell inside the start's own event while the quote still stood. It does not happen: the two counts are equal in all 30 cells (5 pairs, 2 ways, 3 trade days), both by lows and counted once.

**8c. DONE AND TRUE.** Line 715 on.

**8d. DONE AND TRUE.** Line 792. The STEPS sentence is the last of BS-03's point (2).

**8e. DONE AND TRUE.** The counts are made at line 743, before the folder and the files. The need at line 583 names the line and the start. No table I saw makes it fire.

**10. DONE AND TRUE.**
- The check's own fifth word: test 295-297. Its two reasons as literals: 229-231.
- Its own count of distinct starts, by place on the tape and the price not mirrored: 481-483.
- The cut test's head, line 564 on, says rightly what it shows and does not. What it says of the other tests holds for the walks I read, and for the print's own row as far as the diff shows it.
- What you say is not done is not done: known-at words from the program, one cut.
- The outputs say 7 passed on each trade day, and mistakes 13 to 16 are each red in the test they concern.

## (a) Did the mend change a figure?

**Only the two columns it meant to.** I made the `d02cb62` tables of 2023-10-03 again from that commit, in my own folder, and compared every cell of both.
- **First table** (10,572 lines, 155 columns): only `level_at_the_event_end` differs, on 491 lines, all from 'level gone' to 'no own-side level at the print' (225 + 266).
- **Second table** (17,730 lines, 17 columns): only `why_no_low_line` differs, on 2 lines.
- **The receipt's counts:** the only old figures that changed are inside the 'level gone' group. Nothing is gone; the rest is added.

**Ten lows against the stored rows, by a script of my own on 2023-10-03:** 445 figures, 0 differ.
- Lines 3306, 5972, 7888, 8036 and 373 ('no own-side level at the print'), 2023 and 2995 ('level gone'), 2719 and 2361 ('still standing'), 4779 ('broke inside the event').
- Covered: the level word, all its sizes and orders, the settled quote, the row before the next print, every start, both bails and both bests.
- On 5972 and 7888 the own side came to the low's price before the next print (sizes 2 and 4).

The sha256 of all six files match their receipts.

## (b) Does a new word call anything right or wrong, or rank?

**None found.** "NEVER A GATE AND NEVER A TEST" and "neither is over the other" say the opposite. "The earliest stands for all" picks among lines that are alike in what is counted, so it ranks nothing.

## (c) Broken or left half done

- **Broken:** nothing found.
- **Left half done:** line 164 (under 3a), and the phrase in line 690 on (under 4a). Both are words only.

## NOTHING MUST BE MENDED BEFORE THE TABLES ARE PLACED

Line 164 should be mended before anything is entered from the receipt. It is cheapest before placing, because the receipt carries those words and would have to be made again. The tables' values would not change. The phrase at 690 can go in the same mend.

## What I could not show
- The old-against-new comparison and the ten lows are on one trade day. On the other two I counted from the new tables only.
- I did not run the check or the mistakes. I read their outputs.
- Whether anything stood at a low's price deeper than the best line is not in these tables.

## My own slips
- My first making of the old tables failed: I had taken out `root` without `crypto_ng`. The comparison script sent beside it then failed for want of its files. Both ran green the second time.
- Making the old tables again was not asked. I did it because it shows every cell, not ten lines. It wrote only under `/home/user/out/r1046`.
- One long diff print was cut by the tool. I read it whole in two later calls.

## Against the limits
- 19 tool calls of 50, this hand-back among them; about 9 model calls of 50. No sub-agents, background commands or graph writes.
- Two script runs were made a second time, for the slip above; the plan's limit is 0 retries.
- I have no exact figure for the tokens or the wall clock.
- Every script ran under the heavy lock. The heaviest was 695 MB, the longest 6 s.
- My files in `/home/user/out/r1046/`: `cmp.py`, `cmp.out`, `cmp.err`, `ten.py`, `ten.out`, `old.log`, `old.err`, `old/` (the program at `d02cb62`), `oldout/` (its 2023-10-03 tables; not for keeping).
