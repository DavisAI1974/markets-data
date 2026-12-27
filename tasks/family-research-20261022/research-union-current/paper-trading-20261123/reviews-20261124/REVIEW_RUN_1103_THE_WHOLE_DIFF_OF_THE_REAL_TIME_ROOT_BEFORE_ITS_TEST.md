Kept word for word by the main session from reviewer run 1103's hand-back (fiftieth session, 2026-12-27 UTC); the report begins on the next line.

# Reviewer run 1103

Everything here is from reading. I ran no program, check or test of ours.
- "tip" is `/home/user/out/s50/review-1103/tip/`. "Stored programs" is `/home/user/out/s50/programs/`.
- `door.py`, `lines.py`, `ways.py`, `prints.py`, `book.py`, `calls.py` and `members.py` are in tip `root_real_time/`.
- `real_time_feed.py` and `real_time_compare.py` are in tip `tools/decider/`.
- (c) and (d) are the two cases of the list's second thing: trades leaving that share a nanosecond with a later row.
- The numbers are names, not an order of weight.

## (A) MUST BE MENDED BEFORE THE TEST

None found, held to: malfunctions, hands a wrong value silently, opens an old calculation, or breaks one of his holds.

What this rests on:
- I followed each calculation in the package to the stored statement it repeats: reads, line, humps, lows, starts, old stretch, four figures, standings, counts, members, book, two sizes, five ways out. I found no statement that gives another value, apart from (c) and (d), which the list names.
- The build logs show 0 differences on 2023-10-03 and 2023-10-17, and both `differences.jsonl` files are empty.
- The folder check (`real_time_feed.py:89-98`) refuses any file whose name is not a row or book-picture file. The walk is built with `only_layers=()` (:404), and `bare` (:166-171) stops if a tick carries a layer.
- 2023-10-18 and 2023-10-16 are refused from the parsed date before anything is read (:83-86, :351).
- The count and stretch for 2023-10-02 agree with the record. The brief of run 1072 (line 30) gives 819,783 rows from 1696197600000000000 to 1696280400000000000. Review 1072 (line 42) gives the same 819,783 for all gated rows. So no trade-day row is received at or after 17:00 ET, and the stops at :382-385 should not fire if the go carries those three figures.

**One thing for Greg, not a code fault.** The standing rule excludes the settlement window from every backtest. Nothing in the trader, the walk or this feed does so (review 1095, N3, said it too). The third step inherits this from the first paper run. I did not find it answered. He should hear it with the count of trades before the third step.

## (B) SHOULD BE MENDED

Take B1 to B3 first if any are taken: his word now is that all three steps run to their end whatever they show.

**B1. The compare's "first difference of each line" is not the earliest one.**
- `real_time_compare.py:71` keeps the first difference met in section order: calls, lines, closes, reads, values, humps, and so on (:393-399).
- If one read differs and moves later calls, the first call is named as first. The read that caused it is marked `after_the_first_of_its_line`.
- :74-76 also puts the counted (c) or (d) case on every difference of that line, including ones that stand before the case. The figure is a received time, while `tick` beside it is a place on the tape.
- Mend: work out the first by place on the tape after all sections are done, and attach a case only to differences at or after it.

**B2. One extra read makes every later read differ.**
- Reads are matched by index (:202-212) and humps by hump number (:236-238). `hump` is also a compared field of the fitting calls (:312).
- One case of (c) moves all later reads of that line. All are written, so nothing is hidden, but the one real difference is buried and a second, separate fault cannot be told apart.
- Mend: match reads by (moment, trade or leaving) and humps by (line, moment, side). Write a moved number once.

**B3. A stop in the middle loses everything made up to there.**
- `write_facts` runs only after the whole walk (`real_time_feed.py:417`). A book row that does not hold (`book.py:96-98`), an alignment stop (:211) or a `StackStop` ends in a traceback with no facts and no header.
- The first step shows a book difference first and records it (:321-326). But if one row differs there, steps 2 and 3 stop at that row with nothing written.
- Mend: on a stop, write the facts made so far and a header naming the stop and its place, exit code 1, and never call it a whole run.

**B4. The run is used up before the cheap checks.**
- `take_a_run` is at :379. The row count (:381-383), the `--to-ns` check (:384), the seat, and `load_stacks` (:442) come after it.
- A mistyped `--expect-rows` or an unreadable stacks file uses the only run and makes nothing.
- Mend: move the count, the stop and a trial load of the stacks above :379. Without it, copy the three figures from the first paper run's command.

**B5. Duplicate rows would vanish in the compare.**
- Rows become dicts by identity at :136-139 (lines), :174-177 (closes) and :352-357 (trades). A row made twice becomes one, with 0 differences. Only `made` against the stored count would hint at it.
- By reading, the door cannot make a duplicate, so this is about what the compare can prove.
- Mend: write a difference whenever the dict is shorter than the list.

**B6. A wrong line name.**
- :341 writes `"line20"` for every stored fitting call with no made partner, including line60's.
- Mend: carry the line from `stack-calls`.

**B7. The trades compare is narrower than it reads.**
- :345-368 compares `stack-trades.jsonl.gz` only. Not compared: each stack's counts in the header (lines offered, passing, passed over), the differences file, and the order of records.
- `rep.values` uses `.get` (:85), so a missing field equals an empty one.
- Mend: compare each stack's counts too. `stack_compare.py:26` and :120-122 name them.

**B8. The stacks file is recorded, not held.**
- Its sha256 goes into the header (:445). Nothing requires it to be the first paper run's file or the one the go means.
- Mend: put the sha256 in the go and stop if it differs. By hand: compare the two headers' `stacks_file_sha256`.

**B9. A check's go opens the book alone on any trade day not refused.**
- :118-119 lets a go whose `given_by` begins "a check" run `the-book-alone` over all rows, 2023-10-02 included. The stored 50-row limit for checks (`feed_rows.py:876-892`) is not applied.
- It makes no calculation and opens no old one.
- Mend: refuse a check's go off the two build days.

**B10. Run counts hang on the go file's path.**
- :126 writes `<go file>.runs.jsonl` beside the go. A copy of the go in another folder starts at zero.
- Mend: refuse a go that is not in the go folder.

**B11. The folder check is by name.**
- :91-93 look at names only. Another table linked under a row file's name would pass. The header's sha256 list (:397) shows it afterwards.
- By hand: hold those sha256 to the trade day's own files.

**B12. Small text.**
- `lines.py:6` says no sum of bought and sold is written "here". That is true of that file only (see C3).
- The `apart` set at `real_time_compare.py:160-161` is never used.
- Plan section F still makes the third step wait on "no difference". The decisions file now says all three steps run. The plan page should say so.

## (C) THE TWELVE ANSWERS

**1. Known at the tick.** I found no value that depends on a later row. The waits, and what each waits for:
- A start's `no_start`, origin, members and line row wait for the event's last row (`door.py:130-134, 176-192`).
- A call's broken level, `apart`, `apart_free` and members wait for the same (`door.py:135-138, 182-200`).
- A call at an origin's own tick is worked before the lines (:123, then :127). A line is added after that tick's closes (:124-127), so it cannot close at its origin.
- Trades leaving are read at the first tick at or after their moment (`lines.py:103-113`). The print standing is found by the moment (:80), so a print of a later nanosecond is not taken.
- `ends_exchange_event` is taken as known on its own row, as the stored programs do.

**2. The two lines and the second thing.**
- Every read is made by the stored `reads` (`lines.py:66`) and every value by the stored `line` (:72). Nothing of either is rewritten.
- (c) at `door.py:107-113` and (d) at :114-119 read right against the list and stored `crypto_ng/tick.py:93-109`.
- If (c) happened, the compare would show one extra read, a later read with none leaving, perhaps extra humps and calls, then the shift of B2.
- (d) cannot stand in a finished stored day: stored `root/swing_turns.py:183` stops on it.
- Speculation: a trade leaving at exactly a later row's nanosecond should be very rare, so I expect zero cases on 2023-10-02. If so, these branches stay unproven after the test.

**3. The package's own sum of bought less sold.**
- It is at `door.py:102` and `prints.py:33, 40, 51`. It repeats stored `root/swing_fitting.py:767` and `:811`, the "contracts" figure of the old stretch.
- It feeds that figure, its standing, and through it the mean of the four standings, and nothing else.
- It is not divided by bought plus sold, has no 20 or 60 seconds, and is never called dipole or exhaustion. By reading it does not touch the no-reinvention rule.

**4. The book.**
- `book.py` does what stored `look_ahead.py` 150-182 and 213-248 do. An empty figure is handled the same.
- A first row that clears the book seats nothing (`book.py:34-36`; feed :149-150). The clear itself runs at :80-83.
- An unsided row must change nothing, or it stops (:92-95), as in the stored program.
- A picture standing before its row's change is handled at :43-45 and :84. That branch cannot arise on 2023-10-02, whose first row is the clear.
- The stored look-ahead walks the same start-up rows, so I expect the first step to hold. If not, it names the row.

**5. Never run.**

| part | could it run on 2023-10-02 | would a step show it |
|---|---|---|
| cleared-book seat, Sunday start-up rows | yes, certainly | step 1 |
| an empty side; an unsided row or a clear outside the trade day | likely in the start-up | step 1 (totals held at each row) |
| a picture before its row's change | no | no |
| a clear inside the trade day | possible; tallied | steps 1 and 2 |
| (c) and (d) | possible, expected zero | step 2, counted in the header |
| `end()` making a read on a whole day | possible | step 2 (reads and humps compare) |
| a call with no low; empty low-steps member | possible early in the trade day | step 2 |
| go reading, run counts, facts-only under a go | yes | the step itself |
| trader mode, whole | yes | step 3 only |
| the compare's difference paths | only if something differs | see B1, B2, B6; I found no crash in them by reading |
| trades compare | yes | step 3 only |
| refusals: whole price step, print with no price, time going back, too many hump numbers, walk or row misaligned | only on a fault | they stop loudly (B3) |

`outside()` had not run at audit 1098. It has since: 826 and 912 rows on the build days.

**6. The checks.**
- Rows are joined so that differing rows stay, and lengths are held before rows are paired.
- **Taken out:** the assertions that no call and no close is given. In their place, each call and close must carry the row just handed (`test_slices_1_2.py:91-92`; closes also at `test_slices_3_4.py:106`). Those lines alone do not say a close is right; `test_slice_5.py` holds closes to the stored table. Together they hold more than before.
- **Package against itself:** the prefix checks (8, 14) and the cut tape (21) do this on purpose. They show no look ahead, not correctness.
- **What no check sees:** trader mode, (c) and (d), the compare finding a planted difference on stored files, and anything in question 5's table.

**7. The five ways out.** b2, b3, x1, x2 and x3p (`ways.py:116-211`) read the same as `swing_trades.py` 349-401 and 510-557 and `swing_fitting.py` 504-545:
- b1 is carried for b3.
- x2's highest print runs from the start print.
- x3p's guard moves on prints of the origin's own event but cannot close there.
- Only lines that are not `apart` get ways.
- Order at a tick is table, key, way, as stored.

**8. The wall, the go, the trader's mode.**
- The refusals hold as read (section A). The trader without a go, and any other trade day without a go, are refused (:352-356).
- I found no import that opens a stored table when loaded. `root/calcs/leg_peaks` has no copy and was not searched.
- The trader's mode lays calls, then closes, then lines (:174-176), as the walk does. The ticks are the walk's own. Keys agree across the three layers.
- With `--to-ns` at 17:00 ET the end word is the trade day's (:446).
- The trader should read what it read in the first run if the facts are equal. The two columns this mode lacks on line20 rows are read by none of the 86 stacks, per the list.
- `stack_trader.py` is not in the diff. I computed the copy's sha256: `59adbf49deac0315be65722293f76c47141aab7d3488f19c1d6e8f114f500062`. It begins with the same `59adbf49` I had noted for the constant the feed holds (:374); I did not compare the rest digit for digit. The feed does so itself and stops if they differ.

**9. The compare.**
- Nothing is folded, capped or sampled. Every difference is written whole.
- "0 differences" while rows are missing: not possible for missing rows, which are written both ways. Possible for doubled rows (B5). Stored ticks absent from the made values are not listed, but the feed's own totals (:414) guard that.
- Calls are matched by line, tick and way, then order inside the tick. That is sound.
- The order of calls ACROSS lines inside a tick is not compared.
- The trades compare works as written, within B7.
- It exits 0 even with differences, so read the count, not the exit code.

**10. The cut tape, with lines 114 to 118.**
- Only end-of-day reads and the humps they begin are left unheld. I found no way through them for something handed before the cut to depend on later rows.
- A row with an empty place comes only from `door.end()` (`door.py:205-215`), which runs after the last tick and hands back three empty lists.
- Everything handed or made at a tick has a place. It is held field by field, and the row counts must be equal (:121-125). A fact that lost its place in the cut run would make the counts differ.
- No other kind of row can hide there: :118 reads `moment`, which only reads and humps have. Another table would fail loudly.
- So the brief's "every fact and inside value" is met for all that was seen by a tick, and not for these.
- They could be held as well: compare them by moment with the whole-day reads up to the next sided trade.
- What the gate cannot see: rows other than the five cuts on each day, trader mode, (c) and (d), the cleared seat.
- It replaces `odcore/leakage.py`, which the standing rule names. The test says so (:8).

**11. Standing rules.**
- I found no fee, fill, slippage, mid price, pooling, cap, sampling or silent drop. The only mean is the stored mean of the four standings, as an exact fraction.
- Rows outside the trade day reach only the book. No AWS, S3 or boto3.
- No made-up market numbers: refusal checks use real rows with a column removed or a count changed.
- Nothing existing was edited: the diff is 20 new files. I found no scope beyond the plan.
- Greg should still hear one point (review 1095, M13): this is a second writing, not ROOT's own calculation code, apart from the two line functions.

**12. What the test can and cannot show.**
- The three modes are the three steps of the plan's section F: `the-book-alone`, `facts-only`, `with-the-trader`.
- It can show that, on this trade day, these calculations made row by row equal those made afterwards, and that the unchanged trader then makes the same records.
- It cannot show:
  - speed or book keeping on a live feed;
  - equality on other trade days;
  - anything new about the stacks, which were fitted on this trade day;
  - that trades are good. A match repeats a known result.
- 7,343 is ended lines over 86 stacks side by side, not 7,343 different trades.
- "Blind" is true of the program and the builders, not of the stacks.

**For after the test, not a must: what makes the widening harder.**
- **Ways that can close at the origin.** `bq` and `x3q` can. The door settles closes before it adds lines, and the `at_the_origin__` columns are fixed empty. Both must change for them.
- **`FIVE` is written separately** in the package and in the compare. One list should feed both.
- **Only line60's flips** get lines and ways (`door.py:155, 193`). The compare filters on the same words (:28, :133).
- **Count forms** are fixed per line, and line20 rows carry no line60 count. A stack that reads one would stop with a missing key.
- **Members** are split into fixed groups (starts only, calls only, both), and the feed's column lists are literal.
- **Members laid by thirds or tenths** use the whole trade day (stored `root/fitting_walk.py:584-587`). They cannot be handed at a tick as they are. They need a form known at the tick.
- **Call keys of line20** overlap start numbers. Only `table` tells them apart.
- **Single pieces:** the facts already stand as separate rows, so they can be used singly. The fixed lists above are what stands in the way.

## (D) WHAT I COULD NOT DETERMINE

- Whether the first paper run used the stacks file the third step will use: its folder is closed to me.
- The text of the go files for the test: I was not given them.
- Whether the settlement window was put to Greg and answered: I found no answer in what I read.
- How long steps 2 and 3 take and their memory on 2023-10-02. The build days took 130 to 135 s and about 1,600 MB for facts-only. Trader mode was never measured.
- Whether `root/calcs/leg_peaks` does anything when loaded.
- Whether a stored start-up row of 2023-10-02 breaks the book's own check: that day is closed to me; the first step answers it.

## (E) WHAT I READ

**The 20 new files, each whole, 3,256 lines, matching `wc -l`:**
- `root_real_time/`: starts 111, book 113, members 63, errors 6, `__init__` 9, door 215, lines 118, names 13, calls 104, ways 217, prints 61 (1,030)
- `tests/root_real_time/`: test_slice_5 190, stored_rows 47, test_slices_1_2 327, test_slices_3_4 333, test_text 108 (1,005)
- `tests/agent_program/`: test_real_time_cut_tape 131, test_real_time_feed 223 (354)
- `tools/decider/`: real_time_feed 450, real_time_compare 417 (867)

The diff file (3,376 lines): its file headers only. I read the byte copies instead.

**Pages, whole:** head, brief, `run-1103.json`, plan 1-209, list 1-208.

**Stored programs:**
- Whole: `tape.py` 1-263, `stack_trader.py` 1-524, `stack_layers.py` 1-292, `stack_compare.py` 1-156
- `crypto_ng/tick.py` 60-240
- `look_ahead.py` 60-345 (60-119 cut at 260 characters a line)
- `feed_rows.py` 60-560, 646-676 in part, 780-985
- `swing_trades.py` 270-562
- `swing_fitting.py` 375-572, 640-1010
- `swing_turns.py` 140-330
- `swing_candidates.py` 215-330
- `swing_lows.py` 130-375
- `crypto_ng_tick.py` 355-470
- `fitting_counts.py` 255-270
- `fitting_walk.py` 121-190, 297-322, 572-602
- `calendar.py` from line 20
- `test_tape.py` 60-151
- platform `answers.py` 300-385
- By search only: import lines of 13 root programs, and some constants

**Records:**
- REVIEW_RUN_1095 whole
- AUDIT_RUN_1098 whole
- AUDIT_RUN_1100 whole (1-130 with lines cut at 900 characters)
- AUDIT_RUN_1096 first 60 lines
- BUILDER_RUN_1097 lines 1-100, 1099 lines 1-160, 1101 lines 1-175
- Decisions file: its last 12 lines, cut at 6,000 characters each
- Builder 1101's outputs in part: headers, compare texts, one cut log, every exit line
- AUDIT_RUN_1102: not opened; I had only the coordinator's message

**Not opened:** anything of trade days 2023-10-02, 2023-10-18 or 2023-10-16; `/home/user/planes.git`; the first paper run's folder. One of my searches over the pages in git listed names of files that hold the stretch's end time. One is a counts file of 2023-10-02 under `item48-20261129/`; I did not open it.

**Tool count, from my calls:** Read 7, Bash 54 (5 of these were returned unrun when the coordinator's message came, and I made them again), SubagentHandback 1. That is 62 in all.
