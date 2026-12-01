# Reviewer run 912 (Opus): ticket 48, the one read

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 2

# Reviewer run 912 (Opus): ticket 48, the one read

Working copy: /home/user/wt/r912 (detached at `e8f407a`, from FETCH_HEAD of `ccr-b719bb19-vz3udq`). I read each commit with `git show` and the code as it stands at that tip. No commit on my list was taken back or deleted. `1ed9183` (ticket 50 P8, not on my list) changed research_split, research_changes and research_together after their own commits, so the tip lines below include it. No pytest was run and no line was put back, because the brief allows light commands only. Nothing of trade day 2023-10-18 was opened. I ran one light measurement on 2023-10-02 (item K4 below).

## Answer first: what each reading the programs call "known at its tick" reads (K1 to K11)

- **K1. Readings at a trade's start tick (P13).** `research_combine.py:327-328` reads `idx = searchsorted(gp, onset position)`, which is the start tick's own row. A change column uses the gated tick before it: `research_sheet.py:196` puts each asked-for tick and the gated tick before it into `gp`. Nothing later is read.
- **K2. Each CX rule over a tick pair.** `research_combine.py:280-282` builds the pairs (gated tick before, start tick). `research_rules32.py:213-218` calls `rb.confirmation(rule, rows[p], rows[q])` on those two rows. `raw_rows` (:182-205) reads only those positions. Nothing later is read.
- **K3. A rule's saying in the platform's own table at the start tick (a5e074b).** `research_rules32.py:240-266` (`says_at`) reads the stored rules-say row at the start position. The table sits in `afterwards/rules-say` (`research_combine.py:315-318`). The lines that would show the rules-say table's own `armed`, `fires` and `closes` read nothing after their row are in rules_say.py. I was not given them, so this one is not shown.
- **K4. The tape's speed, "the line's read at or before the start" (68e74fd).** This one reads later than its tick.
  - `research_combine.py:185` is `a = max(searchsorted(at, onset_received_ns, "right") - 1, 0)`. It places by moment only, with no tape position.
  - Measured on 2023-10-02 (light python over the line-20s file and program-trades): on 26 of 1,794 trades, the read it takes sits at the start's nanosecond with a tape position after the start tick. For 0 trades was there no read at or before the start.
  - I used program-trades' `onset_received_ns`. The code uses the arcs file's field of the same name, and I assumed the two are the same.
  - Compare `research_prebirth.py:101-109` (`Reads.before`), which limits by position at the same moment.
  - The word as well as the value: `value_thirds` (`research_combine.py:163-173`, called at :193) places each trade's speed among every trade of that direction on the trade day, later trades included. So the low/middle/high word of an early trade depends on later trades. This is the point reviewer 471 raised for prebirth's amount (471 report :137). Here the word is not named "known only afterwards".
- **K5. The line's early movement (68e74fd).**
  - `research_combine.py:186-188` reads the 10 line reads after the start. It is named as such in its disposition ("read over the first 10 reads of the line after the start, not at the start tick").
  - The combine outputs are stated for `afterwards/combine/` (:28, :77-78).
  - Its word is also placed among the day's trades (:193).
- **K6. Readings at a mark while a trade is open (P14, 5baa088).**
  - At the mark tick: `research_combine.py:775-778` sets `idx` to the mark position, and `readings_at` gives the mark tick and the tick before it. Nothing later is read.
  - Seconds, tape trades and the move since the start (the values, :772-790) run from the start to the mark. Nothing later is read.
  - Their words do read later: `row[SECONDS_AT]` :780, `row[TAPE_SO_FAR]` :781 and the amount :791 go through `_thirds_by_value` (:720-726). That places each value among all trades open at that mark on the trade day, later trades included.
- **K7. Pre-birth (V2, V3, V6).**
  - The base is read at `research_prebirth.py:177` through `Reads.before` (:101-109): strictly before the start tick, by moment and then by position.
  - The other moments use `at_before` (:97-99).
  - The stretch is `lo, hi = last[k-1] + 1, first[k]` (:265). Its pieces are `cum[hi] - cum[lo]` with `_cum` = `[0] + cumsum` (`research_rules_pieces.py:134-135`), so the read covers ticks lo to hi-1, and hi-1 is the tick before the start. V6 writes that index (:269).
  - The amount among earlier trades (:239-245) is built from trades that came before, by list order. The line that sorts `lines` by start was not located for me.
- **K8. The day-placed amount (V3, 06c41e8).** It is now named "known only afterwards" (`research_prebirth.py:58`), and `readings(before_only=True)` leaves it out (:285-286), which is how prebirth_combine calls it (:56, :196).
  - `laying()` at `research_prebirth.py:303` still calls `readings(l)` with the default `before_only=False`.
  - So `"... | amount placed among the day's trades, known only afterwards"` is laid in `research-prebirth-laid.csv` and `research-prebirth-lean.csv` (:359-360), side by side with the before-the-start readings. It can carry a "yes" there.
  - The column also stands in `research-prebirth-trades-<day>.csv` (:357).
- **K9. Exhaustion by mark (V5, 2805bd1).**
  - The state at the mark is `c[i]` with `i = a + m` (`research_exhaustion_hold.py:131-134`). Nothing later is read.
  - The new file writes `known_at_the_tick="yes: the state at the mark and the quote's next change from that tick"` (:244). Two parts of that row are not known at the mark:
    - The quote's next change comes from `after.best_*.next_change_direction` (:144; `research_tick_reads.py:64-79`, whose own head at :5 says "known only afterwards").
    - The groups "a hold piece of the 32 on its side" and "no hold piece" (:136-141) come from `hold32` (:218), which is `hold_on_its_side_while_open`. That is any hold piece in the first, middle or last part of the whole trade (`research_rules_pieces.py:262-266`).
  - Concrete case: a trade open at mark 100 whose only hold piece speaks at tick a+500 is counted at mark 100 in "a hold piece of the 32 on its side".
- **K10. Fires with no trade open (V7, fe7b9f2).** The dipole and the line are read at the fire's own tick (`research_uncovered_fires.py:82-83`). The quote's next change is named "known only afterwards" in HEAD (:29-33).
- **K11. The step lines (R0, R6, ticket 50).**
  - The values laid in play are checked by `key_is_not_later` (`root/research_steps.py:174-182`) and the LEAKAGE needs at :244, :527 and :532 (the row is received no later than the step).
  - research_split skips `after.` columns (:80). research_changes skips them (:83) and reads the change from the same move's step before (:79).
  - research_together: its docstring says only `after.steps_left` is read. I did not find the line that leaves the other `after.` columns out (grep for `AFTER` in that file found nothing). Not located.

## Commit by commit

**Builder 470's V2 to V7 (these answer reviewer 471's open points at 471 :151-155 and :209-215)**

- **3743df4 (V2)**
  - `research_prebirth_combine.py:171-180`, `base_alone`: for each cell it counts the base alone over the same trades the reading is laid on (CANNOT and NOT_LAID left out). `lay` (:191-192) skips cells with those two values.
  - Check: test_research_prebirth_combine.py:78 onward recounts `bf` and `bh` with its own helper. Where the reading is not stored on the laid-on day, `bh` is not recounted (`rd not in pieces[b] or`).
  - The movement word (`movement`, :155-161) compares shortest against longest only (`cell[0]*base[2]` against `cell[2]*base[0]`). The middle third is in the counts columns and not in the word. Case: a cell of 5|20|5 against a base of 10|0|10 gives "no move".
  - A skipped CANNOT or NOT_LAID cell writes no line in the six-pairs or second-pieces files. I did not find where the number of trades left out that way is written.
  - 471 :211 also asked to "check `qualifies` against the six-pair file". `qualifies` (:218-221) gives "yes" when every pair has at least one SAME cell and no OTHER cell, so FEW and NO_MOVE cells do not block it. The six-pair row (:302) wants SAME in that cell on all six pairs. No check in this commit sets the two side by side.
- **2805bd1 (V5)**
  - CIRCLE and PARTS_NOTE are added (:52-55). The READ-FIRST is written (:248). The receipt carries both. States, exit and quote files have `parts_are_known_only_afterwards="yes"`. There is a new quote-by-mark file (:243-246). For the `known_at_the_tick` label, see K9.
  - The check (test_research_exhaustion_hold.py:147-148) uses `mine[w] >= plain[w]` and a difference no larger than the trades with no end. It is an inequality, not equality with the plain read. The older check at :66-67 has the same form.
- **fe7b9f2 (V7)**
  - A buy+sell fire is now one line with side `buy+sell` (`research_uncovered_fires.py:66`). It is counted in its own column (:159-161, :188).
  - It is left out of base B (:146 takes only lines whose side is "buy" or "sell") and out of base C (:153, `buy & ~sell`).
  - The check (test :134-147) recounts the with/against counts against the lines. This answers 471 :194.
- **c015414 (V6)**
  - Adds `stretch_first_tick_index` and `stretch_last_tick_index` (`research_prebirth.py:262`, :269). The check (test_research_prebirth.py:179-196) holds the last index to `start - 1` for every trade with a stretch, and asserts more than 50 such trades.
  - The check holds the written index. The pieces read at :272 use the same lo and hi, through an exclusive prefix (K7). This answers 471 :215.
- **06c41e8 (V3):** see K8. The check (test_research_prebirth.py:172-176) tests `readings(..., before_only=True)` and does not test `laying()`. This is the point of 471 :212.
- **c564d0a (V4)**
  - Five trades a value as a floor: `research_prebirth.py:333`, `research_pieces_joined.py:131`, `research_exhaustion_hold.py:195`, `research_uncovered_fires.py:121` and :167, plus `research_prebirth_combine.py:157` (added with V2's movement).
  - What the code does: each compares the cell's TOTAL with 5 × the number of values.
  - What the notes say: "fewer than five trades for each of its values" (`research_tick_reads.py:22-23`, prebirth :59-60). The bracketed part ("two values need ten trades") matches the code; the main wording does not.
  - Case: in the prebirth lean, with "against" = direction (two values), counts 9|1 total 10 and are not "too few to say", although one value holds 1.
  - This answers 471 :180 and :213 by the total.

**The rest, oldest first by the list's dates**

- **b8627df (ticket 50, lay_against)**
  - `lay_against.py:63-77`: two passes. A trade of a with no signal rule takes only a row of b with none. Then every trade left is paired as before.
  - Not a known-at-tick reading. Each row of a still gets a line (the loop after it runs over every row of a).
- **6e766e0 and ce052da (ticket 50, research_split)**
  - `after.` columns are skipped (:80).
  - A group is written only `if on and ended` (:112). A cell, or a base reading inside a cell, whose lines all went on or all ended writes no group and no line in this file.
  - Slides are `np.roll` over the group's lines, each with its own count and marked when equal to the real results (:136-142).
  - Pairs are made only from 10 lines up (:143). A smaller group lists its columns as not paired, with the reason (:162-165).
  - `amounts[name]` is built in `order` (:73, :86-89) and indexed by `lines` position (:126). Whether `rr.read` returns lines in that same order is in research_read, which was not located for me.
- **22bad00 (ticket 50, research_changes)**
  - The change is read from the same move's step before (:79). A later step with no step before in the stretch is listed (:80, :142, :177).
  - The outcome comes from `after.steps_left` (:75): a move left "apart" is in no cell (:114).
- **6391084 (ticket 50, research_together)**
  - `_take` (:35-55) takes, at each turn, the column that leaves the fewest lines on the wrong side (first in table order on a tie, :49).
  - The slides are taken the same way (:86).
  - The console print gives a min..max over the slides (:119). The per-slide counts go to the JSON, as its docstring says. I did not open the JSON.
- **724c0a3 (R0)**
  - `root/research_steps.py:233-234`: the line that sent a read with no place on the tape to "not placed" (`kp_empty`) was removed. Such a read is now placed by `placing_tick` (:159-171) with place -1, which is the first tick at or after its nanosecond.
  - The check `key_is_not_later` (:174-182) compares the same -1 (`kp <= pos`). So when such a read shares a nanosecond with ticks, it is laid at the first of them and the check cannot tell it apart.
  - The comment names the feeder's own rule (`feed_rows.py:210`), which was not located for me. I did not measure whether any placeless read shares a ticked nanosecond.
- **58e91ca (R6)**
  - One walk of the rows gate (:~540-553 of the diff; tip :521-532 with the rows LEAKAGE need at :527 and :532).
  - `Counts` counts word and flag columns by stored value, with "still going" counted in tables of its own.
  - Scale columns are given no table ("columns_along_a_scale_not_tabled"). Their values stand on the lines.
  - No cap and no cut-off in the lines I read.
- **3083702 (P13)**
  - `base_findings` (`research_combine.py:371-396`): the lean is shortest against longest only (:386). Exceptions are taken only from the end thirds (:392), so a middle-third trade is never an exception.
  - `second_pieces` sorts by `moved` (:437). `first_twenty` (:439) and `other20` (:442) keep 20 (LISTED, :75). The full `ordered` is returned.
  - `lay_order` (:460) lays on another trade day only the first twenty and the 32 block. A reading in place 21 or later of the other block is never counted on another day.
  - Each line carries `rank_found`.
- **68e74fd (P13):** see K4 and K5. Length in three measures in `_trades` (:122-161).
- **c037782 (P13)**
  - The CX rules go through the platform's own function on the tick pair (K2).
  - `_term_reading` (`research_rules32.py:62-84`) marks `t.` terms as "no stored reading" (NO_BOUNDARY, :41).
  - `never_holds` (`research_combine.py:398-405`): a rule with only "not" is listed with its words and no place.
- **5baa088 (P14)**
  - See K6.
  - `combine_take` (:821-904) picks the next piece by the fewest on the wrong side, the 32 list first (:883-886). Per depth, only the next four of each block are written (:887). The other scored candidates' counts are not written.
  - `_lean_cells` (:921): on a tie the lean goes to the first result word, so in `lay_one` a line of a tied cell counts as right when its result is the first word.
  - Rows with no result are counted (`left_out_for_no_result`).
- **b22f856 (P15)**
  - Length in ticks is over the rows gate (:147-150).
  - The marks are placed over ALL stored rows (`_daily_rows`, :740-741, :751). A mark row that is not a gated tick is counted out (:756-757), and so is a mark row past the end of the daily file.
  - So `third_by_ticks` (gated ticks) and the mark / `PROGRAM_RESULT` "twice the mark" (:795, all rows) count ticks two ways. Both stand; neither is named beside the other.
  - `sided_list` (:227-252) names where each buyward side is read from, and gives `NOT_SAID` otherwise.
- **675059d:** `research_sheet.py:1004-1005` prints named groups only if present. Not a reading.
- **448682f:** read by reviewer 471 (471 report :62-66). Not read again.
- **9bbfe1a:** read by 471 (:68-75). Not read again.
- **cc27361:** read by 471 (:77-80). Not read again.
- **9615201**
  - The rules_coverage part was read by 471 (:82-86).
  - The tail-reads part has only its check count at 471 :59. I read its head: `research_tail_reads.py:1-19` holds whole-trade readings (the tail up to the picture's last read, and the hump at the end) taken from `afterwards/` files.
  - The tail line "moves 1.0 or more" (`MOVE`) is the recorded scratch read's figure.
- **4b77cfb (P5):** read by 471 (:110-119). Not read again.
- **a5e074b (P6)**
  - Names are changed to "worked over this tick and the tick before it" (`research_rules32.py:33-40`), which answers 471 :94.
  - The platform's own table is laid (K3).
  - `research_read32.py` writes the bases that were not read (`bases_missing`, `research-read32-bases-not-read.csv`), which answers 471 :96.
  - `research_sheet.py:725-728` sets aside an outside column in `lay_groups`, and :779-781 refuses an old groups file that names one. This answers 471 :66.
- **e38ae66 (P7):** `--rules-say` passed through (`research_combine.py:658`, :670). Nothing else.
- **d3921b3 (P8):** read by 471 (:121-127). Not read again.
- **9867ec9 (P9):** read by 471 (:129-145, :171-177). Not read again.

## Speculation (labelled)

- The 26 trades in K4 may be trades whose start tick shares its nanosecond with later prints. Then the "speed" includes the start trade itself and the prints after it.
- The rules-say table in `afterwards/` may be made by a causal engine, which would make K3 a reading at its tick. Not shown.

## Beyond the ticket

- `research_prebirth_combine.py:312-327` makes a third piece only for second pieces that "lean the same way on all six pairs". That uses the carry to other trade days as a gate. Process step 11 says the carry is counted "never to disqualify". This is P10 code and not on my list.

## Open after this read

**For the builder:**
- `research_prebirth.py:303`: `laying()` calls `readings(l)` with `before_only` left at False, so the day-placed amount ("known only afterwards") is laid and can say "yes" in research-prebirth-laid.csv and research-prebirth-lean.csv (:359-360).
- `research_combine.py:185`: the start read is placed by moment only (26 of 1,794 on 2023-10-02 lie after the start tick). `research_combine.py:193` and :780-781, :791: the words are placed among the whole trade day's trades and are not named known only afterwards.
- `research_exhaustion_hold.py:244`: `known_at_the_tick="yes"` is written on rows whose quote result is an `after.` column (:144). Their group is set by hold pieces over the whole trade (:218 → `research_rules_pieces.py:262-266`).
- `research_prebirth.py:59-60`, `research_tick_reads.py:22-23`: the floor note says "five for each of its values". The code at prebirth :333, pieces_joined :131, exhaustion_hold :195, uncovered_fires :121 and :167, and prebirth_combine :157 compares the cell total.
- test_research_exhaustion_hold.py:147-148 (and :66-67): inequalities in place of equality with the plain read.
- `research_prebirth_combine.py:218-221` against :302: `qualifies` and the six-pair row use two different rules. No check lays them side by side (471 :211).
- `research_prebirth_combine.py:191-192`: the trades of skipped CANNOT and NOT_LAID cells are not counted in any written line that I found.
- `research_prebirth_combine.py:159-161`, `research_combine.py:386` and :392: the middle third is not in the movement word, the lean or the exceptions.
- `research_combine.py:439`, :442, :460: only the first twenty of the other block are laid on other trade days. `research_combine.py:887`: only the next four candidates per block are written. `research_combine.py:921`: a tie leans to the first result word.
- `research_split.py:112`: a group whose lines hold one result writes no line.
- `research_combine.py:740-741` against :147-150: mark ticks counted over all rows, length ticks over the gate. Neither is named beside the other.

**For the main session:**
- These lines were not located for me:
  - rules_say.py (whether `armed`, `fires` and `closes` read nothing after their row: K3);
  - `feed_rows.py:210` (the -1 place rule `research_steps.py:233` leans on);
  - the order of `rr.read`'s lines against `research_split.py:73`;
  - the line in research_together that leaves `after.` columns other than steps_left out;
  - where prebirth's `lines` are sorted by start.
- No check file was run and no line was put back (the brief bars pytest).
- Whether any read with no tape place shares a ticked nanosecond (R0) needs a whole-trade-day pass. That is yours, if wanted.

**What code cannot hold:**
- Inside one nanosecond, the only order is the tape position.
- A read with no tape position has only the -1 rule, and the placing and the leakage check both use it.
- Whether the rules-say table is causal depends on the engine that made it.

## Limits (run-0912.json)

- **Tool calls:** 37 of 50 (Read 10, Grep 3, Bash 23, SubagentHandback 1).
- **Model calls:** about 37 of 50.
- **Sub-agents:** 0 of 0.
- **Graph writes:** 0 of 0.
- **Tokens:** the harness total is not visible to me (limit 700,000).
- **Wall clock:** not measured (limit 5,400 s).

I am keeping the working copy /home/user/wt/r912, because builder 916's programs reach me by message in this same run.

## Hand-back 2 of 2

# Reviewer run 912 (Opus): ticket 48, the one read of builder 916's programs

I read the three programs at `31bab63` in /home/user/wt/r912. `git checkout --detach FETCH_HEAD` failed inside the worktree ("invalid reference: FETCH_HEAD"), so I moved the worktree with `git switch --detach 31bab63`. No pytest was run and no line was put back. I ran one light measurement on 2023-10-02, given under kind 1 below. Nothing of trade day 2023-10-18 was opened.

## Answer first
- Most of L1's readings read nothing later than the tick before the start. The lines for each are listed below.
- Three things in L1 do read later:
  - **The line's key.** Each line sits at the tick before a historic trade's start and carries `trade_side`. Its own/other words read that side. So the line's presence and its side tell of the trade that starts at the NEXT row.
  - **The time to the next settlement window's start.** It is the received time of a later row.
  - **The column names** of the resting-facts kinds, the facts' values and the MBO combinations are taken from the whole trade day. Only names come from later rows, not values.
- No L1 file carries a word placed among the trade day's trades. The low/middle/high placing is in L2 only: `_thirds_codes`, called at `research_layers_laid.py:238`.

## L1, `tools/decider/research_layers.py` (472080f): each reading and what it reads

**The tick**
- `trade_ticks` :340-349 sets `tick = first - 1`, with `first = searchsorted(pos, onset_position_on_tape)`. That is the row just before the onset row.
- `tick_is_trade_day_row` (:389) says whether that row is a trade day row.
- Trades with no row before the start are set aside with a reason (:556-558) and named in the receipt.

**(a) The book**
- `book_at` :254-269 takes the last stored picture with `picture_position <= pos[tick]` (`Pictures.last_at_or_before` :232-241). It carries that picture through the rows `start .. tick` (:267).
- Ages are counted from the tick row's own clocks (:272-297).
- `book_matches_the_row_totals` compares with `R[...][tick]` (:563-565).
- Nothing in these lines reads past the tick.

**(b) MBO messages**
- `mbo_lines` :367-377 counts the rows `lo .. hi`, with `hi = tick`.
- The spans come from `span_bounds` :352-364. The seconds spans search `recv[:tick+1]`. The tick spans run `tick - n + 1 .. tick`. The "since the trade before ended" span starts at `prev_end + 1`, and only when `prev_end < tick`.
- The codes come from `Ctx.combos` (:313-315), the set of (action, side, where, what_happened) over the whole trade day. Only combinations with a count above zero are written, so later rows give names only.

**(c) The calculations**
- `calc-* | at the tick` reads `arr[tick]` (:400-404).
- `change over <span>` is `arr[hi] - arr[lo-1]` (:405-416).
- The own/other words for the quote runs and turn peaks are read at `[tick]` (:417-424) and are said against `t["side"]`, the trade's own side (see the key point under kind 2).
- The resting facts are the last line with `known_position <= pos[tick]` (:426-434).
- The fact counts take lines with `known_position` between `pos[lo]` and `pos[hi]` (:436-445).
- Column names from the whole trade day: `kinds = sorted(set(rf["about"]))` (:428) and `values = sorted(set(f["fact"]))` (:440). A kind first seen later in the trade day gets a column whose value is None, or a count of 0, at earlier ticks.

**(d) The clock and the calendar**
- `clock_and_calendar` :455-470 reads the tick row's own received and exchange times, the trade day's date, and `in_settlement_window[tick]`. These read nothing later.
- The two settlement-window distances are kind 1, below.

**(e) Outside columns that change inside the trade day**
- The value is the tick row's own value: `vals[c][tick]` (:510).
- The change since the trade before ended uses `prev_end` when it is `< tick`. The change over 60 seconds uses `j60` from `recv[:tick+1]` (:503-504).
- `read_rows_at` :480-497 reads those row indexes only.
- I did not find, in L1's code, the check that each column's own `known_from_ns` is at or before the tick. The docstring (:31-32) says it is in the check file, which I did not read.

**The key and the side**
- Every line carries `trade`, `onset_position_on_tape` and `trade_side` (:387).
- The own/other words read `t["side"]` (:419, :424).
- The tick is the row before the start, but the trade and its side become known only at the start row. A line beside the rows at the tick therefore says "a historic trade on this side starts at the next row".

**The three kinds the builder names as not proved by its cut**
1. **The settlement window's times.**
   - `build` :550-551 reads `in_settlement_window` and `received_time_ns` over every stored row of the trade day. `_runs` :326-337 turns each run of flagged rows into (the first flagged row's received time, the last flagged row's received time).
   - `calendar_seconds_to_the_settlement_window_start` (:466-468) is `min(start > r) - r`. That start is a later row's received time, not the schedule.
   - Measured on 2023-10-02: one run, from 14:28:00.000548 to 14:29:59.999367 ET, 22,335 rows. So the "start" read is the first message received 548 µs after 14:28:00.
   - `..._since_the_settlement_window_end` (`max(end < r)`) is the last flagged row before the tick. At the tick it is known only by a row after that one.
2. **`trade_before_had_ended_by_the_tick`** (:390).
   - It is `prev_end < tick`, where `prev_end` is the trade before's end row from its stored `end_position_on_tape` or `end_received_ns` (:346-347).
   - Where the end is after the tick, the stored end is a later fact, but the code uses it only for the comparison: the value is False, the stretch is empty (:356), and `gap_seconds` is None (:398).
   - An end exactly at the tick row also gives False, because `<` is strict.
3. **The stands-once outside columns.**
   - Each is read at the tick row (`vals[c][tick]`, :508-509).
   - `constant_proof` :584-597 counts the distinct values over the trade day's own rows and over every stored row, and writes both counts in the receipt (:640, not made on a part run).
   - The value at the tick is the row's own. If a column holds one value, that value appears at the first row too.

**Figures that cut or let a record fall away (Greg's rule of today)**
- :373: `np.maximum(sizes, 0)`. A message with no size (`_ints` fills it as -1, :84-88) adds 0 to `size`. How many such messages there are is not written.
- :398: `max(recv[tick] - end_received_ns, 0)` clips a negative gap to 0.
- :547 and :549: `--first-trades` cuts the trade list and the rows. The receipt carries `first_trades_only`.
- :193-196 (`Pictures._read` cache of 3): a cache only; nothing is dropped.
- :488: read in groups of 40 columns: batching only.
- :635: the column dictionary takes the columns of `wide[0]` only. Today every line of a trade day has the same keys, so nothing is missed. A line with a key the first line lacks would have no dictionary row.
- MBO combinations with a count of zero have no line. This is stated (:16-17).

## L2, `tools/decider/research_layers_laid.py` (a8b15f0, 31bab63)

- **:104-113 `select_cells`.** A cell is laid only if it has at least `LAID_MIN_TRADES` = 15 trades on EACH trade day, and its words on the three trade days are exactly {toward the shortest, toward the longest}.
  - Cells under 15 trades on any trade day are not laid, and neither are cells with "no move" or "too few to say" on a trade day.
  - The code I read writes no count of the cells not selected.
  - This is a figure that cuts the table (Greg's rule of today).
- **:238 `_thirds_codes`.** Each amount is placed in three equal groups among the trade day's trades of the direction, later trades included. The docstring says so (:17-18). The tables go to `--out`.
- **:310 floor.** Code 9 where `na < FLOOR` or `nb < FLOOR`, FLOOR = 5. This is per value count and matches its note. It is a figure that turns counts into "too few to say"; the counts themselves stand in the columns beside it.
- **31bab63, at the loop over `np.nonzero(tot)`.** A reading where no trade of the cell has a value is now written (value `none`, counts 0).
  - Where `tot` has some value, only the values with `tot > 0` are written. A label that none of the cell's trades holds still has no row.
- **:339 slides.** `np.roll(th[rows], max(int(len(rows) * shift_share), 1))`, each slide its own.
- **:247-251 and :254-269 constants and same facts.** Constant readings are listed. Readings identical on every trade are named `same_fact_as`. A reading constant on all three trade days is not compared for sameness (:258). Nothing is removed from the laid tables (docstring :29-32).
- **Middle third.** The cells' words come from `rpc.movement` (`research_prebirth_combine.py:155-161`, via `moves_word` :288), which compares shortest against longest only. This is the same point as M-list item (middle third not in the word).
- **:518** `--cells` (`only_cells`): a part-run cut.

## L3, `tools/decider/research_layers_guards.py` (25e3860)

- **:124 slides.** `shifts = [0.0] + [k/(slides+1) ...]` with `--slides 6` as the default. Each slide is its own count, and the docstring says a slide equal to the real results is marked so.
- **:81 own-fact check.** `if first not in w.columns: continue`. A book-totals and MBO pair whose first column is missing is skipped. No line and no count says so.
- **Slide counts.** Readings named `same_fact_as` are left out of the slide counts (docstring :24-26), and the number left out is written.
- **:118** `--cells`: a part-run cut.

## Speculation (labelled)
- On other trade days the settlement window's first row may come later than 548 µs. Then `calendar_seconds_to_the_settlement_window_start` would carry the market's message timing more than it does on 2023-10-02.

## Open after this read

**For the builder:**
- `research_layers.py:387`, :419 and :424: every L1 line carries the next row's trade start and `trade_side`, and own/other words said against it. Beside the rows at the tick before, this is the next row's fact.
- `research_layers.py:466-469` with :550-551 and :326-337: the start of the settlement window is the received time of a later row (14:28:00.000548 on 2023-10-02), not the schedule's time.
- `research_layers.py:373`: messages with no size are counted as size 0, and their number is not written.
- `research_layers.py:398`: a negative gap is clipped to 0.
- `research_layers.py:635`: the column dictionary is built from the first line's keys.
- `research_layers_laid.py:104-113`: the cells cut by `LAID_MIN_TRADES` = 15, or by their words, have no count or list written.
- `research_layers_laid.py` (31bab63's loop): labels with a zero total in a cell still have no row where the cell holds other values.
- `research_layers_guards.py:81`: a skipped pair writes no line and no count.

**For the main session:**
- The check files' results are not in. The `known_from_ns` check said to be in `test_research_layers.py` was not read by me.
- Whether a decider is ever handed L1's lines keyed at the tick before a historic start is yours to rule.

**What code cannot hold:**
- A stored schedule time for the settlement window is not in the daily files' columns I was shown. Only the per-row flag is, so the window's start can be read only from rows.

## Limits
- **Tool calls for the run:** Read 10, Grep 3, Bash 31, SubagentHandback 2 (46 of 50).
- **Sub-agents, graph writes:** 0 and 0.
- **Tokens and wall clock:** not visible to me.

I am keeping the working copy /home/user/wt/r912 in case more comes by message. Remove it with `git -C /home/user/Markets worktree remove /home/user/wt/r912` when nothing more is owed.
