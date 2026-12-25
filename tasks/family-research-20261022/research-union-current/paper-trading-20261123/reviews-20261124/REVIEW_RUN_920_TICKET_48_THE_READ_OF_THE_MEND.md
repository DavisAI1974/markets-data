# Reviewer run 920 (Opus), ticket 48: the read of the mend of the key fields, then of the cases, of the mend's follow-up and of the plan tables

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 4

# Reviewer run 920 (Opus): ticket 48, the read of the mend of the key fields

**States read.**
- First read: builder 916's mend as it stood uncommitted at 09:39 UTC (the diff is kept at `/tmp/claude-0/s/586082708822/scratchpad/r920/mend.diff`).
- Second read: builder 919's commit `37656c1319720c40e07cf9979c210c49213e2d29`.
- Builder 966's `afa54e3` is NOT begun. This read goes back first because the laying and the stacking wait on it.
- I ran no check file again. The builder's outputs show 55, 16, 7, 41 and 13 passed.

## 1. The question builder 916 left

**The expectation `>= 4` was wrong for that fixture, and the mend also had gaps.** I ran the main session's loop. It gives three set-aside lines, one of them with the key reason. The fixture holds the lines of the historic trades, whose files carry only `trade_day`, `trade`, `onset_position_on_tape`, `tick_position_on_tape` and `trade_side`. `move`, `move_kind`, `move_direction`, `move_number` and `line_is_keyed_at` stand only in the START run's lines. Under 916's code only the wide `trade_side` could get a line.

The three points of the main session:
1. **The book's `trade_side` was filtered out before the key test: a gap.** It was never laid, but it had no line. Closed in `37656c1`.
2. **The four `KEYS` and the MBO key fields had no line: a gap** (older than the mend). Closed in `37656c1`.
3. **Every set-aside name was written with group "book": a wrong label.** Closed in `37656c1`.

**One more gap in 916's state, also closed.** At `1a96302` the wide `move_number`, `move_kind`, `move_direction` and `line_is_keyed_at` were set aside by `SET_ASIDE_RULES` and had lines in the stack's set-aside csv. 916's mend removed them before the names were made, so those lines would have gone. `set_aside_keys_of_the_lines` puts them back.

## 2. What `37656c1` does, measured on the real START files

**Key fields laid: none, in any of the three kinds of line.** I ran `raw_readings` of `1a96302` and of `37656c1` on the first 300 moves of each kind on each of the three trade days:
- 743 to 893 readings go. In the listing by name (made on 916's state, which removes the same number in every group), they are:
  - `book | A/B | level n | move` and `move_direction`, at every level
  - the wide `trade_side`, `move`-key columns and `line_is_keyed_at`
- No reading is added.
- Every reading kept has the same values.
- The key lines equal the parquet schemas exactly: 23 on each (9 wide, 7 book, 7 MBO).

**START figures.** The change reaches them only through the readings that go: the counts of readings, how many readings move an exception, the packed bits and the reading numbers. A reading number of an older output is not the same reading in a new one. The thirds, the results and the slides are not touched by the diff.

**2023-10-18** is refused by name in `stack_heavy`, `merge`, `lay_group_day`, `lay_merge` and `Day` (called with a folder that does not exist; nothing of it was opened).

**Set aside for DIRECTION only.** `research_layers_stack.py`, the `job == "direction"` test in `stack_heavy`: the three named readings stay laid for START. In DIRECTION each goes into `set_aside` with its rule.

## 3. The direction by another name: every reading scanned

I laid every reading of the wide, book, MBO and hump-whole-life columns against up and down, on all moves of all three kinds and all three trade days (14,897 | 15,086 | 17,219 readings a kind). I read each amount as its third among both directions, as DIRECTION lays it, and also by its sign.

**The three named readings are right.** No other reading has every laid value holding one direction only.

**FOUND: two more that the rule misses.** They are `calc-quote_runs.bid_run_distance | at the tick` for runs of the best bid and `calc-quote_runs.ask_run_distance | at the tick` for runs of the best ask.
- `root/calcs/quote_runs.py` defines it as the quote now minus the price before the run, "below zero for a run down". Its sign is the run's direction.
- The signs sort the moves without one exception (all but the one move a trade day that has no run before it):

| Kind | Trade day | Below zero, next move up | Above zero, next move down |
|---|---|---|---|
| best bid | 2023-10-02 | 6,666 | 6,665 |
| best bid | 2023-10-03 | 7,390 | 7,389 |
| best bid | 2023-10-17 | 7,406 | 7,406 |
| best ask | 2023-10-02 | 6,840 | 6,839 |
| best ask | 2023-10-03 | 7,383 | 7,383 |
| best ask | 2023-10-17 | 6,932 | 6,931 |

- The thirds hide it. For the best bid on 2023-10-02, `low` holds 4,443 up and 0 down, `high` 0 and 4,443, `middle` 2,223 and 2,222. Because the middle third straddles zero, the check "every value holds one direction" passes over it.
- As a DIRECTION second piece, `low` and `high` hand in the answer for two moves in three.
- The other quote's run distance is not this case and stays laid. The trade legs have no such signed reading.

**What the label says.** The value is the OPPOSITE of the move's direction: `down` stands before every `up`. A run or leg ends only when the other way begins, so the run under way fixes the next one's direction. It IS known at the tick, so it is not a leak of something later. It is true by construction, given that a new run starts. "The move's own direction by another name" should say that, so nobody later reads the column as one known only afterwards.

**High but not the direction itself; these stay laid** (lowest trade day's share of moves in each value's larger direction):

| Kind | Reading | Share |
|---|---|---|
| quote's runs | orders, size and place-ages at the run's own best level | 0.80 to 0.83 |
| quote's runs | `..._best_still_resting_orders` and `_size` | 0.79 to 0.80 as laid, 0.815 to 0.82 by sign |
| trade legs | none at 0.80 or over except the identifier in section 4 | |

These are the book at the tick (S-13; ST-07's "by construction" note for the quote's runs).

## 4. FOUND: an identifier laid as a reading (so at `1a96302` too)

`shape | hump under way at the tick before the first step | how it was decided`, and the same for "just before the first step". The value is a sentence with the read's number and the hump's first and last read in it: "(read 16) lies in the hump's run of the line (reads 2 to 46)" (`research_layers_moves.py`, the `why` beside `answer`, about line 290).
- For the trade legs on 2023-10-02 it has 5,590 different values on 6,119 moves. For the best bid's runs, 9,173 on 13,332.
- `SET_ASIDE_RULES` catches the column `read number` but not the same number inside this text.
- Concrete case: two moves inside the same read share the sentence. The formula lets one other move with the same result "move" an exception, so the reading can take an exception off the still-unexplained list only because the two moves are neighbours on the tape. I did not count how many.
- It also names the hump's LAST read, which is known only later, while its class says "known at the tick before the first step". Part of that label is wrong.
- Nothing is lost by setting it aside: `yes or no` and `side` are readings of their own.
- `shape | hump before ... | how it was decided` has two or three values and is not this case.

## 5. The builder's four points, and what I found

**To be mended BEFORE the laying and the stacking are made again:**
- **A. The two run distances** (section 3). Add each to its kind's tuple in `DIRECTION_BY_ANOTHER_NAME`, and make the rule's text say "every value, or the sign of every amount" and "the run before, so the other way, by construction". It changes DIRECTION figures.
- **B. The hump sentence** (section 4). Set the two `hump under way ... how it was decided` columns aside as an identifier. It can change START and DIRECTION figures.
- **C. Builder's point 1, the START laying writes no listing.** It changes no figure, but "nothing falls away without a line in a file" is not met. `lay_group_day` already holds `R.aside`: write it beside `<kind>-<day>-own-facts.json` and have `lay_merge` write one csv.
- **D. Builder's point 2, `front_order_number`.** Same standard, no figure changed. In `stack_heavy` the list is filtered by `if why == lay.KEY_REASON`. List all of `R.aside`, each under its own rule, and keep the key-field count and its check filtered as they are.

C and D could be written afterwards without touching a figure. They are here because they are a few lines and the run would otherwise be made without its own record.

**May follow:**
- **Builder's point 3, no check on the DIRECTION names.** My scan has now shown the three names on all three kinds and trade days, so the run need not wait on that. With A, the check should assert that each name of the kind is in `set_aside` for DIRECTION and in `readings` for START. A check on thirds alone cannot find a signed amount, so it needs the sign too. The quote's two kinds can be read a few columns at a time: my scan peaked at 2,290 MB, against 4,578 MB for the stack check file.
- **Builder's point 4, the keys still in `SET_ASIDE_RULES`.** Harmless. They are a second guard if a key ever comes through again. Leave them.

**Beyond the four, may follow:**
- **`messages_with_no_size`** (MBO lines) is neither laid nor listed. It is zero on all lines of the three trade days (5,095,870 | 5,549,886 | 5,298,213), so nothing is lost today.
- **The hump-whole-life columns** dropped in `st.load` (`*__hump_under_way` and the move's keys) are identifiers dropped with no line.
- **The laying's own DIRECTION table** (`research-layers-start-direction.parquet`) still lays the own/other readings and the direction-by-another-name readings with no mark. Only the stacking sets them aside. Whoever reads leads from that table meets the answer as a reading. A line in its READ-FIRST naming them would do.

## 6. For the run itself
- Make the stacking in an EMPTY folder. `merge` takes every `slice*` file it finds, and it stops with a KeyError on a readings json made before `37656c1` (no `set_aside_keys_of_the_lines`).
- A third-piece bases file from the old stacking can name a key field, which would be listed as not present. It can also name a direction-by-another-name reading as a BASE, which `stack_heavy` does not refuse. Use only a bases file written by the new merge.
- `b919-stack.out` shows 4,578 MB, over the 4 GB line, so that check file takes both locks.

## 7. Speculation, labelled
For the best bid's and best ask's DIRECTION count, A may take away few second pieces (one reading a base) but could matter more in which exceptions are "moved" and in any joint base made with it. I did not measure this.

## Open after this read
- **For builder 919:** A, B, C, D. Then only what changed is checked: the laid, moves and stack files, as far as each is touched.
- **For the main session:**
  - The laying and the stacking wait on A and B, and on C and D if you take them.
  - ST-07's entry names three readings; two more join them.
  - `/home/user/wt/b919` holds `37656c1` as committed; I changed nothing in it.
- **Not checked by me:** the code comment "No word reading is the move's KIND by another name".
- **Next for me:** builder 966's `afa54e3`. This hand-back ends my run, so I need a message to go on with it.

**Limits.** Tool calls: Bash 30 run, 2 more refused before they started because a message came first; the hand-back is apart. Nothing else was used. My scans peaked at 2,290 MB against the 2 GB "light" figure, and one early scan was stopped at 170 seconds and made again in smaller parts. The scan and its outputs are in `/tmp/claude-0/s/586082708822/scratchpad/r920/` (`scan.py`, `an.py`, `an2.out`, `cmp5.py`) and need not be made again unless the T1 files change.

## Hand-back 2 of 4

# Reviewer run 920 (Opus): ticket 48, the read of builder 966's Part A (the cases)

Read: commit `afa54e3`, `tools/decider/research_cases.py`, through `git show` (the working copy already holds uncommitted Part B work and I did not read that), and the outputs in `/home/user/out/cases/A/`. I measured the figures from the stored files with my own scripts, without importing `research_cases`. I did not run the check file again.

## The answer

- **The cases stand as counted.** Every place, cell and lean of N-03, ST-01 and ST-03, by all three lengths and both directions on the three trade days, equals my own count trade by trade: no line differs.
- **Nothing falls away.** 1,794 | 1,895 | 1,672 lines, each trade once.
- **The together table** equals my count for ups and downs in every row.
- **The cause of 281 | 306 | 242 is found.** They are ANOTHER trade day's leans laid on the day, not the day's own. The day's own counts for the quote are 284 | 308 | 248. The stored marks are sound; the wording of the one file needs correcting (point 1).
- **CX03 adds nothing at 200 ticks.** The base of three is a base of two there (point 2).
- **To mend or say before Part B leans on the lines:** the quote column can now be filled (1); the label on ST-03's cell (3); "moved" means two different things in ST-01 and ST-03 (4); one wording at the 200-tick edge (5).

## Figures I measured

Left | middle | right = 2023-10-02 | 2023-10-03 | 2023-10-17, each its own.

| What | Measured | Agrees with the builder |
|---|---|---|
| Lines, and the trades in the stored pieces and pre-birth files | 1,794, 1,895, 1,672 | yes, same trades |
| ST-01 unexplained by ticks, up / down | 115/115, 127/108, 95/99 | yes |
| ST-01 by tape trades | 96/106, 97/79, 92/86 | yes |
| ST-01 by seconds | 127/135, 136/162, 112/106 | yes |
| N-03 exceptions by ticks, up + down | 256+268 = 524, 263+165 = 428, 237+226 = 463 | yes |
| ST-03 unexplained by ticks | 208, 230, 115 | yes |
| ST-03 by tape trades | 86, 106, 101 | yes |
| ST-03 by seconds | 417, 409, 353 | yes |
| ST-02 program, ups right / wrong | 285/181, 288/214, 262/184 | yes, word by word on every line |
| ST-02 program, downs right / wrong | 288/207, 303/221, 274/187 | yes, word by word on every line |
| ST-02 no place, up + down | 833, 869, 765 | yes |

Side, direction, ending, start position, the three lengths and the three thirds on the lines equal the stored pieces on every trade.

## 1. Where 281 | 306 | 242 comes from

**What the stored files say.** The files `research-combine-take-laid-from-<other day>-on-<day>.csv` hold, at depth 0, base `dipole & bid run & CX03`, mark 200, up, the quote's own next change, in the column `right_here`:

| Laid on | leans from 2023-10-02 | leans from 2023-10-03 | leans from 2023-10-17 | its own leans |
|---|---|---|---|---|
| 2023-10-02 (of 466) | - | 282 | **281** | 284 |
| 2023-10-03 (of 502) | **306** | - | **306** | 308 |
| 2023-10-17 (of 446) | **242** | 245 | - | 248 |

- I made the same table from the marks and got the same figures.
- Builder 463's report, lines 292 to 295, writes them as laid figures ("Found on 2023-10-17, laid on 2023-10-02: ... Quote 281 → 246"). The decisions file (its lines 11110 and 11111) then set them beside the program's as if they were the day's own.
- The program's figures are 285 | 288 | 262 whichever trade day's leans are used, so nothing showed the mix there.
- Builder 966's guess (CX03 read otherwise at an earlier commit) is not the cause. Its search covered the take files and missed the take-laid ones.

**What follows.**
- ST-02 and H-10 in the one file need the correction, under "a named fault in how it was counted": own leans 284 | 308 | 248; laid from another trade day 281 or 282 | 306 or 306 | 242 or 245. Both are true and each needs its name. Both entries should also say UPS ONLY; the downs for the quote are 268 of 495, 275 of 524, 258 of 461.
- `st02_quote_word` can now be filled from the stored marks with the day's own leans, as the program's word is. Today it says "not made" on all 961 | 1,026 | 907 trades with a place (`QUOTE_NOT_MADE`). `QUOTE_ENTRY` should carry the own-leans figures.
- In the downs for the quote, one cell is a tie on 2023-10-03 and one on 2023-10-17 (dipole `none`, bid run `down`: 2 with, 2 against). Those 4 trades on each day take the tie word, not right or wrong.
- The laid figures bear on whether the base carries over: for the quote it loses 2 or 3, 2, and 3 or 6 trades.

## 2. CX03 at 200 ticks

- Relative to the trade, CX03 reads `none` on 961 of 961, 1,026 of 1,026 and 906 of 907 trades. The one other is a down on 2023-10-17.
- Right and wrong with CX03 and without it are the same for ups and downs, for the program and for the quote, on all three trade days.
- At all five marks together it speaks on 2 of 4,690, 3 of 5,018 and 5 of 4,430 rows.
- So ST-02 and H-10 should say: at 200 ticks the base is the dipole's side and the bid's run direction; CX03 is laid and is silent. This says nothing about CX03 elsewhere.

## 3. When each value is known

The labels in `research-cases-columns.csv` hold, with one to change.

- **`st03_*_cell`, labelled "at the tick before the start".** The rule in M-09 separates the read AT that tick from the read JUST BEFORE the start. The base's dipole read falls later than the tick before the start on 101 | 99 | 105 trades. At that tick the side reads differently on 5 | 12 | 12 of them (mostly `own` that was `other`). One of these trades is an unexplained case by ticks, on 2023-10-02; none on the other two days.
  - It is still before the start. The label should be "just before the start (the last read before it)", with the differing trades marked.
  - The counts of ST-03 stand as made. This also answers N-15 for the 60-second dipole's base read; the other pre-birth readings are not measured.
- **Start-tick labels** (side, direction, start position, N-03 cell): right. The start is the fill's own trade, which `crypto_ng/tick.py` decides from reads up to it.
- **ST-01 cell "only afterwards"**: right, because the tape-speed word is placed among the whole trade day's trades.
- **Leans and places "only afterwards"**: right.

## 4. What a "case" is

The definition is one an analysis can use, with four things to say beside it.

- **"Moved" has two meanings.** In N-03 and ST-01 it is moved by the ONE best second piece of that trade day, direction and length. In ST-03 it is moved by ANY of the pieces that lean the same way on all six pairs. The words in the lines do say this; the together table drops it. A trade under "ST-01 and ST-03" has failed two different tests.
- **The best piece can be a tie.** Where two or more readings move equally many exceptions, the first in the readings' order is taken. The unexplained COUNT is the same either way, but WHICH trades are listed can change:
  - ST-01 by ticks, downs, all three trade days: 2, 2 and 3 readings tied (39, 32 and 34 moved).
  - ST-01 by tape trades, downs, 2023-10-03: 2 tied.
  - N-03 by ticks, downs, 2023-10-02: 2 tied.
  - N-03 by tape trades, downs, 2023-10-03: 2 tied.
  - This touches the ST-01 downs that Part B lays layers on. The tied readings should be written beside the best one, with the trades that would change.
- **Some best pieces are read after the start.** "Seconds the first 10 reads took" and "the line's movement over the first 10 reads" are the best piece in many groups, and by seconds in 11 of the 12 ST-01 and N-03 groups of 2023-10-02 and 2023-10-03. A trade "explained" by one of these is not explained at its start. A column saying when the best piece is known would keep that visible.
- **"None" in the together table is not "explained".** It holds with the lean, the middle third, moved, no lean and tie together. By ticks, ST-01 cells with no lean hold 2 | 28 | 42 trades outside the middle, and N-03's hold 4 | 232 | 10. The 232 on 2023-10-03 (downs) is most of why that day has 165 down exceptions against 268 and 226.

The two kinds of case the brief asks for (short in a cell leaning long; long in a cell leaning short) can be worked out from third and lean but have no column. ST-01 unexplained by ticks, short / long:

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---|---|---|
| Ups | 80 / 35 | 82 / 45 | 39 / 56 |
| Downs | 48 / 67 | 33 / 75 | 42 / 57 |

The two kinds must be kept apart in Part B; joined, one can hide the other.

## 5. Smaller points

- **`NO_PLACE`, "ended before 200 ticks".** The rule is that the end is at or before the 200th tick after the start. The longest trade with no place has `length_ticks` 201 (both ends counted) and the shortest with a place has 202. Better words: "ended by the 200th tick after the start". No trade is misplaced.
- **ST-02 has no length measure.** Its word is the same in the ticks, tape trades and seconds rows of the together table, so those rows are not three separate counts of it.

## 6. Trade day 2023-10-18

`refuse()` is called before a path is built in every opener I read: `_combine`, `prebirth_lines`, `st03_stack`, `st02_stack`, `day_lines`, `part_a`. It refuses that trade day by name and anything outside the three. This is by reading the code and the builder's shown pass (10 passed). I opened nothing of that trade day.

## Speculation, not measured

- The ST-01 ups lean to short trades left unexplained on 2023-10-02 and 2023-10-03 and to long ones on 2023-10-17. That could be one of the differences between trade days that N-06 looks for; I did not lay anything on it.

## Open after this read

1. The one file: ST-02 and H-10 corrected as in points 1 and 2; N-15 answered for the dipole's base read (point 3). Main session's to write.
2. Builder 966: fill `st02_quote_word`; change the ST-03 cell label and the 200-tick words; add the kind of case, the tied best pieces, and when the best piece is known. The counts of Part A do not change.
3. Not read by me: Part B, and builder 919's follow-up for A to D (I wait for the message).

Tool calls for this read: Bash 17 (one ended without running my script because the research lock stayed busy, and was made again), Read 1, and this hand-back. The run so far: Bash 47, Read 1, plus 2 refused, against 50. The next short read will go past that figure. Nothing in any repository or working copy was changed; my scripts are `m966.py`, `m2.py` and `m3.py` in `/tmp/claude-0/s/586082708822/scratchpad/r920/`.


## Hand-back 3 of 4

# Reviewer run 920 (Opus): ticket 48, the short read of builder 919's follow-up (`9551c6e` against `37656c1`), points A to D

## The answer

**A, B, C and D are mended as asked. I found nothing in this diff that the START stacking has to wait for.** Nothing is laid for START that should not be, and nothing is set aside that should be laid. Nothing falls away without a line. 2023-10-18 is still refused.

**Run it in an empty folder, as already decided.** The merge now reads a field, `set_aside_not_readings`, that stacking outputs made before this commit do not have (`research_layers_stack.py:588`). Beside old outputs it would stop with a missing-key error. It would not mix them in silently.

Read (2), builder 966's plan command, is **not begun**. This hand-back ends my run, so I need a message to go on with it.

## Point by point

**A. The run distances, for DIRECTION: mended.**
- `bid_run_distance | at the tick` is set aside for runs of the best bid, and `ask_run_distance | at the tick` for runs of the best ask (`research_layers_stack.py:96-97`).
- The rule only acts when the job is DIRECTION (`:292`). For START both distances stay laid, which is right: they are known at the tick and do not say whether the move goes on.
- The other quote's run distance stays laid for DIRECTION too.
- The rule's text now says "or the sign of every amount", and that the value is the run or leg BEFORE, so it points the other way by construction.
- The new check reads the real files by value, by third and by sign for all three kinds of move and all three trade days. It asks that the columns found on all three days are exactly the ones the rule names. Its output shows 1 passed.
- That check covers the wide columns and the hump-whole-life columns, not the book and MBO amounts. This bears on DIRECTION only, not START.

**B. The hump sentence: mended, and it is right that the START laying no longer lays it.**
- The sentence carries the read's number and the hump's first and last read. That makes it nearly one value a move, and the last read is known only later. It is as wrong for START as for DIRECTION, so it belongs in `research_layers_laid`, where both jobs take their readings.
- No information is lost. Whether a hump is under way, its side, ticks, tape trades and seconds so far, furthest read, whether it is rising or falling, and how it began are all columns of their own and stay laid.
- On the real files of 2023-10-02 the pattern takes exactly two columns of 1,781: the sentence "at the tick before" and the one "just before".
- The neighbours stay laid: `hump before ... | how it was decided` and `... how the line's order decides it` hold fixed sentences with no number in them.
- I also looked for any other word column of that kind. Of the 341 word columns outside the keys and the two sentences, only one has more than 60 different values: the oldest temperature reading, a time stamp. The stacking already sets it aside as a moment of the clock.

**C. The START laying's list of what was set aside: mended.**
- `lay_group_day` saves the list for each trade day and kind. `lay_merge` writes `research-layers-start-set-aside.csv` with trade day, kind of move, reading, rule and why. The one-call laying writes the same file, and the check asks that the two are equal.
- The list is kept for each trade day on its own (`aside_by_day`), so a column that exists on only one day is not credited to the others.

**D. The order number and the rest: mended.**
- Whatever never became a reading, other than the key fields, is listed under `set_aside_not_readings` with its own rule: `front_order_number` on both sides of the book, and the two sentences.
- The key fields keep their own list and count, and both lists go into the merged set-aside csv. The check asks for exactly these names.
- A reason with no named rule would stop the program rather than pass unnamed (`lay.ASIDE_RULE[why]`).

## Trade day 2023-10-18

The diff touches none of the `refuse_unseen` calls. They still stand in `Day`, `lay_group_day`, `lay_merge`, `stack_heavy`, the stack's `merge` and its command line. This is from reading the code; I opened nothing of that trade day.

## Two things to know, neither holding up the stacking

1. **The START laying already made is older than B and C.** It holds lines for the two sentences and has no set-aside csv. The stacking does not read the laid tables: it builds its readings again from the T1 files, and its `--laid` option is only the list of joint bases. So the laying need not be made again. A reader of the old laid table should pass over the two `hump under way ... | how it was decided` readings, and a line in the one file or the ledger would say so.
2. **`lay_merge` cannot be run again on the old group files.** It now needs each group's `-set-aside.json`, which they lack, and would stop with a missing-file error. This matters only if someone merges the old laying again.

## What I ran, and what I took from the builder's outputs

- **Mine:** the diff read whole, and one light script on the real T1 files of 2023-10-02, under the research lock (`w1.py`).
- **Taken from the outputs, not run again:** laid 16 passed, moves 41 passed, stack 15 passed, the real-files check 1 passed, each with exit 0.

## Open after this read

1. Read (2): builder 966's plan command (`ab80903`) and its finding on ST-03. Not begun.
2. The line about the two sentences in the old laying. Main session's to write.

Tool calls for this read: Bash 5 (the first two ended with an error code, one from a wrong `tail` option after the diff had printed), and this hand-back. The run so far: Bash 52, Read 1, plus 2 refused, against 50: the figure is passed and I go on, as you said. Nothing in any repository or working copy was changed; my script is `/tmp/claude-0/s/586082708822/scratchpad/r920/w1.py`.


## Hand-back 4 of 4

# Reviewer run 920 (Opus): ticket 48, read (2): builder 966's plan command (`ab80903`) and its finding on ST-03

## The answer

- **The plan table's figures stand.** I counted all 168 lines of the small table again with my own script: none differs. No trade falls away, and 2023-10-18 is refused.
- **The "known at the tick" labels hold**, with one wording to mend and one limit to say (section 2).
- **What the table calls is HOLD, not START.** Every trade in it starts where the stored program started it, on the side the program took. The table does not say when to start or which way, and it gives no exit moment. This bears on Greg's question.
- **The ST-03 finding is so.** 208 | 230 | 115 was made with only each day's first twenty pieces and the 32 block laid. With every reading laid it is 6 | 16 | 18 by ticks. That is a named fault, and the entry can be opened.
- **But 6 | 16 | 18 must not be read as "explained".** The same pieces also turn away about nine in ten of the trades the base already had right (section 4).

## 1. The figures

- **Small table:** cells taken, trades taken, with, against, the split by lean, and trades skipped match on 168 of 168 lines, at both floors.
- **Large table:** for every pair, base, direction and measure, the cells add up to all the trades of the direction, or for ST-02 to all the trades open at 200 ticks.
- **The quote's next change from the start tick:** all 106 N-03 lines by ticks match the stored `after` files, bid and ask.
- **Tape speed so far:** my own count of the words that change is the same: up 240 | 262 | 183, down 241 | 274 | 179.

What the table says by ticks, floor 15, for the forms known at the tick. "With" is the end third the cell leans to, "against" the other end.

| Base | Direction | 2023-10-02 with / middle / against (taken of all) | 2023-10-03 | 2023-10-17 |
|---|---|---|---|---|
| N-03 | up | 331/286/256 (873 of 888) | 343/309/255 (907 of 946) | 300/269/232 (801 of 835) |
| N-03 | down | 196/188/152 (536 of 906) | 335/304/277 (916 of 949) | 217/178/140 (535 of 837) |
| ST-01, speed so far | up | 374/247/151 (772 of 888) | 375/288/177 (840 of 946) | 355/236/131 (722 of 835) |
| ST-01, speed so far | down | 412/287/165 (864 of 906) | 417/293/158 (868 of 949) | 375/247/124 (746 of 837) |
| ST-03 | up | 334/290/248 (872 of 888) | 353/309/263 (925 of 946) | 307/274/241 (822 of 835) |
| ST-03 | down | 323/300/269 (892 of 906) | 344/313/276 (933 of 949) | 323/275/223 (821 of 837) |

ST-02 at 200 ticks, right / wrong (nothing in the middle):

| Result | Direction | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---|---|---|---|
| Program | up | 278/179 | 282/214 | 257/181 |
| Program | down | 279/210 | 240/166 | 228/158 |
| Quote | up | 278/179 | 303/193 | 241/197 |
| Quote | down | 118/98 | 195/187 | 169/180 |

How to read it:
- **ST-01 with the speed so far carries.** Between the two ends about seven in ten go with the lean, on every trade day and both directions, with leans that do not use the day itself. Counting the middle third, that is a little under half of the trades taken.
- **N-03 and ST-03 alone lean modestly.** With no reading at all, each third holds a third of the trades.
- **ST-02 against the quote, downs, is about even**, and below even on 2023-10-17. The ups lean on all three trade days.
- **Hardly anything is skipped** by most bases, so this rule does not pick out a small group of good trades.

## 2. The labels

**They hold.**
- `speed_so_far` places a trade among the trades of its direction started so far, itself included. My own count uses no later trade and gives the same words.
- The speed as stored is rightly labelled "only afterwards", and its lines are kept apart. By ticks and tape trades it puts fewer trades against the lean than the so-far form in every line, so the as-stored figures must not be quoted for a plan.
- The first few trades of a trade day are placed among very few. The first two of each direction always read `middle`.

**To mend or say:**
1. **ST-03 "the tick before the start"** should read "just before the start", as in my read of Part A. Its cell is said own or other against the trade's SIDE, so the plan can use it only from the start tick, when the side is known.
2. **The lean is known in time only for 2023-10-17.** For 2023-10-02 both leans come from later trade days, and for 2023-10-03 one does. That is allowed in research and READ-FIRST point 1 says so. But only the 2023-10-17 lines are what a plan could have done on the day.
3. **`with_the_lean` on the ST-02 quote lines means "the call was right", not "the quote went with the trade".** `taken_in_cells_leaning_first` is where the quote is called to go WITH the trade. READ-FIRST should say so.
4. **The floor of 15 counts the whole cell, the middle included.** The floor is a choice of ours, not Greg's figure.

## 3. What the table does not hold, for the trading plan

- **START and DIRECTION:** the start tick and the side are the stored program's. Its start rule reads the same 60-second line. CLAUDE.md keeps the program's own trades as observation, not a strategy input, unless Greg says. A plan built on these cells takes that start as given, and that is his to say.
- **HOLD:** a third is a place among the whole trade day's trades. "Longest third" is no number of ticks a plan can act on until it is turned into one from other trade days.
- **EXIT:** nothing here says when to get out. The length measured is the program's own ending.
- **Result:** no line says what a trade gained. The quote's result over a whole trade is not stored and not made (READ-FIRST point 4 says so).

So the "six in ten" and "seven in ten" groups are about how long a trade lasts once it has started. They are not a group whose start, hold and exit are all known.

## 4. ST-03's unexplained list

**The fault is as builder 966 says.**
- The stored order files hold no `ordered_cells`, only `first_twenty` (20) and `block_32` (32).
- Laying only those, my own count gives exactly the stored 208 | 230 | 115, 86 | 106 | 101 and 417 | 409 | 353, and the same number of all-six-pairs pieces (109 of the stored 891 lines).
- The program was changed to lay every reading in `02a4f95` (2026-12-01), after ST-03 was made (2026-11-30). The stored output was not made again.

**Laying every reading (183 for each measure and direction):**

| Measure | stored | every reading | exceptions |
|---|---|---|---|
| Ticks | 208, 230, 115 | 6, 16, 18 | 517, 539, 464 |
| Tape trades | 86, 106, 101 | 4, 16, 12 | 538, 559, 466 |
| Seconds | 417, 409, 353 | 385, 407, 317 | 463, 434, 375 |

Pieces leaning the same way on all six pairs, up / down: ticks 44/41 (stored 14/17), tape trades 47/38 (25/15), seconds 24/18 (21/17). None that qualified before is lost.

**Is it chance?** Builder 966 left this open. I slid the readings against the results by a quarter, a half and three quarters of the trade day and counted the same way:
- **By ticks** 2 to 14 pieces qualify when slid, against 41 to 44, and 307 to 535 exceptions stay unexplained. By tape trades it is 4 to 10 pieces and 283 to 496 exceptions. The fall is not mostly chance.
- **By seconds** the slid counts (399 to 460 | 394 to 410 | 370 to 375) lie close to the real ones on the first two trade days. Little is shown there.

**Why "explained" is too strong.** An exception counts as moved when ANY one qualifying piece moves it, and with over 40 pieces almost every exception meets one. I counted the other side, which the program does not write: the trades the base has RIGHT that at least one qualifying piece turns the wrong way.

| Ticks | base right | turned away, stored pieces | turned away, every reading |
|---|---|---|---|
| 2023-10-02 | 657 | 277 | 590 |
| 2023-10-03 | 697 | 265 | 622 |
| 2023-10-17 | 630 | 299 | 535 |

Tape trades are alike: 588 of 640 | 593 of 673 | 536 of 627. So 6 | 16 | 18 means "some piece leans the right way for it", not "the stack calls it". What the pieces give TOGETHER is not counted yet.

**What was missed is useful for START's pre-birth readings.** H-11's record says none of the 20-second exhaustion line's readings is among the 109. With every reading laid, several are: its side and change at the tick before the start and at the hump the trade began in (ticks, up), and its change at the end of the trade before (ticks and tape trades). Also new: the bid and ask run directions, the 20-second flow, how the trade before ended, and the gap since it. They still speak to how LONG a trade lasts, not to when one starts.

## 5. Trade day 2023-10-18

`plan` refuses each day by name before anything is opened, and takes only the three trade days together. Builder 966 reports its 6 plan checks passed, the refusal among them. I did not run them again, and I opened nothing of that trade day.

## Open after this read

1. **The one file, main session's to write:** ST-03 and H-11 opened under the named fault, with both counts, the turned-away counts beside them, and the exhaustion-line sentence corrected. Part A's ST-03 places rest on the stored list and should say so.
2. **Builder 966:** the three wordings of section 2 (points 1 to 3). No figure changes.
3. **Before ST-03's pieces are used in a plan:** a count of what they do together on each trade, found on one trade day and tried on the others. Any-one-piece is not a rule a decider can follow.
4. **For Greg:** whether the plan may take the stored program's start and side as its own start. The tables rest on that.

Part B was not read. Tool calls for this read: Bash 8, and this hand-back. The run so far: Bash 60, Read 1, plus 2 refused, against 50. Nothing in any repository or working copy was changed; my scripts are `p1.py`, `p2.py` and `p3.py` in `/tmp/claude-0/s/586082708822/scratchpad/r920/`.

