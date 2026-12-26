# The architect's options: the bigger swings (step 6) and the whole trade day run

2026-12-26. Answers `PAGE_FOR_THE_ARCHITECT_20261226.md`. Everything here is an OPTION with its reason. Nothing is ranked, and nothing asks for a piece to be dropped. Provisional and gross.

**What was read.** Markets `e35bca1`; markets-data `bdd3eac`; the daily files of 2023-10-02, 2023-10-03 and 2023-10-17; the kept half-hour run `13dd4a06`. I read the files as they stand and measured in my own copy. No paper run was made and nothing was pushed. My clone brought down the names of all branches, `root-rows-20231018` among them. No file of that trade day was fetched or opened.

**How the counts read.** Each trade day and way is its own, always in this order: 10-02 up, 10-02 down, 10-03 up, 10-03 down, 10-17 up, 10-17 down. "Lows" are the 30,290 "a new price" candidates; a high is the same trade turned over.

**One caution that covers all of it.** I have now looked at all three trade days for every reading below. A claim registered from this page should say so. It was not registered before it was seen.

---

## What the data is telling us that the page does not say

1. **At the end of the entry's own exchange event, the level is already gone under about 3 lows in 10.** Another 921 lows broke inside that same event, so no decider could have acted between the start and the bail. This split sorts how far price then goes, the same way in all six cells (table in 1a).
2. **As one group, the lows go about as far as a price with no lean would.** From a low with a bail one step under it, a price with no lean gets k steps up before the bail on 1 in (k + 1). At 5 steps the lows did it on 820, 888, 987, 922, 895, 867, against 833, 808, 872, 890, 830, 816. This says nothing about any single low. It gives a line to lay each piece's record beside. See `FIG2_EVERY_LOW.png`.
3. **"Price came away" is partly the print jumping across the quote.** Of the lows that came away one step or more by the print, 18 to 27 in 100 never had the quote on the trade's own side rise above the low.
4. **The whole-day cost does not follow rows.** It follows open trades, and each hold call also got dearer as the half hour went on. See `FIG1_RUN_COST.png`.
5. **The sayings are written three times.** The journal is 28.1 GB, not 12.

---

# Question 1: the start piece and the exit piece

## (a) What to lay on the candidates and the breaks next

**A1. Was the level still standing when the entry's own event ended?** Known at the event's last row. No count of ticks or seconds is in it.

| Lows that went this far before the low broke, by the print | 10-02 up | 10-02 down | 10-03 up | 10-03 down | 10-17 up | 10-17 down |
|---|---|---|---|---|---|---|
| Still standing: lows | 3,429 | 3,488 | 3,849 | 3,666 | 3,147 | 2,925 |
| went 1 step or more, in 100 | 70.4 | 72.4 | 73.5 | 73.1 | 66.8 | 67.5 |
| went 5 or more, in 100 | 19.5 | 21.2 | 21.1 | 20.8 | 21.5 | 21.9 |
| went 10 or more, in 100 | 10.1 | 11.2 | 11.4 | 9.5 | 11.5 | 12.6 |
| Level gone: lows | 1,384 | 1,251 | 1,277 | 1,501 | 1,668 | 1,784 |
| went 1 step or more, in 100 | 46.5 | 42.6 | 48.9 | 51.6 | 43.6 | 47.9 |
| went 5 or more, in 100 | 10.9 | 11.8 | 13.5 | 10.7 | 13.1 | 12.7 |
| went 10 or more, in 100 | 5.0 | 6.0 | 8.4 | 4.3 | 6.5 | 7.3 |
| Broke inside its own event: lows | 187 | 106 | 103 | 176 | 162 | 187 |

*Reason:* it splits the lows on something a decider can know, and it leans one way in all six cells.
*What it leaves open:* the distances are from the entry's print, which has passed by the time the event ends. From the first settled quote afterwards, the lows that stood then went 5 steps on before that quote fell under the low on 9 to 12 in 100. So the split needs its own reading at the quote before a start leans on it.

**A2. What took the level, and what came back.** At the end of the event: size taken by trades, size pulled, size added again at the same price, and orders left in line. Each is its own column, as an amount and as a share of what stood there before.
*Reason:* it explains A1 from the inside. The stored `filled`, `pulled` and `refilled` columns already hold the parts.

**A3. The break's own tick, stacked rather than one column at a time.** I laid 45 columns at each distinct first break: size and orders at both best quotes, the breaking print's size, everything added, pulled, filled and refilled since the entry, the runs of both quotes, the tape's speed and the two lines. Then I set each against how far price went on.
- As single columns, none leaned the same way in all six cells by more than it did when the outcomes were slid along the day.
- What did lean was the CLOCK: later in the trade day, price went on less far (rank lean -0.06 to -0.14, all six).

*Reason for stacking:* single columns are now read, and they agree with what step 5 found for the two lines. What has not been read is several small things standing at the same break.
*Form:* take the breaks that went furthest, write what stood at each, set aside the ones explained, then stack on the rest.

**A4. What happens after the break, tick by tick, while price is still under the low.** Does size come back at the broken price, or behind it? Does the selling carry on into it?
*Reason:* everything laid so far stops at the break or needs the stay to be over. This is known as it happens, and nobody has laid it.

**A5. One picture a low, its whole life on one clock.** Before it, the low, the ride, the break, the stay below, and what follows, with the book and both lines stacked under price. Begin with the furthest-going breaks, each beside a near twin that did not go on.
*Reason:* the counts say no single column sorts these. The shape may show what a column does not.

**A6. Read "went on" as a whole distance, not as 5 steps or more.** The 5 is a reading cut only, but "nothing tells them apart" was said across it.
*Reason:* a lean that only shows at 2 or at 20 steps is hidden by one cut.

**A7. The columns step 3 already carries: use them, with two guards.**
- Nine of them are marked known only afterwards: `steps_still_to_go`, `seconds_to_the_furthest`, `seconds_to_the_break`, `furthest_position_on_tape`, `low_broken`, `low_is_swing`, `low_swing_steps`, `low_swing_touch`, `steps_dipped_first`. The receipt's `known` words mark them correctly. The guard should read those words, never the column's name.
- The running totals of the trade day (book totals, sequence number, weather) are the clock under other names. Lay the clock beside any reading that uses them.

With both guards on, two things lean the same way in all six cells for how far price goes before the low breaks: a wider gap between bid and ask (+0.14 to +0.21) and a smaller print making the low (-0.13 to -0.18). Among only those that came away a step or more, nothing leaned past what slid outcomes did. Point 3 above is one reason the gap leans.

## (b) Should a start wait for something after the low?

Four ways to wait, each said by the data with no fixed count:

| Start | Said as | What it leaves |
|---|---|---|
| **B1. At the low** (today's) | the first print at a new price | one step of room, always |
| **B2. The first print above the low** | the low has held one trade | mostly two steps of room |
| **B3. A higher low** | price rose, dipped, stayed above the low, then printed above its first rise | only 20 to 23 lows in 100 ever give it before they break |
| **B4. Back over after a break** | the low broke, and price printed back at or above it | the bail goes under the deepest print of the dip, so the dip itself sets the room |

B3 has two bails, both options: under the first low, or under the higher low.

**The price you read it at changes the story.** Cells, out of six, where more starts went 5 steps before the bail than a price with no lean would, given each start's own room:

| Start | Print to print | The quote on the trade's side, once the start's own event has settled |
|---|---|---|
| B1 at the low | 5 | 0 |
| B2 first print above | 0 | 3 |
| B3 bail under the first low | 1 | 4 |
| B3 bail under the higher low | 0 | 6 |
| B4 back over after a break | 0 | 4 |

*Reason:* a low prints at the bid and a rise prints at the ask, so print to print flatters the low and marks down every start that waits. The six in B3 are by small amounts (315 against 294, 329/310, 393/342, 321/305, 345/312, 359/291).

**B5. Settle the price reading before registering any start.** The gameplan already says results are read at the quote. Name which quote: the settled one after the event. A trade's stored row shows the book before that trade took from it, so its own quote is one trade old. My first quote reading used that row and leaned the wrong way because of it.

**B6. Write down the lows that never gave the start.** A start that waits is only seen on lows that lasted. Keep one line for every low, with "never gave it" as a reading, so waiting is not judged on its survivors.

**B7. A line coming over while the low still stands** (step 3's second kind) stays beside these. It gives more room than B1 on 1,307 to 1,500 candidates a cell, and none on the rest, because the line came over at the low itself.

## (c) One way out

"Almost every low breaks later" stops being a problem once the low stops being the guard. Five ways to say when it does:

**C1. The guard moves up with the ride.** It begins at the low. Each time price dips and then prints a new high, that dip's low becomes the guard. Trading below the guard closes.
*Reason:* the bail and the exit when right become one sentence, and every move of the guard is a fact on the tape.

**C2. The guard changes with the lines.** Until the dipole has come over, bail 2 with bail 3 behind it. Once it has, the exit state (X-04, the line back against the trade with the dipole with it) takes over.
*Reason:* it joins two pieces the record already holds and keeps the owner's rule for the first part of the trade.

**C3. The start turned over.** Close when the same piece that would start the opposite trade speaks.
*Reason:* start and exit are one claim, so there is one thing to register and one thing to explain.

**C4. Close when the reason for the start is gone.** If it started because the level stood and was refilled, close when that size is pulled or taken and not put back.
*Reason:* every trade carries its own reason, so its close explains itself.

**C5. Out, then allowed back in.** Bail 1 closes at the break, and B4 may start again.
*Reason:* step 5 shows waiting under the low mostly closed at bail 1's price or lower, and that price still went on for about 3 in 10. This takes both facts as they are. The two trades carry one low's name.

For all five: write which part closed the trade, and what every other part said then and later. A trade still open when the trade day ends is written "open at the end", never as a close.

## (d) Counting one moment once

**D1. Name the family on every line:** low, first break, exchange event, start, trade. The record then folds at any level with nothing lost.
**D2. Always show the counts side by side.** For 10-02 up, 1,394 lines went on 5 or more, and they stand on 594 distinct breaks. On 10-17 up, one break carries 66 lines.
**D3. One line a low, holding all its candidates,** with the nearest and the furthest entry on it. Each candidate keeps its own line underneath.
**D4. Let the piece take one trade a low until that trade is out.** The later candidates are written "also spoke, already in".
*Reason:* this is what a decider would live through, so the paper record and the research record count the same thing.
**D5. Join trades whose open lives overlap into one stretch,** and show how many stretches a record stands on. The overlap sets the size; nobody picks it.
**D6. Show what each low adds,** sorted, one mark a low. A record that rests on two lows shows it at once.

## What else may be missed in question 1

- **M1. What "unseen" covers for 2023-10-18.** The bigger swings and the paper runs have not touched it. But it was the first trade day the full analysis suite ran on, and the early definitions this work stands on came from all four days. Options: say that scope beside the test's result; or add a trade day nobody has opened; or both. This one is Greg's.
- **M2. A register of looks.** Hundreds of columns, two distances, six cells: some will lean by chance. Write how many were read beside each claim, and what the same reading gives when the outcomes are slid along the day.
- **M3. The no-lean count as a column.** Room over (room + k), for each start's own room. It is a line to read beside, not a gate.
- **M4. Time left in the trade day.** A late low has less time to go far or to break. Carry it on every line.

---

# Question 2: running a whole trade day

## Where the half hour's time and space went

| Measured on the kept run | |
|---|---|
| Hold calls (one a tick, a trade) | 460,981 |
| Sayings in them (58 pieces) | 26,736,898 |
| Time in the step that makes the hold calls | 1,775 of 1,801 seconds |
| A hold call, early on (ticks 100 to 300) and at the end | about 2.1 ms, then about 4.4 ms |
| Open trades at the last tick | 349 of 845 |
| `holds` unpacked | 12.4 GB |
| `events` unpacked, which carries every hold call again | 15.6 GB |
| Sayings where any part changed since the tick before | 1,240,448 (4.6 in 100) |
| Sayings where the word itself changed (close, stay, no reading) | 127,111, of which 49,010 are each trade's first |

**So 200 hours is low.** It holds open trades and the time a call takes at the half hour's level. If both only stayed where they were in the last eighth (340 open a tick, 4.5 ms), a trade day is about 290 million calls, 360 hours and 18 TB. That is my estimate, not a measurement.

**Why a call gets dearer (read in the code, not profiled).** Every call searches the run's signal, order and fill rows backward for the trade's own opening signal. A manager's trade has none, so its search goes through the whole list at every tick, and the list only grows. For a trade that has one, the call also hands over every line written before that signal, and `compare_with_whole` and the first two grounds walk through them again.

**A second thing in the timings:** about once every 1,700 hold calls, one tick takes some 0.4 seconds more, 107 seconds in all. I do not know the cause. A periodic flush or memory clean-up would look like this.

## The options, and which can be shown to lose nothing

| Option | What it helps | Shown to lose nothing? |
|---|---|---|
| **R1.** Journal a saying only when it changes (your a) | disk | **Yes, on this run.** See below |
| **R2.** Write each hold call once | disk | **Yes for the sayings.** The options in `events` equal those in `holds` on 460,981 of 460,981 |
| **R3.** Read a piece once for all the trades that share what it reads (your d, with a wider key) | time | Provable: old and new side by side on the half hour, all 26.7 million sayings |
| **R4.** Look up the opening signal and the earlier lines once a trade, not once a tick | time, and its growth | Provable the same way |
| **R5.** Read a piece again only when a column it names has changed | time | Provable, and it tests each piece's `reads` list too |
| **R6.** Two passes: the trades first, the other pieces' sayings after | time, 4 cores | Provable where the picking listens to one piece |
| **R7.** Stretches that hand everything forward (your c) | memory, restart | Provable: one run whole against the same run cut |
| **R8.** Columns in place of text (your b) | disk, reading | Yes if the reason and reading are kept too, not only the word |
| **R9.** Fewer managers (your e) | time | No, it drops options. Nothing measured here needs it |

**R1, shown.** I wrote every field of every hold line as changes only, read it back from disk and rebuilt it. 12,435,723,360 bytes became 4,685,671. All 460,981 lines came back and 0 differ. One line in 200 was also compared byte for byte, with 0 misses. The same file under gzip is 262,827,058 bytes. Two pieces make 72 in 100 of the changes only because they carry a clock: `ticks_held_since_the_start` and `stop_end_of_the_stretch`. Both can be worked out from the tick's place.
*What it does not fix:* on my machine, turning a call into text and packing it took about 0.4 ms for both journals together. Most of a call is reading, not writing. R1 and R2 save the disk; R3 to R6 save the hours.

**R2.** `events` also holds the readings a second time inside each call's `question`. One copy and a pointer would carry all three. This is a change on the platform's side, and its readers must join the two.

**R3, the key matters.** Sharing by the entry's moment takes 845 only to 777. Sharing by what the piece reads takes 26.7 million readings to 2.9 million. The 58 fall into families:
- 12 give one or two different sayings a tick for all open trades (among them the quote step pieces, the two lines together and the four openings).
- 22 never changed after a trade's first tick.
- The rules' own closes hang on the rule and the parent start.
- The two give-backs hang on the entry's fill and the best result so far.

Each piece should name its key, as it names its columns today.

**R4.** The lines a trade is handed stop at its own opening signal, so they are the same at every tick of its life. Find that signal once, when the trade opens, and keep "there is none" for a manager's trade. Ask grounds 1 and 2 once and carry the answer: on this run neither changed after the first tick on any of the 845 trades. The parts of `decide()` that read the tick itself are still asked at every tick.

**R6.** The run closed trades on the exit state alone, so the other pieces' sayings changed no trade. Pass one runs the venue and the picking piece. Pass two reads every other piece from the stored columns over the known trades, one process a core. If a later picking listens to more pieces, those move into pass one.

**R7, what must be handed over:** the book; working orders and timers; open trades with fill, best result and origin; the hump and hold state; each trade's place in the signal log; the sequence number; the earlier lines, or what R4 keeps of them. Cut the check's run at hard places: inside an exchange event, with an order working, at a tick where trades close.

## What I would measure first

1. **One hold call taken apart,** early and late in the half hour: time by piece, and time against the number of earlier lines. It says whether R4 or R3 is where the hours are.
2. **How many trades stand open through a whole trade day,** with the starts and the picking piece only and no other piece read. It gives the true number of hold calls, and today nobody knows it.
3. **Changes a tick in a busy half hour.** The 4.6 in 100 is from a quiet evening.
4. **What holds the 3,361 MB.** I did not find out. R7 helps only if it is something that can be written down and let go.

## Small things to tie off

- 845 trades is 194 starts' own trades and 651 of their managers' (three for each of 217 starts). 23 starts have no trade of their own.
- "Roughly 3 candidates in 10 went on" is of the new-price lows. For 10-02 up it is 1,394 of 4,983.

---

**With this page:** `FIG1_RUN_COST.png`, `FIG2_EVERY_LOW.png`, and `architect_measurements.zip`, which holds one line for each of the 30,290 lows, the tables behind every count here, and the programs that made them.
