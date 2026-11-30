# Builder run 470, third start, ticket 48: the pre-birth mended and combined, the uncovered fires, the exhaustion as hold and exit

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 3

Builder 470, ticket 48, second start: R1 to R5, P10, P11 and P12 are all coded, checked on real rows and pushed to ccr-e06e2ba0-esr681. The last push is a770720. One thing is not done: the outputs of this start are not in a markets-data checkout with MANIFEST entries (see "Outputs" below).

Tool calls: about 55, counted from my own log. Bash about 38 (several were background launches), Read 7, Grep 2, Write 5, Edit 2, plus this hand-back.

Working copy: /home/user/wt/b470, branch b470. I did not show a diff and wait for a go before writing. I took your standing instruction to continue to ticket 48 as the go.

CHECKS (one file at a time, light commands)
- Passing: test_research_rules_pieces 5, test_research_pieces_joined 6, test_research_prebirth 9, test_research_prebirth_combine 6, test_research_uncovered_fires 4, test_research_exhaustion_hold 5.
- test_research_prebirth_combine failed twice, both times as test bugs, not code bugs.
  - It used the length-measure name `tape_trades`, but research_combine's own name is `trades`. I fixed that.
  - Its six-pairs test split the word on " | ". The stored word is a plain word with the counts in a separate column. I rewrote it to recount the "here" counts from the real pieces and re-derive the word from them.
  - The combine check takes about 4 minutes.
- test_research_uncovered_fires failed once at the first run. My program counted only the entry rules' fires (8,394), while your 8,605 is every rule's fires. I now keep every rule's fires with a `kind_of_its_opening_piece` field on each line, so nothing is left out. The check now asserts 8,605, 8,083 and 9,424.

R1 TO R5 (code and checks were in the working copy; pushed)
- R1: moments 2 to 4 are read strictly before the trade's start tick by tape position, as moment 1 was. Every pre-birth reading carries its own read position, and the check asserts it is below the start position for every trade.
- R2: each line says whether the tick before the start is inside the trade before, its end tick, or in a stretch with none open. The three are laid as splits beside "all trades" in P9 and P10.
- R3: the amount word is renamed "amount placed among the day's trades". Beside it are the amount itself and "amount placed among the trades before this one" ("none" under two earlier trades).
- R4: every lean file has the trades of each day beside the yes/no. It writes `too few to say` where any day's cell holds fewer trades than the reading has values. This covers P9's lean file, the P7 pieces-joined file and the P10 lean.
- R5: the receipt carries `how_a_closes_side_is_decided` (the union of that rule's fires since its previous close; a close with nothing fired has no side; a buy+sell word counts on both sides). P5 now has the fields `entry_on_its_side_at_or_before_the_start`, `hold_on_its_side_while_open`, `exit_on_its_side_in_the_last_part_or_at_the_end_tick`, `exit_on_its_side_in_any_part_or_at_the_end_tick` and `all_three_on_its_side_headline`. The pieces-joined head file (`research-pieces-joined-READ-FIRST.txt`) names the two exit windows. It says "went on for more than its own last third" is the first plus middle part by construction, and gives instead the ticks after the first exit piece in thirds of that count.

P9 RE-RUN ON THE THREE TRADE DAYS (old tip 028b226 against new)
- Unchanged: every moment-1 reading. The dipole's side at the tick before the start is unchanged and stands:
  - Against the trade (other), by ticks, longest / middle / shortest: 324 / 285 / 247 (2023-10-02), 344 / 286 / 259 (2023-10-03), 311 / 269 / 230 (2023-10-17). The longest is larger on all three trade days.
  - With the trade (own): 270 / 305 / 333, 280 / 336 / 353, 234 / 280 / 319. The shortest is larger on all three.
- Moved: the moment-4 readings moved, 90 of 102 cells in the "all trades" split. The moment-2 readings moved, 87 of 102.
- Unchanged among those readings: 12 of 102 at moment 4 and 15 of 102 at moment 2.
- The "start of the hump before that" readings did not move (90 of 90).
- Amount-word cells are renamed rather than moved, so their cells are not compared (432 old keys are gone by the rename).
- New lean file: yes 4,052, no 1,564, tie 436, not on all three days 963, too few to say 296.

P10 THE PRE-BIRTH COMBINED
- Base, by ticks: the dipole's side at the tick before the start (own, other, none), laid against the third by length.
- Shortest / middle / longest, each day side by side (2023-10-02 / 2023-10-03 / 2023-10-17), "up other" row: 113/131/158, 128/145/177, 102/109/135. Longest is larger on all three trade days.
- "Up own" row: 176/159/135, 176/164/135, 172/165/139. Shortest is larger on all three.
- The "down" rows lean the same way on all three trade days: other to longest, own to shortest.
- "None" cells hold 4 to 11 trades per third and carry no lean.
- Exceptions, each trade on its own line (ticks / trades / seconds):
  - 2023-10-02: 517 / 538 / 463
  - 2023-10-03: 539 / 559 / 434
  - 2023-10-17: 464 / 466 / 375
- Second pieces: 940 readings were laid on the six pairs. 60 lean the same way on all six pairs. They are by ticks 29 for ups, by seconds 29 for ups and 1 for downs, and by tape trades 1 for downs.
  - Those 60 are mostly the pieces-of-the-32 readings in the stretch before the start (CL03, CL06, CL07, CL16, CL17, CX03; entry pieces and the closes of CL07, CL12, CL16, "on its side" and "against it").
  - The dipole, the line and momentum readings do not reach all six pairs.
- Third pieces: 9,496 lines, only for second pieces that qualified.
- Unexplained by ticks, no / yes (left unexplained is "yes"): 2023-10-02 176 / 341; 2023-10-03 167 / 372; 2023-10-17 164 / 300. So most exceptions remain unexplained by ticks.
- Both cautions are written into `research-prebirth-combine-READ-FIRST.txt`: the stored program's start rule reads the 60-second lean, and a trade's length is the program's own ending.
- The quote's next change (the `after.` columns) is laid in the quote-counts, quote-takes and quote-laid files.

P11 THE FIRES WITH NO HISTORIC TRADE OPEN
- Counts match yours: 8,605 / 8,083 / 9,424 fires (a buy+sell fire gets one line for each side, so 2023-10-03 has 8,084 lines).
- By kind, 2023-10-02 / 2023-10-03 / 2023-10-17:

| Kind | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---|---|---|
| entry | 8,394 | 7,870 | 9,204 |
| hold | 68 | 80 | 80 |
| exit | 10 | 6 | 13 |
| not said in its file | 133 | 127 | 127 |

- The quote's next change, with the fire / against it (per-day counts are in the lean file), leans WITH on all three trade days for CL01, CL02, CL03, CL04, CL05, CL07, CL08, CL09, CL10, CL11, CL13, CL14, CL17, CX07, CX13 and CX14.
  - Example, CL03 with / against: 1251/318, 1264/299, 1164/351.
- It leans AGAINST on all three days for CL06 (702/1020, 601/1018, 747/1149), CL16 (39/63, 30/48, 63/128), CX11 (2/33, 5/35, 3/45) and CX12 (1/32, 4/36, 3/29).
- Followed by a historic trade on its side, yes / no:
  - Yes on all three days: CL03 (859/710, 862/701, 813/702), CL06, CL08, CL10, CL14, CL17, CX13, CX14.
  - No on all three days: CL05, CL07, CL11, CL15, CX11, CX12.
- Not the same on all three days, so not laid as a lean: the other cells. A cell with too few fires says `too few to say`.
- Caution: most rules lean "with" in the quote's next change. I did not take a base rate for the quote's next change on all ticks, so this is not yet a finding about the rules.

P12 THE EXHAUSTION LINE AS A HOLD PIECE AND AN EXIT PIECE
- Nine joint states of the 20-second line and the 60-second dipole relative to the trade, read from the stored `research_columns` at each tick.
- The pieces table has the same fields as the 32's, plus `where_it_comes_from`: "one of the 32" (CX11, CX12) or "found by the research". No piece is called a lesser reading.
- Marks (50, 100, 200, 400, 800 ticks after the start), "ended by twice the mark / still open", in the state against the rest, 2023-10-02 / 2023-10-03 / 2023-10-17. These are all directions together: your 6/88, 11/108, 7/78 were the ups only, and my marks count gated table ticks, so they are not directly comparable.
  - "Line with, dipole against" at 50 ticks: 15/204, 19/211, 18/180. The rest: 261/1192, 231/1291, 216/1123. More of them still open than the rest, on all three days.
  - The same state at 100, 200 and 400 ticks: more still open than the rest, on all three days. At 800 ticks it is fewer / more / more, so no.
  - "Line against, dipole with" at 50 ticks: 45/111, 38/135, 30/98. The rest: 231/1285, 212/1367, 204/1205. Fewer still open than the rest, on all three days.
  - The same state at 100, 200, 400 and 800 ticks: fewer still open, on all three days. At 200 ticks: 50/25, 51/29, 36/17. At 400 ticks: 29/7, 23/6, 29/4. The 800-tick cells hold 8, 16 and 6 trades, small.
  - So both of the thirty-sixth session's leans stand on all three trade days.
- Other states that also lean the same way on all three days (counts are in the lean file), plus the quote counts (e), the exit file (c) and the hold-parts file (b). Examples: "line with, dipole with" (more still open at 50, 100, 200 ticks) and "line against, dipole against" (fewer still open at 50, 100 and 200 ticks, more at 400).
- Filling the gaps (d): the marks file carries the groups "a hold piece of the 32 on its side", "no hold piece of the 32", "the line with the trade at the mark", "joined" (hold piece AND line with), and each alone.
  - The joined cells are small. At 50 ticks "line with, dipole against" holds 13, 17 and 17 trades. Several joined cells are ones I wrote `yes` for and then confirmed hold at least two trades per cell.
  - Do not read the joined groups as larger than the cells shown.
- (b) as asked, "still open through the next part", is true by construction because the parts are thirds of the trade's own ticks. It is written into `research-exhaustion-hold-parts.csv` with that note. The not-by-construction form is the marks file.
- (c) the exit counts (ticks before the end of the first stand, in which part, and in thirds by place of the ticks after it, plus the trades that never showed it) are in `research-exhaustion-exit.csv`, per state and per trade group.
- Nothing is coded as a rule or option.

OUTPUTS
- In /home/user/out/run470/: prebirth/, prebirth-combine/, uncovered/, exhaustion/ (and prebirth-old/, a scratch copy of the old P9 for the comparison above, which can be deleted). These are outside the daily files and have not been committed anywhere.
- Per the rule that outputs go to a markets-data checkout with a MANIFEST.json entry (path, bytes, sha256, source), I did not place them. Greg's code-only rule and your file layout decide where; tell me the folder and I will write the entries.

NEW CODE
- /home/user/wt/b470/tools/decider/research_tick_reads.py (shared tick reads)
- /home/user/wt/b470/tools/decider/research_uncovered_fires.py
- /home/user/wt/b470/tools/decider/research_exhaustion_hold.py
- /home/user/wt/b470/tools/decider/research_prebirth_combine.py
- Their checks in /home/user/wt/b470/tests/agent_program/ (test_research_uncovered_fires.py, test_research_exhaustion_hold.py, test_research_prebirth_combine.py)
- Changed: research_prebirth.py, research_pieces_joined.py, research_rules_pieces.py and their three check files.

NEXT
- The ticket's box can be marked once the auditor's rows for this start exist.
- Open: your word on where the four output folders go, and whether the quote "with" lean needs a base rate before any of P11 is read as a finding.

## Hand-back 2 of 3

Builder 470, P13 is pushed and its check is clean. The last push is 1dfe7ec on ccr-e06e2ba0-esr681, carrying commit c1534fa (found with `git log --no-merges`). The prebirth-old scratch folder is deleted. `pgrep` showed only the many-columns run (drive.py) and research_sheet; I ran one command at a time.

TOOL CALLS in this part: 6 (Bash 5, plus this hand-back). Since the last hand-back that makes about 61 for the run (earlier part about 55).

CHECK
- The check first failed (the base file did not exist), then passed.
- test_research_uncovered_fires.py: 6 passed in 19 s.
- The base-(a) check recounts, for each trade day and each side, the quote's next change up / down / none over every table tick with no historic trade open. It makes the count directly from the stored rules-say positions, the program-trades start and end, and the stored `after.` columns. It asserts the base file equals that count. It also asserts that the "with" and "against" columns follow from up and down.
- A second check recomputes the lean-against-base word from its four written counts.

FILES in /home/user/out/run470/uncovered/ (all three trade days)
- research-uncovered-fires-base.csv
  - (a) every tick with no historic trade open, up / down / none, buy reading (best bid, with = up) and sell reading (best ask, with = down), each apart.
  - (b) the same over the ticks with no trade open at which any rule fired on that side.
  - (c) each rule's own fires with a historic trade open, with and against.
- research-uncovered-fires-lean-against-base.csv
  - Per rule, side and trade day it writes the four counts (rule with / against / base with / base against) and says above the base, below it, or the same share.
  - The word comes from cross-multiplying those counts. No band is chosen, so "the same share" means exactly equal.
  - It shows "too few to say" where the rule's or the base's cell holds fewer than two.
  - "The same side of the base on all three trade days" is yes only where all three trade days stand on the same side of their own base. That is given for base (a) and, in another column, base (b).
  - Base (c) is laid beside each rule as `inside_a_trade_with_against_<day>`.
- research-uncovered-fires-READ-FIRST.txt says what the base is, and that "most rules lean with" is not a finding until it is read against the base.
- The older lean file and the other P11 files are unchanged.

BASE (a) AND (b), up / down / none, 2023-10-02 / 2023-10-03 / 2023-10-17
- (a) buy reading (best bid): 81,276 / 72,089 / 0; 82,264 / 70,335 / 0; 85,496 / 88,260 / 196.
- (a) sell reading (best ask): 69,687 / 83,678 / 0; 70,604 / 81,995 / 0; 75,126 / 98,719 / 107.
- (b) buy: 2,370 / 1,312 / 0; 2,121 / 1,197 / 0; 2,290 / 1,563 / 3.
- (b) sell: 1,198 / 2,249 / 0; 1,203 / 2,221 / 0; 1,430 / 2,523 / 1.
- The base is not even. In (a) the "with" share is 53 percent for a buy reading and 55 percent for a sell reading on 2023-10-02, near 54 and 54 on 2023-10-03, and 49 and 44 on 2023-10-17. So a lean "with" has to beat that, not 50 percent.

WHERE EACH RULE STANDS AGAINST BASE (a)
Counts are rule with / against, then the base's with / against, then the word, each trade day side by side in the order 2023-10-02 / 2023-10-03 / 2023-10-17. They are all in the lean-against-base file. The rule counts per side are:

The sixteen "with" rules, per side (buy, sell), rule with / against:
- CL01: buy 34/6, 23/3, 62/10; sell 28/5, 27/6, 43/9
- CL02: buy 50/14, 47/6, 49/14; sell 80/20, 42/4, 39/9
- CL03: buy 706/163, 573/146, 571/190; sell 545/155, 691/153, 593/161
- CL04: buy 86/25, 54/25, 66/22; sell 55/19, 70/21, 83/31
- CL05: buy 118/33, 134/25, 141/49; sell 126/32, 115/32, 107/23
- CL07: buy 133/44, 141/41, 108/55; sell 105/28, 141/51, 124/32
- CL08: buy 77/16, 95/15, 84/27; sell 94/24, 85/19, 82/25
- CL09: buy 384/76, 347/42, 487/95; sell 432/61, 352/67, 482/61
- CL10: buy 88/72, 99/76, 77/70; sell 116/88, 80/62, 167/121
- CL11: buy 116/88, 76/66, 147/140; sell 103/56, 116/58, 97/50
- CL13: buy 37/3, 45/4, 52/8; sell 41/3, 29/4, 38/3
- CL14: buy 298/134, 281/122, 247/162; sell 256/129, 290/123, 248/119
- CL17: buy 71/18, 56/20, 139/39; sell 91/33, 87/27, 115/43
- CX07: buy 31/1, 17/2, 8/1; sell 0/0 on every trade day
- CX13: buy 56/16, 52/15, 28/8; sell 0/0 on every trade day
- CX14: sell 44/17, 41/19, 78/13; buy 0/0 on every trade day

The four "against" rules, per side, rule with / against:
- CL06: buy 327/538, 312/497, 337/564; sell 375/482, 289/521, 410/585
- CL16: buy 17/35, 13/30, 32/60; sell 22/28, 17/18, 31/68
- CX11: buy 2/33, 5/35, 3/45; sell 0/0 on every trade day
- CX12: sell 1/32, 4/36, 3/29; buy 0/0 on every trade day

Against base (a):
- Above the base on both sides and on all three trade days: CL01, CL02, CL03, CL04, CL05, CL07, CL08, CL09, CL10, CL13, CL14, CL17. CX07 buy, CX13 buy and CX14 sell also stand above on all three.
- CL11: the sell side stands above on all three days. The buy side stands above on 2023-10-02 and 2023-10-17 but BELOW on 2023-10-03 (76/66 against a base of 82,264/70,335), so the buy side is "no".
- CX07, CX13, CX14 on the side they never fire on, and CX11 sell and CX12 buy, have zero fires, so they show "too few to say".
- Below the base on all three trade days, both sides: CL06 and CL16, so "against" holds against the base. CX11 buy and CX12 sell also stand below on all three, but the counts are small (CX11 buy 2/33, 5/35, 3/45; CX12 sell 1/32, 4/36, 3/29).
- Base (b) gives the same words, with one difference: CL11 buy is "yes" there (above on all three) while CL11 sell is "no" there. The two bases disagree on CL11, so CL11 is the one rule whose lean depends on which base is used.
- So the "with" lean of the sixteen and the "against" lean of the four stand against the base. The base's own 44 to 55 percent "with" share is not what carries them. The two cases that do not stand on one side in every cell are CL11 buy (a) and CL11 sell (b).

CAVEAT
- The three trade days' (a) bases move: the sell reading's "with" share is 55, 54 and 44 percent. A rule "above the base" is above its own trade day's base each time.
- The with/against counts are the next change of one quote from the tick, in the stored `after.` columns, so they are known only afterwards and are for research only.
- The dispositions for P11's lines are unchanged: no line is left out and buy+sell fires keep one line for each side.

Code: /home/user/wt/b470/tools/decider/research_uncovered_fires.py and /home/user/wt/b470/tests/agent_program/test_research_uncovered_fires.py.

## Hand-back 3 of 3

Builder 470: P13 and V1 to V8 are done, checked and pushed to ccr-e06e2ba0-esr681. The last of my commits is 3743df4, and the working copy /home/user/wt/b470 is clean. The three trade days' outputs are re-made in /home/user/out/run470/ in the folders prebirth, prebirth-combine, uncovered and exhaustion. The scratch folder prebirth-old is deleted.

Commits, one point each, each subject carrying "PROPOSED, NOT YET READ BY THE REVIEWER" and "[skip ci]":
- P13: c1534fa. Its subject lacks both markers, because I wrote it before your V8 word and did not rewrite history.
- V4: c564d0a
- V3: 06c41e8
- V6, the stretch bound: c015414
- V7: fe7b9f2
- V5: 2805bd1
- V1, V2 and the V6 six-pair recount: a87717d and 3743df4. They share one function, so I did not split them.
- V8 is a rule I followed from here on, with no code.

Checks (all clean, run one file at a time):
- test_research_prebirth_combine: 8 passed, 927 s.
- test_research_prebirth: 11 passed.
- test_research_pieces_joined: 6 passed.
- test_research_uncovered_fires: 7 passed.
- test_research_exhaustion_hold: 6 passed.
- The combine check twice failed on my own test or code bug before it passed:
  - The first time, the recount of "found" counts failed. I had zeroed the base counts when the reading was absent on the day laid on, instead of checking each day separately.
  - The second time, a base count was wrong. I fixed it once, as the rule says.
- For V3 and V5, and for part of V1, V2 and V7, I wrote the code and the check in the same step, so the check was not seen failing first. Its failure at the end was always on my own bug, not on loosened tests.

What changed:
- P13: the base is beside every rule's with and against count. This was handed back earlier and now stands with V7 applied.
- V1:
  - Every dipole side, change and amount whose read is the base's own read for that trade is "cannot (the base's own fact)". The test is by read moment and read position, per trade. At moment 1 the change and amount are always the base's own fact.
  - "The trade began at the tick after the trade before ended, or after a gap" is its own reading.
  - Every stretch reading is "not laid: no gap" on the no-gap trades. Those cells are not cells of the reading, and the base alone is counted only over the trades the reading is laid on.
- V2:
  - Each cell is written beside the counts the base alone gives for the same trades, and beside its lean word.
  - The word says whether the cell moves the base's split toward the shortest or the longest, by cross-multiplied counts, or does not move it.
  - The same-way-on-all-six-pairs word is said of that movement. The READ-FIRST says a reading with no information of its own takes on the base's lean, and that 18 of the earlier 60 were the base's own values.
  - The check recounts the found, here and base-alone counts for every cell from the stored pieces, recomputes the word, and holds the reading-level word `qualifies` to the six-pairs file.
- V3: "amount placed among the day's trades, known only afterwards" is left out of the before-the-start readings and out of P10. Only "amount placed among the trades before this one" is used.
- V4: the floor of five trades for each value is written as our choice, not Greg's. A cell of two values needs ten trades, of three values fifteen. It applies to the P7, P9, P11, P12 and P13 lean files. I read "for any of its values" as "for each of its values"; say if you meant only the smallest value.
- V5:
  - The P12 READ-FIRST and the receipt carry the circle, and say the parts of a trade are known only afterwards. The states, exit and quote files carry a `parts_are_known_only_afterwards` field.
  - New file `research-exhaustion-quote-by-mark.csv` holds the state at the mark against the quote's next change at 50, 100, 200, 400 and 800 ticks. It is a separate file, not rows in the quote file, because its shape differs. A check recounts the 100-tick counts from the stored files.
- V6:
  - The stretch before a start carries its first and last tick index. A check asserts for every trade of 2023-10-02 that the last is the tick before the start, by index and by tape position.
  - The six-pair recount is under V2.
- V7: a buy+sell fire has one line with side "buy+sell". It is counted in its own column (`fires_on_both_sides_<day>`). It is in no with / against cell and no base. 2023-10-03 has one.

HOW MANY SECOND PIECES MOVE THE BASE'S SPLIT THE SAME WAY ON ALL SIX PAIRS
- 891 second pieces were laid. 109 move the base's split the same way on all six pairs. This replaces the earlier 60 (then 378 before the movement word was made against the base alone).
- By measure and direction:

| Measure | Up | Down |
|---|---|---|
| ticks | 14 | 17 |
| tape trades | 25 | 15 |
| seconds | 21 | 17 |

- The 109 are mostly stretch readings inside the gap trades: CL01 to CL17 entry and close readings, CX06, CX07, CX11 to CX14, and the entry, exit and hold stretch groups.
- The rest are a few 20-second flow readings of the trade before (the flow sum and the flow sold, "amount placed among the trades before this one") and, for tape trades up, the kind of ending and the gap-or-not reading.
- None of the dipole's own readings, the 20-second exhaustion line or the momentum readings is among them.
- Exceptions left unexplained by ticks, counting those that no all-six-pairs piece moves. Each trade day's exceptions are unexplained / explained: 2023-10-02 208 / 309, 2023-10-03 230 / 309, 2023-10-17 115 / 349. The trades and seconds measures are in the unexplained file.

PIECES THAT HOLD ON ONE TRADE DAY AND NOT ON ANOTHER (nothing is dropped for it)
- `research-prebirth-combine-cells-by-trade-day.csv` is new, in /home/user/out/run470/prebirth-combine/. It lists every cell's movement on each of the three trade days (toward the shortest, toward the longest, no move, too few to say, or not laid) with the counts beside it. It has 5,515 cells.
- Of the 4,483 cells laid on all three trade days, 1,091 (501 readings) hold at least fifteen trades on each day and move the split differently on at least one day. Examples:
  - seconds down, "20s flow bought | end of the trade before | change = same", reading value "own": toward the shortest on 2023-10-02 and 2023-10-03, toward the longest on 2023-10-17. Counts: 134 / 103 / 80, 147 / 118 / 84, 113 / 95 / 53, each against base alone 178 / 146 / 114, 205 / 168 / 121, 162 / 120 / 75.
  - seconds down, the same reading with value "fell": toward the longest on 2023-10-02, toward the shortest on the other two.
- The next research step, what differs between these trade days, can start from that file.
- Rule readings from P13 and P12:
  - CL11 buy stands above the base (a) on 2023-10-02 and 2023-10-17 but below it on 2023-10-03 (116 / 88, 76 / 66, 147 / 140). CL11 sell stands above base (a) on all three days but not on base (b).
  - P12 "line with, dipole against" at 800 ticks: fewer open than the rest on 2023-10-02 (22 / 8), more on 2023-10-03 (19 / 9) and 2023-10-17 (19 / 16). At 800 ticks the cells are small.

Light commands throughout: the combine check and run are the only long ones, each run alone.
