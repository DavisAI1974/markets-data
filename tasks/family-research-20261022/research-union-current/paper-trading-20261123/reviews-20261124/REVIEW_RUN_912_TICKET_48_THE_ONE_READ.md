# Reviewer run 912 (Opus): ticket 48, the one read

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 10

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

## Hand-back 2 of 10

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

## Hand-back 3 of 10

# Reviewer run 912 (Opus): ticket 48, the one read of builder 916's START programs (1c49481, 1ddf62b, 400ac1d at 6b1b548)

I read the code with git alone: `git show 6b1b548:tools/decider/research_layers_moves.py` (saved to /tmp/claude-0/-home-user/91d0e58b-f0cd-5c6c-a648-da4a7ed200aa/scratchpad/m.py; line numbers below are that file's) and the diff of 1c49481. I added no working copy, did not touch /home/user/Markets' working tree, and ran no pytest. I read the check files' diffs only as their file sizes, not their content. For the field lists I used one grep of INVENTORY_OF_MARKERS_20261201.md. I opened nothing of 2023-10-18. Points are labelled Q1 to Q15, so they can go on to builder 916 as written.

## Answer first
- **Wrong label on a state.** The 20-second line's state is named "at the first step" (`STATES[1]`, :274), but its value is read at the tick before (:300).
- **Two hump readings are not shown to be "before the tick".**
  - The hump under way can be a hump that has already ended: the code walks back to an older hump on the same side and never checks its stored end (:135-138).
  - The hump before is shown to have ended only when no hump is under way (:144). Where one is under way it rests on the humps being stored in time order (:160).
- **The stored end of a hump is used once in the readings, not only in the check.** That one use (:144, `pr.hump_ended`) picks which hump the "hump before" is when the line reads 0 or has no value.
- **Some records fall away with no count written:**
  - the moves set aside (:449-450, :458);
  - the moves still open at the end of the trade day (:314-315);
  - the group counts in `log` (:399, only its length is returned);
  - T4 (`no_move_ticks`, :250-256, never called by `run_day`).
- **How a move ended is in its own file.** `research-moves-steps-<day>.parquet` holds it, but it is written into the same `--out` folder as the readings (:461).

## 1. The tick: each family of readings and the line that reads it

The tick itself:
- `rl.trade_ticks` sets `tick = first - 1`, where `first = searchsorted(pos, onset_position_on_tape)` and `onset_position_on_tape = first_step_position` (:58-59). So the tick is the stored row just before the first step's row.
- 1c49481 only splits `build` into `prepare` and `lines_for`. The diff shows the same reads (book_at, level_lines, the outside line, mbo_lines on `span_bounds`), with `extra_fn` and `key_extra` added after them.

Each family:
- **The book by level.** `book_at(R, pictures, tick)` takes the last picture at or before the tick's place, carried through the rows up to the tick (`research_layers.py`, as I read it at 31bab63, :254-269). Nothing later.
- **The MBO messages of the stretch before.** `mbo_lines` counts the rows from lo to tick (`research_layers.py` :367-377, `span_bounds` :352-364). Nothing later.
  - "Since the trade before ended" here means since the stored move before's FIRST STEP: `end_position_on_tape = first_step_position` (:59).
  - The "move before" is the move before in the file's stored order (`trade=i`, :57). I did not find whether research-moves is ordered by first step. If it is not, that span is often empty (prev_end >= tick), which reads nothing later.
- **The calculations.** `arr[tick]`, changes `arr[hi] - arr[lo-1]`, and facts by `known_position <= pos[tick]` (`research_layers.py` :400-445). Nothing later.
- **The clock.** The tick row's own times. Nothing later.
- **The calendar's settlement-window distances.** `calendar_seconds_to_the_settlement_window_start` is a later row's received time: on 2023-10-02 the window's first row is at 14:28:00.000548 ET (my last report). Unchanged here.
- **The outside columns.** `vals[c][tick]`, with changes from `prev_end` and `j60`, both before the tick. Nothing later.
- **The dipole and the 20-second line.** `r.before(onset_ns, onset_pos)` (:87) is the last read strictly before the first step, by moment and then by tape position (`research_prebirth.py:101-109`). A read with no tape place at the same moment is left out (`0 <= pos`). The value 20 or 60 seconds before is `min(r.at(m[i] - span), i)` (:95). Nothing later.
- **The 20-second flow (bought, sold, sum).** `r.v[w][i]` and `[i-1]` (:98-102). Nothing later.
- **The trade leg under way.** `pr.legs[...][tick]` (:105-107), the calc-leg_peaks row at the tick. `load_legs` aligns by row index after `slice(0, n)` (:76).
- **The 22 shape columns** (9 for the hump under way, 5 for the hump before, 8 crossings of zero):
  - Crossings of zero: the reads from `recv[lo]` to read i (:172-174). Nothing later.
  - Hump under way: see Q2.
  - Hump before: see Q3.

**What the key carries, and what is relative to direction.** Every line carries `move_kind`, `move_direction` and `move_number` (:179, :186). Every "own/other" word, and every word "relative to the move's direction", is said against `t["side"]`, which is the move's direction (:92, :106, :130).
- A move and its direction are known at the first step, not at the tick before.
- The docstring says the line is keyed at the first-step tick (:11, :186).
- A decider handed these lines at the tick before would be handed the next row's move and its direction.

## The points

- **Q1 (:274 against :300 and READ-FIRST item 2, :418).**
  - `STATES[1]` is "the 20-second line's side at the first step", and that string is written into `state_value` and `state_kind` rows.
  - The value is `prebirth | exhaustion 20s | at the tick before | side` (:300).
  - The READ-FIRST says "at the tick before".
- **Q2 (:133-138, the hump under way).**
  - The code takes the last hump with `began_received_ns <= m[i]`. Then, while that hump's side is not the line's present side, it walks back `j -= 1`, with no check of `ended_received_ns`.
  - Concrete case: if the last hump that began at or before the read is on the other side, the walk lands on an older hump on the line's side. That hump ended before the later one began. Its "ticks so far" (:153), "seconds so far" (:155) and "furthest read so far" (:150, :156) then run from that older hump's begin, across the other-side hump.
  - Of the hump's stored fields, the under-way branch uses `side`, `began_received_ns`, `how_it_began` and `began_on` only (:152-159). `furthest_flow`, `length_seconds`, `how_it_ended` and `ended_received_ns` do not reach it.
  - Whether `how_it_began` and `began_on` are fixed at the hump's begin was not located (they are fields of research-humps, inventory :266).
  - Whether the stored `side` words are "buy" and "sell" (`want`, :134) was not located. If they are not, the hump under way is "no" on every line.
- **Q3 (:160-166, the hump before).**
  - Where a hump is under way, `jb = h - 1` is the hump stored just before. Its `length_seconds`, `furthest_flow` and `how_it_ended` (:164) are whole-life fields.
  - The code does not check that hump's `ended_received_ns <= m[i]`. It has ended by the tick only if the humps are stored in time order and none overlaps.
  - Where none is under way (:144), `jb` comes from `pr.hump_ended`, the stored end (:198). That is a reading's use of the stored end.
  - `searchsorted` on `hump_ended` assumes the ends are sorted, with an open hump set to 2^62.
  - An end at exactly `m[i]` (`"right"`) counts as ended, though the read that ended the hump may lie at that same nanosecond after the first step's tape position.
- **Q4 (:148, :153).** `first = searchsorted(ctx.recv, began_received_ns)`. When the hump began at the tick's nanosecond but after the tick row, `ticks so far = tick - first + 1` is 0 or negative. :154 caps only the tape count (`min(first, tick)`).
- **Q5 (T3, :222-245; how "the same exchange event" is decided).**
  - It compares the stored rows' `exchange_event` column at the two steps' tape positions: `ev[searchsorted(pos, a)] == ev[searchsorted(pos, b)]` (:245). There is no check that the position was found.
  - The inventory lists both `exchange_event` and `ends_exchange_event` among the rows' columns (:14, :126). What values `exchange_event` holds (an event number, or a time) was not located. If it is a time or a kind word, two different events with equal values count as the same, and the counts would be long.
- **Q6 (:229-241, how a step's position is found).**
  - The second (third) step is the first row where `bid_run_moves`, `ask_run_moves` or `leg_steps` equals 2 (3) for a run start position (:232-234).
  - A count that goes from 1 to 3 in one row gives no "2" row. The second step is then None and `same` is None, so `groups_of` puts the move in "went on" (:316-320), not in the same-event group. The counts would be short.
  - The lookup `d.get(first_step_position, d.get(move_start_position))` (:241) tries a key from one field, then from another. A different run of the same kind whose start position equals this move's first step position would be taken first.
  - The 2023-10-02 counts (48 of 2,734, 36 of 2,856, 117 of 2,240) could be short or long by Q5 and Q6. I did not measure that (it needs a whole trade day).
  - research-moves stores `second_step_received_ns` (inventory :268). `step_table` does not set it beside its own second step as a check.
- **Q7 (:449-450, :458).** Set-aside moves and their reasons are collected and then only counted. No file holds them, and `run_day` writes no receipt; the counts are printed (:478).
- **Q8 (:313-315).** A move with `steps_in_all` None (still open at the end of the trade day) is in no group, as READ-FIRST item 5 says. How many there are, per trade day, kind and direction, is not written.
- **Q9 (:399, :411).** `log` holds the went-on, over and same-event counts for each day and group. Only `len(log)` is returned, so whether those counts reach a file depends on `lay.two_group_table`, which was not located for me.
- **Q10 (:250-256, :260-270).** `no_move_ticks` (T4) and `tape_pseudo_moves` are not called by `run_day` or `main`. T4's counts are not written by the run.
- **Q11 (:461).** `research-moves-steps-<day>.parquet` (how each move ended, its steps and the same-event flags: known only afterwards) is written into `--out`, the same folder as `research-layers-moves-<day>-part*.parquet` (the readings, :455-457). They are kept apart by file name only.
  - The laid tables are made against results and are also written into `--out`: `research-layers-start-laid.parquet`, `-start-own-facts.csv`, `-start-READ-FIRST.txt`, `-start-direction.parquet` and its READ-FIRST (:371-372, :403-409).
  - No wide, book or MBO line carries `steps_in_all`. `_extra` and `_key_extra` add kind, direction and number only.
- **Q12 (:299).** Where the book has no best on one side, `size_state` is decided with that side's size as 0. Both sides missing gives "equal".
- **Q13 (`lay_direction` :349-373, `lay_start` :376-411, against the research rules).**
  - Each trade day is its own `MoveDay`, and the groups are built per day (:360-363, :389).
  - Amounts in `lay_direction` are placed among ALL the kind's moves of the trade day (`R.Aall`, :364; docstring :350), later moves included. The direction table is research, written to `--out` (Q11).
  - "Six pairs", "the middle kept" and the codes all live in `lay.two_group_table`, which was not located for me.
  - `state_own_facts` (:326-346) names readings and drops none.
  - No ranking in these lines.
- **Q14 (figures that cut, under Greg's rule).**
  - `CHUNK = 2000` (:44) writes in parts and drops nothing.
  - `--first-of-each-kind` (:64-66, :441-442) is a part run.
  - What does let records fall away: Q7, Q8, Q9, Q10.
  - `step_table` records the second and third steps only (:231), by design of T3.
- **Q15 (trade day 2023-10-18).** `DAYS = rl.DAYS` (the three research trade days) is the default. `lay_start` and `lay_direction` loop over `DAYS` only.
  - `--days` takes any trade day (:473), and `run_day` opens `<rows-root>/<day>` (:439) with no refusal of 20231018.
  - Its daily files are not on this machine, so a run with `--days 20231018` would fail on the missing folder. Only that keeps it closed, not the code.

## Speculation (labelled)
- If the humps file stores one hump per side-run with no gaps, then the Q2 walk-back and Q3's unchecked end never happen on stored data. The code does not show that.

## Open after this read

**For the builder:**
- Q1 :274.
- Q2 :135-138.
- Q3 :160-164 and :144.
- Q4 :153.
- Q5 :245.
- Q6 :232-241.
- Q7 :449-458.
- Q8 :313-315.
- Q9 :399.
- Q10 :250-270.
- Q11 :461.
- Q12 :299.
- Q15 :473 and :439.
- Earlier, still standing on these lines: every line's key and own/other words carry the next row's move and direction (`research_layers.py` key, :186 here). The settlement-window start is read from a later row.

**For the main session:**
- What `exchange_event` holds.
- Whether research-moves is in first-step order.
- The humps' `side` words.
- Whether `how_it_began` and `began_on` are fixed at the hump's begin.
- `lay.two_group_table` (six pairs, middle, codes, counts).
- The check files' contents and results.
- Measuring Q5 and Q6 on 2023-10-02 needs a whole trade day's rows: that is yours.

**What code cannot hold:**
- Inside one nanosecond the only order is the tape position, and the stored hump ends carry a moment only.

## Limits
- **Tool calls for the run:** Read 11, Grep 3, Bash 34, SubagentHandback 3 (51). That is 1 over the plan's 50, on this third hand-back.
- **Sub-agents, graph writes:** 0 and 0.
- **Tokens and wall clock:** not visible to me.
- I have no working copy (removed by the main session). The scratch copy of the program is /tmp/claude-0/-home-user/91d0e58b-f0cd-5c6c-a648-da4a7ed200aa/scratchpad/m.py.

## Hand-back 4 of 10

# Reviewer run 912 (Opus): ticket 48, the read of builder 916's answer to Q1 to Q15 (a1c12f2, tip c0b9249)

I read with git alone: `git show a1c12f2`, `git show c0b9249:tools/decider/research_layers_moves.py` (saved as /tmp/claude-0/-home-user/91d0e58b-f0cd-5c6c-a648-da4a7ed200aa/scratchpad/m2.py; line numbers below are that file's), and the a1c12f2 diff of research_layers.py and research_layers_guards.py. I did not read the builder's hand-back file or /home/user/out/msgs/916-10.txt. I ran no pytest and no working copy.

## Not met

- **Q3, the hump before when no hump is under way (:187-189).** The code says the last hump begun "had ended" because the line's read is 0 or None. Nothing compares that with the hump's stored end; the code does not prove it.
  - The read is None when nothing traded in the 20 seconds (`Reads`, `research_prebirth.py`).
  - If a stored hump can run through a zero or empty read, its `length_seconds`, `furthest_flow` and `how_it_ended` (:212-213) are whole-life fields of a hump that had not ended by the tick.
  - The humps' definition was not located, so this is not settled either way.
- **Q11, files on the readings side that hold what is known afterwards.**
  - `lay_group_day` writes the per-group counts, made against how each move ended, to `<out>/groups/`, not to `afterwards/` (:561, :575-578).
  - `research-layers-moves-<day>-no-move-ticks.json` holds whole-trade-day counts of where moves' first steps fall. It sits in `<out>/` (:771).
  - The receipt `research-layers-moves-<day>-receipt.json` sits in `<out>/` (:785). It carries `second_step_moment_against_the_stored_one` and `moves_open_at_the_end`, both results of the moves.
- **Q15, functions that open a trade day's files with no refusal of their own.** `step_table` :267, `no_move_ticks` :328, `tape_pseudo_moves` :338, `load_moves` :56, `load_humps` :128 and `load_legs` :76.
  - In the program they are reached only through guarded paths: `run_day` :720 and `rl.prepare` (`research_layers.py:569`).
  - Called directly, any of them opens `<folder>/<day>` with 20231018 not refused.
  - `tape_pseudo_moves` is called from nowhere.
- **The two-step laying: where the merge can differ from one-call `lay_start`, by reading.**
  - `state_own_facts_merged` (:654-679) takes the per-day lowest and highest CODES of each word reading. Each trade day codes words from its own labels: in `lay_group_day`, `lay.Readings({day: D})` is built per day (:565). The one call codes words from labels joined over the three trade days (`research_layers_laid.py` `Readings`). So in the merge, code 1 can be one word on 2023-10-02 and another on 2023-10-03.
    - Concrete case: a word reading with labels [none, a] on one trade day and [none, b] on another, each one value inside a state. The merge names it "the state's own fact again ... on all three trade days". The one call sees two values and does not.
  - A reading that one trade day lacks: the merge tests it only on the days that have it (:666-675). The written text still says "on all three trade days" (:678). The comment at :655 ("a trade day lacks has the code of `none` there") is not what the code does.
  - `merge_counts`, `skeleton_of`, `counts_rows` and `two_group_table` are in research_layers_laid.py, which I was not given lines for. Whether the laid tables themselves are equal was not shown by reading. The main session's check is the proof.
- **S-A, change readings.** `prebirth | ... | change since the read before` (:102) is a word relative to the move's direction, with no tape-words reading beside it. Only the present `value` stands. Yet `columns_by_when_known` writes "the tape's own words stand beside every own/other reading" (:712).
- **The columns-by-when-known table (:705-715) lists the wide columns and the steps columns only.** The book and MBO files carry `move`, `move_direction` and `trade_side` in every line (`_key_extra` :228, and the L1 key). They are not listed.

## Met, each with its line

- **Q1.** `STATES` now say "at the tick before the first step" (:352).
  - Left over: the `_lay_start` docstring at :470 still says "at the first step".
  - Left over: READ-FIRST item 2 (:688) lists only bid larger | ask larger | equal, while `STATE_VALUES` (:353) has six values.
- **Q2.**
  - No walk back. The last hump begun is taken (:162). If its side is not the line's side, the answer is "no" with the reason (:166-167).
  - No stored end is read in `shape_for` (:151-225). `hump_ended` is gone from `prepare_moves` (:241-248).
  - "Yes" only where every read from the hump's beginning to read i is on its side (:176-180). A hump that has ended cannot give a "yes": the read that ends it would fail :177.
  - "Not decided inside one nanosecond" covers one case: a hump with no `began_position` that began at the tick row's own received nanosecond (:173-174). Its readings are then None and the line is counted.
  - A hump with `began_position` after the tick row gives "no" (:171-172).
  - Reads at the begin nanosecond but earlier on the tape than the hump's begin fall inside `a:i+1` (:176). Such a read on the other side gives "no", where "yes" might be right: the reading goes against the hump, never to a later read.
- **Q3, the rest.** `prove_humps_in_order` (:134-145) refuses to run on humps out of begin order, on a hump beginning before the one before ends, on an open hump that is not the last, and on side words other than buy and sell. With a hump under way, `jb = h - 1` (:208) has ended by the begin of h, which is at or before the read. No stored end reaches a reading.
- **Q4.** `first` comes from `began_position` (:195), at or before the tick row by :171. Where there is no position, it comes from a received time below the tick's, because :173 takes out an equal one. So "ticks so far" is 1 or more.
- **Q5 and Q6.**
  - Steps are counted "2 or more" and "3 or more" (:284).
  - One key for each kind (`STEP_KEY` :45, :297).
  - The row is proved found (`found` :287-291, :299-303).
  - The second step's moment is set beside the stored one (:304-306), and counted per kind (`step_agreement` :311-325) into the receipt.
  - The "0 differ of 2,856, 2,734 and 2,240" is the check's figure; I did not run it.
  - Still open: the value `exchange_event` holds (event number or time) was not located for me.
- **Q7.** `research-layers-moves-<day>-set-aside.csv` (:756-759).
- **Q8.** `afterwards/research-moves-open-at-the-end-<day>.csv` (:760-769).
- **Q9.** `afterwards/research-layers-start-groups.csv` (:502-506 one call, :635-639 merge).
- **Q10.** The no-move-ticks JSON (:770-771), but on the readings side (see Q11).
- **Q11, the rest.** In `afterwards/`: the steps table (:753), the open-at-the-end file (:764), and everything laid (:471, :444, :598).
- **Q12.** No best on a side is its own word, not 0 (:383-391).
- **Q15, the rest.** 20231018 is refused by name (`research_layers.py:70-76`) in:
  - `rl.prepare` :569 and `rl.run` :689;
  - guards :115;
  - laid :160 and :662;
  - moves `MoveDay` :365, `lay_group_day` :560, `lay_merge` :597 and `run_day` :720.
- **S-A.** The tape's words stand beside the own/other readings in:
  - the prebirth side (:101);
  - the leg's direction (:116);
  - the hump's side (:200, :212).
- **S-B.** The window distances now read the schedule, not rows.
  - `research_layers.py:468-471` computes the window from `root_calendar.SETTLE_FROM_EASTERN` and `SETTLE_TO_EASTERN` for the trade day's date.
  - :489-490 compare it with the tick's exchange time. Nothing later is read.
  - `_runs` (:339) is still defined. I found no use of `window_runs` at the tip.

## New since my last read
- Nothing new reads later than the tick before the first step.
- Nothing new falls away without a count. The "no" and "not decided" lines are written with their reasons (:182, :216).
- `run_day` writes a `verdict` word ("clean" or "NOT clean") into the receipt (:783).

## Open after this read

**For the builder:**
- Q3, :187-189.
- Q11, :561, :771 and :785.
- Q15, :56, :76, :128, :267, :328 and :338.
- The two-step own facts, :654-679 and :655.
- S-A, :102 and :712.
- The columns table, :705-715.
- Q1's left-overs, :470 and :688.

**For the main session:**
- The check that the two-step tables equal the one-call tables.
- What `exchange_event` holds.
- Whether a stored hump runs through a zero or empty read.

**What code cannot hold:**
- The order inside one nanosecond for a hump with no tape position.

## Limits
- Tool calls for the run: Read 12, Grep 3, Bash 36, SubagentHandback 4 (55). That is 5 over the plan's 50, all on the fourth message.
- No working copy is held.

## Hand-back 5 of 10

# Reviewer run 912 (Opus): ticket 48, the read of builder 916's U1 to U7 (15ce693)

**Before the T1 run:** in the T1 path (`run_day` and what it calls) I found nothing known afterwards on the readings side, and no record that falls away without a file. One case can still read later than the tick, at the begin nanosecond (U1). Line numbers below are from the 15ce693 diff (`git show 15ce693`). I read `916-11.txt` only for what U6 asked. No pytest was run.

## Not met
- **U1, almost all of it.**
  - **Met:** `prove_no_hump_runs_through_a_zero_read` runs in `prepare_moves`, before any line is made (diff +86). It checks every read strictly inside each hump's life (`lo = searchsorted(m, began, "right")`, `hi = searchsorted(m, ended, "left")`, diff +66-67) and refuses to run on an empty, zero or other-side read.
  - **Not covered:** reads at a hump's own begin nanosecond or end nanosecond are left out of the proof.
  - **The case:** the line's read before the first step is 0 or None and lies at the same nanosecond as the last hump's `began_received_ns`, earlier on the tape than the read that began it. Then the hump has begun and has not ended. Yet :187-189 take it as "the hump before". They write its whole-life `length_seconds`, `furthest_flow` and `how_it_ended` into the line, which reads later than the tick.
  - **What would close it:** the "had ended" branch should also require the read's moment to be after that hump's begin moment.
- **U3, the columns table (diff +406-408).**
  - Five files the run writes are not listed, nor their columns:
    - `research-layers-moves-<day>-set-aside.csv` (its 5 columns);
    - `research-layers-moves-<day>-receipt.json`;
    - `afterwards/research-layers-moves-<day>-receipt-afterwards.json`;
    - `afterwards/research-layers-moves-<day>-no-move-ticks.json`;
    - `columns-by-when-known.csv` itself.
  - The book columns are taken from `book[:1]`, the first book line of each part (diff +391). That holds only because every book line has the same keys.
- **U5, partly.**
  - **Not met:** `load_tapes` (:73-74) opens `crypto-ng-tick-tape-trades-<day>.parquet` and refuses nothing itself. In the run it is reached after `run_day`'s refusal (:720) and through `no_move_ticks`'s refusal.
  - **Also:** in `load_legs` the refusal stands above the docstring (diff +35), so the docstring is no longer the function's docstring.
  - **Met:** `load_moves`, `load_humps`, `step_table` and `no_move_ticks` each refuse 20231018 (diff +27, +51, +94, +102). `tape_pseudo_moves` is gone (diff -110 to -120).

## Met
- **U2.**
  - The change words now have tape-words columns (diff +43).
  - `own_other_columns` (diff +327-339) pairs every own/other column of the wide line: prebirth and shape sides, the leg's direction, the dipole and 20-second change words, and L1's `at the tick, own or other` beside its raw `at the tick`.
  - `prove_tape_words` raises if a pair is missing (diff +342-348). It runs when the columns table is written, which is after the reading files.
- **U4.** These are now in `afterwards/`: the steps table, open-at-the-end, no-move-ticks (diff +401), the new receipt-afterwards (diff +421-423), groups (diff +230, +261) and everything laid.
  - The receipt on the readings side no longer carries the second-step agreement, the open moves or T4 (diff +413-420).
  - I found no file left on the wrong side.
- **U6.** The `_lay_start` docstring now says "at the tick before the first step" (diff +216). READ-FIRST item 2 names all six values (diff +313).
- **U7.**
  - Both paths now join on labels: `own_fact_record` writes the per-day word and amount labels (diff +133-164), and `own_facts_merged` joins them (diff +167-201). The one call `state_own_facts` is the same function over the same records (diff +204-205).
  - A trade day that lacks a reading reads "none" in both paths, and the line says which days lack it.
  - By reading, the merge and the one call now give the same lines, provided `lay.Readings` built for one day gives the same per-day amount thirds and word labels as when built over three days. That part of research_layers_laid.py was not located for me.
  - Left over: the wording "on all three trade days" (diff +199) is written even when `lay_start` or `lay_merge` is given two trade days.

## Open after this read
- **For the builder:**
  - U1: the hump that begins at the read's own nanosecond, at :187-189 and diff +66.
  - U3: the files missing from the table, and `book[:1]`, at diff +391 and +406-408.
  - U5: `load_tapes` at :73, and the `load_legs` docstring.
  - U7: the "three trade days" wording at diff +199.
- **For the main session:** the check file and the equality check of the two-step laying.

Tool calls for the run: Read 14, Grep 3, Bash 38, SubagentHandback 5 (60). That is 10 over the plan's 50.

## Hand-back 6 of 10

# Reviewer run 912 (Opus): ticket 48, the read of builder 916's V1 to V4 (8c74b49)

**Before the T1 run:** No. With 8c74b49 I found nothing in the T1 path (`run_day` and what it calls) that reads later than the tick before the first step, puts what is known afterwards on the readings side, or lets a record fall away with no file. There is one limit of the stored data, not of the code, under V1. Line numbers below are from the 8c74b49 diff. I did not read `916-12.txt` and did not check the builder's 4, 2 and 2 counts. No pytest was run.

**V1: met.**
- The "had ended" branch now takes the last hump begun only where `r.m[i] > began_received_ns` (diff +213).
- Where the moments are equal, it takes `j - 1` (diff +215-217), or "not decided" where `j` is 0 (the else branch).
- `j - 1` had ended by the read: the order proof at load holds `ended(j-1) <= began(j) = m[i]`.
- Each case is flagged on the line (`shape | the last hump began at the read's own nanosecond`, diff +237), counted in the receipt (`moves_where_the_last_hump_began_at_the_reads_own_nanosecond`, diff +815 and +850), and has its own count function for the check (diff +257-271).
- What code cannot hold: when `ended(j-1)` equals `m[i]`, the stored end has a moment and no tape position. Whether that end lies before read i on the tape cannot be decided inside the nanosecond. The comment at diff +216 says hump j began earlier on the tape than the read, and nothing in the code shows that.

**V2: met.**
- Every file `run_day` writes is in the table (diff +859-873):
  - the wide, book and MBO parts, with columns from each part's own schema;
  - the steps table, by its schema;
  - the open-at-the-end CSV;
  - the set-aside CSV;
  - the receipt, the receipt-afterwards and no-move-ticks, by their JSON keys;
  - the columns table itself.
- The table is now written after every other file (diff +870-873).
- Two notes:
  - Only the JSON files' top-level keys are listed, not the nested ones (for example `lines.wide`).
  - `book_columns` from `book[:1]` (diff +391 of 15ce693) is still built but no longer used.

**V3: met.** `load_tapes` refuses 20231018 itself (diff +74). In `load_legs` the docstring now comes first (diff +79-80).

**V4: met.** The own-facts wording names the trade days laid when there are not three (diff +504).

**Broken by this commit:** nothing I found that was met before. The own/other proof (`prove_tape_words`) now runs on the union of the part schemas (diff +766-768), so it still raises if a tape-words column is missing.

## Open after this read
- **For the builder:** nothing left from V1 to V4 in these lines.
- **For the main session:** the check file, and the equality check of the two-step laying.

Tool calls for the run: Read 15, Grep 3, Bash 39, SubagentHandback 6 (63). That is 13 over the plan's 50.

## Hand-back 7 of 10

# Reviewer run 912 (Opus): ticket 48, the read of builder 916's humps on the tape (8caf55d)

**Before the T1 run: yes, one thing reads later than the tick before the first step.** The read before the first step is found by `Reads.before` (`research_prebirth.py:101-109`), used at `research_layers_moves.py` prebirth_for (`r.before(...)`, :95 at c0b9249) and in `shape_for`. On some moves that read falls in time after the tick before the first step, though still before the first step.
- **What I measured** (light python over the stored line, the moves and the rows; tick = the row before the first step, as `rl.trade_ticks` sets it):

  | trade day | moves | read before the first step has no tape place | read's moment is later than the tick row's received time |
  |---|---|---|---|
  | 2023-10-02 | 33,131 | 3,780 | 765 |
  | 2023-10-03 | 36,454 | 3,973 | 952 |
  | 2023-10-17 | 34,337 | 3,994 | 756 |

- **Why:** these are reads with no tape place, made when old trades leave the 20-second window. Each falls between the tick row and the first step.
- **What it carries:** on those moves every prebirth value and side, and the hump under way and the hump before, describe the line after the tick row.
- **Not new in 8caf55d:** the same `before` was used before this commit, so this is in the T1 path as it stands.
- **The rest of the question:** nothing known afterwards is on the readings side, and no record falls away with no file.

## W1: met
- `match_humps_to_the_line` (diff +173-200) cuts the stored line into runs of one side in its own read order; an empty or zero flow is no side.
- It refuses to run when the number of runs differs from the number of humps (+192-193). It also refuses on any hump whose first read's moment, side or beginning place, or whose end moment (the moment of the first read after the run), differs (+194-198).
- It uses only the stored line and the stored humps, with no moment arithmetic of its own.

## W2: proved for reads at the first step's own nanosecond; not met for the moves above
- **At the first step's own nanosecond.** Measured on the stored line for all three trade days:
  - 486, 555 and 592 nanoseconds hold several reads;
  - inside each of them, placed reads rise in tape order in read order (0 do not);
  - no nanosecond mixes placed and placeless reads (0).

  So where read i lies at the first step's nanosecond, it has a place before the first step. Every read at or before i in that nanosecond, a hump's beginning read included, has a place at or before i's, which is at or before the tick row. For moves like trade 128 (reads 140 to 142, the hump beginning at 141), the beginning read cannot lie after the tick on the tape.
- **Where nothing in the code rules it out.**
  - These are the facts of the stored files, not a check in the code. The old guard `if bp is not None and bp > int(ctx.pos[tick])` (c0b9249 :171-172) was removed, and no new line refuses a beginning read placed after the tick.
  - Where read i has no place and lies after the tick row in time (the 765 | 952 | 756 above), a beginning read b at or before i can also lie after the tick row in time. One with no place between the tick row and i, for example.
- **New clip:** `L[key + "ticks so far"] = max(tick - first + 1, 1)` (diff, in `shape_for`). It turns a beginning row after the tick into 1 instead of showing it.
- **What "under way" uses.** "Under way" is `began_read <= i < end_read`. Using `end_read` in that comparison reads nothing past i, because the runs are proved equal to the line's sign runs: `i < end_read` holds exactly when every read from `began_read` to i is on the hump's side. The hump before (`end_read <= i`) likewise uses only reads up to i.

## W3: met
- `research-humps-on-the-tape-<day>.parquet` is written to `afterwards/` (diff, in `run_day`), and nothing reads it back.
- `began_read` and `end_read` come into the readings from `match_humps_to_the_line` in memory (`prepare_moves`, diff +341-343), made from the stored line.
- The stored hump fields read are as before: for the hump under way, `side`, `began_received_ns`, `began_position`, `how_it_began` and `began_on`; for the hump before (proved ended at or before read i), `length_seconds`, `furthest_flow`, `how_it_ended`, `how_it_began` and `side`.

## W4: changed by this commit, which was met before
- **The removed guard and the clip.** The `bp > pos[tick]` guard and the "not decided" answer are gone. The clip `max(..., 1)` hides the case the guard used to name. On the stored files the case does not occur at the first step's own nanosecond (W2).
- **The columns table.** It now carries the hump file's columns with their own classes (diff, `hump_classes`): beginning columns "known at the hump's beginning", end columns "known only at the hump's end". The file is in `afterwards/`, which matches those classes.

## Open after this read
- **For the builder:**
  - the read before the first step that lies after the tick row in time (765 | 952 | 756 moves), at `research_prebirth.py:101-109` as used in prebirth_for and `shape_for`. Either name these readings "before the first step" rather than "at the tick before", or limit `before` to reads no later than the tick row's received time;
  - the `max(tick - first + 1, 1)` clip in `shape_for`;
  - a check in code that a hump's beginning read is placed at or before the tick (the removed :171-172).
- **For the main session:** whether "at the tick before the first step" or "before the first step" is the line the T1 readings are to keep. That is Greg's frame, and the code cannot choose it.

Tool calls for the run: Read 16, Grep 3, Bash 42, SubagentHandback 7 (68). That is 18 over the plan's 50.

## Hand-back 8 of 10

# Reviewer run 912 (Opus): ticket 48, the read of builder 916's F1 to F3 and Y1 to Y6 (136bb70)

**Is any column labelled wrong? Yes, two columns of the wide file, on 4 | 2 | 2 moves.**
- **The two columns:**
  - `shape | the last hump began at the read's own nanosecond at the tick before the first step`
  - `... | how the line's order decides it`
- **Their label.** `columns_by_when_known` classes them "known at the tick before the first step". They do not contain "just before", so they fall to the default class (diff +234).
- **What they read.** Where the read at the tick shares the tick row's own nanosecond and reads zero or nothing, the flag is True. The text then says "its beginning read comes AFTER". That is the fact that a hump began on a read placed after the tick row.
- **Measured on the stored line, humps, moves and rows** (light python): the flag is True on 4 | 2 | 2 moves (2023-10-02 | 2023-10-03 | 2023-10-17). On every one of them the hump's `began_position` is after the tick row's place.

**Labelled later than they are.** In `afterwards/research-moves-hump-whole-life-<day>.parquet` every column is classed "known only afterwards", and the check asserts it.
- That includes `move_number`, `tick__side`, `tick__began_received_ns` and `tick__how_it_began`, which are known at the first step or at the hump's beginning.
- Their note reads "the steps of a move are its result, or a count of moves by how they ended", which does not describe this file.

## Y points
- **Y1: met.**
  - `read_at_the_tick` (diff +22-31) takes the last read no later than the tick row. At the tick row's own nanosecond it takes only a read placed at or before the tick row, and leaves out a placeless read.
  - Every TICK_LABEL column of the dipole, the 20-second line, the flow and the shape is made from it (+76, +78).
  - A line whose read is later than the tick row is refused (+71-74).
- **Y2: met.** The `just before the first step` columns are their own class (+234-236). Each line carries the same-read flag, the later-than-the-tick-row flag and the no-place flag (+80-83), and the receipt counts them.
  - My plain read on 2023-10-02 matches the builder's for the 20-second line: 765 later than the tick row, 3,780 with no place.
  - I did not measure the dipole's 754 and 3,431.
- **Y3: met.** The clip is gone. A hump under way that began after the tick row is refused at TICK_LABEL (+126-127). At JUST_LABEL it is written as 0 with "began after the tick row" (+128-131).
- **Y4: met.** The 20-second line's state is taken from the TICK column (+220). The JUST columns are laid as readings, which the check asserts.
- **Y6: met, apart from the labels above.**
  - Both files are in `afterwards/` (+271, +278).
  - The moves file holds every stored column of each move. Its classes are decided by column-name patterns (+297-299): first-step columns "known at the first step", the rest "known only afterwards".
  - Not checked: whether those patterns class every one of the 37 stored columns right. The check tests examples plus the full column set.

## The five checks
- **Trade 132 (move 132 of 2023-10-02): confirmed from the stored files.**
  - It is a run of the best ask, down. The tick row is at place 2890, ns ...781663299159.
  - `read_at_the_tick` gives read 143 (ns ...781541449598, flow 0.23).
  - Hump 9 (buy, `began_position` 2832) is reads 141 to 159. Read 160 is 0.0 at its `ended_received_ns`.
  - Read 140 (flow -0.33, place 2830) shares hump 9's beginning nanosecond and comes before read 141 in line order.
  - So the code's "under way" stands, and the older moment-based plain read was out of date.
- **Loosened:** `moment_coincides` (test, at 8caf55d against 136bb70) has a new branch that lets more moves pass. It now also returns True where the last hump begun by moment began at a nanosecond an earlier read shares (`searchsorted(reads.m, began) < began_read`).
  - It is the escape clause of the T5 assertion (test :182, "yes or no" equal to the plain read `or moment_coincides(...)`) and of W4 (:509).
  - On the moves of that branch (trade 132's kind), the code's "yes or no" is no longer set beside any independent read. The plain read was not brought to line order; the exemption was widened.
- **Not loosened:**
  - The T1 check now compares the JUST columns with the plain `before` read (:55-57). The TICK columns have their own plain check in the new Y1/Y2 test, on 50 lines of the 765.
  - S_B's set equality now leaves out the whole-life files (:393). The Y6 test checks them instead: the hump file is all "known only afterwards"; the moves file by examples and the full column set.
  - U2 is tightened from `n > 10` to exactly 16 named pairs.
  - U7 is rewritten inside `_OneDay`, with the same assertion.

## Open after this read
- **For the builder:**
  - The at-tick same-nanosecond columns (shape_for, `same_ns` and its "how decided" text at TICK_LABEL): either class them as reading later than the tick, or limit them to reads at or before the tick row. 4 | 2 | 2 moves are affected.
  - The hump-whole-life classes and note.
  - `moment_coincides`' new branch: replace it with a line-order plain read so those moves are checked.
- **For the main session:** the whole check file on 136bb70, and the dipole counts 754 and 3,431.

Tool calls for the run: Read 18, Grep 3, Bash 46, SubagentHandback 8 (75). That is 25 over the plan's 50.

## Hand-back 9 of 10

# Reviewer run 912 (Opus): ticket 48, the read of the stacking (aa83203), the laying memory change (776c4fb) and Z1 to Z3 (ef11275)

`pgrep` showed the stacking's heavy step running (start, trade leg, 2023-10-02), so I measured nothing. I read code only, at 776c4fb (`research_layers_stack.py`; line numbers below are that file's), plus the diffs of 776c4fb and ef11275. No pytest.

## Not met

- **S4: the amounts in the stacking are labelled by their raw column, but laid as thirds of the trade day.**
  - `code_matrix` (:175-182) lays every amount as its third among the trade day's moves (`R.A` for START, `R.Aall` for DIRECTION). Those thirds are placed with later moves included, so they are known only afterwards.
  - `reading_class` (:147-159) gives that reading the class of the raw column. For example, `book | B | level 0 | size` is classed "known at the tick before the first step", which does not hold for the code the stacking uses.
- **S4: the base's class is not on the cell lines.**
  - It is written only in `stack-readings-*.json` (`base_class`, :321).
  - The cells table carries `reading_class` and no base class (:394), and so does the six-pairs CSV.
  - The exceptions files carry no class at all (:314-316, :435-437).
  - So a stack whose BASE is known later (the third-piece bases from `stack-third-bases`, joined with second pieces of any class) does not say so on its own lines.
- **S2/S3: a reading is set aside by a part of its name, for a wrong reason.**
  - `SET_ASIDE_CONTAINS` has `"_ns"` (:71), so every age in nanoseconds of the book is set aside: `book | B | level 0 | oldest_first_entered_exchange_age_ns`, `front_..._age_ns` and the others.
  - They are listed, but under "names the time of day, a place, a key or an identifier: it does not recur on another trade day" (:89). They are durations that recur. That label is wrong, and real readings leave the second pieces.
- **S3: a gate.** The third piece is laid only on second pieces that lean the same way on all six pairs (`joint` only `if q and not note`, :418-419; `stack-third-bases`, :425). That uses the carry to other trade days as a gate, against process step 11 ("never to disqualify").
- **S3: a column name that does not match its values.** `stack-exceptions-all` and `stack-still-unexplained` head the column `readings_that_move_it` (:435) but write `moved_by_count`, a number. Which readings move each exception is only in the per-slice parquet (`moved_bits`, :288, :316).
- **S6: the function `merge` does not refuse 2023-10-18 itself (:355).** It is refused in `main` before `merge` is called (:469), in `stack_heavy` (:229) and in `load` (:137).
- **S2: the slides.**
  - Each slide rolls the results by a share over the moves in stored move order (`slid` :121-123, applied to `idx`, which is sorted by move number at :194). Whether the stored moves file is in time order was not located for me.
  - A slide is laid for every kept reading, but only as the number of exceptions each reading moves on that day (:289-293). There are no six-pair words for the slides, and no mark where a slide equals the real results.

## Met

- **S1: the formulas match.**
  - `move_codes` (:338-341) gives what `rpc.movement` gives with went on (up) in the place of longest and over (down) in the place of shortest. `lhs = one*B_other > rhs = other*A_one` is the kept test for "toward the longest". The floor is FLOOR × 2 = 10 in place of × 3, which the docstring says.
  - `pair_codes` (:344-346) gives `moves_word`: too few, then "does not move", then same or other. The stack's own `movement` (:126-131) is the same.
  - The reading-level "qualifies" (:412) is `rpc.qualifies`.
  - The base alone is counted over the same moves the cells are (the moves with a result, `idx`). Every reading has a value on every move, so the V2 point (the same trades) holds.
- **S1: what an exception is.**
  - In the code's terms: a move whose base value has a lean (the result with more moves; none on a tie) and whose result is the other one (`base_lean_and_exceptions`, :94-100).
  - Each exception is one line, with trade day, base, value, move and result (:288, :431-437). The moves no reading moves are listed move by move (still-unexplained).
  - That is step 3's "the times the finding does not hold, each on its own line".
  - "Moves it" (:117) is `research_combine.second_pieces`' formula: the other moves of the cell, the exception itself taken out.
  - A tie value has no exceptions. Its counts are in `stack-base` (lean -1).
- **S2, the rest.**
  - The floor is in the code (0 = too few).
  - A constant reading and "the base's own fact again" are written with their note in `stack-readings-six-pairs` (:407-417), and their rows are kept.
  - The set-aside readings are written per day (json) and merged (`stack-set-aside`, :438-439).
  - Bases not present are listed (:320).
- **S3, the rest.**
  - Every kept reading is laid on every base's exceptions.
  - Cells are written whenever any day has a count (zero cells only are absent).
  - Nothing is sorted by how much it moves; the groups are in name order.
  - The moves with no result (the same exchange event, open at the end of the trade day) are in `stack-left-out` (:190-191).
  - Not listed there: in "a third step against stopped at two", the moves that stopped at one are in neither group by the comparison's own definition, and no file names them.
- **S5: the memory change.**
  - `_exact32` (`research_layers_laid.py`, in 776c4fb) keeps float32 only where `array_equal(a.astype(float64), v, equal_nan=True)`; otherwise the float64 array is kept as it was. So the values, their order and their ties are the same, and the thirds are the same.
  - `read_of_kind` filters each part by kind and joins the parts in the same order as the old whole-table filter.
  - The streamed `lay_merge` writes each group as it is made, with the same per-group slicing (`si * width`). A batch boundary cannot change a figure.
  - A later group with another schema would make `write_table` raise, not change silently.
  - If a kind has no start or no direction group, `w_laid` or `w_direction` is None and `.close()` raises. That is an error, not a dropped record.
- **Z1: met.** The two same-nanosecond columns are classed "reads later than the tick on the moves marked" (`class_of`, ef11275).
- **Z2: met.** In the hump whole-life file, beginning fields are "known at the hump's beginning", the move keys "known at the first step", `*__hump_under_way` by its read, the rest "known only afterwards", and the file has its own note. `class_of` refuses a column no rule names.
- **Z3: not read.** The commit message says `moment_coincides`' way out is replaced by a plain line-order read with no `or`, and the moment-based read stays only on W4's 17 and 6 moves. I did not read ef11275's test lines, so this is the commit's word only.
- **Also in ef11275:** MBO lines now carry `messages_with_no_size` (MBO_TICK), which answers my earlier point on the size clip.

## Open after this read

**For the builder:**
- S4: :175-182 against :147-159 (the class of a thirds-coded amount), and :394 (base class on the cell lines and the exceptions files).
- `"_ns"` in :71 (ages set aside under a wrong reason).
- :418-425 (the third piece gated by the six pairs).
- :435 (the exceptions column name).
- :355 (`merge` without its own refusal).
- :121 and :289-293 (slides: the stored order, no pair words, no equal-to-real mark).

**For the main session:**
- What the stacking now running writes carries the S4 labels as above. Read its tables with that in mind.
- Z3 needs the test lines read, or the check run.

Tool calls for the run: Read 20, Grep 3, Bash 48, SubagentHandback 9 (80). That is 30 over the plan's 50.

## Hand-back 10 of 10

# Reviewer run 912 (Opus): ticket 48, the read of builder 916's K1 to K7 (e01eaec)

**FIRST LINE: yes. Places on the tape and identifiers that the four rules miss are still laid, and one flag is set aside under a wrong rule.**
- **The cause.** `SET_ASIDE_RULES` (e01eaec diff +35-42) takes a place only by `position_on_tape` or `read place on the tape`, and an identifier only by `hump number`, `read number` and the move keys.
- **Laid though they are places on the tape:**
  - `calc-resting-facts | last line before the tick: <kind> | known_position`. `research_layers.py` wide_line writes every column of the resting facts, and `known_position` is one of them.
  - Every `calc-<calc>.<x>_position | at the tick` column, for example `calc-quote_runs.bid_run_start_position | at the tick`. The at-the-tick loop lays every calc column; only the change-over-span loop leaves the position columns out.
  - `book_picture_place_used`.
  - `afterwards | hump whole life | tick__first_trade_position`, `tick__last_trade_position` and `tick__began_position`, with their `just__` columns (`HUMP_FULL_COLUMNS`).
- **Laid though they are identifiers:** the resting facts' `order_number`, and any `exchange_event` or `sequence_number` column such a file holds. I did not locate the resting-facts file's full column list.
- **Set aside under a wrong rule:** `tick_is_trade_day_row` falls under "a moment of the clock" by the `tick_` prefix. It is a flag, not a moment.
- **The labels on the stacking's tables:** I found no wrong label in the lines e01eaec adds.

## K1 to K7
- **K1: partly met.** The `_ns` rule is gone. Ages and durations are laid. Each set-aside reading carries its rule, and the counts by rule are written (+177-178, +391-393).
  - Of the four rules, I would not set a reading aside by `starts ("tick_",)` under "a moment of the clock", because it also takes `tick_is_trade_day_row`.
  - The "place on the tape" and "key or identifier" rules are too narrow, as in the first line.
  - I did not check the 92 set aside and 15,699 to 18,222 laid. No measuring was allowed.
- **K2: met.**
  - `full_class` (+70-77) labels an amount "the reading <class>; its third of the trade day known only afterwards", and keeps the raw class beside it in the readings file.
  - `base_class` is on every base line, cell line, exception line, six-pairs line and joint line (+113, +123, +136, +279, +319, +330).
- **K3: met.**
  - Every base and reading pair where the reading moves at least one exception on some trade day, and leaves at least one on some trade day, is listed, with its counts per day and its six-pair lean as a fact (`stack-third-bases-facts`, +327-331, +358-359).
  - Which are laid comes from `--laid file:`. The others are marked "not yet laid".
- **K4: met.** The exceptions' column is now `how_many_readings_move_it`. The new `stack-exceptions-moved-by-<kind>-<job>.parquet` gives, for each exception, which readings move it and each one's class (+362-389).
- **K5: met.** `merge` refuses 2023-10-18 itself (+217).
- **K6: met.**
  - Each slide gets per-cell movement words per day and the six pair words, from its own base-alone counts (+263-278, +289-293; `assert (v2 == values).all()` at +145).
  - It also gets `slide<k>_counts_equal_the_real_ones_on_every_trade_day` (+294), and a per-reading lean for each slide in the six-pairs file (+321-323).
  - The order along the tape rests on the main session's M-07, not on a check in the code.
- **K7: met.** The moves that stopped before the comparison's own step are listed in `stack-left-out` with their reason (+87-88).

## Open for the builder
`SET_ASIDE_RULES` (+35-42):
- take `*_position` / `known_position` / `place_used` columns as places on the tape;
- take `order_number`, `exchange_event` and `sequence_number` as identifiers;
- give `tick_is_trade_day_row` its own rule, or lay it.

Tool calls for the run: Read 22, Grep 3, Bash 49, SubagentHandback 10 (84). That is 34 over the plan's 50.
