# Reviewer run 1035: two short reads (the exits from the kept journal; the bigger swings, steps 1 and 1b)

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Reviewer run 1035: two short reads

Nothing in either part is marked MUST BE MENDED BEFORE ANYTHING IS COUNTED ON IT. The findings that change how a count may be read are 5a to 5f (part one) and 6b and 7a (part two).

## PART ONE: the exits from the kept journal. Read to `1648761` (`git diff 5bd231c..1648761`)

Paths: P = `/home/user/wt/b1034/tools/decider/exits_from_holds.py`, C = `/home/user/wt/b1034/tests/agent_program/test_exits_from_holds.py`.

**1. Does it do the brief's points 1 to 5, and nothing else? I found no departure.**
- **Test day:** `start.json` is read at P:176 and the test day is refused at P:177. `FILES.json` is opened at P:182 and the hold calls at P:184. The refusal parses the date, and an unreadable or missing trade day is refused too.
- **A trade's first close:** P:118-119 takes the first row on which any piece said close, with every such name in row order (P:112). P:96 makes "first row" mean "earliest tick".
- **A piece's first close:** its own first (P:113).
- **The four counts:** `no_item` is worked out as the remainder (P:145), so the sum is true by construction. The check counts absences separately (C:126-127). On this run `no_item` is 0 on all 49,010 lines, and every row holds exactly 58 items.
- **Every trade beside every piece:** P:141-143. 845 x 58 = 49,010 lines, all there.
- **Receipt:** I took both tables' sha256 and line counts again, and they equal the receipt.
- **Note:** the refusal trusts the day written in `start.json`. The rows' own `received` is not held to that trade day.

**2. Cut, ranked, pooled, averaged, costed or dropped without a word? None found.**
- The builder's additions are right: P:96-97 (tick order, rule change), P:102-103 (a piece twice, a fourth word), P:178-180 (no overwriting). Each stops the whole program before anything is written, so none can hide rows.
- **Note:** if the program died between its two table writes (P:191-192), one table would stay without a receipt, and the next run would be refused until it is removed. That is loud, not silent.

**3. The check.**
- **Is it apart?** Yes in unpacking, storage and search: `gzip -dc`, one letter a piece, first close looked for afterwards. What both share is the row's own fields (`says`, `name`, `position`), so a wrong word in the journal would be in both.
- **By reading:** a first close moved in the table by trade is caught at C:111. Names in another order are caught at C:113.
- **Proved:** I made the copied check's second method once (460,981 rows, 120 s, 533 MB). I ran its three table tests on the builder's real tables, then on tables with one change each. I doctored the tables, not the program.

| Change | Result |
|---|---|
| none | green |
| first close one hold call later, table by trade | red at C:111 |
| two names swapped | red at C:113 |
| one name left out | red at C:113 |
| last trade's line dropped | red at C:109 and C:152 |
| last trade-and-piece line dropped | red at C:119 |
| one space added to a reason | red at C:138 |

- The cross-check with the kept trades table (C:156-163) is green as well.
- **Should be mended (small):** C:37 throws the header row away, so a wrong or swapped column name would not be caught. I read both headers against P:29-35 and they are right on this output.
- **Note:** the sha256 mismatch path (P:186-187) and the receipt's output sha256 and line counts are not tested.

**4. My own spot count** (one streamed pass; names and words cut from the raw text, not parsed). For each piece I compared the first close's position, nanosecond and calls before it, plus the counts of close, stay and no reading.

| Trade | Rule | Hold calls | Lines agreed / differed |
|---|---|---|---|
| `7d3caf4f-a1f5-5323-906b-a31d1d153fb2/CX05` | CX05 | 312 | 58 / 0 |
| `10f98461-a48d-560e-9886-3f51d03f35f9` | CL11 | 819 | 58 / 0 |
| `4c61af64-8822-5ac7-8dfb-6f1c4148a50e` | CL06 | 1 | 58 / 0 |
| `65f49d22-75bf-5bb4-ae38-ed09d1459811` | CL01 | 1,418 | 58 / 0 |
| `a25a0d12-29a6-56d2-879d-1fbfc6d03b2b/CX14` | CX14 | 346 | 58 / 0 |

Total 290 agreed, 0 differed. The five lines of the table by trade also agree, names in order.

**5. What the tables can and cannot be read for.** All of these are notes for the entry and for the second short run. Only 5b asks for a change.

- **a. A trade's rows end where the run's own exit closed it. HOLDS.**
  - 496 trades end on the exit state and 349 at the end of the half hour.
  - "Never said close" therefore means "not before the trade ended". For example, `give_back` was silent on 448 trades the exit state ended and on 173 the half hour ended.
  - The exit state's own first close is always the trade's last hold call (496 of 496). It never spoke earlier.
  - So the case in your brief, a piece's first close standing on calls the picking was ALREADY closing, does NOT hold. At most both speak on the same last tick.
- **b. "Never read on" is not "not read". Should be mended in words before PT-02 is entered.**
  - It counts trades where every call was `no reading` (P:153), as the brief defined it. The journal uses `no reading` for several different things:
    - The hold pieces were read, and the state did not hold.
    - `ticks_held_since_the_start (hold)` says "a measure, not a saying" on all 460,981 rows.
    - `rule_CLxx_close` says the trade is another rule's.
    - `second_decider_*` and most `o3*` say the trade has no opening signal line of its own.
    - The two lines were empty.
  - The reason is in the column `first_no_reading_reason`, but it is only the FIRST one.
- **c. The hold pieces cannot be compared as exits.** All nine `(hold)` pieces never said close in 460,981 rows. The same is true of `rule_CX05_opening (exit)`, `rule_CX06_opening (exit)`, `stop_end_of_the_stretch` and `second_decider_ground_1`. A zero there is not a finding about an exit.
- **d. Trades share ticks. HOLDS, strongly.**
  - The 845 trades come from 217 parent starts: 194 give four trades each, 23 give three.
  - They have 190 distinct pairs of first hold tick and side. Up to 20 trades share one pair.
  - Their first closes fall on 219 distinct pairs of side and tick.
  - The 496 exit-state closes fall on only 13 ticks (130 trades on one, 102 on another, 94 on a third). `give_back`'s 224 first closes also fall on 13 ticks, and `hold_state_has_ended`'s 426 on 12.
  - A count of trades is not a count of separate market moments. The second run should carry side and tick, so each moment can be seen once beside its trades.
- **e. One close stands under two names.** `rule_close` and the trade's own `rule_<X>_close` first say close on the same tick in all 179 trades where either does. They are one reading, not two that agree. `rule_close` has no written close for CX05 and CX06 (217 trades).
- **f. Some pieces are events, others are states.**
  - `o4_step_against`, `o5_step_against_with_the_dipole`, `step_with_the_20s_line_on_its_side` and `rule_<X>_close` speak only on the tick something happens.
  - `give_back`, `hump_of_the_line_has_ended`, `hold_state_has_ended` and `rule_close` mostly go on saying close.
  - `said_close` counts are not comparable between the two kinds. First closes are.
- **g. The clock starts at the first hold call, not at the opening.** In the first trade the opening tick is place 7438 and the first call is 7439. 155 trades have a first close on their first call (0 seconds). 21 trades have only one hold call.
- **h. One step can satisfy several pieces.** On a single step against the trade, `give_back_also_before_profit`, `o4`, `o5` and `step_with_the_20s_line` can all speak together, so "earliest, alone or with others" overlaps heavily. The receipt does not split alone from together. The table by trade does.
- **i. The half hour only.** The 349 trades still open were cut at 19:00, and nothing after that is seen.
- **j. For the price run (speculation, not shown):** `give_back`'s open profit appears to be measured from the opening FILL. Its reading was -1,000,000, one price step, on the first call of the first trade. If so, that piece's saying rests on a fill, though these tables hold no price of ours. This wants a look in the program before prices are laid on it.

## PART TWO: the bigger swings, steps 1 and 1b. Read to Markets `5bd231c`

Paths: S = `/home/user/Markets/root/price_swings.py`, K = `/home/user/Markets/tests/root/test_price_swings.py`. I ran the program again with no pictures. The list's sha256 is the kept one (`78a67567...`), so the kept list is this commit's.

**6. Is the list what step 1 says? Yes.**
- **a.** A print AT the low again does not end the swing; only a print strictly below does (S:127). That is what "traded below that low" says. Counted again from runs of equal price, the origins are the same sets: 3,059 up and 3,060 down, none missed, none made twice. A low held over several prints is one line.
  - **First print:** 2.958, the origin of down swing 0. There is no up swing from it, because price fell away from it.
  - **Last stay:** never an origin, because nothing follows it (S:143). Price ends at 2.841 after 2.842, a low with no rise yet, and it has no line. A note.
  - **Not traded back through:** kept, 16 up and 152 down.
- **b. Should be mended, or said beside every count.** When price leaves a low and comes back to the same price without breaking it, each return is its own line. That is right by "for every low", but the list has no mark for it.
  - 1,331 of the 3,059 up lines share both their origin price and their furthest print with another line (418 groups, up to 27 lines in one). For down it is 1,454 of 3,060 (463 groups, up to 20).
  - Lines are not turns. `picks` removes these repeats for the pictures (S:213-218); a count on the list would not.
- **c. Fixed size:** none in the list. The "more than one step" test (S:214, S:377) touches only the pictures and the receipt's counts. `CROWDED = 600` (S:106) is drawing only.
- **Note:** 2,230 of the 38,127 prints carry no side, the first print among them (2.958, the highest origin of the trade day). They are in the list as price.

**7. The marks.**
- **`whole_both_ways`:**
  - **a. Should be mended (words).** The column text (S:89-90) states only the read back, but the code also requires `farthest_to_its_peak` (S:186). On 316 up and 191 down lines the read back is TRUE and the mark is FALSE, because the line is a later touch of the same low. For those, S:20 ("Where it is false the origin is a turn inside a larger move") is not so.
  - **b. Note.** The mark does not make a valley single. Where price goes low, top, same low, same top, both lines are marked whole. By my grouping (same price, same size, no print beyond either between), the 1,100 whole up lines are 734 distinct ranges (up to 15 lines in one), and the 914 whole down lines are 643.
  - **c. Note.** Three up and three down whole swings are not broken, so their furthest print is only the furthest by the last print. One down whole swing is read back to the trade day's first print, and no flag says so for this mark. It is swing 0, which `begins_at_the_first_print` does mark.
- **`farthest_to_its_peak`:** the column text (S:88) is right.
  - **Note.** S:16-18 reads wider than the code does. The mark holds among swings that END at that same print. On 588 up and 661 down marked lines the read back finds an origin further out. Two tops at one price are two tops. On a down swing "peak" means the valley.
- **`steps_into_the_origin` and `came_from_*`:** these hold what they say. For a later touch, the side "came from" can stand before the first touch. 217 up lines read back to the first print and are flagged.
- **`begins_at_the_first_print`:** holds.
- **`broken`:** holds. **Note:** the text says "before the last print", but a break ON the last print would also be true. No such case on this trade day.

**8. When is each column known?**
- **Should be mended (words).** No column says when its value is known; only the file as a whole does (S:34-35 and the receipt). These could be mistaken for known at the tick:
  - `origin_*`, `origin_trades`, `begins_at_the_first_print`, `steps_into_the_origin`, `came_from_*` and `seconds_into_the_origin` use nothing after the origin. But that the price WAS a low is known only when price leaves it, at the first print after `origin_last_position_on_tape`. A join on `origin_first_received_ns` would look ahead.
  - `swing` numbers only origins that turned.
  - Everything from `furthest_*` on, `broken` and the two peak marks are plainly afterwards.
- **What it reads:** `LR.stored` (S:360) for the prints and the two lines, and `TR.quotes` (S:387, through the rows gate, only when pictures are drawn). `root.crypto_ng_tick` gives functions only. Nothing else.
- **Trade day only:** every print is held inside 18:00 to 17:00 ET by its received time (S:361-362).
- **Trade day 2023-10-18:** refused at S:355, before anything is read.
- **Should be mended.** The check has no such refusal. K:16 takes the day from the variable `RESEARCH_DAY`, and K:24 reads the tape directly through `LR.stored`. If `RESEARCH_DAY=20231018` were set where those files exist, the test day's tape would be read.
- **Note:** S:365-366 and S:400 overwrite an earlier output without a word, and older pictures would stay beside a new receipt.

**9. The picks.**
- The code does what the words say: laid by the smaller side, then the more even turn, then tape order (S:219). The kept 36 are picked again identically.
- Two cases where the short wording is not the whole of it (notes):
  - Down swing 0 begins at the first print, so it has only one side and is laid by that (123 steps, S:199). The code says so.
  - "Touched again" means the same came-from print AND the same furthest print (S:215). Up swings 2769 and 2792 are the same low, 2.843, with no print below it between them, and both are drawn because one of those two prints differs.
- No swing leaves the LIST by the picks. The table is written before them (S:366), and all 6,119 lines are there.

**10. The check.**
- **Is it apart?** Yes. It walks print by print, with no stays and no stacks. It shares the loader and the rounding to steps with the program.
- **Can it fail?** Yes. I ran its first five tests on lists made with one change each:

| Change in the program | Result |
|---|---|
| a print AT the low ends the swing | caught by two tests |
| last instead of first print at the top | caught |
| one line dropped | caught |
| read back of `steps_into` shifted | caught |
| `seconds_to_the_break` wrong | NOT caught |
| `furthest_received_ns` wrong | NOT caught |
| `ticks_to_the_furthest` wrong | NOT caught |

- **Should be mended.** No test asserts `furthest_received_ns`, `break_received_ns`, `origin_first_received_ns`, `came_from_received_ns`, `seconds_to_the_break`, `ticks_to_the_furthest` or `swing`. Four of these (`seconds_to_the_break`, `ticks_to_the_furthest`, `came_from_received_ns`, `swing`) I checked on all 6,119 lines: none wrong. The other three I checked on my 20 swings: none wrong.
- **Not covered:** the values in the written parquet against the list (only names and line count), the frames and drawing, and the choice inside the middle groups.
- **Note:** K:155 needs at least 18 pictures a direction, which another trade day might not give.

**11. My own spot count.** Plain scan of the prints in whole thousandths, 17 figures a swing: how far, the furthest print's place, the break's place, the times and the counts between.
- **Up:** 0, 1, 205, 905, 1009, 1029, 1070, 2447, 2869, 2870.
- **Down:** 0, 1, 2, 4, 5, 767, 901, 1059, 1071, 2448.
- **Covered:** origins held up to 29 prints (up 1009), the first print (down 0), not traded back through (up 2869 and 2870; down 0, 1 and 2), and the origin price traded again inside the swing (up 0 and 1; down 4 and 5).
- **Result:** 340 figures agreed, 0 differed.

## What I could not show
- The sha256 mismatch refusal of part one was read, not triggered.
- Whether `give_back` rests on the opening fill (5j). I did not open the program that made the journal.
- Trade days 2023-10-03 and 2023-10-17 were not run. Every count in part two is of trade day 2023-10-02 only.
- I did not look at the pictures, as told, and did not check the drawing beyond reading the code.

## Limits
- 24 tool calls against 80, no sub-agents, no retries. I did not measure my token total.
- I ran neither check file whole. Two streamed passes of the hold calls: my spot count (173 s, 116 MB) and the copied check's second method (120 s, 533 MB).
- My scripts and outputs are in `/home/user/out/r1035/`. I edited and committed nothing, and `/home/user/wt/b1034` is clean at `1648761`.

