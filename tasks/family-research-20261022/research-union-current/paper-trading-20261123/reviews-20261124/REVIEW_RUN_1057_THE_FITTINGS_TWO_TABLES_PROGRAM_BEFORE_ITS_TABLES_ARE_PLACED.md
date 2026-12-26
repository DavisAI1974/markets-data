# Hand-back of reviewer run 1057: root/swing_fitting.py and tests/root/test_swing_fitting.py, after the build, before the two tables are placed; and the mends 8cdb7ef and 9a114ad

**READ TO:** Markets `ba552b6` (both files unchanged in the working copy from start to end); markets-data `119cbf36`. Nothing was edited, committed or fetched. The two new tables were not opened. I read their receipts' column lists and counts of lines.

**Names:**
- PROG = `/home/user/Markets/root/swing_fitting.py`
- CHECK = `/home/user/Markets/tests/root/test_swing_fitting.py`
- PAGE = `/home/user/markets-data/tasks/family-research-20261022/research-union-current/the-fitting-s46/THE_OPTIONS_OF_THE_FITTING_SAID_EXACTLY_20261226.md`

Figures in threes are 2023-10-02 | 2023-10-03 | 2023-10-17.

**IN SHORT**
- By reading, the values are built as the page says. I found no stored value that reads past its place on the tape.
- Four things must be mended before placing:
  - **F1:** one missing key column on the calls. Without it, an empty "count turning" can be read the wrong way.
  - **F2:** the known-at words of 14 columns of the calls, which are too early.
  - **F3:** columns of the calls that no test recounts.
  - **F4:** two columns of bail 2 left out of the calls without a word.
- F1 to F3 do not ask for any existing value to change.

---

## 1. THE PROGRAM AGAINST THE PAGE

### What agrees (sections 2 and 3), by reading

**(a) A call**
- **Flip (M1):** PROG:781-782. True where the line stood on the other side anywhere in the stretch. The program stops if step 2's column says otherwise.
- **Tick (M2):** PROG:804. The trade's own row, or the first row received at or after the moment.
- **Old stretch (M3):** PROG:777-789. It begins at step 2's `w` (`swing_turns.py:308`). With no print it gives 0, 0, 0; with prints and none before them the steps are empty. The four figures and `low_is` follow the page.
- **NO START (M4):** PROG:844-849 includes the tick itself.
- **`low_line` (M5):** PROG:791-793, copied by `candidate_line`.

**(b) Standings, the count, the contract figure, the first flip**
- The population is earlier flips of the line, both ways, that hold the figure. Ties count half. It is empty where there is none (PROG:390-402).
- The mean is taken over the four standings of one call and is named a mean (661).
- **A call's own flip DOES enter its own count (663-672), and its own steps and contracts enter the contract figure.** The page says so ("with that call counted"). Its own figure does NOT enter its own standing (400 comes after 399). The page says that too.
- After the day's first flip the forms that need a standing read 0, not empty, because that flip has no standing. This follows the page.
- A flip with empty steps enters neither sum (673).

**(c) The ways out from a call's origin (PROG:455-546)**
- They are the join program's own text and helpers, with the same meaning of start print, level and origin.
- Prints between the start print and the origin only move the guard, as there.

**(d) The holds**
- `hold_state` (549-558) matches the page: "half or less" for H2, "more than half" for the ride exit's state.
- The counts run past the life's end up to each close (607-610). The state at the origin and at each close is at 616-619.

**(e) The first going back:** PROG:573-575 and 620-641 follow the page.

**(f) The look-ahead at the origin**
- A line is looked up by place on the tape (433-435).
- A state begun as trades left counts that nanosecond's ticks as after it (446-448).
- A turn stands since the direction last changed (`look_ahead.py:259-269, 344`).

**(g) The last and the next call**
- The highest hump number at one tick for the last call (923), the lowest for the next (944).
- The next call must be seen at its tick; its quotes are read at its event's end (951-959).

**(h) The trade day so far:** prints before the start print, the last print at each extreme (374-385, 412-416); the highs unbroken (408).

**(i) The way back in:** PROG:970-1001, with the fifth words the note of the page names.

### What does not agree

**F1 (MUST). On the calls, the count that decides the count turning is not on the line.** PROG:711-715 and 888; PAGE section 2, "THE COUNT TURNING".
- The page: "Empty where the count in that form was not with the trade at the origin, or never turned ... (the two are told apart by the count at the origin, which is on the line)". True on the starts. Not on the calls.
- A call's line holds the count at the call's OWN PLACE. `count_turnings` reads the count after the last call whose tick is at or before the ORIGIN (`i0`). Several calls of a line often share one tick, so that can be a later call.
- **Measured** from the stored reads, prints and gated rows, never from the two tables, over live calls (the line still on the call's side at its tick, and at least one flip so far):

| | line20 | line60 |
|---|---|---|
| Live calls whose last call at the origin is another one | 139, 144, 109 | 95, 99, 67 |
| Of them, some form's count differs | 67, 62, 43 | 48, 48, 32 |
| Lines where some form is on another side of "above zero" | 3, 4, 2 | 5, 6, 1 |
| Cells of line and form: with it at its own place, NOT at the origin | 7, 6, 4 | 8, 13, 1 |
| Cells the other way round | 0, 0, 0 | 1, 2, 0 |

- **What goes wrong:** on the 39 cells of the fourth row the line shows a count above zero with an empty turning. A reader following the page's rule takes that for "never turned by the trade day's end", so open. In truth the count was not with it at the origin. On the 3 cells the other way, a turning may stand beside a count that is not above zero.
- `count_with_less_against_<form>` of the counts program (the page's note, (3)) is made from the same column and would carry the same fault. I did not open that program.
- CHECK:624-638 works from the origin as the program does, so it cannot see this.
- **Mend:**
  - Add one key column on the calls, for instance `origin_last_call_line`: the `call_line` of the last call of the same line whose tick is at or before the origin, known at the origin. The count at the origin is then that line's count.
  - Say in the turning's column text and on the page that on the calls the two empties are told apart through it.
  - One assertion in the check. The counts program must read the count through it.

**F4 (MUST). Two columns of bail 2 are missing from the calls, and nothing says so.** PROG:282 drops `b2_by_the_clock_received_ns` and `b2_by_the_clock_seconds_before_the_tick`.
- PAGE section 2 says the calls hold "the ten ways out ... with the join table's own columns for each". Section 6 says "every way-out column" gives back the join table.
- Neither the receipt, the docstring nor the page's note (1) names them. CHECK:272 is called "every column" and checks the list without these two.
- **Mend:** either build them, or name them as left out in the receipt and on the page, with why, and change the test's name and words.

**Notes**
- **`seen_at_its_tick` where no tick follows.** The page says false; the code leaves it empty (PROG:809-810). No such call exists on the three trade days (0 | 0 | 0 on both lines). CHECK:240-242 does not look. One line mends it.
- **A call "seen at its tick" may not be the hump that stands there.** Where a line leaves and comes back inside one tick, the earlier call is "seen" as well, because the column stands on its side. This follows the page's words. 234 | 243 | 176 live calls have a later call of their line at or before their origin. So one tick can hold two or more live call lines of one side, line and origin. The counts should show distinct ticks for calls too.
- **`<kind>_start_trade_line` can name a line that is no start** (PROG:757-759 takes every line). The page says "the line of the join table", so it is true, but a reader would not guess it.

---

## 2. KNOWING AHEAD

**F2 (MUST). Words that are too early, all on the calls.**

*(i) Four columns say "at the start print's own tick":*
- `later_extreme_so_far`, `start_earlier_highs_unbroken`, `start_earlier_highs_unbroken_distinct_prices`, `start_steps_from_the_trade_days_first_print`.
- They come from `_so_far_columns()` (PROG:165-174), shared with the starts.
- On a call made by trades leaving, the start print is a print from BEFORE the call. At that print's tick there is no call, and nobody can know that this print will be a start print.
- Their sisters `start_price`, `start_earlier_lows_unbroken` and `start_place_...` rightly say "at the call's tick" (252, 266-269).
- PAGE section 2 has them "at the call's start print". Section 4 allows the calls only "own place, its tick or its origin" for a decider.
- **Failing case:** someone building a known-at entry from the receipt places the reading before the call exists.
- **Mend:** on the calls the word is `AT_THE_CALLS_TICK`.

*(ii) Ten columns: `<kind>_start_seconds_from_the_call` and `_ticks_from_the_call` (PROG:274-275):*
- They say "at its own tick where it came". Where the start came first (the value is below zero), its own tick is before the call, and the figure needs the call's tick.
- `governed_by` (CHECK:945-948) returns the start's origin, so the check carries the same mistake. It passes only because it compares calls whose origin is already past.
- **Mend:** "at the later of the call's tick and that start's origin", with `governed_by` changed to match.

**No other column is too early, by reading.** In particular:
- Standings and counts hold earlier flips and the call itself, nothing after.
- `seen_at_its_tick` is the decider's column at the tick.
- The last call's columns on a start are known by the origin, also where the call's tick lies in the origin's own event (tick at or before origin).
- `starts_standing_at_the_call` counts origins and bails at or before the call's tick. Both are known there.
- `origin_hold_state` uses prints up to the origin.
- Columns copied from placed tables and said known at the call read nothing later. `came_from`, `value_at_the_beginning`, `other_side_most_one_sided_value`, `seconds_not_on_this_side`, `low_price` and `low_position_on_tape` read only reads and prints up to the call (`swing_turns.py:287-312`). `low_line` is likewise (`swing_lows.py:529-541`).
- The highs unbroken use a table of where each broke, but compare it only up to the print (`swing_trades.py:332-336`).

**Later than need be (notes)**
- **`back_of_is` says "only afterwards".** Three of its words and "that start is no start" are known at the back start's origin. Only the split between "it had not closed" and "it never closed" needs the day's end. S7 lays this member. A decider's form would join those two into one word.
- **`<kind>_start_trade_line` says "only afterwards".** Where the start came first, it is known at the call's tick.
- An empty `tick_position_on_tape` would be known only at the day's end. It never happens on these days.

---

## 3. THE CHECK FILE

### Test by test: is the second method another one?

| Test | Second method? |
|---|---|
| Test day refused | Direct |
| Every call | Yes. A plain walk over reads and prints; the standings by counting; the tick, origin and NO START by walking the gate's rows. The line values are `C["s"]` (stored input read once: no weakness) |
| Ways out give back the join table | The program's function on the program's context, against a placed and separately checked table. Strong for the starts. It always hands `tick = row[p]`, so the calls' own case (start print before the tick) is not tried here |
| The plain tick walk | Yes. It takes the call's tick and level from the written table, which the first test holds |
| Last and next call | Yes, a plain search of the written calls, on every start |
| The count turning | Yes, a plain walk, one line in ten. Blind to F1 |
| The look-ahead at the origin | Partly. See below |
| The day so far | Yes, one line in ten. The calls' clock is held on every call |
| Starts a low gave, next call after bail 2 | Yes. `starts_standing` one line in ten, the rest full |
| The way back in | Yes, one line in ten |
| Columns and receipt | Counts from the written table. The words are held by name patterns, which F2 passes |
| Cut tape | The program against itself |

**The look-ahead test leans on the program most.**
- It takes the states from `made["C"]["look"]`. The page allows that, since the look-ahead has its own check.
- But CHECK:693-695 finds the read by the SAME search and step back as PROG:433-435.
- The two line sides are held to the join table on every line, which is a real check of that search. The three turns and the 300-second flow have no second method for WHICH read stands at the origin.
- A cheap addition (note): `origin_size_at_the_best_quote` must be the sign of bid size less ask size on the gate's own origin row where both quotes stand, on every line.

### F3 (MUST). Columns of the calls that no test recounts
The page's section 6 says the calls' ways out are checked "by the join table's own plain walk". The join table's walk checks these things (`tests/root/test_swing_trades.py:320-429`). The fitting's walk does not. Never named or compared by a second method on the calls:
- **At the origin:** `origin_best_bid`, `origin_best_ask`, `origin_own_quote_size`, `origin_other_quote_size`, `origin_own_quote_steps_from_the_bail_level`, `origin_other_quote_steps_from_the_bail_level`.
- **So far:** `start_place_in_the_trade_days_range_so_far`.
- **Copied from step 2:** `value_at_the_beginning`, `other_side_most_one_sided_value`, `seconds_not_on_this_side`.
- **For each way out:** the word itself (closed, no life, closed at the origin, open), `_result`, `_received_ns`, the closing print and its steps, `_event_end_position_on_tape`, `_other_quote_steps_from_the_origin`, `_line20`, `_line60`, the four measures of how long. Also the own-side quote's change for j1 and j2 (CHECK:499-505 reads eight ways, not ten).
- **The four bails' readings of the day so far** (16 columns).
- **The extras:** `x2_ride_high_steps_from_the_start`, `x2_then`, the two guards' moves and steps, `j1_spoke`, `j2_spoke`. `plain_walk` counts the guard's moves and then does not hand them back (CHECK:314, 323, 381, 415).

*A wrong build that would pass:* own-side and other-side sizes swapped at PROG:822, or a wrong place in the range at PROG:838. These columns are options for the counts and for S3. I read these lines and found them right; the point is that nothing holds them.

*Mend:* add the assertions, taken from the join table's own walk, on the calls already walked. The origin's columns and the copied ones on every call.

### Assertions weaker than the page (notes)
- **Every form of the count is recounted on one call in 37** (CHECK:228), and the contract figure with it. The page says "every form ... by a plain pass". `every_flip` and the standings are full.
- Sampled one in ten though the page names no sample: the count turning, the look-ahead, the day so far, the way back in, the starts standing. The page allows one in ten for the walks and the way back in.
- CHECK:636: the empty case of the turning does not look at `_other_quote_steps...`.
- CHECK:511: on a line that is no start, only `line60_` turnings are held empty, not `line20_`.

### The cut tape
- **It truly cuts:** the lines' reads, the rows, the prints, the lows (made again), the join table (made again), the look-ahead (walked to the cut), and step 3's entries after the cut.
- **Handed whole:** the humps table and the lows table's second file. A value from after the cut COULD reach a column by copying, and the test would then compare the copy with itself. This holds for `value_at_the_beginning`, `other_side_most_one_sided_value`, `seconds_not_on_this_side`, `low_price`, `low_position_on_tape`, `came_from`, `low_line` and `why_no_low_line`. By reading steps 2 and 6, none holds anything later. The low and `came_from` are recounted elsewhere; the first three are in F3.
- **The branch at CHECK:1000-1004 can never run.** The cut is an event's end with the next event strictly later. So every call that began by the cut has its tick and origin by the cut. "At the call's own place" is therefore never tried apart from "at the origin", and a column that reads a little further inside the call's event passes. The first test's plain recounts are what holds those words. A cut where a line's leaving read lies between two events, with that read kept, would make the branch run.
- There is one cut a trade day, so a short leak shows only on the few lines near it.
- Columns that came after the cut are counted, not held empty, but for the calls' ten words (1018-1019).

---

## 4. THE TWO MENDS

**`8cdb7ef` (root.swing_trades, run 1052)**
- The MUST (H2 has no record on the trades) is carried in the receipt, as asked.
- The notes on first seen, the fourth group and `_result` are carried. The words on "unchanged" at the origin are true to the code.
- Only strings change in the program, so no cell and no count changes.
- The added checks:
  - Bail 3 and the clock's bail 2 against step 5 for every kind: another program's table.
  - The handover again from the written closes: a true recount. It closes the change run 1052 saw go by.
  - The earliest labels pinned by name: holds them against a slip, but does not prove them.
- **Note, now going stale.** The placed join receipt says a hold at a repeated price "is counted NOWHERE". Once these tables are placed that is no longer so: `<h2>` counts every such print. The new receipt should say that it answers that sentence.

**`9a114ad` (root.look_ahead, run 1051)**
- M1 to M5 are mended in words, true to what 1051 showed.
- M6 is mended by making the slid count after a move too. The turn, the 20 slides and the stop at the halt are the same as for "before".
- No line that makes the two tables changes. In the counts, one yes/no field is replaced by a word for its side, and the after-side is added. No program under Markets `root`, `tests` or `tools`, or in the platform, still reads the old field.
- The added checks:
  - Every distance and slide from the written tables alone: a true second method. It closes 1051's m05 and m06.
  - The best levels by an own walk from a stored picture: another way of finding. It shares the rows' own "size after", as it says. It closes m13.
- **Note:** the text of each `<reading>_stood` column still says a line is read "before the event began", with no exception for a print's move. 1051 asked for the head, the label and the receipt; those have it.

**Did a mend change a figure already entered or placed?** I found none.
- The placed look-ahead tables name Markets `9a114ad`, the placed join tables `8cdb7ef`.
- D-08's counts of moves, and its counts for the size at the best quote before a bid move, are the figures run 1051 gave before the mend.
- N-25 and N-26 hold open work.
- I compared no other figure of D-08 or BS-07.

---

## 5. THE RULES
Nothing found to mend.
- No cost, fee, fill, slippage or mid price.
- No fixed count as a start, hold or exit. The tenths of a standing are forms, not a cut-off.
- No rank and no verdict word.
- One mean, named as one, inside one call.
- Nothing of a crypto market: only the stored natural gas lines are read.
- 2023-10-18 is refused before a path is built (PROG:1065-1066, 1083-1084; CHECK:45).
- The rows come through the gate in both readers. The stored trades must equal the gated trade rows (`swing_lows.py:317-320`).

---

## 6. WHAT COULD MISLEAD
1. **The page's note says too much about what was seen.** It says no result was "counted, printed or read ... only how many lines and columns each holds". The receipt and the run's printout also hold how many starts fall in each word of `back_in_is` and `back_of_is`, and how many have a first going back (PROG:1040-1045). "Bail 2 never closed" is something that came. The check prints the same words. These are group sizes, not a way out's result, but the sentence should name them, since S7's claim is registered as written before.
2. **Two kinds of empty on every column known at its own tick.** It never came, or it was not read (not with the trade, no start). On the starts the line tells them apart. On the calls see F1.
3. **`last_call_seen_at_its_tick` false.** 315 + 283, 317 + 302 and 246 + 286 calls of line20, and 152 + 165, 148 + 147 and 129 + 157 of line60, were not seen at their tick. They still enter the count of flips and can be a start's last call, as the page says. A decider asked only at ticks would never have seen them, and would hold another count unless he is handed the count itself.
4. **The count turning may fall at a call nobody saw at its tick.** The next call must be seen (M14); the turning need not be. The page builds it so. It should be said beside S10's counts.
5. **"No start standing" is an empty group:** 0, 1, 0, 1 | 1, 0, 1, 0 | 0, 1, 1, 1 lines in the four cells. The page says so for 2023-10-02; the other two trade days are alike.
6. **The receipt names the page only as "second writing"** (PROG:66-67), with no commit. The page has since gained its dated note. The join program names a commit and a sha256.
7. **In a sell's line "the low" is the trade day's high.** The column says so. A deciding agent handed the bare word would not see it.

---

## WHAT MUST BE MENDED BEFORE THE TABLES ARE PLACED

- **F1.** The calls lack the key to the count at their origin, so an empty count turning can be read as "never turned". Add `origin_last_call_line`, the words and one assertion. The counts program reads the count through it.
- **F2.** Words too early on the calls. The four `_so_far` columns: "at the call's tick". The ten `_from_the_call` columns: "at the later of the call's tick and that start's origin". Pin both by name in the check.
- **F3.** Add to the check the columns of the calls listed in point 3, on the walked calls, and the origin's and copied columns on every call.
- **F4.** Build the two `b2_by_the_clock` columns on the calls, or name them as left out in the receipt and on the page, and correct the words "every column".

F2 and F4 (if named, not built) change only the receipt and the check. F1 changes the calls table by one column. No mend asks for another value in a column that exists. Everything else above is a note.

---

## WHAT I COULD NOT SHOW
- That the columns in F3 are right in the written tables. I read the code only.
- That a changed copy passes the checks. I made none; "would pass" is from reading.
- F1's figures come from my own script, which used the program's pure functions `counted` and `tape_sides` and the stored inputs. It did not read the written table. Its "live" does not leave out the few calls that are no start.

## SEEN ONLY IN PART
- **Whole:** PROG, CHECK, the page, run 1056's, 1051's and 1052's hand-backs, both diffs, the brief, the head, my limits.
- `swing_trades.py` 60-680; `swing_turns.py` 125-345; `swing_lows.py` 240-336 and 509-566; `look_ahead.py` 122-150, 184-212, 253-348 and the diff; `swing_bails.py` 227-268; `tape.py` 201-250; `leg_renders.py` 112-135; `research_threads.py` 157-170; `swing_candidates.py` 285-306.
- `tests/root/test_swing_trades.py`: the diff, and search hits cut at 230 characters.
- The one research file: lines 270-300 and 2024-2075 whole, others as search hits cut at 200 to 260 characters. Those lines hold entered results of D-08 and BS-07.
- The three check outputs: their last 600 characters (each 12 passed, `EXIT=0`). `run-fitting-20231002.txt`: its first 40 lines.
- The receipts by script: column names and known-at words for 2023-10-02, held equal on the other two, and the calls' counts of lines. The starts' counts were not printed.

## MY OWN SLIPS
- For one word search I wrote a copy of the check file into my scratch folder and deleted it in the same command.
- Each of my two scripts was written and started in one command.
- I deleted both scripts and their outputs at the end, so F1's count must be written again if it is wanted. How it was made is above.
- I replied twice with one plain line while a background script ran.

**Scripts:** two, each under the heavy lock and `peak`, in the background, read after its notice: 11.2 s, 340 MB; 12.5 s, 408 MB. `/home/user/out/r1057/` is deleted; nothing is left.

**Tool calls:** 33 with this one, against 110. No retry, no sub-agent, no graph write. No outside service was called, and nothing of trade day 2023-10-18 was opened.
