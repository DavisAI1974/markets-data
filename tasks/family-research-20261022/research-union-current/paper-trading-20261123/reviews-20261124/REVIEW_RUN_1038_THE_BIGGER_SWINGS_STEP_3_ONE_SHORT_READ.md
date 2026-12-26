# Reviewer run 1038: the bigger swings, step 3 (one short read before the tables are placed)

Kept word for word from the run's own hand-back (the input of its hand-back call in its transcript, `transcripts/run-1038.jsonl.gz`). Plan: `run-plans/run-1038.json`; brief: `run-plans/briefs-s42-20261226/run-1038.md`. Read to Markets `d89d3c6`. Nothing below this line is the main session's.

---

# Reviewer run 1038: the bigger swings, step 3 (`root/swing_candidates.py`)

READ TO: Markets `d89d3c6` (the tip before and after the read), commits `18e0ab8` and `d89d3c6`. The tree also held an untracked `root/swing_rides.py`; it is not mine and I did not read it. Nothing was edited, committed, fetched or pulled. Nothing of trade day 2023-10-18 was opened. No AWS tool was used.

SHORT ANSWER TO THE MAIN QUESTION: one column marked "known at the candidate's tick" is made from later on the tape: `at.calc-research_columns.humps_begun_between_ticks`. I found no other. It comes from the known-at table, not from this program's own arithmetic. In my spot count of the 182 own columns nothing differed.

---

## MUST BE MENDED BEFORE THE TABLES ARE PLACED (one)

**A. `at.calc-research_columns.humps_begun_between_ticks` looks ahead.**
- **What the writer does.** `root/research_columns.py:153-158` describes it as "How many humps began at a moment with no tick AFTER this tick and BEFORE THE NEXT". Lines 165-180 fill it that way: a hump begun as trades left is counted on the last row received before its moment. The value on a row is therefore settled only when the next row arrives.
- **How it gets in.** `tools/kgraph/known_at.py:61` places every column of the layer at the tick except five prefixes (`leg__`, `bid_run__`, `ask_run__`, `hump__`, `hump_between_ticks__`). This count begins with none of them. Its `shown_by` cites `research_columns.py:104-114`, which covers the lines and the measure, not the count. `swing_candidates.py:160` takes the table's word, and `:443-444` tells the reader it is known at the tick.
- **Why it matters here.** A candidate made by "trades leaving" stands on exactly that last row. Its cell counts humps of the 20-second line that begin after the candidate and before the next row.
- **Measured from the stored 20-second line and the stored rows:**

| trade day | lines where the cell is filled | of them, the count holds at least one hump begun later than the candidate |
|---|---|---|
| 2023-10-02 | 2,243 (line20 2,133; line60 110) | 432 (381; 51) |
| 2023-10-03 | 2,267 (2,163; 104) | 480 (430; 50) |
| 2023-10-17 | 2,006 (1,911; 95) | 358 (321; 37) |

- **Every cell is affected, not only those.** A 1, or an empty cell on a 60-second candidate, also says that nothing more came before the next row. The cell is empty on every candidate made by a trade.
- **The check cannot see it.** `tests/root/test_swing_candidates.py:231-242` takes its expected columns from the same known-at table, and line 242 names only the five prefixes.
- **The mend.** Give the column its own `afterwards` entry in `known_at.py` (the source is a column named "tick" that is not one), make the three tables again, and have the check name the column.
- **BEYOND THIS STEP, for the main session.** The same `tick` entry places the column for whatever else uses the known-at table: `signal_packet.py`, `feed_rows.py`, `row_deciders.py` and others name the module. I did not trace whether the column reaches a decider's packet. Look at that before any run.

---

## The points

**1. THE CANDIDATES.**
- **A new price** (`:206-210`): every print whose price in whole steps differs from the print before, both ways, once each. The down side is the exact mirror. The trade day's first print is no candidate, since nothing stands before it. No finding.
- **A line came over** (`:269-276`): the `while` loop finds the hump's own first read. The hump number, side and read of ten humps were found again by my own count and all agreed.
- *A note* (`:271-274`): the loop goes by moment and side, not by the hump's number. Two humps of one line on the same side beginning in one nanosecond would both be given the first one's read. That happens on none of the three trade days (0 cases). Taking `ST.humps_of(values)[1][hump][0]` would remove the possibility. The guard on `:274` does not catch this case.

**2. KNOWN AT THE TICK, the program's own columns.**
- **The row.** For a trade it is that trade's own row (`:285`). For trades leaving it is the last row received up to the moment (`:283`). No candidate's row is received after its candidate on any of the three trade days. `row_shares_the_moment` is false on every such line (3,410, 3,449 and 3,070), so the "very nanosecond" case does not arise. The flag is enough for what is stored. If it were ever true, whether the row came before or after the leaving is not decided by the tape.
- **`read_at` and the lines' columns** (`:244-250`, `:322-341`): by place. For a trade, no read of a later print of the same nanosecond is taken. At a hump candidate the other line is read by the same key. No finding.
- **`fell_from_*` and `price_last_at_or_below`** (`:293-299`; `before` at `:221`): prints before the candidate only. No finding.
- **The four stretches** (`:317-346`): for `off20` and `off60` the first print and the row before are by place where a trade took the line off. Where trades leaving did, prints and rows after that moment are taken. The `20s` and `60s` stretches begin by the nanosecond at their far edge, as the lines' own formula does, and end by place at the candidate. No look-ahead.
- **Step 2's columns copied in** (`:300-305`): I agree with run 1037. Each of `low_price`, `low_position_on_tape` and `*_from_the_low` ends at the candidate's print (`swing_turns.py:306-323`).
- **SHOULD BE MENDED, B: the row of a trade does not yet show what the trade did to the book.**
  - The head says "what the tick did to the book is on the row" (`:19-20`). On all 40,937 candidates made by a trade (13,440, 14,281 and 13,216) the row is action `T`, "no change".
  - `book_totals.py:19-21` counts a fill on the later row where the book shows it. On 13,360, 14,215 and 13,037 of them, fills of that same exchange event are counted only on later rows, up to 3.5, 4.7 and 5.6 thousandths of a second after.
  - So at a new low `at.rows.best_bid`, its size and its orders are the book BEFORE the trade took from it. In a stretch the tape sums hold the candidate's own trade while `bid_filled` / `ask_filled` do not. The same shift sits at a stretch's beginning: fills of the trades just before it can fall inside it.
  - This is not a look-ahead. Unsaid, "sold 40, bid filled 12" would be read as something about the market. Say it at the head and in the text of the book columns (`:377-378`).
- **SHOULD BE MENDED, C: an off-side stretch that begins at the line's first read of the trade day is not marked.**
  - Its text (`:100`, `:375`) says "since the line was last on the candidate's side", but the line had never stood there.
  - Lines: 18 (line20) and 41 (line60) on 2023-10-02; 4 and 4 on 2023-10-03; 4 and 4 on 2023-10-17.
  - Step 2 marks the case only for a hump whose own first read is the trade day's first (`came_from`). Say it in the text or add a yes/no column.

**3. THE `at.` COLUMNS.**
- **Is the known-at table's word sound?** For all but the one column of A, on what I read and measured.
  - Read whole: `calcs/book_totals.py`, `info_measure.py`, and the line, measure and count parts of `research_columns.py` with `standing()` in `research_threads.py:157-169`. `standing()` goes by place on the tape, so `exhaustion_20s`, `dipole_60s` and the `info_` columns hold no later read.
  - For the other writers under `calcs/` I read only the `calculate` loops, not the bodies: each gives a tick's values inside the loop over the ticks.
  - The stored receipts of the 16 stored calculations of `root/calcs` carry the cut-off playback (every value the same with the tape cut at a tick), all "same as full run" on all three trade days. The stored rows of 2023-10-02 have their own playback, identical at four cuts. `calc-research_columns` HAS NO SUCH PLAYBACK, and the one leak is there.
  - Measured on every candidate of the three trade days: no `at.` received-time or `known_from_ns` column is later than the row, and no `at.` column whose name ends in `_position` or `position_on_tape` lies beyond the row.
- **Row order** (`:416-430`): sorting, reading by part and taking back gives the candidates' order. The check holds every layer's own `position_on_tape` to the candidates' rows (`test:245-246`). My 100 figures agreed.
- **SHOULD BE MENDED, D: `NOT_LAID` (`:129-141`) is not the whole of what is left out, and two statements are wrong.**
  - `:130-132` says the per-tick count of each facts layer IS laid. For `dipole-peaks-facts` it is not: `dipole_peak_facts_known` is placed afterwards, so only the position is laid from that layer.
  - `:136-137` says "the three count columns of dipole-peaks". There are four.
  - Left out and not said: the `calc-*-open-at-the-end` tables; `info-measure` (the twenty bought and twenty sold pieces and the pieces-with-buying and pieces-with-selling counts); `crypto-ng-tick-humps`; `research-threads` (moves, humps) and `research-trace`; `native-episodes`; `vendor-restatements`; the `trade-legs-6pm-to-8pm` tables; the `desktop` peak lives; the picture folders; everything in `afterwards/`. Some are rightly left out; each needs its line.
  - *A note:* for a "trades leaving" candidate, `at.calc-research_columns.exhaustion_20s` and `at.calc-flow_peak.*` stand at the ROW, before the line came over. They differ from `line20_value_at` on such a line, and rightly so. One sentence would save a misreading.
- *A note:* some `at.rows` columns are empty on every line of a trade day (8, 6 and 6), among them `best_bid_moved_from` and `best_bid_moved_to`. That follows from B for candidates made by a trade.

**4. THE BOOK OVER A STRETCH.**
- The totals are running sums from the trade day's first tick (`book_totals.py:10-13`). The difference of two rows is the amount counted on the rows after the first up to and including the last, with the shift of B. Never below zero for `bid_filled` in any of the four stretches.
- The empty cell where a stretch reaches back before the first tick is right (`:360`): what was done before the first tick is not in the totals.
- **SHOULD BE MENDED, E: the tape sums of such a stretch are not said for what they are.** They hold only what printed since the first tick, while `seconds` still says 20 or 60. Over the `20s` and `60s` stretches together that is 92, 26 and 53 stretches. The text of `OVER_TAPE` (`:107-115`) does not say it; only the book columns' text does.

**5. WHAT CAME.**
- For a new price (`:307-312`) it is the same measure as step 2's for a hump: the first print strictly beyond the low ends it, the furthest is the first print at the highest price before that, and the low is its own price. `steps_dipped_first` = 0 follows from that.
- `low_is_swing` and its two columns (`:313-316`): the swing whose origin stay holds the print. Agrees with my count.
- **SHOULD BE MENDED, F (text only), `:120`:** `seconds_to_the_furthest` is below zero on 1,482, 1,497 and 1,339 lines: trades leaving, price went no further, the furthest print is the one already standing. Step 2's text says this; here it is not said.

**6. WHAT IS READ, THE REFUSAL, FIXED SIZES.**
- It reads what it names. Every candidate's row is held to the rows gate (`:286`). `stored_rows` (`:174-178`) also reads places and times of rows outside the trade day; they serve only to find the row before a stretch, and there the book cell is empty.
- Trade day 2023-10-18 is refused at `:400`, before any path is built.
- No fixed count or time other than 20 and 60 seconds. The 48 at `:423` is columns read at a time and drops nothing.
- Nothing is pooled, averaged, ranked or cut. No line, pass mark, or right or wrong is drawn in the program, the receipt or the check.
- *A note:* `GROUPS` (`:65`) are fixed bands of steps in the receipt's count only. Each candidate keeps its amount in the table, and the text says they are "grouped only to be read".

**7. THE CHECK.**
- **A true second method:** the new prices; how far price went after a new price; the way in; the lines at the candidate by the merged walk and against stored per-tick columns; the tape sums of `20s` and `60s`; the row.
- **Not a second method:**
  - The `at.` list and the program both come from the known-at table (`test:226-243`). One mistake is in both, and that is finding A.
  - Humps and swings are held to `ST.humps` and `PS.swings`, the very functions the program calls (`test:178-196`, `:128-145`). That shows a true copy; the recount is step 2's and step 1's own check.
  - The first print of an off-side stretch uses the same rule in both (`test:316`, program `:343-346`).
- **SHOULD BE MENDED, G: own columns no test recounts:**
  - the 24 book columns of `over.off20` and of `over.off60` (48 columns), though their first row is the least simple step in the program (`:344`, `:346`);
  - 18 of the 24 book columns in each of `over.20s` and `over.60s` (6 are recounted);
  - of `over.off20` and `over.off60`: `seconds`, the three `prints_`, `steps_above_the_low_inside`, `steps_below_the_high_inside`;
  - `line20_seconds_off_this_side` and `line60_seconds_off_this_side`, except on a hump's own line;
  - for a new price: `low_position_on_tape`, `seconds_from_the_low`, `tape_trades_from_the_low`;
  - `trade_day`.
  - The values of the `at.` columns are recounted for about twenty columns; the rest rest on the shared take and on the place column of each layer.
  - My count in point 8 covers all of these own columns, on twenty lines.

**8. MY OWN SPOT COUNT.** Trade day 2023-10-17, `/home/user/out/r1038/c.py`: masks over whole arrays, no code of the program; step 1's stored swing table for the swing number, touch and size.
- **New price** (lines 10, 6703, 1272, 2704, 4033, 5464, 6764, 8195, 9565, 712): six up, four down. Line 10 is in the first minute; 6703 never broke and went 64 steps.
- **A line came over** (lines 9877, 13804, 11458, 10997, 11897, 11670, 15324, 15390, 15664, 15773): six on the 20-second line, four on the 60-second; six up, four down; six began by trades leaving, four by a trade. Line 9877 is in the first minute; 13804 and 11897 never broke (14 and 70 steps).
- **Own columns:** 182 a line, 3,640 figures: **3,640 agreed, 0 differed.** Seven of the 182 are the line's identity and were taken from the line (`trade_day`, `candidate`, `direction`, `line`, `hump`, `began_received_ns`, `began_by`), so 3,500 were counted anew. The hump's number and how it began were held apart from the stored line. For a candidate made by a trade the print's place was also taken from the line and held to its nanosecond.
- **`at.` columns**, five from five layers (`rows.best_bid_size`, `calc-flow_peak.peak_size`, `calc-quote_runs.bid_run_distance`, `calc-turn_peaks.run_size`, `calc-research_columns.info_flow`): **100 agreed, 0 differed.**
- The program run again at `d89d3c6` on 2023-10-17 gives the same table byte for byte as the one waiting to be placed (sha256 `0fe718a8...`).

## In one list
- MUST BE MENDED BEFORE THE TABLES ARE PLACED: A.
- Should be mended: B, C, D, E, F (what the texts say), G (what the check covers). The making for A will be done again anyway, and the texts travel in the receipt.
- Notes: the hump search at `:271`; the leaving candidate's `at.` lines at the row; the columns empty on every line; the bands of `GROUPS`.

## What I could not show
- That no other `tick` column looks ahead by reading every writer: beyond those named in point 3 I stand on the `calculate` loops, the playback receipts and the time and place measurement. A column that is neither a time nor a place, in a writer I did not read, is covered only by its playback.
- Whether `humps_begun_between_ticks` has reached any decider's packet.
- The program was run again on one trade day only. I did not run the check file; "11 of 11" and the red run are the main session's word.
- I counted book fills for the same exchange event, not order by order for the candidate's own trade.

## Against the limits
- Tool calls: 23 of 60, this hand-back included. Sub-agents: 0. Graph writes: 0. Tokens and wall clock I cannot read from here.
- Largest script of mine 1,642 MB, 3.7 s; the program's own run 1,416 MB, 16.0 s.
- MY OWN SLIPS: two short inline python reads (stored JSON receipts and one parquet's column names) ran without `/home/user/out/bin/peak` and without the heavy lock, though never measured. Several of my read-only file reads (no git in them) did not carry `GIT_OPTIONAL_LOCKS=0`. My first script ended with rc=1 on a layer with no placing entry (my script's fault); what I used from it had already printed.
- My scripts and outputs: `/home/user/out/r1038` (`a.py` to `d.py` with their `.txt`; `again/` is the program's second run and can be deleted).
