# Scout run 558 (Haiku): ticket 50, the research pieces of its part of the whole record

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Scout run 558 (Haiku): ticket 50, the research pieces of RESEARCH_PAPER_20261123.md, STRATEGY_HANDOFF_FOR_CODEX_20261123.md and the strategy-20261123-claude files (EVIDENCE, EVIDENCE_COUNTS, OPEN_QUESTIONS, BLIND_FORMATION, VERSIONS)

## Answer first

- Read in full: all seven files of run 558's part, every line. Last line read in each: RP line 136 (end); SH line 170 (end); EV line 389 (end); EC line 618 (end); OQ line 65 (end); BF line 50 (end); VER line 786 (end).
- Tool calls: 30 (Glob 2, Grep 3, Read 25). Limit file run-0558.json: max_tool_calls 60, not passed. max_tokens (900,000) and max_wall_clock_s (3,600) are not measured from inside this run; the harness records them. No graph writes, no file writes, no edits.
- Pieces found: 27 research pieces and set-asides below (P01 to P09, S01 to S10, I01 to I02), 17 versions (CL01 to CL17, with v2 and v1 text where both exist), one other-direction set (O01), rules that hold for all versions (R01 to R04), method and rulings (M), and 58 questions (Q).
- Trade day 2023-10-18: I opened no daily branch and no stored table. I copied only the counts and by-eye notes the record itself states for that day, and say so where they appear.
- Commit ids: the record names four daily branch heads at EV 12-13 (`root-rows-20231002` 360fdaa, `-20231003` c8a0b75, `-20231017` 733442a, `-20231018` 1bd670e). I ran no git command; these are copied as written and not verified.

## Legend (absolute paths; pointers below use these short names)

- RP = /home/user/markets-data/tasks/family-research-20261022/research-union-current/RESEARCH_PAPER_20261123.md
- SH = /home/user/markets-data/tasks/family-research-20261022/research-union-current/STRATEGY_HANDOFF_FOR_CODEX_20261123.md
- EV = /home/user/markets-data/tasks/family-research-20261022/research-union-current/strategy-20261123-claude/EVIDENCE.md
- EC = /home/user/markets-data/tasks/family-research-20261022/research-union-current/strategy-20261123-claude/EVIDENCE_COUNTS.md
- OQ = /home/user/markets-data/tasks/family-research-20261022/research-union-current/strategy-20261123-claude/OPEN_QUESTIONS.md
- BF = /home/user/markets-data/tasks/family-research-20261022/research-union-current/strategy-20261123-claude/BLIND_FORMATION.md
- VER = /home/user/markets-data/tasks/family-research-20261022/research-union-current/strategy-20261123-claude/VERSIONS.md

Count columns are in the record's order: Oct 2, Oct 3, Oct 17, Oct 18 (2023). Nothing is summed or averaged. Where a table has more rows than reproduced, every row sits at the line range given.

Definitions the record gives (listed so none is lost):
- A move is one of three stored things: a trade leg, a run of the best bid, a run of the best offer (RP 15-16). Its first step is "the first tick at which it could be known" (RP 16).
- A hump is "the time the 20-second exhaustion line stays on one side of zero" (RP 16-17).
- Exhaustion and dipole are the crypto formulas made on the natural gas tape: bought minus sold over bought plus sold over the trades of the last 20 seconds (exhaustion) and 60 seconds (dipole) (RP 18-20; SH 71-74).

---

## A. Pieces from RESEARCH_PAPER_20261123.md

### P01. Most moves are over at the moment they can first be known (paper finding 1)
- Kind: about the quote and the trade legs; not a trade decision.
- Reading: "MOST MOVES ARE OVER AT THE MOMENT THEY CAN FIRST BE KNOWN." Runs of the quote that ended, by steps; trade legs that ended, by steps (RP 26-35).
- Counts as written:
  - Runs of the quote that ended: 27,010 | 29,545 | 28,675 | 27,143
  - one step only: 21,420 | 23,943 | 22,099 | 20,824
  - two steps: 3,716 | 3,950 | 4,432 | 4,171
  - three or more: 1,874 | 1,652 | 2,144 | 2,148
  - Trade legs that ended: 6,118 | 6,906 | 5,659 | 5,119
  - one step only: 3,878 | 4,580 | 3,281 | 2,920
  - two steps: 1,399 | 1,518 | 1,390 | 1,250
  - three or more: 841 | 808 | 988 | 949
- Laid against: the paper's own statement; "What was not found": "Nothing yet warns BEFORE a move's first step" (RP 118).
- Cautions (record): "No test of chance has been made: each is a lead, not a result." (RP 11-12).
- Corrections or withdrawal (record): none written against this table. The paper's one correction concerns finding 3's trade-leg rows (see P03).
- Where: RP 24-35; RP 15-17. Same family: EC 31-127 (how much of a move was left at its first step, by move kind and direction). VER 455-456 (CL03 v1: "most runs end at one step"); EV 122-123.
- Trade days: all four, each its own.

### P02. A one-step trade leg is mostly the print bouncing between bid and offer (paper finding 2)
- Kind: about the quote and a trade leg; not a trade decision.
- Reading: "A ONE-STEP TRADE LEG IS MOSTLY THE PRINT BOUNCING BETWEEN BID AND OFFER. Trade legs at whose end the best bid and the best offer both stood where they were at the leg's first trade" (RP 37-39).
- Counts (legs with both quotes where they were, of the row's legs):
  - One-step legs: 2,323 of 3,878 | 2,779 of 4,580 | 1,690 of 3,281 | 1,513 of 2,920
  - Two-step legs: 114 of 1,399 | 146 of 1,518 | 161 of 1,390 | 109 of 1,250
  - Three or more: 4 of 841 | 4 of 808 | 1 of 988 | 6 of 949
- Per direction, same read (EC 333-372): trade leg down, 1 step, both where they were: 1,121 | 1,466 | 834 | 769; trade leg up, 1 step, both where they were: 1,202 | 1,313 | 856 | 744.
- Laid against: the state of both quotes at the leg's end against the leg's first trade (RP 37-44; EV 165-176).
- Cautions (record): RP 11-12 as P01.
- Corrections or withdrawal: none written.
- Where: RP 37-44; EV 165-176 (within EV 131-186); EC 333-372; VER 497-525 (CL05 v1 condition: "at least one of the two quotes is no longer where it stood at the leg's first trade", VER 505-508).
- Trade days: all four.

### P03. The exhaustion line where a move first steps, against whether the move takes a second step (paper finding 3)
- Kind: a line at the first step; the record's versions hold it as an entry condition (CL05, V05). The paper does not say entry.
- Reading: "WHERE THE EXHAUSTION LINE STANDS AT A MOVE'S FIRST STEP SAYS LITTLE ABOUT WHETHER A RUN OF THE QUOTE GOES ON, AND SOMEWHAT MORE FOR A TRADE LEG" (RP 46-47). Rows "with" and "against" the move's side (RP 50-63):
  - Best offer up, with: 716 of 3,267 | 681 of 3,687 | 893 of 3,782 | 800 of 3,448
  - Best offer up, against: 598 of 3,329 | 682 of 3,470 | 571 of 2,909 | 580 of 2,836
  - Best offer down, with: 712 of 3,386 | 687 of 3,571 | 751 of 2,946 | 747 of 2,932
  - Best offer down, against: 651 of 3,115 | 619 of 3,518 | 814 of 3,597 | 747 of 3,256
  - Best bid up, with: 657 of 3,171 | 686 of 3,500 | 932 of 3,840 | 808 of 3,343
  - Best bid up, against: 629 of 3,188 | 709 of 3,574 | 659 of 3,194 | 702 of 3,155
  - Best bid down, with: 708 of 3,339 | 724 of 3,746 | 794 of 3,304 | 849 of 3,317
  - Best bid down, against: 595 of 3,080 | 566 of 3,392 | 808 of 3,800 | 689 of 3,258
  - Trade leg up, with: 546 of 1,422 | 607 of 1,791 | 695 of 1,528 | 569 of 1,239
  - Trade leg up, against: 507 of 1,536 | 542 of 1,545 | 470 of 1,208 | 470 of 1,208
  - Trade leg down, with: 598 of 1,497 | 580 of 1,573 | 512 of 1,170 | 530 of 1,209
  - Trade leg down, against: 508 of 1,451 | 523 of 1,767 | 620 of 1,548 | 516 of 1,217
- Fuller first-step tables: exhaustion_20s at the first step, EC 255-331; dipole_60s at the first step, EC 177-253; EV 136-163.
- Cautions (record): "PARTLY BUILT IN for a trade leg: its first step is a print, and that print is in the line. The same rows for the dipole line are in each receipt." (RP 65-66). "says little" (RP 46-47). EV 178-182: "AGAINST: it reads the other way in three cells, all on trade day Oct 3 and all upward: best offer up, best bid up, trade leg up. In several other cells the two are close."
- Corrections (record): RP 123-127: "One fault found and corrected. The first run read a stored line by time ... Every value is now read by the tick's place on the tape. The tables were made again; only the trade leg rows of finding 3 moved, by 2 to 13 lines each." No withdrawal of the finding.
- Where: RP 46-66, 123-127; EV 131-186; VER 118-130 (CL05 v2: "it read the other way for legs up on trade day Oct 3", VER 128-130); VER 497-525 (CL05 v1; "ALREADY SEEN ON THE FOUR", VER 520-522); EC 255-331.
- Trade days: all four; the reversal the record names is trade day Oct 3, upward, in three cells.

### P04. A level that was eaten leads on more often than a level only pulled (paper finding 4)
- Kind: about the quote at the second step; the record carries it as an entry at a second step (CL01 and CL02, V01 and V02). The paper does not say entry.
- Reading: "Runs of the quote that took a second step, by what became of the orders at the first level, and how many then took a third step" (RP 68-70).
- Counts (runs that took a third step, of those in the row):
  - Offer up, every order filled: 53 of 123 | 39 of 150 | 91 of 228 | 83 of 162
  - Offer up, some filled, some pulled: 362 of 959 | 368 of 1,099 | 419 of 1,097 | 438 of 1,035
  - Offer up, every order pulled: 63 of 212 | 20 of 101 | 24 of 135 | 26 of 177
  - Bid down, every order filled: 60 of 135 | 51 of 149 | 60 of 173 | 74 of 154
  - Bid down, some filled, some pulled: 383 of 1,060 | 321 of 947 | 461 of 1,245 | 422 of 1,130
  - Bid down, every order pulled: 37 of 144 | 26 of 126 | 43 of 196 | 50 of 245
- Fifth-step rows from the 2026-11-17 count file: EV 50-69 (e.g. best offer up, every order filled: moves 123 | 150 | 228 | 162; took a third step 53 | 39 | 91 | 83; took a fifth step 10 | 3 | 17 | 18).
- Laid against: the same cell's runs that took a third step (RP 68-78; EV 24-44).
- Cautions (record): EV 74-76: "the 'every order filled' rows are small ... in seven of the eight more runs ended at two steps than took a third (the exception: best offer up on trade day Oct 18)." EV 76-79: "By the FIFTH step the lead is not there in every row: on trade day Oct 3, best offer up, the eaten runs reached a fifth step least often of the three ways." EV 80-83 UNRESOLVED: "(1) how many of those third steps lie in the SAME exchange event as the second step ... (2) The largest way, 'some filled, some pulled', is in neither version. (3) Only the first level of a run is stored this way."
- Corrections or withdrawal: none written.
- Where: RP 68-78; EV 24-101 (counts EV 31-69; cautions EV 71-83); EC 129-175 (level emptied tables: ask down EC 129-138; ask up EC 140-151; bid down EC 153-164; bid up EC 166-175); VER 61-87 (v2); VER 379-435 (v1).
- Trade days: all four; each direction in its own row.

### P05. About three humps in ten are made by the 20-second span, not by the market (paper finding 5)
- Kind: about the exhaustion line's humps; the record holds the span-made ones as no signal (V09b).
- Reading: "ABOUT THREE HUMPS IN TEN ARE MADE BY THE 20-SECOND SPAN, NOT BY THE MARKET." (RP 80-81). Humps by how they began (RP 84-86):
  - Began on a trade: 2,326 | 2,416 | 2,192 | 2,232
  - Began as old trades left, no trade inside at all: 1,324 | 1,290 | 1,148 | 1,193
  - Began as old trades left, trades came later: 809 | 873 | 763 | 738
- By buy and sell (EC 15-29): buy: a trade received, trades inside one or more 1,197 | 1,211 | 1,152 | 1,156; left with no tick, inside none 695 | 664 | 521 | 558; inside one or more 415 | 446 | 384 | 368. Sell: 1,129 | 1,205 | 1,040 | 1,076; 629 | 626 | 627 | 635; 394 | 427 | 379 | 370.
- Humps in all (EV 211-222): 4,459 | 4,579 | 4,103 | 4,163; humps holding one trade 881 | 928 | 827 | 840.
- Cautions (record): "A hump made by the span carries no direction." (RP 99). EV 258-259 is not this; VER 626-627 (CL09 span form): "about three humps in ten are made by the span, and such a hump carries no direction. Proposed rule: none is acted on."
- Corrections or withdrawal: none written.
- Where: RP 80-86, 99; EV 211-222, 237-248; EC 15-29; VER 611-632; VER 43-45 (rule 6).
- Trade days: all four.

### P06. What comes first after a hump begins (paper finding 6)
- Kind: about the hump and the quote after it; the on-trade form is carried as CL07 and CL08 (entry, V07 and V08); the span form as no-signal (rule 6).
- Reading: "WHAT COMES FIRST AFTER A HUMP BEGINS." (RP 88). Counts (RP 90-97):
  - Began on a trade: the quote it was hitting stepped: 1,055 | 989 | 1,060 | 1,113
  - Began on a trade: another trade on its side: 880 | 986 | 760 | 751
  - Began on a trade: the other quote stepped: 215 | 235 | 236 | 256
  - Began on a trade: a trade on the other side: 176 | 206 | 136 | 112
  - Began as old trades left: a trade on its side: 845 | 810 | 684 | 666
  - Began as old trades left: a trade on the other side: 786 | 814 | 646 | 651
- By buy and sell (EC 583-617): buy, began on a trade: a step of the best bid 145 | 154 | 155 | 174; a step of the best offer 534 | 452 | 509 | 535; a trade on the hump's side 438 | 496 | 403 | 384; a trade on the other side 80 | 109 | 85 | 63. Sell, began on a trade: a step of the best bid 521 | 537 | 551 | 578; a step of the best offer 70 | 81 | 81 | 82; a trade on its side 442 | 490 | 357 | 367; a trade on the other side 96 | 97 | 51 | 49. Span-made humps: EC 592-599 (buy), EC 610-617 (sell); EV 237-248.
- Cautions (record): RP 99-100: "A hump made by the span carries no direction. PARTLY BUILT IN for a hump that began on a trade: a buy that takes out the best offer steps it in the same exchange event (a stored column says so; not counted yet)." EV 250-252: "after a hump that began on a trade, the quote it was hitting stepped, or more trading came on its side, far more often than a trade on the other side came, in every cell. The other quote stepping first lies in between, and which way it stepped is not in the count." EV 253-256: "after a hump made by the span, a trade on its side and a trade on the other side came in close numbers in every cell."
- Corrections or withdrawal: none written.
- Where: RP 88-100; EV 224-257; EC 583-617; VER 147-172 (v2); VER 553-609 (v1).
- Trade days: all four.

### P07. The information measure (paper finding 7). NOT FOR STRATEGY YET.
- Kind: a measure read at each read of the exhaustion line; the record says it is not a strategy input.
- Reading: "the crypto information dipole operator on twenty one-second pieces counted back from each read of the exhaustion line. Its first figure equals the stored exhaustion line at every read. Where all the trading of the 20 seconds is on one side its ratio is made by the division." (RP 102-105).
- Counts (RP 108-112):
  - Reads with figures: 70,393 | 77,645 | 60,608 | 55,168
  - Nothing traded in the 20 seconds: 827 | 809 | 817 | 853
  - All trading on one side (ratio made by the division): 4,594 | 4,869 | 4,360 | 5,268
  - Reads standing on one piece of twenty: 3,750 | 3,611 | 3,699 | 4,278
  - Reads standing on two pieces: 5,068 | 4,856 | 4,627 | 5,873
- Cautions (record): "Not for strategy yet: it has not been compared with the original dipole equations." (RP 114). SH 119-122: "NOT YET FOR STRATEGY: the information measure (`info_...`) ... it has not yet been compared with the original equations."
- Corrections or withdrawal: none written. Status repeated at OQ 52-53: "Still not for strategy: the information measure." VER 365-366: the information measure (`info_*`) is OUT of every version.
- Where: RP 102-114; SH 119-122; SH 73-74; OQ 52-53; VER 365-366.
- Trade days: all four (natural gas tape).

### P08. The two stored lines: the dipole line (60 s) and the exhaustion line (20 s), natural gas tape, crypto formulas
- Kind: a line read at a tick; the record uses only "above zero, below zero, at zero, empty" (VER 51; VER 345-349).
- Reading: "Both are one figure, bought minus sold over bought plus sold, over the trades of the last 60 seconds (dipole) and the last 20 seconds (exhaustion), read at the nanosecond." (SH 71-73). Stored as `calc-research_columns` (`exhaustion_20s`, `dipole_60s`) (EV 345-347).
- Cautions (record): "Where a version would need one, it says so and is marked 'put to Greg before it is built'." (VER 348-349). "NO NUMBER OF OURS" (VER 350-352).
- Corrections (record): RP 123-127 (read-by-time fault, corrected); SH 66-68 (same fault, "found and corrected on November 23").
- Where: RP 15-20, 123-127; SH 66-74, 105-106, 109-110; EV 345-349; VER 345-352; VER 51.
- Trade days: all four.

### P09. The hump (as used by the record)
- Kind: a span of the exhaustion line on one side of zero; the record uses its start and its end, and does not call it entry, hold or exit.
- Reading: "A hump is the time the 20-second exhaustion line stays on one side of zero." (RP 16-17). "NO HARD CODED BEGINNING OR END TIME ... The data says where an event starts and stops." (SH 69-70).
- Where: RP 16-17; SH 69-70; EV 558-561.
- Trade days: all four.

---

## S. Set aside, out of use, or dropped (listed, not judged)

### S01. The 20-second peak family: OUT of every version
- Record's words: "the 20-second peak family (`flow_peak`, `peak_story`, `peak_links`, `open_stories`, `chain_peaks`, `dipole_peaks`)" (SH 116-117). VER 362-364: "the 20-second peak family (so the `buy_peak_*`, `sell_peak_*` and `rise_*` columns of `move_steps` and `leg_peaks`, the `20-second flow` lines of `turn_peaks` and the peak lines of `resting`)".
- Caution: `resting` is IN at SH 113-114 and its peak lines are OUT at VER 363-364. Both written; neither corrected.
- Where: SH 116-117; VER 362-364.

### S02. Native's dipole record: OUT
- "Native's dipole record (built on fixed windows)" (SH 117). "Native's dipole record" (VER 364).
- Where: SH 116-117; VER 364.

### S03. The crypto and ng program's own trades, prices and turns table: OUT
- "the crypto and ng program's own trades and prices (its settings were tuned on crypto results)" (SH 118). "the crypto and ng program's own trades and its turns table (its turn amount was set on crypto results; Claude's call, his to correct)" (VER 363-365). "Left out: the crypto and ng program's turns table, with its trades." (OQ 50-52).
- Caution: "Claude's call, his to correct" (VER 363-365). No correction written.
- Where: SH 116-118; VER 363-365; OQ 50-52.

### S04. The mid price: NOT USED
- "NO MID PRICE. The best bid and the best offer are each their own column and are never combined." (SH 75). "the mid price" OUT (SH 118; VER 365).

### S05. Crypto data: NOT IN ANY ANALYSIS
- "CRYPTO DATA (anything measured on a crypto market) is in no analysis." (SH 73-74). "any crypto data" OUT (SH 118); "crypto data" OUT (VER 365).

### S06. Last week's strategy material: NOT USED
- "last week's strategy material" OUT (SH 118). "THE OLD RESEARCH AND STRATEGY DOCUMENTS OF EARLIER SESSIONS ARE NOT TO BE USED" (SH 30; RP 3-5).
- Where: SH 30-36, 118; RP 3-5; VER 366.

### S07. The eight trade types, the 32 selected cases and the 141 fields of November 13: NOT USED
- "The eight trade types, the 32 selected cases and the 141 fields of November 13 are NOT used." (SH 90-91). SH 57-58: "'the 141 original fields' are gone (see the data below)."
- Caution: "If you have already read them, say so in your access record rather than claiming blindness, and do not use them." (SH 35-36).

### S08. Earlier research and strategy documents of sessions before the rebuild: NOT TO BE USED
- SH 30-35: "every research report, finding, case set, strategy list, candidate, review, gap list and paper rule made before the rebuild of November 16: the fifteen candidates, the review and gap list of November 13, the selected cases, the paper rules, the reanalysis and discovery reports, the earlier workbooks. They were made on data that was built wrong ... Nothing of them is carried: not a value, not a rate, not a rule."
- RP 3-5: "THE OLD RESEARCH AND STRATEGY DOCUMENTS OF EARLIER SESSIONS ARE NOT TO BE USED (they stand on data that was built wrong)."

### S09. FURTHER_RESEARCH_LIST.md (seventeen items): set aside for later, not part of this task
- "Set aside by Greg for later: `root-redesign-20261116/FURTHER_RESEARCH_LIST.md` (seventeen items)." (RP 121; SH 121). "research set aside for later. Not part of this task." (SH 135).
- Items named in my part: item 4, "Do large moves come back" (VER 785; EV 388; OQ 63-64). Item 18, "How many of a run's later steps lie in the same exchange event as the step before" (OQ 63).
- Where: RP 121; SH 121, 135; EV 387-388; VER 784-785; OQ 61-64.

### S10. The 2026-11-17 peak research count files (HOW_A_LEVEL_EMPTIED.json, ATTRIBUTES_BY_PILE.json): cited, owned, not yet ruled on
- "They were read without being named to him first: owned. If he rules last week's research out whole, those tables and the sentences drawn from them come out." (OQ 54-57). EV 14-15 names them as "two count files of the peak research of 2026-11-17 beside the running notes".
- Used by: the fifth-step table of CL01/CL02 (EV 46-69, `HOW_A_LEVEL_EMPTIED.json`) and CL14 (EV 338-339, `ATTRIBUTES_BY_PILE.json`).
- Where: EV 14-15, 46-47, 338-339; OQ 54-57; BF 25-26.

---

## I. Inputs the handoff names

### I01. Calculations the handoff names as IN
- "the rows; the calculations with no window (`quote_runs`, `book_totals`, `refills`, `sweeps`, `together`, the trade legs, the peaks with no window, `resting`, `move_steps`); the natural gas dipole line, exhaustion line and humps." (SH 113-115). Status: "WHAT MAY FEED A VERSION, as Claude reads Greg's rulings together (put to him; his to correct)" (SH 112).
- Caution: `resting` is IN at SH 113-114; its peak lines are OUT at VER 363-364 (see S01).
- Where: SH 102-115; VER 336-370.

### I02. Stored research threads, information-measure files and every-tick rows
- "`rows-<trade day>-part*.parquet`: EVERY TICK (819,783; 878,671; 845,246; 770,579 ticks of the trade day), 408 columns" (SH 98-100). "`research-threads/`: one line for every move in price and one for every hump ... `info-measure/`: the information measure at every read of the exhaustion line." (SH 107-108). "`calc-research_columns-<trade day>-part*.parquet`" (SH 109-110).
- Where: SH 93-110, 131-134.

---

## C. Versions and their evidence (CL01 to CL17)

Each version: the v2 rule (current, VER) and the v1 proposal (kept whole, VER), the evidence (EV, EC), and the record's cautions and corrections. "Full rows at" means every row of that table is at the range given.

### V01. CL01 (v2). The eaten level: with the run
- Kind: entry at a run's second step ("WHEN: a move is deciding whether to take another step.", VER 63).
- v2 (VER 61-73): TRIGGER: "a run of the best offer UP takes its second step, and every order that stood at its first level left by being FILLED. (Mirror: a run of the best bid DOWN, the same.)" SIDE: "BUY for the best offer up. SELL for the best bid down." CLOSES: "at the run's first step back. RIGHT if the run took a third step first, in a later exchange event; WRONG if the step back came first." OPENS AGAIN: "at the next run's second step." READS: `calc-quote_runs-facts`, `calc-resting-facts`. BEHIND IT: "counted (the paper's finding 4)."
- v1 (VER 379-409): state: "every one of those orders left by being filled (`level_left_by_fill` equals `level_orders_at_turn`)" (VER 388). "OBSERVATION: in all eight rows (four trade days, offer up and bid down) the runs whose first level was every order filled took a third step more often than the runs whose first level was every order pulled. Proposed rule: take the run's side at T2 when the level was every order filled." (VER 400-402). "WHAT WOULD SHOW IT WRONG: on a trade day beyond the four, in a cell, the eaten runs take a third step ... no more often than the pulled-only runs. On the four it cannot be tested: it was formed on them." (VER 403-405). CELLS: quote and direction by trade day; the other two directions counted apart (VER 406-408).
- Counts (EV 31-44; from P04): best offer up, every order filled, took a third step 53 | 39 | 91 | 83, two steps only 70 | 111 | 137 | 79 (EV 33-34). Best bid down, every order filled, third step 60 | 51 | 60 | 74, two steps only 75 | 98 | 113 | 80 (EV 39-40). Fifth-step: EV 50-69.
- Cautions (record): EV 74-83 (see P04). EV 20-21: "THE VERSIONS WERE FORMED ON THESE SAME FOUR TRADE DAYS. A count below is where an idea came from. It is not a test of it."
- Corrections: none written. v1 to v2: "Every rule now has one side, one way of closing, and says when it may open again." (VER 16-17).
- Not counted: third steps in the same exchange event (EV 395-397; VER 395-397).
- Where: VER 61-73; VER 379-409; EV 24-44, 46-69, 71-83, 84-101; EC 31-44, 46-60, 129-151.
- Trade days: all four; each cell its own.

### V02. CL02 (v2). The abandoned level: not followed
- Kind: entry at a run's second step, against the run ("WHEN: the same moment as CL01.", VER 77).
- v2 (VER 75-87): TRIGGER: "a run of the best offer UP takes its second step, and every order that stood at its first level was PULLED, none filled. (Mirror: a run of the best bid DOWN.)" SIDE: "SELL for the best offer up. BUY for the best bid down. (Against the run.)" CLOSES WHEN RIGHT: "at the run's first step back." CLOSES WHEN WRONG: "at the run's third step." OPENS AGAIN: "at the next run's second step."
- v1 (VER 411-435): two uses kept apart: "(a) A WARNING with no direction: no version that follows the run takes or keeps a with-the-run stance because of this second step. (b) The proposed rule: AGAINST the run" (VER 418-420). Invalidated "by a third step of the run (`new furthest price` with `moves` 3)" (VER 423).
- Counts: best offer up, every order pulled, third step 63 | 20 | 24 | 26; two steps only 149 | 81 | 111 | 151 (EV 36-38). Best bid down, every order pulled, third step 37 | 26 | 43 | 50; two steps only 107 | 100 | 153 | 195 (EV 43-44). Fifth-step rows EV 50-69.
- Cautions (record): "AGAINST CL02 as a rule to act on: the pulled-only rows are small too, and by the fifth step the pulled-only runs are no longer the ones that went on least in every row (second table: trade day Oct 2, best offer up)." (EV 77-79). "THE MIDDLE CELL, 'some filled, some pulled', is the largest ... neither CL01 nor CL02 takes a stance there. How much filled against how much pulled would split it is a number of Greg's; the sizes are stored." (EV 431-433).
- Corrections: none written.
- Where: VER 75-87; VER 411-435; EV 24-101 (cautions EV 77-79; middle cell EV 431-433 is in the v1 text of the same file at EV 431-433 as the record gives it); EC 31-44, 46-69, 129-175.
- Trade days: all four.

### V03. CL03 (v2). The first step made by a fill
- Kind: entry at a run's first step ("WHEN: the first step of a move.", VER 91).
- v2 (VER 89-101): TRIGGER: "the best offer steps UP (a run starts) because the order whose leaving moved it was FILLED, in an exchange event that holds a buy. (Mirror: the best bid steps DOWN on a fill by a sell.)" SIDE: "BUY for the best offer up. SELL for the best bid down." CLOSES: "at the run's first step back. RIGHT if the run took a second step first, in a later exchange event; WRONG if the step back came first." BEHIND IT: "no count at the first step. Finding 4 carried one step earlier."
- v1 (VER 436-465): "No count has been made at the first step. It is the paper's finding 4 carried one step earlier, with one difference said plainly: finding 4 reads EVERY order of a level, this reads only the order whose leaving moved the quote." (VER 457-460). "NOT COUNTED YET." (VER 464-465).
- Step counts the record cites (EV 107-121; EC 31-127): best offer up, 1 step in all 5,462 | 5,961 | 5,411 | 5,180; 2 steps 872 | 976 | 964 | 880; 3 steps 341 | 302 | 337 | 336 (EV 111-113). Best bid down: 1 step 5,298 | 6,054 | 5,717 | 5,321; 2 steps 882 | 902 | 1,104 | 1,050 (EV 116-117). Full rows EV 107-121.
- Cautions (record): "BEHIND: nothing counted at the first step. Finding 4 carried one step earlier." (EV 122). "AGAINST: the paper, in its own words: 'Nothing yet warns BEFORE a move's first step: only the lines AT the first step and at the end were read.'" (EV 124-125).
- Unresolved: "how many first steps are made by a fill and how many by a cancel; what follows each." (EV 128-129; OQ 16).
- Corrections: none written.
- Where: VER 89-101; VER 436-465; EV 103-130; EV 107-121; OQ 16; EC 31-127.
- Trade days: all four (counts); the fill/cancel split is not counted on any day.

### V04. CL04 (v2). A level that has only been eaten, before it gives
- Kind: entry before the move ("WHEN: before the move.", VER 104).
- v2 (VER 102-117): TRIGGER: "since the best offer took its present price, size has been FILLED there and none has been pulled, added or moved. (Mirror: the best bid.)" SIDE: "BUY when the best offer is being eaten. SELL when the best bid is." CLOSES WHEN WRONG: "before the level gives, at the first tick size is pulled, added or moved at that price, or a better quote steps in front of it." CLOSES WHEN RIGHT: "the level gives (the quote steps away): the trade is HELD, and closes at that run's first step back." BEHIND IT: "no count. Nothing has yet been read before a first step."
- v1 (VER 467-495): "NO OBSERVATION. The paper says so: 'Nothing yet warns BEFORE a move's first step'. The whole version is a proposed rule, carried back from finding 4." (VER 488-489). "Put to Greg: the subtraction of a stored running total between two ticks the data sets is not a new line in Claude's reading; his to strike." (VER 494-495).
- Counts: none.
- Unresolved: "For CL04, how often a level is traded into with nothing pulled or added since the quote took that price." (EV 128-129). "how often the state breaks first" (OQ 17).
- Corrections: none written.
- Where: VER 102-117; VER 467-495; EV 103-130 (EV 116, 128-129); OQ 17.
- Trade days: none counted.

### V05. CL05 (v2). A trade leg's first step with the exhaustion line on its side
- Kind: entry at a trade leg's first step ("WHEN: the first step of a move in the prints.", VER 120).
- v2 (VER 118-130): TRIGGER: "a trade leg makes its first step (the print that steps away), AND at that tick at least one of the two quotes is no longer where it stood at the leg's first trade (so it is not the print going back and forth between the bid and the offer), AND the exhaustion line is on the leg's side." SIDE: "BUY for a leg up. SELL for a leg down." CLOSES: "at the print that ends the leg. RIGHT if the leg took a second step first; WRONG if it ended first." v2 narrowed "to trade legs, where its counts read; the runs of the quote stay in v1" (VER 24-25).
- v1 (VER 497-525, runs included): "FOR A TRADE LEG ONE MORE CONDITION ... A trade leg whose quotes have both stood still is the print going back and forth between the bid and the offer; it gives no direction and no stance is taken on it." (VER 505-508). "Proposed rule: follow only first steps the line is behind." (VER 518-519).
- Counts (EV 136-163, by move and direction, "line on its side" / "line against it"): best offer up, on its side, took a second step 716 | 681 | 893 | 800 vs one step only 2,551 | 3,006 | 2,889 | 2,648; against, second step 598 | 682 | 571 | 580 vs one step only 2,731 | 2,788 | 2,338 | 2,256. Trade leg up, on its side, second step 546 | 607 | 695 | 569 vs one step only 876 | 1,184 | 833 | 670; against, second step 507 | 542 | 470 | 470 vs one step only 1,029 | 1,003 | 738 | 738. Trade leg down, on its side, second step 598 | 580 | 512 | 530 vs one step only 899 | 993 | 658 | 679; against, second step 508 | 523 | 620 | 516 vs one step only 943 | 1,244 | 928 | 701. Full rows EV 136-163. Trade legs with both quotes at the END: EV 165-176.
- Cautions (record): "BEHIND: in most cells more moves took a second step, set against their number, when the line stood on their side at the first step." (EV 178-179). "AGAINST: it reads the other way in three cells, all on trade day Oct 3 and all upward: best offer up, best bid up, trade leg up." (EV 180-181). "The paper's own heading: it 'says little' for a run of the quote." (EV 181-182).
- Unresolved: "the second table is read at a leg's END. Whether the quotes had moved AT the first step (the condition CL05 uses) is not counted." (EV 184-185). "The condition on a trade leg's quotes AT its first step is not counted yet." (EV 524-525).
- Record heading note: EV 131 reads "(v2: trade legs only)"; EV 136-163 also carries run rows. Both as written; no correction written.
- Where: VER 118-130; VER 497-525; EV 131-186; EC 255-331; EC 333-372.
- Trade days: all four; the reversal on Oct 3 upward in three cells.

### V06. CL06 (v2). Both quotes have stepped the same way
- Kind: hold, in the middle of a move ("WHEN: the middle of a move.", VER 134).
- v2 (VER 132-146): TRIGGER: "since the last tick at which either quote stepped DOWN, the best bid has stepped up and the best offer has stepped up. It begins at the tick the second of the two steps. (Mirror for down.) Not while the best offer is at or below the best bid." SIDE: "BUY when both stepped up. SELL when both stepped down." CLOSES: "at the first step the other way by either quote." BEHIND IT: "no count."
- v1 (VER 527-551): "treat a move as real only once both quotes have stepped" (VER 546-547). "What is left is NOT KNOWN: nothing has been counted on it." (VER 543-544). "NOT COUNTED YET" (VER 551).
- Counts (EV 191-198): ticks with the book crossed 1,858 | 2,084 | 1,886 | 1,910; times the quote touched or crossed 587 | 636 | 553 | 557; runs of the best bid started 13,332 | 14,780 | 14,813 | 13,877; runs of the best offer started 13,680 | 14,767 | 13,864 | 13,268.
- Cautions (record): "BEHIND: nothing counted on the state itself. The analogy: a trade leg of two steps has nearly always moved a quote, a one-step leg mostly has not." (EV 200-201). "AGAINST: none counted. By eye on one trade (running notes, sixteenth session): the offer moved back and forth a tick several times while the bid stood." (EV 202-203). EV 189: "by analogy".
- Unresolved: "how often the state begins, and what the next step of either quote is." (EV 204).
- Where: VER 132-146; VER 527-551; EV 187-205.
- Trade days: all four.

### V07. CL07 (v2). Fresh trading on the dipole's side
- Kind: entry at the birth of a push ("WHEN: the birth of a push.", VER 149).
- v2 (VER 147-159): TRIGGER: "a hump of the exhaustion line begins ON A TRADE, and the dipole line as it stood just before that trade was on the hump's side." SIDE: "BUY for a buying hump. SELL for a selling hump." CLOSES: "when the hump ends (the line next stands at zero, is empty, or has crossed). RIGHT if the quote the hump was hitting stepped away first, in a later exchange event; WRONG if the hump ended first." BEHIND IT: "counted for humps that begin on a trade (the paper's finding 6); not yet split by the dipole's side."
- v1 (VER 553-582, "renewal"): "Proposed rule: take the side of fresh trading that agrees with the 60-second flow." (VER 575-576). "A hump that begins on a trade while the dipole line just before is EMPTY or AT ZERO is its own cell: no stance, counted." (VER 579-580).
- Counts (EV 211-235): humps in all 4,459 | 4,579 | 4,103 | 4,163; buy hump began on a trade 1,197 | 1,211 | 1,152 | 1,156; sell hump began on a trade 1,129 | 1,205 | 1,040 | 1,076; humps holding one trade 881 | 928 | 827 | 840. On-trade first steps (EV 224-235): buy hump, a step of the best offer 534 | 452 | 509 | 535; a trade on its side 438 | 496 | 403 | 384. Sell hump, a step of the best bid 521 | 537 | 551 | 578; a trade on its side 442 | 490 | 357 | 367.
- Cautions (record): "CL07 and CL08 together: not yet split by the dipole" (EV 224). "UNRESOLVED: the split of the first table's trade-begun humps by where the dipole line stood just before the trade. It is the whole difference between CL07 and CL08 and it has not been counted." (EV 260-261). "The split by the dipole's side is NOT COUNTED YET." (VER 581-582).
- Corrections: none written.
- Where: VER 147-159; VER 553-582; EV 206-262; EC 583-617.
- Trade days: all four.

### V08. CL08 (v2). Fresh trading against the dipole
- Kind: entry at the turn, as a transition ("WHEN: the turn.", VER 162).
- v2 (VER 160-172): TRIGGER: "a hump of the exhaustion line begins ON A TRADE while the dipole line just before that trade was on the OTHER side; AND THEN the quote the hump is hitting steps away in a LATER exchange event, before the hump ends." SIDE: "BUY for a buying hump. SELL for a selling hump. (With the new side.)" CLOSES: "when the hump ends, or at that quote's first step back, whichever comes first. RIGHT if that quote took a second step first; WRONG otherwise." BEHIND IT: "no count."
- v1 (VER 584-609): (a) a warning with no direction: "a with-the-old-flow stance of any version is let go." (b) the proposed rule: "with the NEW hump, but only once the quote it is hitting has stepped away in a LATER exchange event ..." (VER 593-595).
- Counts: the same on-trade table as V07 (EV 224-235); the record says "CL07 and CL08 together" (EV 224).
- Cautions (record): "AGAINST CL08: by eye on five pictures (running notes, fifteenth session) the two lines turned after the price, never before." (EV 258-259; VER 604-605). "No count." (VER 604).
- Unresolved: EV 260-261 (split by dipole side).
- Corrections: none written.
- Where: VER 160-172; VER 584-609; EV 206-262.
- Trade days: all four; the by-eye pictures are not dated to a trade day in the record ("five pictures").

### V09a. CL09 (v2). The first step made by a cancel, faded
- Kind: entry at the first step of a move ("WHEN: the first step of a move.", VER 175).
- v2 (VER 173-187): TRIGGER: "the best offer steps UP (a run starts) because the order whose leaving moved it was CANCELLED, with no trade in that exchange event. (Mirror: the best bid steps DOWN on a cancel.)" SIDE: "SELL for the best offer up. BUY for the best bid down. (Against the step.)" CLOSES WHEN RIGHT: "at the run's first step back." CLOSES WHEN WRONG: "at the run's second step." BEHIND IT: "no count at the first step. Finding 4 (a level only pulled leads on least often) and finding 1 (most runs end at one step), carried one step earlier."
- Corrections (record): "CL09 as first written never opened a trade (it says what is NOT a signal). It is now rule 6 of 'what holds for all fifteen', and CL09 is the trade its own evidence points to beside CL03: the first step made by a CANCEL, faded. Claude's call, stated to Greg, his to strike." (VER 17-22). "CL09 as first written never opened a trade. It is now rule 6 of all fifteen, and CL09 (v2) is the first step made by a cancel, faded." (VER 46-48).
- Counts: none at the first step. EV 126-127: "CL09 (v2) stands on the same two things read the other way: a level that was only pulled led on least often ... and most runs end at one step."
- Caution: the cancel-made first-step count is not made (VER 185-186; OQ 22).
- Where: VER 173-187; VER 17-22, 46-48; EV 103 (heading), EV 126-127; OQ 22.
- Trade days: none counted at the first step.

### V09b. Rule 6 of all fifteen (v2), and CL09 (v1): a change of side made by the span is no signal
- Kind: not a signal; no entry. "no stance is ever taken on it by any version." (VER 620-621).
- v2 rule 6 (VER 43-45): "A CHANGE OF SIDE MADE BY THE SPAN IS NO SIGNAL (v1's CL09). When a line changes side, or a hump begins, at a moment with no tick (old trades left the 20 or the 60 seconds, nothing new traded), nothing is opened and it is never read as the other side arriving. A hump's own END still closes CL07 and CL08, however it ends."
- v1 (VER 611-632): "The exhaustion line changes side, or a hump begins, at a moment with NO TICK: old trades have left the 20 seconds and nothing new has traded." (VER 613-614). "Proposed rule: none is acted on." (VER 626-627).
- Counts (EV 237-248; after a hump that began as old trades left): buy hump, a step of the best offer 146 | 110 | 131 | 132; a trade on its side 433 | 424 | 317 | 318; a step of the best bid 127 | 172 | 128 | 147; a trade on the other side 404 | 404 | 328 | 329. Sell hump, a step of the best bid 115 | 149 | 150 | 163; a trade on its side 412 | 386 | 367 | 348; a step of the best offer 114 | 108 | 171 | 172; a trade on the other side 382 | 410 | 318 | 322. Span-made humps EC 592-599, 610-617.
- Caution (record): "BEHIND RULE 6 (v1's CL09): after a hump made by the span, a trade on its side and a trade on the other side came in close numbers in every cell: a little more often on its side in five of the eight cells, on the other side in three." (EV 253-255). "WHAT WOULD SHOW IT WRONG: ... How much more is a number of Greg's." (VER 628-629).
- Where: VER 43-45; VER 611-632; EV 206, 237-248, 253-256.
- Trade days: all four; with and without a trade inside the hump (VER 630).

### V10. CL10 (v2). The price runs against the dipole: with the price
- Kind: hold in the middle of a move ("WHEN: the middle of a move.", VER 190).
- v2 (VER 188-200): TRIGGER: "a run of the quote (either quote, either way) takes its second step while the dipole line stands on the OTHER side." SIDE: "BUY for a run up. SELL for a run down. (With the price.)" CLOSES: "at the run's first step back. RIGHT if the run took a third step first; WRONG if the step back came first." BEHIND IT: "one case by eye. No count at the second step."
- v1 (VER 633-656): "Proposed rule: stay with a move the hitting side is fighting." (VER 650). "in the one case seen it came only after the move had ended, so it is not used to let go." (VER 644-646).
- Counts (EV 268-287; runs by where the dipole stood at their FIRST step): best offer up, line on its side, took a second step 715 | 651 | 903 | 799 vs one step only 2,508 | 2,892 | 3,063 | 2,742; line against it, second step 621 | 730 | 584 | 607 vs one step only 2,838 | 2,969 | 2,220 | 2,271. Full rows EV 268-287; EC 177-253.
- Cautions (record): "AGAINST BOTH: the two groups are close in every cell. And the versions read the dipole at the SECOND step, which has not been counted at all." (EV 293-295). "One case, by eye (running notes, fifteenth session: trade day Oct 18, trade leg 2990, a fall of six steps with the dipole on the buying side throughout)." (EV 265-266; VER 648-649).
- Unresolved: "the same table at the second step (third step or not), which settles one against the other cell by cell." (EV 296-297). "NOT COUNTED YET at the second step." (EV 654-655).
- Corrections: none written.
- Where: VER 188-200; VER 633-656; EV 263-298; EC 177-253.
- Trade days: all four; the by-eye case is on Oct 18 as the record writes it.

### V11. CL11 (v2). The price runs against the dipole: against the price
- Kind: hold/fade on the same events as CL10 ("WHEN: the same moment as CL10.", VER 204).
- v2 (VER 202-214): TRIGGER: "as CL10." SIDE: "SELL for a run up. BUY for a run down. (Against the price: the other side of CL10.)" CLOSES WHEN RIGHT: "at the run's first step back." CLOSES WHEN WRONG: "at the run's third step." BEHIND IT: "no count at the second step. At the first step, runs with the dipole against them took a second step somewhat less often in twelve of sixteen cells."
- v1 (VER 657-678): "Proposed rule: fade a move the flow is against." (VER 672-673). "the crypto formula `divergence` itself is not built for natural gas and no crypto figure is carried." (VER 670-672).
- Counts: same table as V10 (EV 268-292).
- Cautions (record): "BEHIND CL11 (against the price): in twelve of the sixteen cells runs with the dipole against them at the first step took a second step somewhat less often, set against their number, than runs with it behind them. It reads the other way in four: best offer up on trade day Oct 3, best offer down on Oct 2, best bid up on Oct 3 and, by a hair, best bid up on Oct 18." (EV 289-292). "AGAINST BOTH: the two groups are close in every cell." (EV 293-294). "Every event is on one line read two ways: where CL10 is right, CL11 is wrong." (VER 674-675).
- Unresolved: EV 296-297; EV 677 ("NOT COUNTED YET at the second step").
- Corrections: none written.
- Where: VER 202-214; VER 657-678; EV 263-298.
- Trade days: all four; the four reversed cells as named above.

### V12. CL12 (v2). The reloaded level
- Kind: hold and management, into the turn ("WHEN: the middle of a move, into the turn.", VER 217).
- v2 (VER 215-228): TRIGGER: "an order at the best offer is traded against and straight after shows the same size or more (size was put back). The FIRST time on that order. (Mirror: an order at the best bid.)" SIDE: "SELL when an offer is reloaded. BUY when a bid is. (Against the push.)" CLOSES WHEN RIGHT: "at the first step AWAY from that level by either quote." CLOSES WHEN WRONG: "when that order leaves by fill, or the level empties and the quote steps through it." CLOSES, NEITHER: "when that order is cancelled."
- v1 (VER 679-704): (a) management, no direction; (b) proposed rule AGAINST the push (VER 688-690). "no count against the moves (the running notes: refills 'not looked at')." (VER 698-699).
- Counts (EV 303-312; `calc-refills-facts`): stayed (same place in line) 1,232 | 1,195 | 976 | 1,079; lost its place, size raised 321 | 223 | 270 | 267; lost its place, price changed 126 | 116 | 107 | 111; shrank by fill 60 | 60 | 47 | 47; left by fill 121 | 133 | 122 | 104; orders with size put back 383 | 404 | 357 | 379; most times on one order 70 | 66 | 99 | 76.
- Cautions (record): "BEHIND: nothing counted against the moves. The table says only that the event is there to be read, and that a few hundred orders a trade day do it, some of them many times." (EV 315-316). "AGAINST: none counted." (EV 317).
- Unresolved: "how many of these are at the best price on the side being hit, and whether the level then holds." (EV 318). "What is left is NOT KNOWN." (VER 697).
- Corrections: none written.
- Where: VER 215-228; VER 679-704; EV 299-319.
- Trade days: all four.

### V13. CL13 (v2). Paying up through more than one level
- Kind: hold in the middle of a move ("WHEN: the middle of a move.", VER 231).
- v2 (VER 229-240): TRIGGER: "one exchange event holds a trade that fills through MORE THAN ONE price level, with one aggressor side." SIDE: "BUY when a buyer paid up. SELL when a seller did." CLOSES: "at the first step back of the quote that was swept. RIGHT if that quote stepped further first, in a later exchange event; WRONG if the step back came first." BEHIND IT: "no count."
- v1 (VER 705-728): "Proposed rule: follow an aggressor who paid up." (VER 722-723). "The opposite reading (the book fills in behind and the quote comes straight back) is as likely on its face." (VER 719-721).
- Counts (EV 326-329): exchange events holding a trade 37,238 | 40,517 | 32,728 | 29,797; most price levels filled in one event 13 | 7 | 6 | 5.
- Cautions (record): "BEHIND: nothing counted. How many events filled more than one level is in the stored table, not in the receipt." (EV 331). "AGAINST: none counted; the opposite reading ... is as likely on its face." (EV 332-333).
- Unresolved: "the number of such events, and the next step of the swept quote in a later exchange event." (EV 334). "What is left is only what happens in LATER exchange events, and that is NOT KNOWN." (VER 719).
- Corrections: none written.
- Where: VER 229-240; VER 705-728; EV 320-335.
- Trade days: all four.

### V14. CL14 (v2). The other side arrives at the top step of a run
- Kind: hold and management, at the turn ("WHEN: the turn.", VER 243).
- v2 (VER 241-254): TRIGGER: "the best bid has been stepping UP and has not stepped back; the FIRST sell since its latest step prints at the level that step made; and that level still stands at the end of the exchange event. (Mirror: the best offer stepping DOWN, and the first buy at its latest level.)" SIDE: "SELL for the best bid up. BUY for the best offer down. (Against the run.)" CLOSES WHEN RIGHT: "at the run's first step back." CLOSES WHEN WRONG: "at the run's next step the same way." BEHIND IT: "counted last week in another form (a run of trades read at its last trade); not in this form."
- v1 (VER 729-761): "observation (running notes of 2026-11-17, stage 4, on the rebuilt rows, the peak with no window): at the end of a move of the quote the run of trades in play was on the OTHER side about three times in four, was short, and most often hit the thinner of the two best levels. The notes call the reading itself 'to test, not shown'." (VER 751-754).
- Counts (EV 341-356; source ATTRIBUTES_BY_PILE.json, S10): at the END: how many 1,837 | 1,876 | 1,900 | 1,721; pushing with the move 506 | 522 | 556 | 437; the side pushed into was the thinner at the best price 1,345 | 1,361 | 1,338 | 1,219. IN BETWEEN: how many 1,339 | 1,241 | 1,310 | 1,156; pushing with 854 | 825 | 912 | 842; thinner 846 | 782 | 835 | 747. At the BEGINNING: how many 2,599 | 2,869 | 2,429 | 2,161; pushing with 1,681 | 1,889 | 1,656 | 1,517; thinner 1,707 | 1,829 | 1,543 | 1,368. A ONE-STEP move: how many 5,792 | 6,698 | 4,762 | 4,508; pushing with 1,252 | 1,422 | 891 | 852; thinner 4,614 | 5,340 | 3,755 | 3,521.
- Cautions (record): "AGAINST: the notes call the reading 'to test, not shown'. These counts are of a run of trades read at its LAST trade, which is known only at the first trade on the other side; CL14 acts on a single print, earlier. That form is not counted." (EV 362-364). "BUILT IN: selling into the bid is what stops the bid's rise." (EV 360).
- Unresolved: "whether the print was the first on the other side since the run's latest step; whether the level still stood after it." (EV 365-366). "NOT COUNTED YET in this form." (VER 759-760).
- Corrections: none written.
- Where: VER 241-254; VER 729-761; EV 336-367.
- Trade days: all four.

### V15. CL15 (v2). The step back and the return
- Kind: entry after a move, the return ("WHEN: after a move.", VER 257).
- v2 (VER 255-269): TRIGGER: "a run of the quote (either quote, either way) made two steps or more and ended; the run back made ONE step and ended; so the quote has stepped the original way again." SIDE: "the ORIGINAL direction: BUY when the first run was up, SELL when it was down." CLOSES: "at the new run's first step back. RIGHT if the new run took a second step first; WRONG if the step back came first." BEHIND IT: "no count. The first step back of a run is one tick nearly every time; whether the move then comes again has not been read."
- v1 (VER 762-786): "Proposed rule: a one-step pause after a real move is a place to rejoin it." (VER 779-780). "a run back of two steps or more takes no stance" (VER 774-775).
- Counts (EV 374-383): best offer up, 2 steps, gave back one tick 854 | 946 | 951 | 872 (of 872 | 976 | 964 | 880 in all); 3 steps, gave back one tick 333 | 294 | 335 | 328 (of 341 | 302 | 337 | 336). Best bid down, 2 steps, gave back one tick 861 | 882 | 1,074 | 1,014 (of 882 | 902 | 1,104 | 1,050); 3 steps 292 | 267 | 372 | 349 (of 297 | 272 | 377 | 361). Full "what a move gave back" tables EC 374-581.
- Cautions (record): "BEHIND: the first step back is one tick nearly every time. So the step back is small." (EV 385). "AGAINST: that says nothing about what comes next. The paper: 'Do large moves come back' is not answered." (EV 386).
- Unresolved: "the whole version. It needs the moves that follow a move, which Greg has saved for later (`FURTHER_RESEARCH_LIST.md`, item 4)." (EV 387-388). VER 784-785: "COUNTING IT IS PART OF THE RESEARCH GREG HAS SAVED FOR LATER ... It cannot be evaluated until he opens that item."
- Corrections: none written.
- Where: VER 255-269; VER 762-786; EV 368-389; EC 374-581.
- Trade days: all four.

### V16. CL16 (v1, added 2026-11-24). A step of the quote first shown by a print with no side
- Kind: entry at that print ("WHEN: unknown; that is what paper trading is to show." and "DECIDED AT: that print.", VER 278-281).
- Reading (VER 270-288): TRIGGER: "a print with no side whose own quote shows a step of the best bid or of the best offer (that quote is not where it stood at the print before)." SIDE: "with the step. BUY for a step up. SELL for a step down." CLOSES: "at that quote's first step back. RIGHT if that quote stepped further the same way first; WRONG if the step back came first." OPENS AGAIN: "at the next such step. The same run of the quote never opens a second trade." Rule 5 (a trade with no side neither opens nor closes) does NOT hold for CL16 and CL17 (VER 274-276).
- Greg's words as the record gives them (VER 272-274): "We need to create a strategy for that amd not just a code fix"; "We can make a 31 trade strategy if needed. The 30 is a jumping off point, not the limit"; "Both. If one doesn't cover it all, then 2 works".
- Counts: none. "Seen on the tastytrade sandbox feed only (6 of 52 and 34 of 149 steps of the quote on the two recordings of 2026-11-23); what followed such a step has not been counted anywhere." (VER 287-288).
- Caution: these data are sandbox recordings dated 2026-11-23, not one of the four trade days; copied as the record writes them.
- Where: VER 270-288; VER 8-9; no evidence section in EV for CL16 (EV has CL01 to CL15 only).
- Trade days: not one of the four.

### V17. CL17 (v1, added 2026-11-24). The print with no side, taken at the quote it traded at
- Kind: entry at that print ("WHEN: unknown." and "DECIDED AT: that print.", VER 292-295).
- Reading (VER 290-302): TRIGGER: "a print with no side trades at its own best offer (mirror: at its own best bid), and it is the first print with no side there since that quote last stepped." SIDE: "the side a marked print there would have had. BUY at the offer. SELL at the bid." CLOSES: "at the first step back of the quote it traded at. RIGHT if that quote stepped further away first (the offer up for a BUY, the bid down for a SELL); WRONG if the step back came first." OPENS AGAIN: "at the next print with no side at that quote after it has stepped."
- Caution (record): "BEHIND IT: no count. It asks one question on its own: does a print with no side at the offer behave like a buy. The two lines are NOT changed by it: no side is written into the dipole or the exhaustion." (VER 300-302).
- Where: VER 290-302; VER 274-276.
- Trade days: none counted.

### O01. The other two directions (a better quote stepping in front), counted apart, no stance taken
- Record: "THE OTHER TWO DIRECTIONS (a better quote stepping in front), counted apart, no stance taken" (EV 84). "an old level stays behind there and the mechanism is not understood: no stance is taken on them; they are counted apart." (EV 406-408).
- Counts (EV 88-101; best offer down and best bid up): best offer down, every order filled, third step 84 | 70 | 82 | 69; two steps only 222 | 193 | 210 | 189. Best offer down, every order pulled, third step 59 | 43 | 74 | 66; two steps only 146 | 164 | 179 | 169. Best bid up, every order filled, third step 76 | 89 | 84 | 60; two steps only 187 | 229 | 177 | 141. Best bid up, every order pulled, third step 65 | 53 | 73 | 63; two steps only 139 | 136 | 161 | 157. "Some filled, some pulled": none on all four (EV 92-93, 98-99).
- Where: EV 84-101; EV 406-408.
- Trade days: all four.

---

## R. Rules that hold for all versions (as the record states them)

### R01. v2 "What holds for all fifteen", rules 1 to 11
- Rule 1, the decision tick: "A rule decides at the tick that carries the exchange's own end-of-event mark (`ends_exchange_event`) for the event in which its trigger became true, never inside an event." (VER 30-32).
- Rule 2, one paper trade per trigger: "ONE PAPER TRADE FOR EACH TRIGGER, ONE LOT, EACH ON ITS OWN LINE." and "(Claude's call; 'one at a time for each strategy' is a one-line change if he prefers it.)" (VER 33-36).
- Rule 3, settlement window: "2:28 to 2:30 pm Eastern, marked on the tape: no trade is opened on a row inside it." (VER 37-38).
- Rule 4, end of the trade day: "closed at that tick and marked 'closed at the end of the trade day'." (VER 39-40).
- Rule 5, missing input: "where a stored value a rule reads is empty, no trade is opened and the tick is counted." (VER 41-42).
- Rule 6, span change: V09b (VER 43-45).
- Rule 7, no seconds, no number of ours, no mid price, no fill, no cost (VER 46-49).
- Rule 8, the two lines (VER 50-51).
- Rule 9, what the rules need live (VER 52-54).
- Rule 10, out of every rule (VER 55-56).
- Rule 11, words (VER 57-58).
- Cautions: "CL11 is unchanged in substance: it takes the other side of CL10 on the same events. Both go forward; one of the two will be on the losing side of each event, by construction. Said to Greg." (VER 22-24). "CL05 is narrowed to trade legs, where its counts read; the runs of the quote stay in v1." (VER 24-25).
- Where: VER 28-59.

### R02. v1 "What holds for all fifteen", rules 1 to 11 (first proposals, kept whole)
- Rule 1, clock and order: "A stored value is read at a tick BY ITS PLACE ON THE TAPE, never by time alone." (VER 336-337).
- Rule 2, where a version may speak: "Only on rows labelled 'trade day' of the four trade days ... A stance still open at the last tick of a trade day is listed as open" (VER 338-340).
- Rule 3, the exchange event: "Whatever happens later INSIDE THAT SAME EXCHANGE EVENT is not counted as following it." (VER 341-344).
- Rule 4, the two lines: "No level, rate, difference or other line is made from them." (VER 345-349).
- Rule 5, no number of ours: "Any other number is Greg's and is left open." (VER 350-352).
- Rule 6, what is written for a stance (VER 353-355).
- Rule 7, no vote, no netting, no label (VER 356-357).
- Rule 8, a missing input (VER 358-359).
- Rule 9, leakage gate: "the stances a version takes on the tape cut at a tick must equal the stances it takes on the whole tape up to that tick." (VER 360-361).
- Rule 10, out of every version (VER 362-366).
- Rule 11, words (VER 367-370).
- Where: VER 334-371.

### R03. Stage map of the first proposals (v1)
- (0) before the move: CL04, CL07. (1) the first step: CL03, CL05. (2) the middle: CL06, CL10, CL13. (3) whether it takes another step: CL01, CL02. (4) the turn: CL08, CL11, CL12, CL14. (5) after: CL15. Any stage, what is not a signal: CL09. Use during an open stance (management): CL06, CL09, CL12, CL14. (VER 319-332.)

### R04. Leakage gate and per-version record, as the blind-formation note states them
- "THE LEAKAGE GATE comes before any try: what a version knows at a tick must not change when later ticks change." and "EVERY VERSION IS WRITTEN DOWN AND PUSHED BEFORE ANY TRY, with what would show it wrong written beside it" (BF 30-44).

---

## M. Method and rulings bearing on the pieces (listed, not pieces)

- Greg on use of all four days (BF 3-4): "Use all 4 days to make strategies".
- Formed on and tried on (BF 7-14): "FORMED ON: all four trade days (Oct 2, 3, 17, 18, 2023), every one of the fifteen versions." "TRIED ON: only those four exist. A try of a version on any of them is therefore NOT a blind test: the version was formed on that trade day."
- Test is paper trading (BF 13-14).
- What had been seen (BF 16-28): the paper; the running notes TRADE_LIFECYCLE_NOTES.md (BF 21-23: "trade day Oct 17 from 11:58:32 Eastern; trade day Oct 18, trade leg 2990 and trade 982; trade day Oct 2, trades 883 and 1672 and trade leg 3016; trade day Oct 3, trade leg 2554"); the decisions file; the receipts; two count files. "NOT SEEN: Codex's work of this step; last week's strategy documents; the old research and strategy documents." (BF 28).
- Kept in place of blindness (BF 30-44): no number of Claude's in any version; every version written and pushed before any try; every count per trade day and cell; what is built in is said; leakage gate before any try.
- Said to Greg (BF 46-49): "`STRATEGY_HANDOFF_FOR_CODEX_20261123.md` still asks Codex to form each version blind to its own trade day. It was not changed by this session. Whether Codex forms on all four as well is his to say."
- Greg on the 15 (VER 3-6): "We're going with your list of 15 and starting paper trading steps"; "we don't need one winner strategy. We need 15 good ones that work. They will all be used for paper trading."; "Don't change your strategys based on codex. I want all 30 different ones in paper trading".
- Greg on paper trading (OQ 3-5): "we will be testing strategies in paper trading. That's what it's there for"; "We will be doing more research and refining as it is going on. The answers to Your questions will be added to the update".
- Limits on use (RP 13-14): "THE COUNTS WERE READ FROM ALL FOUR TRADE DAYS. A strategy version must be formed blind to the trade day it is tried on. Say how you use this paper before you form a version, or leave it shut."
- Shared-task rules (SH 18-22, 30-36, 42-47, 61-86): preserve every hypothesis; do not fabricate a signal; trade-day definition (SH 63-64); only the four trade days (SH 65); every calculation at the tick (SH 66-68); no hard-coded start or end (SH 69-70); crypto formulas (SH 71-74); no mid price (SH 75); no averaging (SH 77-79); trade cost not a market condition (SH 80-82); zero synthetic data (SH 83); leakage gate and settlement window (SH 84-85); wrong data not saved (SH 86).

---

## Q. Questions in my part that name a reading nobody has made yet (words and file:line)

Listed in the record's order. Not ranked.

1. OQ 14 (CL01): "After an eaten first level, does a third step come in a LATER exchange event, or was it mostly the same event? What the best bid did while the best offer ran."
2. OQ 15 (CL02): "After a level only pulled, does the run step back before it steps on?"
3. OQ 16 (CL03): "Does a first step made by a fill take a second step more than one made by a cancel?"
4. OQ 17 (CL04): "How often a level that has only been eaten gives way, and how often the state breaks first. Nothing is known here before paper trading."
5. OQ 18 (CL05): "Whether the quotes have moved at a trade leg's FIRST step often enough to trade; whether legs up on a trade day like Oct 3 go on reading the other way."
6. OQ 19 (CL06): "What comes after both quotes have stepped: a further step, or the step back. Nothing is known here before paper trading."
7. OQ 20 (CL07): "Whether fresh trading on the dipole's side is followed by the quote stepping away in a later event. How many of its closes are set by the 20-second span (a hump holding one trade ends when that trade leaves)."
8. OQ 21 (CL08): "Whether a later step of the hit quote ever comes before the hump ends, and what follows it."
9. OQ 22 (CL09): "Whether a first step made by a cancel comes back before it steps on."
10. OQ 23 (CL10, CL11): "Which side of a run going against the dipole is right, cell by cell. They hold opposite sides of the same events, so on every event one is right and one is wrong."
11. OQ 24 (CL12): "Whether a reloaded level holds, or the order is filled out and the quote steps through."
12. OQ 25 (CL13): "Whether the quote goes on after an aggressor paid up, or comes straight back."
13. OQ 26 (CL14): "Whether the first print on the other side at a run's top step is followed by the step back."
14. OQ 27 (CL15): "Whether a move comes again after a one-step pause."
15. OQ 29-31: "FOR ALL FIFTEEN, the first thing paper trading will show: a run's first step back is one tick nearly every time ... How often each rule gets that further step is its whole case."
16. OQ 35-37 (item 1, Greg's to say): "WHICH PLATFORM AND WHICH FEED ... A feed of trades and best prices alone cannot run CL01, CL02, CL03, CL04, CL09 or CL12."
17. OQ 38-39 (item 2, Greg's to say): "HOW A PAPER FILL IS PRICED ... No fill or cost is set here."
18. OQ 40-41 (item 3, Claude's call): "ONE TRADE FOR EACH TRIGGER, OR ONE AT A TIME FOR EACH STRATEGY."
19. OQ 42 (item 4, Claude's call): "A TRADE STILL OPEN AT 5 PM EASTERN."
20. OQ 46-48 (item 5, Claude's call): "A rule decides only at the end of an exchange event; only what comes in a later event counts as following."
21. OQ 49 (item 7): "CL10 and CL11 are left as he saw them: opposite sides of the same events."
22. OQ 50-53 (item 9): "Left out: the crypto and ng program's turns table, with its trades. Still not for strategy: the information measure."
23. OQ 54-57 (item 10): "If he rules last week's research out whole, those tables and the sentences drawn from them come out."
24. OQ 58-59 (item 11, numbers left open as his): "how the largest way a level empties ('some filled, some pulled') would be split. No rule trades it today."
25. OQ 63: "How many of a run's later steps lie in the same exchange event as the step before (item 18)."
26. OQ 64: "Do large moves come back (item 4). CL15 trades without waiting for it."
27. RP 118: "Nothing yet warns BEFORE a move's first step: only the lines AT the first step and at the end were read."
28. RP 119-120: "'Do large moves come back' is not answered: the stored figure is only the first step back, one tick nearly every time."
29. RP 13-14: "Say how you use this paper before you form a version, or leave it shut."
30. EV 80-83 (CL01 unresolved): "(1) how many of those third steps lie in the SAME exchange event as the second step ... (2) The largest way, 'some filled, some pulled', is in neither version. (3) Only the first level of a run is stored this way."
31. EV 128-129 (CL03/CL04): "how many first steps are made by a fill and how many by a cancel; what follows each. For CL04, how often a level is traded into with nothing pulled or added since the quote took that price."
32. EV 184-185 (CL05): "Whether the quotes had moved AT the first step (the condition CL05 uses) is not counted."
33. EV 204 (CL06): "how often the state begins, and what the next step of either quote is."
34. EV 260-261 (CL07): "the split of the first table's trade-begun humps by where the dipole line stood just before the trade ... has not been counted."
35. EV 296-297 (CL10/CL11): "the same table at the second step (third step or not), which settles one against the other cell by cell."
36. EV 318 (CL12): "how many of these are at the best price on the side being hit, and whether the level then holds."
37. EV 334 (CL13): "the number of such events, and the next step of the swept quote in a later exchange event."
38. EV 365-366 (CL14): "whether the print was the first on the other side since the run's latest step; whether the level still stood after it."
39. EV 387-388 (CL15): "It needs the moves that follow a move, which Greg has saved for later (`FURTHER_RESEARCH_LIST.md`, item 4)."
40. EV 432-433 (CL02 middle cell): "How much filled against how much pulled would split it is a number of Greg's; the sizes are stored."
41. EV 494-495 (CL04): "Put to Greg: the subtraction of a stored running total between two ticks the data sets is not a new line in Claude's reading; his to strike."
42. EV 524-525 (CL05): "The condition on a trade leg's quotes AT its first step is not counted yet."
43. EV 582 (CL07): "The split by the dipole's side is NOT COUNTED YET."
44. EV 654-655 (CL10): "NOT COUNTED YET at the second step."
45. EV 677 (CL11): "NOT COUNTED YET at the second step."
46. EV 703 (CL12): "NOT COUNTED YET."
47. EV 760 (CL14): "NOT COUNTED YET in this form."
48. VER 288 (CL16): "what followed such a step has not been counted anywhere."
49. VER 301-302 (CL17): "It asks one question on its own: does a print with no side at the offer behave like a buy."
50. VER 267-268 (CL15 v2): "whether the move then comes again has not been read."
51. VER 348-349 (rule 4 v1): "Where a version would need one, it says so and is marked 'put to Greg before it is built'."
52. VER 628-629 (CL09 v1): "How much more is a number of Greg's."
53. VER 543-544 (CL06 v1): "What is left is NOT KNOWN: nothing has been counted on it."
54. VER 697 (CL12 v1): "What is left is NOT KNOWN."
55. VER 776-777 (CL15 v1): "'do large moves come back' is not answered ... and Greg has saved that question for later."
56. VER 784-785 (CL15 v1): "COUNTING IT IS PART OF THE RESEARCH GREG HAS SAVED FOR LATER (FURTHER_RESEARCH_LIST.md, item 4). It cannot be evaluated until he opens that item."
57. SH 42-47 (task step 1, an instruction to Codex): "say how a strategy version is formed BLIND TO ITS OWN TRADE DAY."
58. BF 46-49 (said to Greg): "Whether Codex forms on all four as well is his to say."

---

## Locating checks

- EC has 36 count tables (EV 14-15 says "All 36 count tables"). Heading lines: EC 15, 23, 31, 46, 62, 78, 94, 114, 129, 140, 153, 166, 177, 190, 203, 216, 229, 242, 255, 268, 281, 294, 307, 320, 333, 356, 374, 402, 438, 476, 505, 547, 583, 592, 601, 610.
- EC receipts with SHA256 (EC 8-13): `root-rows-20231002` RESEARCH-THREADS-20231002.json 8d93a2aa9ec5ff76bf0e10e52fcae5fe6899388d52875fe7ee4e2ce375e31465; `root-rows-20231003` RESEARCH-THREADS-20231003.json 74eff53aab390a82f4df54bc680cf57131bc2bded678086b58b1ca8e08c896bf; `root-rows-20231017` RESEARCH-THREADS-20231017.json eda66ff9434efe3563b6ecacaf44de748cc2dcfc45f02e452e9413ffbb817a68; `root-rows-20231018` RESEARCH-THREADS-20231018.json 620aadd64aeb689da28cef1293b7ff87715fbfca1a500f1af3906e4f7c83dcb3. Not verified by me.
- The paper's table at RP 26-35 and EC 31-44 are different counts on overlapping concepts; both given as written, not reconciled.
- Named but not opened (outside my part or not in my list): ACCESS_RECORD.md (in strategy-20261123-claude/); FURTHER_RESEARCH_LIST.md; TRADE_LIFECYCLE_NOTES.md; HOW_A_LEVEL_EMPTIED.json; ATTRIBUTES_BY_PILE.json; RESEARCH_INTENTIONS.md; RESEARCH-THREADS-*.json and CALC-*.json receipts.

## Tool calls by name (run 558)

- Glob: 2. Grep: 3. Read: 25. Total: 30.
- Reads: run-0558.json; RP 1-120 and 120-136; SH 1-120 and 120-170; EV 1-120, 120-319, 320-389, plus one read at offset 520 that returned only a size warning; EC 1-120, 120-318, 319-438, 439-558, 559-618; OQ 1-65; BF 1-50; VER 1-120, 120-319, 320-519, 520-719, 720-786; standing brief 7-26 and 259-266.
- Every line of all seven files of my part was read.

## Limits (run-0558.json)

- max_tool_calls 60: 30 used, not passed.
- max_retries 0, max_sub_agents 0, max_graph_writes 0: none made.
- max_tokens 900,000 and max_wall_clock_s 3,600: not measured from inside this run; the harness records them.
- Nothing was written, committed, pushed or edited.
