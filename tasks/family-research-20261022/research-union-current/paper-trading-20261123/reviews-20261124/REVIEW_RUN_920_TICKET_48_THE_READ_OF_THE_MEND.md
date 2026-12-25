# Reviewer run 920 (Opus), ticket 48: the read of the mend of the key fields

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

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
