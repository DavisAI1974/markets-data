# Reviewer run 912 (Opus): ticket 48, the one read

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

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
