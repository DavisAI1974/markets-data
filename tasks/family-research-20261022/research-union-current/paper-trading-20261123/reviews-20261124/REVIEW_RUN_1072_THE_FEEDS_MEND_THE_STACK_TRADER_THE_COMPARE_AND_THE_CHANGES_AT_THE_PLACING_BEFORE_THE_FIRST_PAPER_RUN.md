# Reviewer run 1072 (2026-12-27 UTC, forty-ninth session): its hand-back, word for word (the one read Greg's go is conditioned on: the feed's mend, the stack trader, the compare and the changes at the placing, before the first paper run)

REVIEWER RUN 1072, HAND-BACK. ONE READ, BEFORE THE FIRST PAPER RUN, OF THE FEED'S MEND, THE STACK TRADER, THE COMPARE AND THE CHANGES AT THE PLACING

Read at Markets `697d49e` (working copy clean), markets-data `149b5b66`, platform `7cf28a1`. Read only. No sum, no count of above or below and no trade's result was printed. Counts are of trade day 2023-10-02 only.

IN SHORT
- I found no way for the new feed to hand a row earlier than the old one did, or before its own known time and place.
- The trader's rules at a tick are the walk's, branch by branch.
- Over the whole trade day, the stored inputs meet none of the trader's stop conditions.
- The command would be taken as written.
- **NOTHING MUST BE MENDED BEFORE THE FIRST PAPER RUN.** Eleven notes stand below. Two matter most:
  - Nothing in the program holds the go to one run; only the main session's script does.
  - The run's header does not say the 86 stacks are fitted.

## 1. THE FEED, KNOWING AHEAD (`tools/decider/feed_rows.py`)

**Fact layers.**
- The test that decides the handing, `_known` (:371-381), is unchanged and used by both readings.
- `_place` makes the same key as `_fact_rows` (:350-365).
- `_fact_forward` reads the key columns first. It falls back to `_fact_rows` if any key is below the one before. Rows that share a key are not "below", so they stay in file order, which is what the old stable sort gave.
- A batch border cannot move a row: the walk holds one row ahead per layer and hands it only when `_known` says so.

**Per-tick layers.**
- `_Forward.window` gathers every row with `lo <= key <= hi`. It goes on to the next batch while the current one is used up, so rows sharing a key across a batch border come together.
- A row in the held window whose tick has not come is not in `tick.per_tick`: the walk looks up its own position only.
- Every per-tick key is a whole-number type (I read the types of all of them), so the order test cannot be fooled by an empty number.

**Rows in parts.** `_write_parts` keeps names that sort in row order. The gate runs its own tape-order test over them.

**Order of a tick's facts.** Layers by name, then file order within a layer, as before. The trader separates the layers itself, and N2's file orders are what it needs. I measured that all three stack files' placing keys rise.

**Out of order.** `peak-lives` and `research-moves` go to `_fact_rows`, whose statements are unchanged, and are named in `read_whole`.

**`only_layers`, `asked_layers`, `ONLY_WHEN_ASKED` (:283-297).**
- A stack layer is opened only when named in one of the two.
- A name that is not stored raises an error.
- I found no call that hands an unasked stack layer or drops an asked one.

**`carried_in`.** Same statements in both readings.

**Rows before the open.** Places 0 to 468 and the 17:00 to 18:00 stretch are not handed, as before. Measured: 820,670 stored rows, 819,783 gated (places 469 to 820,251, without a gap), 887 not gated.

## 2. THE FEED'S PROOF AGAINST M4

- **(i)** Old against new over the kept span (9,230 ticks): once with 24 parts and 31 windows, once with a run's sizes. Equal.
- **(ii)** Each of the three stored borders, and the last 200 rows. Equal.
- **(iii)** `feed_counts` over the kept span: 50 layers, none differs.
- All of it was run again after the placing on the final text: 12 passed, EXIT=0 03:13:58Z. I read the endings of all 13 outputs; each is EXIT=0.

**What the proof cannot catch.**
- A fault only at a run-size border: 20,000-row parts are never crossed at that size in the proof.
- For the three stack layers this gap is closed two ways: the trader's alignment stop, and `feed_counts` over the whole trade day.
- For every other layer, (iii) over the whole trade day is still owed. This run does not read them.

**What grows with the length of the walk.**
- 16 bytes a tick for position and time (about 13 MB over the trade day).
- The scratch copy of the rows on disk. The stored rows files are about 59 MB; `/tmp` has 29 GB free.
- In the trader: one small entry a call (7,005 calls), and the differences list, which should stay empty.
- Nothing else is held across windows. `stack-lines` (28,954 rows of 338 columns) comes in two batches. The first and larger was already inside the 1,849 MB of stretch C.

**What could stop a walk of the whole trade day.** I read the inputs of every stop:

| Condition | Measured over 819,783 gated rows |
|---|---|
| received time goes back | 0 |
| rows received before `from` / at or after `to` | 0 / 0 |
| best bid or best ask empty / not a whole step | 0 / 0 |
| prints (38,127) with an empty price / not a whole step | 0 / 0 |
| rows whose `exchange_event` is not their event's (609,484 events) | 0 |
| the last row ends its event | yes |
| rows of the three layers at no gated row / with another time | 0 / 0 |
| call starts with no call row / a later tick | 0 / 0 |

So no `StackStop` I can name from the code would fire.

## 3. THE TRADER (`tools/decider/stack_trader.py`)

**What it reads.** The `Tick`, the file of stacks, the go file and its own source (for its sha256). It builds no `Day`. Paths holding `afterwards` are refused (:56-60, :489-490).

**At a tick.**
- The event's end comes from the row's own `ends_exchange_event` (:242).
- A part that speaks inside an event is only remembered (:222, :225, :237, :239). The close and its quote are taken on the event's last row (:245, :308).
- 5,577 of the trade day's 7,293 closes speak on a row that is not the event's last, so this rule is well tested by the run.

**The order against the walk's.** Calls, closes, event's end, then lines by (table, key), the walk's `order`. The three named cases:
- *A line on the row its stack's trade closes on:* the close comes first and `p < close_row` is false (:284), so the line may be taken, as with `bisect_left(o, max(c, o + 1))`.
- *Two parts in one event:* `min(fired, key=(c == BY_TEN, c))` (:307) is `first_of`'s order: not one of the ten first, then the lowest code. 100 such trades.
- *A close inside an event and a new line:* origins are events' last rows, so the close is settled first.

**Turning.**
- OURS `<= 0`, HIS `< 0`, read on the plain sign, not the kept side (:220-221). The walk does the same.
- Only calls at a place after the origin count (:215).

**Flip against.** A null standing is not at or above any tenth (:142-144).

**Print across.** Only `action == "T"` (:200). The first print is the trade day's first gated one.

**One of the ten.** Matched by table, key and `way` name (:236).

**`prove` (M5).**
- Taking any trade clears the remembered side (:291).
- It is set at the close only when `by == BY_TEN` (:320).
- The test at :288 is the walk's.
- A line that passes while a trade is open is counted there and not under `prove`, as in the walk.

**Reviewer run 1070's point 6.**
- `apart` is read under one of the ten and `apart_free` otherwise, both before anything else (:269).
- A null in `at_the_origin__<x>` is not leave to start, because the flag came first.
- The two kinds of empty are both handled, and `not on this table` does not pass.
- Quotes are mirrored for a sell (:251).

**No trade before the stretch.** `_offer` is called only in the stretch (:255).

**A trade open at the trade day's end.** It is marked with the own-side quote of the last event's end that held both quotes (:258-259, :334-335). On this trade day that is the last gated row, place 820,251, the walk's own.

**The three alignment errors** compare the row's place with the tick's.

I found no case where the trader's rule would give a trade other than the walk's.

## 4. WHAT THE RUN WRITES

**As B4 and N7 ask.**
- All named fields of a trade line are there.
- The header has the counts by the walk's names, the four sums a stack, the sha256 of the stacks file, and the branches used and not used.
- Not used by the 86: the count read above zero, `brought`, `b1`, `bq`, `x3q`, `j1`, `j2`, the two `at_the_origin__` columns, the print across.
- `stack-pieces.json`: 42 pieces. Each layer and column it lists carries its known-at entry; the kinds are `known` for the three layers and `tick` for the rows.
- I found no fee, fill, cost, mid price, ranking, pooled or averaged figure, and no verdict word in the run's records.

**Notes.**
- **N-a. The header does not say the stacks are FITTED (N8).** The word is nowhere in the program; `what` (:446) says only "gross; provisional". It is an omission, not an untrue line, and plan N8 does not name the header as its place. The run's entry must say it, and a short text can be placed beside the kept run.
- **N-b. Every taken line carries `record_ends: "open"` (:296), also for trades that close later.** The file will hold about 14,686 lines for 7,343 trades. Anyone counting must take `record == "ended"` only.
- **N-c. The exit pieces do not list the row columns the close reads:** `ends_exchange_event`, `exchange_event`, `best_bid`, `best_ask`. All are of kind `tick`, so nothing ahead is hidden; the list is short.

## 5. THE COMPARE (`tools/decider/stack_compare.py`)

**The same input on both sides. An equal compare shows nothing of these:**
- that a line exists, its kind, side, `apart` and `apart_free`;
- the dipole and every `m__` member at the origin;
- which tick each of the ten closed at;
- the values on the calls (counts, standings, which are flips);
- the reading of the stacks file (`from_file`).

If one of these were wrong or known late, both sides would be wrong alike. That rests on reviewer runs 1065 and 1070.

**Truly a second way:**
- the feed's handing, and the order at a tick;
- the count's sign and side kept through zero, its turning, the push, the last flip at or above, the count coming over, and the flip against, all remade from the calls one at a time;
- waiting for the event's end, and the tie of two parts;
- one trade at a time, and `prove`;
- the quotes at origin, close and mark, read from the fed rows;
- the seconds.

**`restricted` over the whole trade day is the walk itself.** No gated row is received before `from` or at or after `to`, so every line is kept. The cut is the trade day's, so no close is changed (:41).

**Fields compared.**
- A closed trade, or one open at the trade day's end: all 13 (:28-29).
- A trade cut by a stretch's end: table, key, side, origin, closing row.
- Seven counts a stack.
- A differing line is written whole. A missing, extra or doubled line shows.

**Can it say `equal` of a wrong trade?** Not in any compared field, given the same input as above.

**Not compared:** the readings written on a line (`layers`), the header's four sums, `origin_received_ns`, two of the `passing_...` counts, and `rows_in_stretch`.

**Note N-d. B5's third point also asks for the walk's PLACED file of trades, for a run of a whole trade day.** The compare does not open it, and no hand-back says so. I closed this gap for this trade day: all 86 stacks are in a placed file, and the walk made today equals it line by line (line, side, origin, closing row, closed by, own, gap, across). So an equal compare also means equal to the placed file.

**Note N-e.** The key `verdict` in the compare's output is an unlucky name; its values are only `equal`, `differs` and `not walked`.

## 6. THE CHECK OF THE TRADER

**The choice of the stretches is no leak.** `find_check_stretch.py` reads the walk and prints counts of lines and ways closed. Only two times and the counts go into the check. The trader imports none of it.

**What the whole trade day exercises that the check did not.** Read from the walk; the check columns are the three stretches together.

| Branch | Check (A, B, C) | Whole trade day |
|---|---|---|
| closed by one of the ten | 16 | 5,335 |
| closed by the next flip against | 1 | 1,370 |
| closed by the count turning | 0 | 588, in 76 stacks |
| two parts in one event | not said | 100 |
| open at the trade day's end, all fields compared | 0 | 50 |
| a trade on a line of the calls table | 0 | 341 |
| taken under `came over` | 0 | 19 |
| lines passed over by `prove` | 1 | 18,844 |

So the run and its compare are the first test of the count turning, `came over`, a calls-table trade and the marked open trade.

**The compare can catch a wrong close by each.** One measure: if HIS turning were read at or below zero instead of below, 816 trades would close in an earlier event, and each would be written as differing.

**What the whole trade day still will not exercise:**
- the ten unused branches of point 4;
- a close with no own-side quote (0);
- a quote missing at an origin (0);
- a line closed at the origin or with no life (0).

## 7. THE GO AND THE REFUSALS

**The command would be taken as written.**
- I called the program's own go reader with the go file: taken, not a check's, no row limit.
- `to_ns` is 17:00 Eastern, so the run is cut as a trade day.
- `--expect-rows 819783` is the gate's count.
- `--out` is outside git and outside the daily files.
- I would change nothing in it.

**Refusals.**
- 2023-10-18 and 2023-10-16 are refused before a file is opened (:483-485).
- No go file: refused (:486).
- A check's go of more than 50 rows, or with no row limit: refused.
- `--out` may not lie under `afterwards`, inside the daily files, inside a git work tree, or where a run already lies.

**Note N-f. NOTHING IN THE PROGRAM HOLDS THE GO TO ONE RUN.**
- `runs_allowed` is read by no code of the trader, the feed or the platform. The same command with another `--out` would run again, and `--first N` would be taken too.
- What holds it is `run_first_paper_run.sh`: it refuses if `run-1` exists, also after a run that stopped halfway.
- Read to the letter, your "lets a run be made that the go does not cover" reaches this. I do not make it a MUST: the first run is covered, none was made before it, and the script holds the second.
- The mend, before any later go: `read_go_for` refuses when `runs_allowed` is reached in a small kept list of go ids already used, written when a run starts.

**Note N-g.** `feed_counts` needs no go file and does not refuse an `--out` that exists. The go's words cover it here.

## 8. THE CHANGES AT THE PLACING

**`efd71d1`.**
- No assertion on a layer says less. `NOT_PLACED_YET` is empty, so the equality of table and branches is the plain one again.
- 650, 766, 703 and the three totals are the figures reviewer run 1070 gave.
- The added correction line is held exactly: one line, the 25 layers by name, its words equal to each entry's note.
- The corrected sentence is reviewer run 1070's MUST 1 word for word. FITTING-COUNTS is now named for the groups and sets.
- **Note N-h.** The set `named` in that check now also takes in the 25 names of the correction line, which loosens one substring test in principle. I looked for a layer name lying inside another of the 25: the only one is `research-swing-lows` in `research-swing-lows-candidates`, itself one of the 25. Nothing is excused today.

**`697d49e`.**
- Neither check asserts less.
- The feed's check now compares a folder without the four files, a folder with them, and the placed folder: one comparison more than before.
- The decider check's figures are exact ones (650, 584, 54), and the three names are added.

**The placing.** On this machine the four files and `FILES.md` have the blob ids of `16990a8` (I compared all five). The three pushes show remote equal to local.

## THE ANSWER

**NOTHING MUST BE MENDED BEFORE THE FIRST PAPER RUN.**

## FOR THE MAIN SESSION: WHILE THE RUN IS ON
- **Time.** Stretch C took 65 s for 409,146 ticks. By arithmetic, not a measure, the whole trade day is about twice that. The program prints nothing between "count proved" and its end, so silence is not a fault.
- **Memory.** About 1.9 GB is what the code leads me to expect. If it climbs steadily past 3 GB, something is held that I did not see.
- **If it stops halfway:** there is a trades file and no `header.json`. That is not a run to compare. The folder stays, and a second run is put to Greg.
- **What to hold when it ends:**
  - `rows_in_stretch` 819,783 and `warm_ticks` 0;
  - `the_end_of_the_run` "cut by the end of the trade day";
  - `records_taken` and `records_ended` both 7,343;
  - `lines_whose_stored_quote_differs_from_the_rows` 0;
  - the program's sha256 `59adbf49...`.
- **`feed_counts`:** rows handed 28,954 (`stack-lines`), 7,005 (`stack-calls`), 258,286 (`stack-closes`).
- **The compare:** exit 0, 86 equal, 0 not walked.
- `header.json` holds each stack's sums: do not print it whole where results are not wanted.
- **Note N-i.** Two folders `/tmp/stretch-*` lie there from other walks, not mine. I did not touch them. A walk that is killed leaves its folder.

## WHAT THE RUN'S ENTRY MUST SAY
1. The 86 stacks were reached after sums were seen and are FITTED to this trade day. The run says nothing of whether a stack holds on a trade day it was not fitted to.
2. An equal compare shows the trading at the tick: handing, order, counts and flips remade from the calls, one trade at a time, `prove`, closes at the event's end, quotes from the fed rows. It gives no new figure for 2023-10-02.
3. It does NOT show that the lines, the members or the ten closing ticks can be made at the tick from the tape. The three layers were made afterwards from the whole trade day's tables and only placed at their known time. A maker at the tick is owed before any live run.
4. Name the ten branches no stack used, and the three cases with no instance: no own-side quote at a close, a quote missing at an origin, closed at the origin.
5. No decider was asked; no order, no fill; both readings gross. `across` carries the crossing assumption that waits for his choice.
6. 7,343 trades are 14,686 lines in the file (N-b), 50 of them open and marked at the trade day's end.
7. The other layers of the feed have not been walked over a whole trade day.

## WHAT I COULD NOT SHOW
- The trader's own running over the whole trade day: I read it and its inputs, I did not run it. Its time and memory there are inferred.
- The feed's equality at a run-size part border.
- That the ten, the calls and the members are free of look-ahead: I stand on runs 1065 and 1070.
- I did not walk the feed myself.

## SEEN ONLY IN PART
- `feed_rows.py`: the whole diff; lines 75-150, 212-410, 490-760, 775-905, 912-985.
- `fitting_walk.py`: 1-140 cut at 400 characters; 140-440, 473-480, 529-736, 849-862.
- `swing_lows.py`: 272-317, cut at 220 characters. `fitting_counts.py`: a search with 6 lines after each hit.
- `tape.py`: whole. `answers.py` of the platform: `read_go` only.
- `efd71d1`: the first 24,000 characters. The rest, further `shown_by` texts of the afterwards entries, I did not see.
- Audit 1071: only its lines holding "1067", cut at 900 characters, first 40.
- The after-placing outputs: the last 4 lines of each, cut at 300. The push and place outputs: up to 2,500 characters each.
- `test_known_at.py`: the diff, and one block read by a script.
- The stacks file's reasons: every ninth, cut at 230 characters.
- Whole: the brief, the head, the limits, the go file, the plan, the trader, the compare, `feed_counts.py`, the two check files, `697d49e`, the hand-backs of 1065, 1067, 1068 (both) and 1070.

## MY SLIPS
- One inline python3 that read the reasons of the stacks file ran without `peak`.
- I first printed the plan with a gap between two pieces, and read the missing lines in a later call.

## RUNS, LEAVINGS, COUNT
- Two scripts built the walk's `Day`, each under the heavy lock and `peak`: 7.9 s and 1,203 MB; 5.9 s and 1,237 MB.
- Two scripts that read columns only, under `peak`, no lock: 2.3 s and 400 MB; 0.2 s and 90 MB. Two short inline reads under `peak`: 42 MB and 14 MB.
- One of those inline reads imported the trader's module to call its go reader, `branches` and `pieces`. The trader itself was not run.
- `/home/user/out/r1072` is deleted; I left nothing else.
- No command was refused by the permission check. No check file, trader run, compare, `feed_counts`, walk `main`, paper run, decider door or architect's program was run. No cloud tool. Nothing of 2023-10-18 or 2023-10-16 was opened.
- Tool calls, counted from my calls: 33 of 120, this one included. Retries: 0.
