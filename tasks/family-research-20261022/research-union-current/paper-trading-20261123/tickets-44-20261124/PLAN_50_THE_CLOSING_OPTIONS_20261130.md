# Plan for ticket 50, written again from the research read: THE CLOSING OPTIONS the decider picks from (2026-11-30, thirty-fifth session)

A PLAN. NOTHING OF IT IS REGISTERED OR RUN. Written by the main session from the research read
(`item48-20261129/RESEARCH_READ_20231002_1830_1900.md`), the laying of the rules' own closes (the README of run `9c738b13...`),
and the kept reports of scouts 453 and 461 and reviewer 455. It replaces the form H1 of `PLAN_50_THE_HOLD_RULE_20261129.md`;
that plan's section 10 and the parts of section 9 it keeps still hold. PROVISIONAL AND GROSS. One half hour.

Greg: "There are a bunch of different options that the agents pick from and nothing is dropped"; "the multi option, no strategy
dropped applies to all and not just the closing"; "We started with 32 initial strategies with the expectation that we would
do research on everything in the excel sheets to build the rest of them"; "refine things without tuning".

## 1. What the decider answers
At every tick of an open trade: STAY or CLOSE. It is handed A SET OF OPTIONS, each a way of closing with what it reads at
the tick. EVERY option's saying at that tick is recorded (close, stay, or no reading), with its disposition: picked, or
not picked and why. No option is switched off by another. Nothing known only afterwards is handed to it; how many
steps are left is laid against its call afterwards only.

## 2. The options (each: what it reads; its mechanism in its own code's or the research's words; what the stored record shows)
Cells below are the research read's (kind of move, direction); counts are lines where the move went on / ended there.
A step DOWN of the best bid is the step against a long; a step UP of the best ask is the step against a short.

- O1, THE RULE'S OWN WRITTEN CLOSE. Reads what each rule's file says (scout 461, A: for the CX rules the quote back through
  the opening quote, or the dipole or the exhaustion line on the other side of zero; for the CL rules mostly "the run's
  first step back"). Mechanism: each rule's own written ending. Shown (the laying of 2026-11-29): it comes within 10
  seconds for 335 of 534 trades and leaves 490 of 527 below zero by about the spread; it lets go of the losers.
- O2, THE GIVE-BACK. Reads the trade's open profit and its highest (`paper_execution.py` 350-358). Mechanism: none of the
  market's; a money rule. Shown: it closed on the first tick back from a high of 1 to 3 ticks (192 trades, 14
  instants, all on step ticks; at 13 the price later went the trades' way); it never closes a trade never in profit.
- O3, THE OPENING QUESTION ASKED AGAIN, each of the second decider's grounds its OWN option (`decider_v2.py`): O3a the
  20-second line against the trade (198-202); O3b the leader weakening (209-214; reads two amounts); O3c the dipole
  against the trade (222-227); O3d the first level of the book against the trade (234-245; reads two amounts).
  Mechanism: `decider_v2.md`'s for each. Shown for the two that read a side of zero: see O5 and O6a. O3b and O3d read
  amounts, which the research read did not lay (section 5, his).
- O4, A STEP AGAINST ALONE. Reads the move-steps fact at the tick on the quote the trade is closed at (`known_at.py:79`).
  Mechanism: the research's TIMING (the fine price reversal). Shown: best bid down 14 / 18; best ask up 26 / 49: at
  more lines the move against ended at that very step than went on.
- O5, A STEP AGAINST WITH THE 60-SECOND DIPOLE ON ITS SIDE (the first plan's H1). Reads O4 and `dipole_60s`'s side of zero.
  Mechanism: the research's divergence read (the flow with the step: the leader's move; the flow against it: a step
  back). Shown: best bid down, dipole below zero 7 / 6, above zero 7 / 10; best ask up, dipole above zero 19 / 29,
  below zero 6 / 17. It does not sort the step against on this half hour. It stays an option.
- WHAT THE READ ADDS (seen in the laying; what admits each is its mechanism and a registered claim, never its counts here;
  the half hour that suggested them cannot be what proves them: different data afterwards is the test):
  - O6a, A STEP AGAINST WITH THE 20-SECOND LINE ON ITS SIDE. Reads O4 and `exhaustion_20s`'s side of zero
    (`research_columns.py:49`; "bought minus sold, over bought plus sold", `flow_peak.py:36`). Mechanism: who is trading in the
    last 20 seconds is on the step's side. Shown: best bid down, line below zero 7 / 5, above zero 1 / 10, zero 6 / 3;
    best ask up, above zero 18 / 30, below zero 4 / 11. It lays differently on the bid than on the ask: per cell.
  - O6b, A STEP AGAINST WHILE THE OTHER QUOTE IS RUNNING THE SAME WAY. Reads O4 and the side of zero of the other quote's run
    distance (`calc-quote_runs`, "the runs of the best bid and of the best ask", `quote_runs.py:1,43`). Mechanism: both quotes
    moving against the trade is the price moving; one quote stepping while the other runs the other way is the spread
    opening. Shown: best bid down, the ask's run distance below zero 7 / 4, above zero 7 / 14; best ask up, the bid's
    run distance above zero 18 / 18, below zero 8 / 31. TO BE CONFIRMED IN THE CODE BEFORE ITS CLAIM IS REGISTERED: that a
    distance below zero is a run down and above zero a run up (`quote_runs.py:43`); the main session read it so.
  - O6c, WHAT THE FLOW LINES READ WHEN THE MOVE BEFORE ENDED. Reads `research-moves.exhaustion_20s_at_end` and `dipole_60s_at_end`:
    by the code a fact of an EARLIER move that had ended by the tick, never of the line's own move (scout 453, B).
    Mechanism: the state of the leader at the last turn. Shown: best bid down, the 20-second line at that end above
    zero 0 / 9, below zero 5 / 1, zero 1 / 2, none 8 / 6; best ask up, above zero 10 / 20, below zero 3 / 7, zero 0 / 2,
    none 13 / 20.
  Every other laid column stays in the laid file and becomes an option the same way: its mechanism named first.

## 3. The order of work (each step uses what the last one stored)
1. THE CLAIMS: one for each option (its mechanism, a competing explanation, falsifiers read by instant and per cell with
   no majority and no total), registered on a scratch copy first, then challenged by the reviewer, BEFORE step 2 is
   looked at.
2. EVERY OPTION LAID BESIDE EACH OF THE 534 TRADES OF RUN `9c738b13...`, FROM ITS KEPT FILES ONLY (the every-tick file, the journal, the
   sheet of every trade; no engine, no tape, no new run), as the rules' own closes were laid: for each trade and each
   option, the first tick the option says close, the quote there, the result in ticks, beside what the give-back and
   the stop did. Each trade its own line; per cell (rule, side); written as each claim's check in the three plain
   fields with the program builder 450 is building (tickets 05 and 11: one system). HIS GO, put to him now.
3. THE SEAM carries the set (builder 452, on reviewer 455's read: the question holds each option's reading, the answer
   every option with its disposition, every call journaled, stay included).
4. HOW THE DECIDER PICKS, put to him with step 2's laying in hand. The main session's lean: PER CELL. In each cell the
   decider closes on the options whose claim has stood there, and records every other option's saying with "not
   picked: no standing claim in this cell" or "says stay" (the house rule: a signal that holds on a subset of cells is
   kept and used on those cells). Closing when ANY option says close is the rules' own closes again: within seconds.
5. ONE RUN on the same half hour, only on his go, laid trade by trade against run `9c738b13...`.

## 4. What stays from the earlier plan
Nothing afterwards handed to a decider; the afterwards columns bounded at 19:00 (line 243 set apart); the call asked
inside the step; a trade with no counterpart listed apart; no figure chosen because it scores.

## 5. Left to him
- THE GO FOR STEP 2 (every option laid beside each trade, kept files only).
- THE AMOUNTS: the research read set aside 978 columns that are amounts (sizes, counts), as his words for it asked for
  words, sides and signs; reviewer 455 points out O3b and O3d read amounts. The main session's lean: lay each PAIR of
  mirrored amounts (bought against sold, bid against ask) as WHICH IS LARGER, a side with no cut-off, in the same six
  cells. A second read of the same 248 lines; his go.
- HOW THE DECIDER PICKS (step 4), after step 2.
- THE GO FOR THE RUN (step 5).

## 6. ADDED AFTER REVIEWER 455'S READ OF THIS PLAN AND AFTER THE FURTHER READS (2026-11-30). Where it differs from what stands above, this holds.

The read: `reviews-20261124/REVIEW_RUN_455_TICKET_50_THE_ONE_READ_OF_THE_SEAMS_AND_THE_RESEARCH_READS_PROGRAM.md`, its second hand-back.
Every count this plan quotes matches the laid file. Its points, each taken in:
1. ADDED TO THE SET, each an option with its disposition recorded: THE STOP at the end of the stretch (what closes a trade no
   option closed; not trade data); THE GIVE-BACK'S OTHER FORM that also acts before a trade is in profit
   (`paper_execution.py`, `also_before_profit`); THE SECOND DECIDER'S GROUNDS 1 TO 3 (additions suspended; the same run; a
   crossed quote, `decider_v2.py:127-150`). O1 does not exist for CX05, CX06 and CX15 (their written close list is
   empty) and the rule files' keys `release_any` and `directional_close` are not yet read: read before O1 is laid.
2. STEP 4 AS WRITTEN IS WITHDRAWN (the reviewer: "where a claim has stood" can leave one option or none standing in a cell,
   and "stood" would rest on the same half hour that suggested the claim). How the decider picks stays HIS; nothing
   is proposed for it until the reads below are in.
3. O6a, O6b AND O6c ARE NOT OPTIONS YET. O6a turns over between the bid and the ask; O6b's "run" can be minutes old (it
   would need the run's age, `run_since_start_ns`); which earlier move O6c reads at a step line is not settled. Each
   stays in the laid file as a lead, and the half hour's counts are where it came from, never its evidence.
4. STEP 2 IS NOT A READING OF THE RUN'S KEPT FILES ALONE (the every-tick file keeps counts of what was handed, not the values):
   laying each option beside each trade needs the half hour's stored rows of the trade day's sheet. Still his go.
5. THE FURTHER READS (his word: a reading with both results is researched further, never called random):
   `item48-20261129/RESEARCH_SPLIT_20231002_1830_1900.md`. At the step's own tick nothing stored on the step line parts a
   step the move went on from and a step it ended at. SO NO OPTION THAT DECIDES AT THE STEP'S TICK FROM THE STEP LINE ALONE (O4,
   O5 and what was added to them) IS SHOWN TO KNOW WHETHER THE MOVE GOES ON. Each stays in the set with that said beside it.
   The call is made at every tick of an open trade; the next read is of the ticks AFTER a step, up to the quote's
   next change. The options are written from what that shows.
WHAT IS BUILT AND STANDS WHATEVER THE OPTIONS TURN OUT TO BE: the seam (the platform `15f58c0`, builder 452): the question
carries each offered option's reading, the answer every option with its disposition, every call is journaled.
