# Scout run 557 (Haiku): ticket 50, the research pieces of its part of the whole record

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Scout run 557 (Haiku): ticket 50, the research pieces of lines 8899 to 10123 of ROOT_GAMEPLAN_DECISIONS.md

**Answer first.** My part is `/home/user/markets-data/tasks/family-research-20261022/research-union-current/root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md` lines 8899 to 10123, all of them. I found 27 pieces (P01 to P27), 27 questions (Q01 to Q27) that name a reading nobody has made yet, and 12 non-piece groups (N01 to N12) so that nothing is dropped. The last line I read is 10123, the file's last line. No figure of my limits file was passed (15 of 60 tool calls; the harness token total is not visible to me).

**Tool calls by name (15 in all):** Read 15 times. Read 1: the inventory brief. Read 2: `/home/user/out/briefs/head.md`. Read 3: `BRIEF_STANDING_20261124.md`, whole. Read 4: `paper-trading-20261123/run-plans/run-0557.json`. Reads 5 to 15: `ROOT_GAMEPLAN_DECISIONS.md` in eleven pieces, offsets 8899, 9019, 9139, 9259, 9379, 9499, 9619, 9739, 9859, 9979 (120 lines each) and 10099 (25 lines). The pieces run back to back with no gap: 8899 to 9018, 9019 to 9138, 9139 to 9258, 9259 to 9378, 9379 to 9498, 9499 to 9618, 9619 to 9738, 9739 to 9858, 9859 to 9978, 9979 to 10098, 10099 to 10123.

**Notes on the reading.**
- The deleted figure: the record writes it as "[figure deleted]" at most lines. Line 9483 names it by a fragment. I have not copied that fragment or any figure of the cut-off.
- Trade day 2023-10-18 is not opened by me. The record gives four-trade-day counts at 9158 to 9160 and 9384 to 9388; they are copied as the record states them (flag in P12). The record says at 10116 to 10119 that the other three trade days are held back for now.
- Run 558's files are not in my part and I have not read them.
- The record's counts are copied exactly. None is summed across trade days and none is ranked.

---

## PIECES

### P01. First written decider (`decider_v1`): flow condition on the deleted cut-off
- **Kind:** ENTRY (take or skip at an opening signal).
- **Reading (record's words):** a written decider whose "divergence condition" skips a trade made with the move when the flow against it is at least a cut-off (9201-9203). The constant is `STRONG_DIVERGENCE = [figure deleted]` in `tools/decider/programs/decider_v1.py` (9441-9442). The condition sits on the 20-second line (9096).
- **Laid against and what it showed:** the figure was taken from crypto data (P02); its use on natural gas was never measured. "The first decider is NOT tried ... in the 30 minute test or in any run or loop" (9106-9109). Its revised claim does NOT rest on the second decider's claim (9284-9286). Reviewer 401 and auditor 402 were not started: "that claim is the figure's and goes with it" (9499-9500).
- **Cautions and corrections (both lines, not chosen):**
  - Caution: "The code's own note calls the data thin (two days, 1-minute bars) and asks for it to be confirmed on more" (9093-9094).
  - Earlier line: the decider's page and the loop's control file were to say in plain words that it is a record (9224-9227).
  - Later line: the number is deleted completely; "It should have never been in this" (9433-9434, 9482-9495). Deleted from the code, the live documents and the records (file list 9441-9447; 9839-9847). Kept: his deletion words (9489-9495, 9508-9509).
- **Where written:** 9057; 9085-9096; 9099-9112; 9224-9227; 9433-9456; 9482-9514; 9839-9847; 9957-9960; 9284-9286; 9499-9500.
- **Trade days:** none. Crypto only, per the record (P02).

### P02. Crypto flow figure (the crypto work's cut-off, taken over 30 minutes before an entry)
- **Kind:** not said. The record gives it as a filter on entries: "the 30 minutes before an entry on 1-minute bars" (9088-9090).
- **Reading (record's words):** the figure is (bought minus sold) over (bought plus sold), from -1 to +1, the same formula as the natural gas lines, taken over the 30 minutes before an entry on 1-minute bars, times the sign of the price change over those 30 minutes (9088-9090). Sources named: `SESSION_HANDOFF_2026-06-22_S36.md` lines 23-26 and `odcore/info_dipole.py` `divergence()` on branch `archive/crypto` (9086-9087).
- **Laid against and what it showed (crypto, pooled, the record's words):** "At or below [figure deleted] the handoff counts 234 cases of 1,560, pooled, of which about 65 per cent were followed by a reversal; first part of the data 70 per cent, later part 62; by market and side: Bitcoin on Bybit sells 100, Bitcoin on Kraken buys 84, Bitcoin on Kraken sells 68, Bitcoin on Coinbase buys 67, Ether on Kraken 61 to 62, Bitcoin on Bybit buys 50" (9089-9093). Two crypto days (9093).
- **Cautions and corrections (both lines):**
  - "How the cut-off [figure deleted] itself was chosen is not said in the three files" (9094-9095).
  - "The scale is the same as ours ... but the SPAN is not" (9094-9096).
  - Greg: "Don't use crypto number" (9097); "We need to find ng number, not crypto" (9113-9114); "The number has no standing" (9217-9220); "It's bad data" and "delete all mentions" (9482-9483, 9489).
  - Answered: question F of the sheet (9111-9112).
- **Where written:** 9085-9096; 9097-9121; 9217-9220; 9433-9456; 9482-9514.
- **Trade days:** crypto only (Bitcoin and Ether on Bybit, Kraken and Coinbase). None of our four.

### P03. Second written decider (`decider_v2`): take or skip at each opening signal
- **Kind:** ENTRY. The stay-or-close words are HOLD/EXIT (see the gap below).
- **Reading (record's words):** "the second decider answers one question (take or skip a rule's signal) and reads a rule in every packet" (9535-9536). "At a rule's signal the second decider as it stands (the two lines and the depth, no number, already registered and challenged) says take or skip; an open trade is stayed in or closed as its rule says; 'nothing' is the answer where no rule speaks" (9574-9578). Program: `tools/decider/programs/decider_v2.py`, unchanged since `4522869` (9787-9789). Tests: `tests/agent_program/test_decider_v2.py`. Its claims: sixteen claim files, each with the nine keys (8989-8991); revision 2 challenged by reviewer 382 (9264-9267, 9273-9277).
- **Gap (record):** "the decider that exists has nothing to say at a tick where no rule fired, and no words for stay or get out" (9546-9547).
- **Laid against and what it showed (2023-10-02, the 30-minute stretch, 18:30 to 19:00 Eastern):**
  - First trial, run `89be2dcca36f406aa4490669cadbcdaf`: 217 opening signals, 217 questions, 0 orders, 0 fills, 0 trades. "All 217 answers are skips by the door's own guard with one reason": the packet failed the state-hash leak check (9287-9296).
  - First 50 rows of the stretch (builder check): asked 4 times, two takes, one skip that placed no order, one refused by the guard (9887-9889).
  - Second run, `9c738b138d67400ab24718466c34041f`: all 217 opening signals answered, 139 take and 78 skip. The 78 skips had these reasons: the 20-second line against the trade at tick 32 (32), the book against it (28), the dipole against it (17), the same rule already open on that run (1). 556 opening orders against last time's 868, all 556 among last time's (9998-10000).
  - With or against after each answer: takes WITH 64, AGAINST 70, no change 5; skips AGAINST 45, WITH 31, no change 2 (10016-10017). Record: "the builder's reading, his to correct".
  - Timing: 0.3 to 89 ms per question; largest question 1.03 MB (10011-10012).
  - Three counts at all 217 signals: the earlier exhaustion read never had a time of its own (217); the fallback to the book's first level was never taken (0); the widths arrived as line text (217) (10013-10015). No timer signal arose (0).
- **Cautions and corrections (both lines):**
  - Reviewer 382's seven points. Three are counted at every signal: the earlier exhaustion read with no time of its own (line 283), the fallback to the book's first level (line 310), the line's width compared as text (line 292) (9789-9791). Greg: "A" (9787-9789): the run is as the program stands.
  - "Not later than the tick": the main session keeps this (9148-9151); his to correct.
  - Stay-or-close: "the decider makes no stay-or-close call" (10029-10032).
  - A rule signal fired by a timer between two rows has no row at its own moment; the decider will answer it cannot read it; counted, not worked around (9824-9826).
- **Where written:** 8989-8992; 9148-9151; 9264-9267; 9273-9277; 9287-9299; 9535-9536; 9546-9547; 9574-9579; 9787-9793; 9878-9897; 9887-9890; 9998-10017; 10011-10015; 10029-10032.
- **Trade days:** 2023-10-02, 18:30 to 19:00 Eastern only.

### P04. The 32 starting rules (CL01 to CL17 and CX01 to CX15) as the signal source
- **Kind:** ENTRY (signals, opening and closing).
- **Reading (record's words):** CL rules are code in the platform's `paper_platform/claude_rules.py`; CX rules are data in `paper_platform/rules/CX*.json`, read by `rulebook.py`. Every event reaches them through `Engine.tick(message)` (`engine.py:214`) and `StrategyInputs.at(message)` (`inputs.py:55`) (9586-9590). "The 32 rules are the starting strategies" (9214). The 32 initial rules are read on every row as it passes (9576-9577).
- **Laid against and what it showed (2023-10-02, the half hour):** the 217 questions came from 19 of the 32 rules: CL03 36, CL06 36, CL09 30, CL15 22, five CX rules 8 together; 123 on the buy side and 94 on the sell side (9426-9429). Also "the 217 times in the first trial that a rule gave an opening signal" (9583-9584).
- **Versions (tying to claims):** first state: "of the 30 rule versions of the platform, 17 are tied ... and 13 are NOT" (9849-9852). Later: all 30 tie, 591 ties, 503 for the 17 CL versions and 88 for the 13 CX versions through `VERSIONS.md` (9904-9910; 9965-9969). Grounding on record: "23 HAVE A PATH, 7 STILL ASK" (9909-9910; 9968-9969).
- **Cautions and corrections (both lines):**
  - "CL16 and CL17 were not located in `claude_rules.py` (the auditor is asked where they stand)" (9593-9594). Not corrected in my part.
  - "CL01 and CL02 cannot arm from stored rows alone" (9671-9673). See P05.
  - Earlier paper run (2023-10-02, the 32 rules without a decider): "We have lost on every trade"; "we are using the right signals. Just the timing is off" (his words, as quoted at 9633-9634).
- **Where written:** 9426-9429; 9583-9584; 9586-9594; 9631-9635; 9671-9673; 9849-9852; 9904-9910; 9965-9969.
- **Trade days:** 2023-10-02 (the half hour). Rule versions are not per trade day.

### P05. CL01 and CL02 arming on order numbers at a best level
- **Kind:** ENTRY (arming condition).
- **Reading:** order numbers at a best level a tick moved, held in the platform's `entered_levels`, read at `claude_rules.py:138` only. "No stored column holds the order numbers at a best level a tick moved" (9670-9672).
- **Laid against and what it showed:** not measured. The feed "gives the order numbers the rows alone do not hold" (9659-9660).
- **Cautions and corrections:** none. The gap is stated twice (9659-9660, 9671-9673).
- **Where written:** 9659-9660; 9670-9673.
- **Trade days:** 2023-10-02.

### P06. Exhaustion line, 20-second (the crypto formula on the natural gas tape)
- **Kind:** ENTRY (take or skip reason) and HOLD (on every tick).
- **Reading (record's words):** "bought minus sold over bought plus sold ... over the last 20 seconds", stored as `crypto-ng-tick-line-20s-<trade day>.parquet` (defined in CLAUDE.md; cited here by the record's use at 9209-9210). "On EVERY tick the exhaustion line" is a column of `calc-research_columns` (9410-9411). The platform's own version is made in `inputs.py` as ticks pass (9590-9593).
- **Laid against and what it showed (2023-10-02, the half hour):** the second decider's skips: the 20-second line against the trade at tick 32 (9998-9999). Platform's two lines against the stored ones: 18,460 compared, 0 differ (9993-9994). "The earlier exhaustion read never had a time of its own (217)" (10013-10014). The record's six-table count "the exhaustion_20s line at the first step" (9209-9211; 9385-9387).
- **Cautions and corrections:**
  - "WHAT IS NOT YET IN GIT: the line's VALUE along its scale (only its sign is counted)" (9210-9212).
  - "the earlier read of the exhaustion line that has no time of its own (line 283)" (9789-9790).
  - The 20 trade columns "held back", "the two columns of the 20-second line among them" (9602-9603): see Q12.
- **Where written:** 9209-9212; 9385-9387; 9410-9411; 9590-9593; 9789-9790; 9993-9994; 9998-9999; 10013-10014.
- **Trade days:** 2023-10-02. The six-table counts are over four trade days (9385-9387; `strategy-20261123-claude/EVIDENCE_COUNTS.md`, not read by me).

### P07. Dipole line, 60-second (the crypto formula on the natural gas tape)
- **Kind:** ENTRY (take or skip reason) and HOLD (on every tick).
- **Reading:** "the dipole line (60 seconds)", stored as `crypto-ng-tick-lean-60s-<trade day>.parquet` (defined in CLAUDE.md; cited by use). "On every tick the dipole line" is a column (9410-9411). The count "the dipole_60s line at the first step" against the move (9210-9211; 9385-9387).
- **Laid against and what it showed (2023-10-02):** the second decider's skips: "the dipole against it 17" (9999). Platform's two lines against the stored ones: 18,460 compared, 0 differ (9993-9994). The page draws "the dipole line and the exhaustion line" (9862-9863; built at 9878-9881, `594853d`).
- **Cautions and corrections:** the line's value is not in git, only its sign (9210-9212).
- **Where written:** 9209-9212; 9385-9387; 9410-9411; 9861-9863; 9878-9881; 9993-9999.
- **Trade days:** 2023-10-02.

### P08. The line's value along its scale (not yet counted)
- **Kind:** not said.
- **Reading:** "the line's VALUE along its scale (only its sign is counted), the steps after the first, and the steps left set beside ALL that was in play at the step" (9210-9213).
- **Laid against and what it showed:** nothing yet ("WHAT IS NOT YET IN GIT").
- **Cautions and corrections:** none in my part.
- **Where written:** 9210-9213.
- **Trade days:** 2023-10-02 (the record's canary, 9394).

### P09. Information measure (`root/info_measure.py`, the pin of the crypto `info_dipole.py`)
- **Kind:** not said.
- **Reading:** "the information measure as it stood at each tick" (9410-9411), a column of `calc-research_columns`. Its module is `root/info_measure.py`, pinned to `odcore/info_dipole.py`; the pin was brought to the file's new fingerprint after the deletion (9606-9608; 9690-9692).
- **Laid against and what it showed:** none in my part.
- **Cautions and corrections:** `root/info_measure.py` "now refuses to run" until its pin is brought up to date (9606-9608); then done (9690-9692).
- **Where written:** 9410-9411; 9606-9608; 9690-9692.
- **Trade days:** the four daily files, per the record's general statement (9410-9412). No count given.

### P10. Research columns of each daily file (327 columns: per-tick lines, first-step moves, humps)
- **Kind:** not said. A column set that the pieces above read from.
- **Reading (record's words):** "`calc-research_columns-<trade day>-partNNN.parquet` (327 columns: on EVERY tick the exhaustion line, the dipole line and the information measure as they stood at that tick; each move on the tick of its first step; each hump)" (9410-9412).
- **Laid against and what it showed:** the four daily files: 819,783; 878,671; 845,246; 770,579 ticks; 408 columns (9407-9408). "No .xlsx is on a daily branch" (9413-9415).
- **Cautions and corrections:** "the calculations are already done for each tick" (9416-9419): the earlier plan that re-joined the layers is set aside.
- **Where written:** 9405-9420; 9459-9460.
- **Trade days:** the four trade days, as the record names them. The 10-18 count is included in those four; see the flag in P12.

### P11. Pinned workbook sheets: `dipoles` (25 columns), `peaks` (5), `crypto and ng` (20)
- **Kind:** not said. A reference layer.
- **Reading:** `root-redesign-20261116/ROOT_dipoles_pinned.xlsx`: for each of the four trade days a `dipoles` sheet of 25 columns, a `peaks` sheet of 5 and a `crypto and ng` sheet of 20 (9455-9457). Short workbook `ROOT_short_stretch_20231002_0900.xlsx`: 20,000 rows of 2023-10-02, 408 columns (9477-9480).
- **Laid against and what it showed:** none in my part.
- **Cautions and corrections:** the workbook in parts "waits for his word" (9414-9415).
- **Where written:** 9412-9415; 9453-9460; 9477-9480.
- **Trade days:** four, per the record; the short workbook is 2023-10-02.

### P12. Next price step (the best bid's and best ask's step, as `quote_runs` follows it)
- **Kind:** about the quote and not a trade.
- **Reading (record's words):** "one line for each step of the best bid and of the best ask on the four trade days ... an event is a step as `quote_runs` follows it (not a trade print, not a rule's signal)" (9156-9163). Counts as the record gives them: 35,493; 37,571; 38,618; 36,903, total 148,585 (9158-9159).
- **Laid against and what it showed:** stored step lines of `move_steps`: 45,340; 48,145; 48,493; 46,015 for the four trade days (9384-9385). The 2023-10-02 run made 45,340 lines (10089-10090). The six "how much of a move was left" tables give 45,337; 48,140; 48,489; 46,010 step lines of ended moves; the facts hold 3, 5, 4 and 5 more (9385-9388).
- **Flag for the main session:** the four-trade-day counts at 9158-9160 and 9384-9388 include the fourth trade day as the record lists it. The record elsewhere keeps 2023-10-18 unseen (10116-10117). I did not open it. The counts are copied as the record states them.
- **Cautions and corrections:** the plan has been rewritten several times ("the calculations are already done for each tick", 9416-9420; 9779-9786). Reviewer 405: "AGAINST holds for every ended move and the one subtraction holds" (9810-9811).
- **Where written:** 9156-9163; 9383-9395; 9416-9420; 9779-9786; 9808-9811; 9384-9388; 10089-10091.
- **Trade days:** 2023-10-02 (the run). The other three: counted from tables in git, not run (10116-10119).

### P13. With or against (WITH or AGAINST the next move, from the side of a trade taken with the step)
- **Kind:** about the quote and not a trade; for decisions it is afterwards only.
- **Reading (record's words):** "WHETHER THE PRICE GOES WITH THE TRADE OR AGAINST IT is the first thing tracked for any trade." HOW HELD: "the after of every step is written as WITH or AGAINST, from the side of a trade taken with the step ... the first column after the flow on every line" (9168-9172). "With or against" after an answer is read as "the first change of the one price that side depends on" (the builder's choice, 9892-9894).
- **Laid against and what it showed (2023-10-02, the half hour):** takes WITH 64, AGAINST 70, no change 5; skips AGAINST 45, WITH 31, no change 2 (10016-10017). Ticket 48 run: "WITH or AGAINST at the very next step" for 2023-10-02 (9390-9391).
- **Cautions and corrections:** "the builder's reading, his to correct" (10016). "what 'with or against' means" is still his (10033-10034; Q21).
- **Where written:** 9154-9175; 9168-9172; 9390-9391; 9892-9894; 10016-10017; 10033-10034.
- **Trade days:** 2023-10-02 (the half hour for the answers; the whole day for the step table).

### P14. Steps left after a step (how long the run lasts)
- **Kind:** not said. Record: "HOW MANY STEPS ARE LEFT IN A TRADE IS THE UNKNOWN ... never an input and never given to a decider" (9481-9486).
- **Reading (record's words):** "HOW LONG THE RUN LASTS AFTER A STEP, SET BESIDE EVERYTHING IN PLAY AT THAT STEP" (9217-9220). "A trade going with us is stayed in for as long as it goes with us" (9176-9182). The steps left in the run after each step is the first thing the tables set out against each line (9191-9198). Stands "only in the afterwards columns, to lay a call against once the move has ended" (9485-9486).
- **Laid against and what it showed (2023-10-02, the whole trade day, one run; counts as the record gives them):**
  - 33,128 moves ended, 3 still going.
  - Steps left after a step: 0: 33,128; 1: 7,830; 2: 2,715; 3: 957; 4: 404; 5: 161; 6: 74; 7: 38; 8: 13; 9: 7; 10: 4; more: 6 (the most 14) (10092-10094).
  - By step of its move, the record's words "went on and ended there": step 1: 7,830 and 25,298; step 2: 2,715 and 5,115; step 3: 957 and 1,758; step 4: 404 and 553; step 5: 161 and 243; the sixth or later: 142 and 161 (10094-10095).
  - Reviewer 405: "AGAINST holds for every ended move and the one subtraction holds" (9810-9811).
- **Cautions and corrections:**
  - Greg: "I feel that the number was arbitrarily put in there and is now holding some significance it shouldn't"; "no single figure on the flow line is sought" (9217-9220).
  - Where the table is kept is still his (10096-10097).
- **Where written:** 9176-9198; 9204-9216; 9217-9220; 9481-9486; 9810-9811; 10092-10097.
- **Trade days:** 2023-10-02 for the counts (whole day, ticket 48's one run). Other days: not run.

### P15. How much of a move was left at its first step (six tables)
- **Kind:** not said (afterwards).
- **Reading:** six tables of `strategy-20261123-claude/EVIDENCE_COUNTS.md` ("how much of a move was left at its first step"; "the exhaustion_20s line at the first step"; "the dipole_60s line at the first step": the line against the move, on its side, at zero, empty, one step only or took a second step) (9208-9211). Counts as the record gives them: 45,337; 48,140; 48,489; 46,010 step lines of ended moves (9385-9387).
- **Laid against and what it showed:** the counts as given. "Neither the scout's pointers nor the reviewer's read named those tables against the plan; the main session did not look before it planned" (9210-9212).
- **Cautions and corrections:** as stated above.
- **Where written:** 9206-9213; 9385-9388.
- **Trade days:** four, per the record's six tables. The file is not in my part.

### P16. Layers in play at each step (`move_steps`, 2026-11-17)
- **Kind:** about the quote (depth) and not a trade.
- **Reading (record's words):** "at every step of the best bid's run, the best ask's run and the trade leg, what was in play once that tick was done: the 20-second flow bought and sold, the run of trades on one side, the best bid and ask with the size and the number of orders at each, each side's total size, the peaks in play" and on the move's closing line "how many steps it made in all" (9204-9209). Stored as `calc-move_steps-facts-20231002-part000.parquet` in `root-rows-20231002` (9228-9229).
- **Laid against and what it showed:** not added to ticket 48's run by the main session: "what else is in play at a step (the book's depth, the peaks, the other layers `move_steps` already lists at every step) is not added to this run ... and is put to him as the next thing to set beside the steps left" (9196-9198). Then the one run laid "every layer of facts ... by its own stored column" (9808-9809).
- **Cautions and corrections:** "the main session did not look at the daily sheets before it planned" (9416-9419).
- **Where written:** 9196-9198; 9204-9216; 9228-9229; 9416-9419; 9808-9809.
- **Trade days:** 2023-10-02 (the stored step lines).

### P17. Peaks in play (book peaks)
- **Kind:** about the quote and not a trade.
- **Reading:** "the peaks in play" at each step (9208-9209). The 5-column `peaks` sheet of the pinned workbook for each trade day (9457).
- **Laid against and what it showed:** not in my part.
- **Cautions and corrections:** "put to him as the next thing to set beside the steps left" (9196-9198).
- **Where written:** 9196-9198; 9208-9209; 9455-9457.
- **Trade days:** four, per the pinned workbook (9455-9457).

### P18. Give-back rule: out at 20% of the highest open profit
- **Kind:** EXIT (while open, close).
- **Reading (record's words):** "the give-back plan" as the hold rule; its figure "20% of the highest open profit" is "his and stands" (9643-9644). "The give-back plan (`ea4c1d2e`, `0f33fec4`) ... is our hold strategy until research finds a better one" (his words, 9636-9638).
- **Laid against and what it showed (2023-10-02, the half hour, the 30-minute run `9c738b...`):**
  - 192 trades closed by the give-back rule, in ticks: -9: 3; -8: 3; -7: 15; -6: 15; -5: 3; -4: 6; -2: 8; -1: 57; 0: 52; +1: 22; +2: 8 (10001-10002).
  - 342 still open at 19:00, closed by the run's own stop, "not trade data" (10002-10003).
  - "All 192 of its closes had a highest open profit of 1, 2 or 3 ticks and closed one tick back from it; 20% of a profit under 6 ticks is less than a tick" (10004-10005).
  - "A trade never in profit is never closed by it: 342 of 534 stood open to the end" (10005-10006).
  - "Each trade its own figure (534 trades; `TRADES_EACH_ITS_OWN_LINE.csv`)" (10001).
  - The deletion of the crypto cut-off touched no line of the give-back rule (9643-9644).
- **Cautions and corrections:**
  - Greg: "Yes for hold rule" (10077-10078): the 20% give-back is to be tried in place of, as ticket 50 (P20).
  - Greg's observation: "a problem of selling too quickly when things are in our favor" (10029-10031; P23).
- **Where written:** 9635-9638; 9643-9644; 9999-10006; 10029-10034; 10078-10082.
- **Trade days:** 2023-10-02, the half hour. The same rule ran on last time's paper runs `ea4c1d2e` and `0f33fec4` (9635-9636).

### P19. Rules' own closes (no give-back) and the last paper runs on 2023-10-02
- **Kind:** EXIT (the rules' own close) and ENTRY (the rules' signals with no decider).
- **Reading (record's words):** "the platform fed the stored tape of trade day 2023-10-02 like live at the tape's pace, the 32 rules in force and no decider ... the half hour 18:30 to 19:00 Eastern was run to its end with the rules' own closes (`058313bb`) and with the give-back plan (`ea4c1d2e`, `0f33fec4`: 9,707 messages, 4,033 journal rows each)" (9631-9636).
- **Laid against and what it showed:** last time's run `ea4c1d2e` (from the tape): 449 signals, 1,710 paper orders, 1,684 fills (9829-9830). The new run and that run "each journaled 449 signals: 445 the same rule, action, side and tape nanosecond; the other 4 are the closes at the stretch's end" (9995-9997). "556 opening orders against last time's 868, all 556 among last time's" (10000).
- **Cautions and corrections:** "THE SCREENSHOTS AND THE FIRST PAPER RUNS ARE CONTEXT, NOT A SPEC" (9652-9654). "The runs of 2026-11-24 fed the platform from the raw stored tape files" (9656-9657).
- **Where written:** 9631-9636; 9652-9660; 9829-9831; 9995-10000.
- **Trade days:** 2023-10-02, the half hour.

### P20. Hold rule for the decider (a stay-or-close call at every tick of an open trade): not built
- **Kind:** HOLD and EXIT.
- **Reading (record's words):** "A HOLD RULE FOR THE DECIDER IS TO BE TRIED IN PLACE OF THE 20% GIVE-BACK. Held as it was put to him: registered as a claim, challenged by a reviewer, and run only on his go. OPENED AS TICKET 50 ... the decider's stay-or-close call at every tick of an open trade, learned from ticket 48's table per cell and per trade; the steps left never handed to it" (10078-10081). Greg: "Yes for hold rule" (10077).
- **Laid against and what it showed:** nothing yet. "Nothing is built; its plan follows ticket 48's counts" (10081-10082). "The full logic is not yet in use (the decider makes no stay-or-close call)" (10031-10032).
- **Cautions and corrections:** "ticket 50's plan and every run of it stay on the half hour and are laid trade by trade against run `9c738b...`" (10120-10122). Greg: "still his: a hold rule for the decider to try in place of the 20% give-back ... run only on his go" (10032-10034).
- **Where written:** 10029-10034; 10076-10082; 10117-10122.
- **Trade days:** 2023-10-02, the half hour only, until he says more (10111-10119).

### P21. Ride rule: a trade going with us is stayed in as long as it goes with us
- **Kind:** HOLD.
- **Reading (record's words):** "If it's going with us then we ride it as long as we can" (his word, 9176-9177). "A TRADE THAT IS GOING WITH US IS STAYED IN FOR AS LONG AS IT GOES WITH US" (standing word, 9177-9178). HOW IT IS HELD: "every step's line also says HOW MUCH OF THE RIDE WAS LEFT ... No clock, no span" (9178-9181).
- **Laid against and what it showed:** the steps-left table (P14). "No rule file, exit rule or decider is changed on it by the main session" (9181-9182).
- **Cautions and corrections:** "TAKEN AS, his to correct: it is a word on how staying in and getting out are judged" (9181).
- **Where written:** 9176-9182; 9191-9198.
- **Trade days:** not stated as a reading; the table is 2023-10-02.

### P22. Our own lots walking down the book (deep closes)
- **Kind:** EXIT (observed closes).
- **Reading (record's words):** "THE DEEP CLOSES ARE OUR OWN LOTS WALKING DOWN THE BOOK: at 18:43:22 one tick closed 121 trades; three manager rules held 30 lots each and their closes filled one after another down each rule's paper book" (10007-10008).
- **Laid against and what it showed:** the 30-minute run (2023-10-02). No further counts in the record.
- **Cautions and corrections:** none recorded in my part.
- **Where written:** 10007-10008.
- **Trade days:** 2023-10-02, the half hour.

### P23. Greg's observations: sells too quickly when going our way; direction and shape are good
- **Kind:** EXIT (sells too quickly) and ENTRY (direction and shape). Recorded as his observations, not as tests.
- **Reading (record's words):** "It feels like we have a problem of selling too quickly when things are in our favor so it makes sense that the decider isn't making that call. On a positive note, we're doing well with direction and our shape is similar" (10029-10031). Recorded: "THE FULL LOGIC IS NOT YET IN USE; WE SELL TOO QUICKLY WHEN IT GOES OUR WAY; DIRECTION AND SHAPE ARE GOOD" (10031-10032).
- **Laid against and what it showed:** the give-back counts (P18). "Direction and shape" has no count in my part.
- **Cautions and corrections:** "DECIDED BY HIM, nothing new to build on his word alone" (10031).
- **Where written:** 10022-10034.
- **Trade days:** 2023-10-02, the half hour.

### P24. Spread and the exit batch as the cause of small negative figures per trade
- **Kind:** EXIT and about the quote.
- **Reading (record's words):** Greg: "We actually had some positive trades. Most were" followed by two small negative per-trade figures, "for some reason" (10026-10027). The answer from the journal: "the spread, and the exit batch" (10026-10027).
- **Laid against and what it showed:** the run's journal (not in my part).
- **Cautions and corrections:** the record quotes his figures; I have not copied them.
- **Where written:** 10026-10027.
- **Trade days:** 2023-10-02, the half hour.

### P25. Gap piece: a rule's signal fired by a timer between rows
- **Kind:** not said. A gap in the sheet, not a trade's reading.
- **Reading:** "a rule's signal fired by a timer between two rows has no row at its own moment, so the sheet cannot say what the two lines were then; the second decider ... will answer that it cannot read it; that is counted, not worked around" (9824-9826).
- **Laid against and what it showed:** "No timer signal arose (0)" (10014-10015).
- **Cautions and corrections:** none.
- **Where written:** 9824-9826; 10014-10015.
- **Trade days:** 2023-10-02.

### P26. Exhaustion read with no time of its own (decider input gap)
- **Kind:** not said (a gap in the decider's input).
- **Reading:** "the earlier read of the exhaustion line that has no time of its own (line 283)" (9789-9790). Count: "the earlier exhaustion read never had a time of its own (217)" (10013-10014).
- **Laid against and what it showed:** 217 of 217 at the half hour.
- **Cautions and corrections:** none recorded.
- **Where written:** 9787-9791; 10013-10014.
- **Trade days:** 2023-10-02, the half hour.

### P27. The feed's own agreement tests on natural gas (platform lines against stored lines; book against stored best bid and offer)
- **Kind:** about the quote and not a trade. These are checks that the rows and the platform agree, not research readings.
- **Reading and counts:** the platform's two natural gas lines against the stored ones: 18,460 compared, 0 differ (9993-9994). The platform's best bid and offer against each row: 0 differences, 9,699 rows (9993). The book seated from the 7,428 rows before 18:30 gives each row's stored best bid and offer, 0 differences (9884-9886).
- **Cautions and corrections:** first 50 rows (builder check): "28 ticks took longer than the gap to the next" (9672-9674). Full run: "1,043 done before the next tick's own time" (10009-10010).
- **Where written:** 9884-9886; 9993-9994; 9672-9674; 10009-10012.
- **Trade days:** 2023-10-02.

---

## QUESTIONS (readings nobody has made yet, or readings the record puts to Greg)

- **Q01** 8905-8907: "still his from the thirtieth session: the first decider's [figure deleted] and Codex's two strategy documents." Reading named: Codex's two documents (`strategy-20261123-codex/EVIDENCE.md`, `VERSIONS.md`).
- **Q02** 8982-8986: the thirteen CX versions "stay asking while Codex's document is not read (his word, still owed)." Reading named: Codex's document.
- **Q03** 9044-9046: "what is still his from before (the [figure deleted]; Codex's two documents)." Reading named: Codex's documents.
- **Q04** 9062-9064: "The go for the test was put to him with its limits; NOT ANSWERED YET." Reading named: the 30-minute test on the stored tape (a run).
- **Q05** 9113-9121: "PUT TO HIM: what counts as 'after'." Reading named: the afterwards columns.
- **Q06** 9186-9188: whether this calculation may call the two line functions of `crypto_ng` "exactly as they are" (CLAUDE.md lets nothing of that package be imported by a calculation). Reading named: the two lines.
- **Q07** 9189-9190: "whether the next step is the same quote's or either quote's" (P12).
- **Q08** 9189-9190: "whether the gate tests about 1,486 ticks or every step" (the leakage gate on the ticket 48 table).
- **Q09** 9200-9216: "ticket 48 written again as 'how long the run lasts, set beside everything in play at the step', ... or left as the search for one figure." Reading named: the steps-left table (P14) with the layers in play (P16).
- **Q10** 9512-9514 and 9558-9559: whether the 314 kept transcripts are rewritten to take the number out (not a reading; listed because the record keeps it open).
- **Q11** 9563-9567: "the wording of the done-lines of 40, 41 and 05"; "the guard kept as the stored row's fingerprint"; "no new challenge round for the 32 rules." Partly a reading: the 32 rules (P04).
- **Q12** 9602-9604: "the program's 20 trade columns; the two columns of the 20-second line among them." Reading named: the 20 columns held back by the known-at table (P06).
- **Q13** 9620-9621: "this is what a 30 minute run looks like to him, and the test fed from the sheet is to be seen the same way" (the page's drawing of each trade under its rule). Reading named: the run's page. Not answered in my part.
- **Q14** 9625-9628: "our paper fills were made by the platform's matching engine; the test fed from the sheet has no matching engine, so a trade there is a mark ... not a fill" (the test's own trade definition). Not answered in my part.
- **Q15** 9661-9664: the inventory "list put to him, each item with whether it is ready or needs building" (the list of graphs and strategies; a reading inventory).
- **Q16** 9522-9525: "whether what answers at each tick is the written decider program ... or a model called at every tick" (answered at 9551-9553: the written program).
- **Q17** 9875-9877: "B (ticket 08's second half: mark, or reword) and C (the go for ticket 48). Both are put to him again." Reading named: ticket 48's one run (P14).
- **Q18** 9925-9936: "go test P1, mark, go 48" (answered at 9925-9936; listed for completeness).
- **Q19** 9947-9953: the Render service and its token (a question of the run's page, not a reading).
- **Q20** 9962-9968: the 30-minute test run's journal and its page (a run, not a reading).
- **Q21** 10033-10034: "what 'with or against' means" (definition of P13). Also "the wording of the done-lines of 40, 41 and 05" (not a reading).
- **Q22** 10088: "NOT ANSWERED, still his, the wording of the done-lines of 40, 41 and 05" (not a reading).
- **Q23** 10096-10097: "STILL HIS: where the table is kept; the go for the other three trade days." Reading named: the other three trade days of ticket 48's table (P14).
- **Q24** 10117-10119: "TICKET 48'S OTHER THREE TRADE DAYS ARE NOT RUN NOW (the go put to him is answered: not yet)." Reading named: the other three trade days (same as Q23; answered "not yet").
- **Q25** 9491-9498 and 9512-9514: "PUT TO HIM, one yes or no: the 314 kept transcripts" (not a reading).
- **Q26** 9523-9525: "the one thing the plans do not say: whether what answers at each tick is the written decider program ... or a model called at every tick" (answered; same as Q16).
- **Q27** 9824-9826: "the second decider as it stands will answer that it cannot read it; that is counted, not worked around" (recorded as a gap, see P25; listed so it is not dropped).

Other questions in the range that are not readings, listed so nothing is dropped: his choice on the first decider's figure (9057; 9071; 9499-9500); what counts as the page's paper fills (9625-9628); whether the page and its token stay (10083-10087, answered "kept and reused").

---

## OTHER ITEMS IN THE RANGE (not pieces; listed so nothing is dropped)

- **N01** 8899-8900, 8924-8928, 8929-8944: session set-up, branches, groups of agents and their limits (bookkeeping).
- **N02** 8945-8962: refused agent types, the first write into the real graph, parts (a) and (b) of the second write (graph bookkeeping).
- **N03** 8963-8992: auditor results; sixteen claim files of the second decider; reviewer 325's five points.
- **N04** 8993-9002: Greg's "Why are we running multiple context checks?" and the rule "only what is new or changed is tested" (a rule, not a piece).
- **N05** 9003-9018: agents restarted under new numbers; the audit of run 325 (bookkeeping).
- **N06** 9019-9036: check files on the scratch copy and their counts (check bookkeeping).
- **N07** 9037-9062: "let's get more groups going", "go", the four readers of ticket 45 (bookkeeping).
- **N08** 9065-9071: Greg's answer on Codex's documents; the main session's fault in bringing them over (bookkeeping).
- **N09** 9122-9141: ticket 45's readers and ticket 09's mark (bookkeeping).
- **N10** 9154-9175: the "with or against" standing word (covered in P13).
- **N11** 9287-9299: the first trial's result (covered in P03).
- **N12** 9300-9316, 9317-9378, 9396-9430, 9433-9476, 9477-9480: session close bookkeeping, the GitHub and Render set-up, ticket 20's content test (ten texts, not in git), scouts and auditors of the thirty-second session, the four faults of the first run (covered in P03 and P18). Also the partial-clone fault and the three failing checks of `test_ingest_artifacts.py` (9693-9705; 9763-9778: "3 failed, 27 passed"; owed repair), and the thirty-third close's auditor check "COUNTS runs=426 not_audited=0 ... auditor_runs=114 no_report=0 plan_no_line=9" (10098-10100).

Total in the range: 27 pieces, 27 questions, 12 non-piece groups.

Last line read: 10123 (the file's last line).
