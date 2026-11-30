# Builder run 470, started a third time (Sonnet): ticket 48, the pre-birth mended and combined, the fires with no historic trade open, the exhaustion line as a hold piece and an exit piece

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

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
