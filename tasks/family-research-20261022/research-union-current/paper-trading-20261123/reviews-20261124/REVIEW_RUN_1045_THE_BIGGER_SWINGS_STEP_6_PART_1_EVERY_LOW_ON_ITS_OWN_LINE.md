# Reviewer run 1045: one read of the bigger swings, step 6, part 1 (every low on its own line, read at the print and at the settled quote), Markets d02cb62

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Reviewer run 1045: hand-back

**Read to:** Markets `d02cb62171eca9518e7b3ff882356f73457613ff` (HEAD, clean tree). I read whole: `root/swing_lows.py`, `tests/root/test_swing_lows.py`, the brief, the head, the limits and the gameplan.

**Of the functions it stands on, I read:**
- `price_swings.py` 136-146
- `swing_candidates.py` 1-60, 75-102, 196-217, 233-251, 281-330
- `swing_bails.py` 227-237
- `leg_renders.py` 112-135
- `tape.py` 195-250
- N-21, N-22 and BS-03

`trade_renders.trade_day_bounds` was not read.

**Read in part:**
- `six_cells.txt`: lines 1 to 300 of 509, cut at 140 to 230 characters a line.
- The three receipts: opened by key for `files` only. Their words were read in the program that writes them.

**In one line:** I found no wrong figure in the tables. One known-at statement is false and would be placed with them (6a). Five things in the receipt's words and counts should be mended before anything is entered from it: 3a, 4a, 6b, 8a, 8b.

## MUST BE MENDED BEFORE THE TABLES ARE PLACED

**6a. A known-at word is false. `swing_lows.py:103` (`AT_THE_NEXT_PRINT`), on six columns.**
- The word says "at the last event's end before the next print's event: nothing of the tape later than that row is in it".
- `next_print_position_on_tape` holds the place of a LATER row. Measured: it is one row after the marked moment on every low that has a next print (4,999, 4,845, 5,229, 5,343, 4,977 and 4,895 lows).
- The other five columns are values that stood at the marked row. That this row was the LAST event's end before the next print is known only when that print arrives.
- The check already treats it that way: `known_by` (test 557-558) uses the next print's position, not the marked row's. So the check and the receipt disagree, and the check stays green.
- A words-only mend is enough, for example: "at the next print's own tick: the row read is the last event's end before that print's event; that no print came sooner is known only then".

## The points

**1. The lows**
- `lows` takes `SC.new_prices` in order (395, 399). `families` refuses if any line is not its own line of step 3's table (499-500, 524-526).
- A line could not be another low's with the check still green. Test 155-157 holds direction, print, price and time against the placed table. Test 178-182 holds that every price change is a low and that there are no others.
- The mirror holds. In my spot count, both ways agreed on every `steps`, bid/ask and size column.
- Own size before the print equals step 3's `at.rows` best size on every line of all three trade days.

**2. The settled quote, counted on trade day 2023-10-03.** 878,671 rows, 653,851 events, 40,517 of them with a trade, 41,410 T rows.
- **The claim holds.** On 41,409 of 41,409 T rows the best bid, best ask and both sizes equal the row before (the first row has none before it). On all 893 later T rows of an event they equal the book before the EVENT. No T or F row changed the best book (0 cases).
- **A small wording point, a note (18-19).** "The quote on a trade's own row is one trade old" is short of it: in the 671 events with several T rows, a later T is more than one trade old.
- **The last row is the safe row, but not always the first that shows the final best book.** That state is first reached for good at the last row in 17,599 trade events and earlier in 22,918. Most of those end in an 'N' row or in changes that do not move the best line. In 1,375 trade events a quote between is neither the T row's nor the end's, so not reading inside an event is right.
- **Events split over two received times:** 101,985, among them 40,384 of 40,517 trade events. The end row carries the later time, and the program uses that row's own time. Nothing is wrong here.
- **Trade row that is its event's last row:** 2 events. Both are size 2, inside the gap, with no fill and an unchanged book.
- **Events starting in the received nanosecond the last one ended in:** 5,804, of which 79 are trade events. They are kept apart by position. Only 5 events share an exchange nanosecond with the event before.
- No event ended locked, crossed or with an empty side. Event numbers only increase, and each is its first row's position.
- **The gate:** every row used is a gate row (260-261). `stored_rows` opens the row files itself with `pq.read_table` (257), as step 3's program does at 196-217. `tape.py`'s own words say "a calculation must never open a stored file itself". Note: known house practice, held to the gate by position.
- `held` and `by_way` do what they say.

**3. The level at the event's end**

3a. **Should be mended: 'level gone' is also said where the low's price never was an own-side level (95, 441).** A low printed at the other-side quote or inside the gap has its own-side quote below it before and after. 'Level gone' lows, in the order 10-02 up, down, 10-03 up, down, 10-17 up, down:

| | 10-02 up | 10-02 down | 10-03 up | 10-03 down | 10-17 up | 10-17 down |
|---|---|---|---|---|---|---|
| all 'level gone' | 1,384 | 1,251 | 1,277 | 1,501 | 1,668 | 1,784 |
| never on the own side | 269 | 238 | 225 | 266 | 263 | 295 |

- `level_size_at_the_event_end` is 0 there, which reads as "taken".
- `print_stood` is on the line, so the table can be split, but the receipt's group does not split it.
- Either give it its own word, or say it in the word's text and lay the counts by `print_stood`.

3b. **Note: 'still standing' covers a quote ABOVE the low.** This is very few lines: 1, 2, 1, 0, 2 and 1. Of these, 6 printed at the other side and 1 inside the gap. The definition says "at or above", so it is said. It also holds 5, 4, 4, 7, 8 and 7 lows where the own-side quote came UP to the low.

3c. **Should be mended (words): what printed at the low was not always taken from the own-side line (713-716).** NET against gross is said plainly. Not said: size printed at the low is not always size filled from the own-side line there. On 10-03, for lows AT the own-side quote:

| | up | down |
|---|---|---|
| printed equals own-side fills | 4,389 | 4,347 |
| no own-side fill at all | 236 | 166 |
| another amount | 109 | 223 |

- "Before less printed against end" is therefore not what was pulled or added on those lines.

The sizes before the print, `inside`, `_line_at` and the last end before the next print all do what the words say.

**4. The starts**
- **above:** the first later print at another price, so a print below cannot come first. Right.
- **higher:** `fits[0]` is the first completing print. A dip to the low itself does not fit, and a later dip can. Right by the words.
- **back:** right.
- No start uses anything later than its own print.

4a. **Should be mended before anything is entered: the starts' records count lows, not starts, and one start print is counted many times.** The program's head says the families are there "so one moment is never counted as many" (45). The receipt gives no family for the starts (`_record` 558, 632), and its warning (719) speaks of candidates only.

| | 10-02 up | 10-02 down | 10-03 up | 10-03 down | 10-17 up | 10-17 down |
|---|---|---|---|---|---|---|
| back, lines | 4,862 | 4,692 | 5,024 | 5,157 | 4,801 | 4,766 |
| back, distinct start prints | 1,897 | 1,832 | 1,815 | 1,882 | 2,142 | 2,099 |
| higher, lines | 1,032 | 1,043 | 1,224 | 1,058 | 1,018 | 959 |
| higher, distinct start prints | 472 | 508 | 537 | 475 | 534 | 535 |

- Up to 34 lows share one start print. `above` has no sharing.
- It can change a reading. On 10-03 up, `higher_under_the_low`, at least 20 steps: by line 234 beside 245.5 with no lean; by distinct start and level 131 beside 129.4.
- Same cell, `back`, at least 10 steps: 1,151 beside 1,153.3, against 443 beside 420.7.
- Mend: lay the distinct (start print, bail level) count and its record beside each `the_starts` cell. No table column needs changing.

**5. What came**
- It does what the words say.
- `_first(own, settled, ...)` cannot return a place before the settled moment. The highest quote is taken only from `[settled:under]`, so it cannot lie after the quote bail.
- An empty quote is no reading, and none occurs on these three trade days.

**6. Known at** (6a is above)

6b. **Should be mended: the 'never gave it' words of `AT_THE_START` (104-105) are wrong for `back`.** They say it is known "only when the low has broken or the trade day has ended". For `back`, the low HAS broken and it is still open. "Never" is known only at the trade day's end.

6c. **Note: the same number carries two words.** `low_line` is `A_KEY` (114-115), while `level_line` holds a `low_line` and is `AT_THE_ENTRY` (128-131). In the second table `low_line` is `AT_THE_ENTRY` (235) and `candidate_line` is `A_KEY` (226). Lows are numbered in tape order, so a low's own number IS known at its tick.

6d. I recounted `touch`, `place_in_the_event` and the before-print columns for 20 lows from rows and prints up to the low only. All agreed.

6e. The `OUTCOME` columns marked `AT_ITS_TICK` and `AT_ITS_EVENT_END` are true as worded.

**7. The families**
- Right as read. The level root, the first break and `candidates_on_this_break` (a separate family) all hold. On all three days a low's exchange event equals that of its own line in the second table.
- **Should be mended, small: `NO_LOW` (109) is not true of the trade day's opening stay.** 2 candidates a trade day stand on it. Nothing "came up into" it; no print stood before. Test 228 takes the word from the program, so it cannot see this.

**8. The counts**
- They count the tables' own lines. Nothing is pooled across ways or trade days, averaged or ranked. The room `where - level + 1` is right for a price that moves one step at a time. `went_at_least` is only a grouping to read.

8a. **Should be mended (words): the receipt does not say that prints and quotes jump (641-643).** It says "a price that steps up and down alike".
- First breaks at 2 steps or more below the low: 50, 92, 54, 27, 103 and 56. The quote bail also lands as deep as 6 steps below.
- Not said either: a low prints mostly at the bid, so a one-step rise can be the quote's gap being crossed (the head says it at 15-16; the counts' words do not), and starts still open at the trade day's end are among those counted.

8b. **Should be mended (words): the two settled-quote records hold different starts (651-652, 563).** 'With the print bail' also takes starts whose quote ALREADY stood below the bail level. The quote-bail record leaves them out. At the low, 10-02 up:

| | starts | went at least 1 step |
|---|---|---|
| quote bail | 3,429 | 1,236 |
| print bail, all its starts | 4,813 (1,384 already below) | 2,722 |
| print bail, the same 3,429 starts | 3,429 | 1,852 |

- Read side by side, much of the gap comes from the different starts, not the bail. Say it, or lay the same-starts count beside it.

8c. **Note: 'the size at the best quote under the low' (623) is not under the low on every line.** On 10-02 up, 348 lows print beyond the own-side quote, so that line is above them. Another 278 print at the other side or inside the gap. The words at 657 say which row is read, not this.

8d. The step 3 pieces are the low's own line's (688, held by 525). BS-03's figures on the STEPS of the way in are not made again, and `not_laid_in_this_part` does not name them. Note.

8e. **`_record`'s TypeError: a note, a cheap mend.** On a rightly made table it cannot happen. If the table is wrong it falls over with no line named, and only AFTER both parquet files are written (682-687 against 726). That leaves tables with no receipt. A `checks.need` naming the line, and the counts made before the files are written, would mend it.

**9. The standing rules**
- 2023-10-18 is refused at 670, before any path or read.
- No fixed count is a start, a hold or an exit. `READ_AT` and the thirds are for reading only.
- No order, fill, fee or cost is in a figure. No line is made under the names dipole or exhaustion.
- No word calls a start, bail or low right, wrong, good, bad, a winner or a loser. `the_exits_when_right` (722) is only the gameplan's name for an exit. Note.
- Note: `his_go` (696) quotes Greg's words of this session. A search of `ROOT_GAMEPLAN_DECISIONS.md` and the top-level `.md` files of `research-union-current` did not find them yet.

**10. The check**
- The recounts are second methods: plain lists through the gate, event ends by number change against the flag, a plain walk for the starts, blocks for the bails, `level_of`.
- `record` and `went` are the same formulas written again. They would catch a slip in the code, not a mistaken idea (4a, 8b).
- Taken from the program, not judged by itself: the known-at words (465-470 only compare the receipt with `SL.COLUMNS`), `SL.NO_LOW`, and `SL.READ_AT`.
- **The cut-tape test.** It shows that one cut, at an event's end, changes nothing already known.
- **Should be mended, or said in the test's head: it cannot tell 'at the low's tick' from 'at its event's end'.** With the cut always at an event's end, every low up to the cut has its whole event. A column wrongly marked at the tick would stay green. The same goes for a start's tick against its settled moment. A cut inside an event is refused by `held` as it is written.
- Not covered: the second table on a cut tape, columns marked afterwards or a key on a cut tape, more than one cut, and the truth of the words.

**11. My own spot count, trade day 2023-10-03.** 20 lows, drawn at random within your groups.
- **Lines:** 7637, 10004, 413, 9046, 10107, 6151, 957, 4775, 1900, 7654 (up); 6232, 10031, 6205, 7632, 3233, 10274, 7740, 9094, 2572 (down); 10038 (up).
- **Method:** event ends walked back by the flag, prints and quotes one by one, 115 figures a line. They cover the level and sizes, each start's print and settled quote, both bails and both bests for all five start and bail-level pairs.
- **Result: 2,300 figures, 2,300 agreed, 0 differed.**
- Covered: all three words that occur, starts given and not given, two or more that never broke, quote bails at the settled moment, events with another low of its way, and touches up to 7.
- Both files' sha256 match the receipt on all three trade days.

## What I could not show
- The spot count and the event count are on one trade day. On the other two I read the tables only.
- I did not run the check or the mistakes. I read their output files: 7 passed on each trade day.
- What 'level gone' or a shared start MEANS for a trade is not read here.

## My own slips
- My first spot count drew 19 lows, because no down low on 10-03 stands above its low. I added one line and ran it again.
- Three long file prints were cut by the tool, and I read the missing parts in later calls.

## Against the limits
- 25 tool calls of 80, this hand-back among them. No sub-agents, retries, background commands or graph writes.
- About 11 model calls of 80. I have no exact figure for the tokens or the wall clock; the transcript has them.
- Heaviest script 859 MB, 6 s. All five script runs were under the heavy lock.
- My files: `/home/user/out/r1045/` (`ev.py`, `spot.py`, `spot20.py`, `tab.py`, `more.py`; outputs `ev.out`, `spot.out`, `spot20.out`, `tab.out`; `more.py`'s output was only printed).

