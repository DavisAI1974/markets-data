# ALL RESEARCH IN ONE PLACE

Greg, 2026-12-01 (thirty-eighth session): "we need to make sure all of our research is kept in one spot so things don't get overlooked. Like the stuff we
found with the 7 of 10 trades, the things since then and what we will be doing in the future along with our original findings. Everything should be in one
place to draw from for strategies and new research topics or directions."

THIS FILE IS THAT PLACE. It is the first thing read before any research is planned and before any strategy is drawn. It is arranged by THE FOUR JOBS
(START, DIRECTION, HOLD, EXIT), then what tells one trade day from another, the 32 rules, the data, the cautions, and WHAT IS NEXT.

## How this file is kept (the rule)

1. EVERY FINDING IS ENTERED HERE WHEN IT IS RECORDED, in the same commit as its entry in the decisions file. A finding that is not here is not yet kept.
2. EVERY OPEN QUESTION AND EVERY PLANNED PIECE OF RESEARCH IS ENTERED HERE under the job it serves. When it is answered, its answer is entered as a
   finding and the question's line says which finding answers it. Nothing is deleted from this file: an entry that is corrected or withdrawn stays, with
   what corrected it.
3. NO RANKING. The order inside a job is the order found. No entry is set over another; where two differ both stand, each with where it holds.
4. EACH TRADE DAY ITS OWN. Counts are written 2023-10-02 | 2023-10-03 | 2023-10-17. Nothing is pooled or averaged. Gross only.
5. AN ENTRY SAYS: what was found; its counts; where it holds and where it does not; what it leaves open; where its record is (file and lines) and where
   its stored data is in THE DAILY FILES. The record keeps every figure; this file keeps enough to draw from and the pointer to the rest.
6. PROVISIONAL UNTIL LIVE. Every entry is a lead counted on three trade days. No test of chance has been made on any of them.
7. TRADE DAY 2023-10-18 IS THE TEST, KEPT UNSEEN. The counts of 2026-11-23 (the research paper and the strategy evidence) were read from four trade
   days, before it was set apart. THEIR FOURTH FIGURE IS NOT COPIED INTO THIS FILE; it stays where it was written and is not drawn from.

Where the records are (short names used below):
- DEC = `root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md` (the decisions file; line numbers as of markets-data `81ea0221`).
- PAPER = `RESEARCH_PAPER_20261123.md` (the seven findings of 2026-11-23). EVID, VERS, OPENQ = `strategy-20261123-claude/EVIDENCE.md`, `VERSIONS.md`,
  `OPEN_QUESTIONS.md`. FRL = `root-redesign-20261116/FURTHER_RESEARCH_LIST.md`. PROCESS = `THE_RESEARCH_PROCESS_COMBINING_20261130.md`.
- Every sentence of those files that states a finding or leaves a question open is listed, with its file and line, in
  `paper-trading-20261123/scout-20261124/SCOUT_RUN_915_...md`, hand-back 2 (parts A, B, C). This file was built from that list and from the thirty-eighth
  session's entries; that list is the proof of what was read.
- The data: THE DAILY FILES, the stored files of a trade day on its `root-rows-<trade day>` branch of markets-data; what is known only afterwards is in
  their subfolder `afterwards/`.
- The pieces the deciders are offered (entry, hold and exit pieces): the register in Markets `tools/decider/` (`closing_pieces.py`,
  `research_rules_pieces.py`) and `paper-trading-20261123/item50-20261130/`. A piece in the register points back to its finding here.

## THE FRAME: THE FOUR JOBS (Greg, 2026-12-01; Markets `CLAUDE.md`, the first standing rule of the research)

START (when a trade starts), DIRECTION (which way), HOLD (how long to stay), EXIT (when to get out). Each is counted against what the QUOTE did next as
well as against the stored program's own trades, joined into one strategy from a trade's start to its end, and the WHY is looked for in the full book
and the MBO messages. Where each job stands on 2026-12-01:

| Job | Where it stands |
|---|---|
| START | Nothing found yet that warns before a move's first step. The first whole run for it has his go (see N-01). |
| DIRECTION | The larger size at the best quote goes with the quote's next change, about two to one, on all six pairs of trade days. The dipole's side at a start does not say the direction. |
| HOLD | The 20-second line WITH the 60-second dipole, the tape's speed, the dipole's side at the start: together from about even to about seven in ten. |
| EXIT | The line back against the trade once the dipole is with it: strong against the program's own ending (partly its own rule), modest against the quote's next change. |

---

## 1. START (when a trade or a move starts; whether a first step goes on)

- S-01 MOST MOVES END AT ONE STEP (2026-11-23). Runs of the quote that ended 27,010 | 29,545 | 28,675: one step only 21,420 | 23,943 | 22,099; two steps
  3,716 | 3,950 | 4,432; three or more 1,874 | 1,652 | 2,144. Trade legs that ended 6,118 | 6,906 | 5,659: one step 3,878 | 4,580 | 3,281; two
  1,399 | 1,518 | 1,390; three or more 841 | 808 | 988. Record: PAPER L28-35 (finding 1); EVID L109-123 (CL03).
- S-02 A ONE-STEP TRADE LEG IS MOSTLY THE PRINT BOUNCING BETWEEN BID AND OFFER (2026-11-23). Both quotes stood where they were at the leg's first trade
  in 2,323 of 3,878 | 2,779 of 4,580 | 1,690 of 3,281 one-step legs; in 114 of 1,399 | 146 of 1,518 | 161 of 1,390 two-step legs; in 4 of 841 |
  4 of 808 | 1 of 988 legs of three or more. So a leg of two steps has nearly always moved a quote. Record: PAPER L42-44 (finding 2); EVID L165-201.
- S-03 A FIRST LEVEL THAT WAS EATEN LEADS ON MORE OFTEN THAN ONE THAT WAS PULLED (2026-11-23). Runs that took a second step, how many took a third:
  offer up, every order filled 53 of 123 | 39 of 150 | 91 of 228; some filled, some pulled 362 of 959 | 368 of 1,099 | 419 of 1,097; every order pulled
  63 of 212 | 20 of 101 | 24 of 135. Bid down: filled 60 of 135 | 51 of 149 | 60 of 173; mixed 383 of 1,060 | 321 of 947 | 461 of 1,245; pulled
  37 of 144 | 26 of 126 | 43 of 196. AGAINST IT: the filled and pulled rows are small; in most rows more runs ended at two steps than took a third; by
  the fifth step the lead is not there in every row. The largest way ("some filled, some pulled") is in neither reading. Record: PAPER L73-78
  (finding 4); EVID L33-83.
- S-04 THE HUMPS OF THE 20-SECOND LINE, AND WHAT COMES FIRST AFTER ONE BEGINS (2026-11-23). Humps 4,459 | 4,579 | 4,103: began on a trade
  2,326 | 2,416 | 2,192; began as old trades left the span, no trade inside 1,324 | 1,290 | 1,148; as old trades left, trades came later
  809 | 873 | 763. After a hump that began on a trade, first came: the quote it was hitting stepped 1,055 | 989 | 1,060; another trade on its side
  880 | 986 | 760; the other quote stepped 215 | 235 | 236; a trade on the other side 176 | 206 | 136. After a hump made by the span: a trade on its
  side 845 | 810 | 684, on the other side 786 | 814 | 646: A HUMP MADE BY THE SPAN CARRIES NO DIRECTION. Partly built in: a buy that takes out the best
  offer steps it in the same exchange event (the stored column says so; see N-05). Record: PAPER L84-100 (findings 5, 6); EVID L215-254.
  Data: `research-threads/research-humps-<day>.parquet`.
- S-05 NOTHING YET WARNS BEFORE A MOVE'S FIRST STEP (2026-11-23, and still so). Only the lines AT the first step and at the end had been read.
  Record: PAPER L118; VERS L488-489.
- S-06 AT THE STEP'S OWN TICK NOTHING PARTS THE STEPS THAT WENT ON FROM THOSE THAT ENDED (2026-11-30, the half hour of 2023-10-02 and then the whole
  trade days). 248 step lines in six cells; in every cell more lines ended at the step than went on; a step against alone does not say the move goes
  on; 285 readings, 424 amounts and 43 pairs laid: in no cell does any part the two results, and the slid results part as often. On the three trade
  days (45,340 | 48,145 | 48,493 step lines): the 20-second line leans the same way in all twelve cell-days; the 60-second dipole in eleven of twelve,
  less strongly; THE OTHER QUOTE RUNNING THE SAME WAY is the largest difference, only for steps that open the spread (about a third went on against
  about a fifth); none parts the lines. Read as it stands: what decides it comes in the ticks after the step. Record: DEC L10396-10491, L10500-10553.
- S-07 WHAT THE 32 RULES GIVE AT A START IS LITTLE (2026-11-30). An entry piece stands on the trade's side at or before its start in 52 | 75 | 48 of
  1,794 | 1,895 | 1,672 historic trades. Eleven of fifteen CX rules hold at no trade's start. (The counts of how many starts a CX rule holds at were
  withdrawn and are read again from the platform's own table: see R-05.) Record: DEC L11260-11262, L11302-11305, L11334-11337.
- S-08 THE DIPOLE AGAINST THE TRADE AT THE TICK BEFORE ITS START GOES WITH THE LONGEST (2026-11-30; pre-birth, laid against length, not against
  whether a trade starts). Longest | middle | shortest: 324 | 285 | 247, 344 | 286 | 259, 311 | 269 | 230; with the trade, to the shortest (333
  against 270, 353 against 280, 319 against 234). Also under HOLD (H-11). Record: DEC L11334-11337.
  Data: `afterwards/` pre-birth tables (`research-prebirth-*`).
- S-09 A LEAD, NOT A KEPT PROGRAM (2026-11-30): a reading at the tick before the start, ups, longest | middle | shortest by ticks 24 | 29 | 45,
  19 | 26 | 52, 19 | 34 | 45 against 110 | 120 | 121, 110 | 132 | 114, 113 | 125 | 119; downs 18 | 39 | 35, 25 | 34 | 49, 13 | 18 | 43 against
  113 | 99 | 116, 116 | 128 | 116, 77 | 92 | 97. Not checked. Record: DEC L11263-11265.
- S-10 THE SIZE AT THE BEST PRICE AT A TRADE'S START (2026-12-01, a first look, not a kept program). An up trade starts with the ASK the larger side on
  about three in four trades and a down trade with the BID the larger, on all three trade days and in every third by length (2023-10-02 ups, ask larger
  217 | 219 | 216 against bid larger 64 | 57 | 69; downs, bid larger 214 | 213 | 209 against 68 | 70 | 75; 2023-10-03 ups 210 | 218 | 215 against
  87 | 83 | 89; 2023-10-17 ups 175 | 194 | 203 against 78 | 77 | 58). It tells WHERE A TRADE STARTS (his words: "That's great that it tells when it
  starts ... Even if it's not what we expected to find it's valuable info"). IT READS THE OTHER WAY FROM D-01 (there the bid's size larger goes with
  the bid's next change UP; here an up trade starts with the ASK the larger); both stand, and what explains each is looked for (the stored program
  starts a trade on a turn of the 20-second line, after the other side was traded into). Record: DEC L11429, L11432.
  Data: on the machine, the L1 layers run (`/home/user/out/layers/L1/`), not yet placed in the daily files (see N-09).
- S-11 A MOVE'S LATER STEPS ARE SELDOM IN THE SAME EXCHANGE EVENT AS THE STEP BEFORE (2026-12-01, measured by the builder's program; the reviewer's
  points on how a step is found are being fixed, so the counts may move: see N-01). Second steps in the same event: best bid 48 of 2,734 | 36 of 2,810
  | 58 of 3,382; best ask 36 of 2,856 | 49 of 2,792 | 86 of 3,194; trade legs 117 of 2,240 | 146 of 2,327 | 151 of 2,379. Third steps: 32 of 914,
  19 of 960, 77 of 841 | 22 of 842, 31 of 810, 57 of 809 | 29 of 1,091, 29 of 1,053, 88 of 988. So nearly every second step came in a later exchange
  event: a second step did follow something. Answers FRL item 18 in a first count. Record: DEC, thirty-eighth session ("BUILDER 916 ON THE JOB START").

## 2. DIRECTION (which way)

- D-01 THE LARGER SIZE AT THE BEST QUOTE AND THE QUOTE'S NEXT CHANGE, ABOUT TWO TO ONE (2026-11-30). Trade day 2023-10-02, the best bid's next change:
  bid's size larger, up 261,164, down 131,849; ask's larger, up 146,996, down 235,354; equal 23,418 and 20,890. The best ask's next change: bid larger
  up 240,293, down 152,682; ask larger up 126,952, down 255,393. Counted on 2023-10-03: 289,326 / 142,850; 156,994 / 245,999; 267,431 / 164,745;
  131,446 / 271,553. THE LARGER SIDE IS THE SAME ON THE OTHER TRADE DAY FOR 16 TO 18 OF 18 FIRST-DEPTH GROUPS ON ALL SIX PAIRS OF TRADE DAYS, and at
  the second depth 33 to 38 the same against 1 to 4 the other way. In a run: best bid run up, bid's size larger, went on 66,538 ticks, ended 34,675;
  ask's larger 81,173 and 162,570. The slid results do not part by it at all. Record: DEC L10790-10802, L11013-11019, L11200-11205, L11219-11222.
  Data: `afterwards/research-after/` and the whole-trade-day read's tables; the register's piece `size_larger_at_the_best_quotes`.
- D-02 THE QUOTE'S NEXT CHANGE, COUNTED AT EVERY TICK (2026-11-30). Best bid's next change up / down / none: 431,578 / 388,093 / 112 |
  469,540 / 409,059 / 72 | 432,487 / 412,563 / 196. Best ask's: 387,455 / 432,173 / 155 | 418,980 / 459,688 / 3 | 391,867 / 453,272 / 107.
  This is the result every reading is laid against that is not the program's own. Record: DEC L10588-10595. Data: `afterwards/research-after/`.
- D-03 WHERE THE 20-SECOND LINE STANDS AT A MOVE'S FIRST STEP SAYS LITTLE FOR A RUN OF THE QUOTE AND SOMEWHAT MORE FOR A TRADE LEG (2026-11-23). Moves
  that took a second step, line with / against: best offer up 716 of 3,267 | 681 of 3,687 | 893 of 3,782 against 598 of 3,329 | 682 of 3,470 |
  571 of 2,909; trade leg up 546 of 1,422 | 607 of 1,791 | 695 of 1,528 against 507 of 1,536 | 542 of 1,545 | 470 of 1,208 (all twelve rows: PAPER
  L52-63). IT READS THE OTHER WAY in three cells, all on 2023-10-03 and all upward. Record: PAPER L52-66 (finding 3); EVID L140-185.
- D-04 THE DIPOLE AGAINST A RUN AT ITS FIRST STEP: A SECOND STEP SOMEWHAT LESS OFTEN, IN MOST CELLS, NOT ALL (2026-11-23). The two groups are close in
  every cell. Not counted at the second step, where CL10 and CL11 read it. Record: EVID L272-297; VERS L648-673.
- D-05 THE DIPOLE'S SIDE AT A TRADE'S START DOES NOT SAY ITS DIRECTION (2026-12-01, from the stored counts). Ups, dipole with | against the trade:
  449 | 424, 453 | 475, 455 | 364; downs: 420 | 472, 468 | 461, 340 | 485. On 2023-10-17 it stood above zero at most starts whichever way the trade
  went. What the dipole's side at the start goes with is LENGTH (H-03, H-11). Record: DEC L11436.
- D-06 BY EYE, NOT COUNTED (2026-11-23): on five pictures the two lines turned after the price, never before; one trade leg fell six steps with the
  dipole on the buying side throughout. Record: EVID L258-266.
- D-07 HIS OWN POINT, TO BE READ (2026-12-01): the exhaustion graph was looked at for the direction and the beginning of trades too, not only for
  length; his earlier guess, kept as a guess: the first half of the arc goes with direction and the second with length. The shape of the line before a
  start is built into the START run and laid in a table of its own for direction (see N-01). Record: DEC L10813-10817 and the thirty-eighth session.

## 3. HOLD (how long to stay)

- H-01 THE ARC OF THE 20-SECOND LINE OVER EVERY HISTORIC TRADE (2026-11-30). 1,794 | 1,895 | 1,672 trades (buys 888, 946, 835; sells 906, 949, 837).
  Of the 25 longest ups the line was below zero at the start in 21, 17 and 17; of the 25 longest downs above zero in 19, 19 and 24; the shortest show
  no such lean. By tenths of length, on the line's own side / the other side: shortest tenth ups 32/52, 26/66, 27/54; longest tenth ups 49/36, 59/32,
  52/30; downs 56/33, 65/29, 68/15. The shortest ended at once by the next fill, the line moving against them (fell in 21, 18, 18 of the 25 shortest
  ups); the longest often ended with nothing traded in the last 20 seconds. Named mechanism, to be challenged: a trade begun against the last 20
  seconds' flow is begun into flow that is running out; one begun with the flow joins it late. Record: DEC L10818-10849.
  Data: `afterwards/` exhaustion-shapes tables and pictures.
- H-02 THE THREE KINDS OF HISTORIC TRADE (2026-11-30). Lead-in trades 1,329 | 1,404 | 1,213; ended by a trade on the other side within the 30-second
  wait 366 | 375 | 330; the wait ran out 99 | 116 | 129. The 25 longest of each kind lean to the other side on every trade day. In the long groups the
  line crosses zero INSIDE the run in 22 to 25 of 25; in the short groups in 1 to 10. Said with it: two of the kinds rest on the program's 30-second
  wait, a setting carried from the crypto work. Record: DEC L10851-10889.
- H-03 THE LINE AND THE DIPOLE TOGETHER AT THE START (2026-11-30; three equal groups by length, shortest | middle | longest; ups of each trade day,
  then downs). BOTH AGAINST THE TRADE, toward the longest: by seconds 82 | 103 | 121, 73 | 102 | 146, 58 | 75 | 119; downs 85 | 98 | 140,
  86 | 105 | 147, 82 | 100 | 158; by ticks 91 | 95 | 120, 91 | 105 | 125, 79 | 70 | 103. THE LINE AGAINST BUT THE DIPOLE WITH, toward the shortest:
  by seconds 26 | 26 | 24, 31 | 33 | 15, 36 | 29 | 15; by ticks 32 | 21 | 23, 39 | 23 | 17, 34 | 27 | 19. THE LINE WITH BUT THE DIPOLE AGAINST:
  27 | 34 | 45, 34 | 48 | 51, 19 | 32 | 43. BOTH WITH, toward the shortest: 142 | 121 | 88, 158 | 117 | 83, 156 | 126 | 78. The line alone at the
  start is a small lean by ticks (against the trade: 127 | 119 | 143, 133 | 130 | 144, 114 | 101 | 123). Said beside it: the program's own rule for
  where a trade starts reads the 60-second lean. Record: DEC L10899-10906, L10945-10950, L11434.
  Data: `afterwards/combine/research-combine-base-*.csv`.
- H-04 THE TAIL BEFORE THE START AND THE EARLY MOVEMENT (2026-11-30). The line moves 1.0 or more in the tail in 22 and 23 of the 25 longest lead-ins
  (2023-10-02), 20 and 21, 20 and 19, against 2 and 4, 3 and 6, 10 and 10 of the 25 shortest. Over all trades the calm third shows no lean; the moving
  third leans to the long (ups 89 | 91 | 116, 90 | 102 | 123, 68 | 86 | 124). WITHDRAWN IN THE SAME ENTRY: the finding from the extremes alone.
  To be separated before it is leaned on: a slow tape makes a trade long in seconds AND makes the line jump further. Record: DEC L10909-10929.
- H-05 THE HUMP A TRADE BEGAN IN (2026-11-30). Shortest third, ended inside the hump it began in / in a later hump: ups 204 / 80, 201 / 101, 189 / 78;
  longest third 12 / 272, 25 / 277, 19 / 248. A hump seldom runs past 20 seconds. Record: DEC L10931-10939.
- H-06 SECONDS, TICKS AND TAPE TRADES DO NOT PUT A TRADE IN THE SAME THIRD (2026-11-30). The middle trade of the shortest third lasts 121 to 141
  ticks, of the longest 365 to 388; ticks a second 52 to 66 (shortest third), 10 to 12 (longest); seconds and ticks agree on the third for about half
  the trades. So NO ONE MEASUREMENT FOR EVERYTHING. Record: DEC L10941-10945.
- H-07 READING WHILE A TRADE IS OPEN (2026-11-30). Half the trades end by 211 to 231 ticks; of those open at 50 ticks about five in six reach 100; at
  200 about half reach 400; at 800 about one in four reaches 1,600. At 200 ticks, ended before the next mark / went on to it (the order the record writes them in): the line against the trade 100 / 83, 110 / 107,
  78 / 76 (ups); the line with the trade 123 / 150, 111 / 157, 114 / 161. THE LINE WITH WHILE THE DIPOLE IS STILL AGAINST (the hold state) at 50 ticks
  6 / 88, 11 / 108, 7 / 78; THE LINE AGAINST WITH THE DIPOLE WITH (the exit state) at 200 ticks 19 / 9,
  26 / 12, 18 / 8. The caution said with it: these trades are ended by the program's own rule, which acts on turns of the same line. Record: DEC
  L10954-10965. Data: `afterwards/exhaustion-hold/`.
- H-08 THE TAPE'S SPEED, AND "ABOUT SEVEN IN TEN" (2026-11-30). At 200 ticks, fast tape 58 / 97, 47 / 120, 48 / 100 (ups) and 52 / 113, 58 / 116,
  46 / 107 (downs); slow tape 104 / 51, 105 / 62, 93 / 55 and 114 / 51, 121 / 53, 109 / 44. TICKS, SECONDS AND THE LINE TOGETHER MOVE THE COUNT FROM
  ABOUT EVEN TO ABOUT SEVEN IN TEN EITHER WAY, on the three trade days and both directions. This is the first set of strategy corrections of
  2026-11-30 that he named ("when we ended up explaining 7 of 10 trades"); the way it was reached is the process every later piece follows
  (PROCESS). Record: DEC L10974-10985, L11372.
- H-09 COMBINING: WHICH MEASURE A PIECE HOLDS IN (2026-11-30). "The line against the trade goes with lasting" holds in seconds on all three trade days
  and both directions; in ticks the ups hold only on 2023-10-02 and the downs on none; in tape trades the ups only on 2023-10-17. Inside "line and
  dipole both against": by seconds MOVING goes with the longest (17 | 29 | 47), by ticks CALM does (calm 21 | 28 | 73, moving 46 | 28 | 19). By ticks
  the second pieces that moved most: the two quote-run direction words for the ups; CX03 for the downs (176 of 292 exceptions on 2023-10-02); by
  seconds the dipole's side with CX14 (ups) and CX13 (downs). TO BE READ AGAIN from the corrected outputs before they are leaned on. Still unexplained
  after the best second piece, by ticks: ups 55, 53 and 20 of 277, 297 and 264; downs 63 and 24 of 292 and 271. Record: DEC L11041-11056, L11198-11199.
- H-10 THE BASE OF THREE, AND SIX PIECES THAT DO NOT CARRY (2026-11-30). At 200 ticks the dipole's side puts about half to six in ten of the open
  trades right; the base of three (the dipole's side, the bid's run direction, CX03) 285 of 466, 288 of 502, 262 of 446 for the program and 281, 306,
  242 for the quote; six pieces found on a trade day put 334 of 466 right there and FEWER on another trade day (found 2023-10-17, laid on 2023-10-02:
  285 down to 231; found 2023-10-03 on 2023-10-02: 285 down to 167). Owed: why the pieces beyond the base put fewer right on the other trade days
  (K-03). Record: DEC L11105-11116, L11194-11199, L11385.
- H-11 THE PRE-BIRTH COMBINED (2026-11-30, builder 470). 891 second pieces laid; 109 move the base's split the same way on all six pairs of trade days
  (ticks: 14 up, 17 down; tape trades: 25 up, 15 down; seconds: 21 up, 17 down; 18 of those were the base's own values read again). Exceptions by
  ticks: unexplained 208 | 230 | 115, explained 309 | 309 | 349. 1,091 cells (501 readings) hold at least fifteen trades on each trade day and move
  the split differently on at least one: THOSE ARE WHERE WHAT DIFFERS BETWEEN THE TRADE DAYS IS LOOKED FOR. Record: DEC L11386.
  Data: `afterwards/` pre-birth combine tables; `research-prebirth-combine-unexplained.csv`.
- H-12 HOLD AND EXIT PIECES OF THE 32 TOGETHER GO WITH THE LONGEST THIRD (2026-11-30): CX11's hold with CL06's close, shortest | middle | longest
  3 | 12 | 59, 6 | 9 | 57, 7 | 13 | 73. A hold piece stands on a trade's side while it is open in 156 | 163 | 168 trades. Record: DEC L11334-11337.
- H-13 BASES LAID AGAIN FROM THE CORRECTED OUTPUTS (2026-11-30, a scratch read, not leaned on until a kept program): base "the tape's speed" ups
  43 of 169, 56 of 180, 36 of 148; base "the early movement" 46 of 174, 62 of 178, 28 of 154; base "the exhaustion line" 76 of 277, 39 of 133,
  34 of 114; it fills a quarter to four in ten of the gaps; most are still open. By seconds the dipole's side under the base "the tape's speed":
  ups 172 of 285, 189 of 291, 153 of 246. Record: DEC L11250-11269.
- H-14 FIRST LOOK AT THE LAYERS AGAINST LENGTH (2026-12-01, a scratch read; laid on raw length before the frame, so it is to be read again inside the
  states of H-03): the first five levels of the book show no lean by length; size pulled at the best in the last 20 seconds: ups with more pulled from
  the bid lean to the longest third on 2023-10-03 (113 | 109 | 133) and 2023-10-17 (125 | 124 | 149), little on 2023-10-02. Record: DEC L11429.

## 4. EXIT (when to get out)

- X-01 THE FIRST STEP BACK OF A RUN IS ONE TICK NEARLY EVERY TIME (2026-11-23). Best offer up, two steps: 854 of 872 | 946 of 976 | 951 of 964 gave
  back one tick. It says nothing of what comes next: "do large moves come back" is not answered (N-04). Record: EVID L376-388; PAPER L119-120.
- X-02 AT THE END OF A MOVE THE RUN OF TRADES IN PLAY (2026-11-23). It pushed WITH the move far less often than at the move's beginning or in between
  (at the end 506 of 1,837 | 522 of 1,876 | 556 of 1,900), and most often hit the thinner of the two best levels (1,345 | 1,361 | 1,338). Read at the
  run's LAST trade, which is known only at the first trade on the other side: the form a rule can act on is not counted. Record: EVID L345-366.
- X-03 WHAT THE OLD RULES' OWN CLOSES DO (2026-11-30, the record of run `9c738b13` on the three trade days). The rules' own closes come within 10
  seconds for 335 of 534 trades and leave 490 of 527 below zero by about the spread; the give-back closed 192 trades at 14 instants on the first tick
  back. Record: DEC L11083-11090.
- X-04 THE EXIT STATE: THE LINE BACK AGAINST THE TRADE ONCE THE DIPOLE IS WITH IT (2026-11-30 and 2026-12-01). Against the program's own ending at 200
  ticks 19 / 9, 26 / 12, 18 / 8 (ups; H-07). AGAINST THE QUOTE'S NEXT CHANGE, with the trade / against it, all trades, at 200 ticks: the hold state
  (line with, dipole against) 71 / 61, 90 / 56, 68 / 55; the exit state 35 / 40, 35 / 45, 22 / 31. So: yes for the program's own trades, where most
  of the strength is its own rule seen from inside; only a modest lean against what the quote did next. Record: DEC L11436.
  Data: `afterwards/exhaustion-hold/research-exhaustion-quote-by-mark.csv`.
- X-05 WHERE THE EXIT PIECES OF THE 32 FALL (2026-11-30). An exit piece stands on a trade's side in its last part or at its end tick in
  1,128 | 1,193 | 1,041 trades; the FIRST exit piece on a trade's side falls in the first third of the trade in 1,375 | 1,427 | 1,319, the middle in
  202 | 237 | 165, the last in 85 | 92 | 53: the exit pieces speak early. Record: DEC L11334-11337.
- X-06 HOW THE SHORTEST AND THE LONGEST END (2026-11-30): H-01 (ended at once by the next fill; or with nothing traded in the last 20 seconds).

## 5. WHAT TELLS ONE TRADE DAY FROM ANOTHER (the reasons; where a piece holds and where it does not)

- K-01 THE OUTSIDE FIGURES MOSTLY STAND ONCE FOR A WHOLE TRADE DAY (2026-12-01, the inventory). Storage, positioning and the like stand once a trade
  day, and 2023-10-02 and 2023-10-03 carry the same reports, so they can only tell 2023-10-17 from the other two (funds net on NYMEX -56,208 |
  -56,208 | +25,626; storage 3,359 | 3,359 | 3,529; sessions since expiry 3 | 4 | 14). The forecasts change inside a trade day (GFS 4 new runs, NAM
  2), the weather about 100 times, the traded curve 13,141 | 13,596 | 14,559 times. The street estimate of storage is empty with its reason. His two
  jobs for these: the outside figures say WHY conditions changed; the difference itself is looked for in the full book and the MBO messages.
  Record: DEC L11403; `reasons-20261201/INVENTORY_OF_MARKERS_20261201.md`.
- K-02 THE WHOLE BOOK'S HEAVIER SIDE DIFFERS BETWEEN THE TRADE DAYS (2026-12-01, a first look). The bid side holds the more size at every trade's
  start on 2023-10-03 (all 1,895); on 2023-10-02 the ask side is the heavier at 61 downs (8 | 14 | 39) and 32 ups (4 | 4 | 24); on 2023-10-17 at 36
  downs and 23 ups; where it is the ask the trades run longer, both directions: a state of the market in a stretch of the trade day, not a side.
  Record: DEC L11429.
- K-03 PIECES THAT LEAN ONE WAY ON TWO TRADE DAYS AND THE OTHER ON THE THIRD (2026-11-30). CL11 buy stands above the base on 2023-10-02 and
  2023-10-17 and below it on 2023-10-03 (116/88, 147/140, 76/66). By seconds, downs, "20s flow bought | end of the trade before | change" = "same"
  where the dipole's side is "own": toward the shortest on 2023-10-02 (134|103|80 against 178|146|114) and 2023-10-03, toward the longest on
  2023-10-17 (113|95|53 against 162|120|75). The three upward cells of D-03 that read the other way are all on 2023-10-03. Kept, each with where it
  holds; what differs between those trade days is the next research step (N-06). Record: DEC L11386; EVID L180-182.
- K-04 THE OUTSIDE TEMPERATURE COLUMN IS TAKEN SECOND OR THIRD IN EVERY CELL OF THE MANY-COLUMNS READ, AND ITS VALUES DO NOT RECUR ON ANOTHER TRADE
  DAY (2026-11-30): the 525 to 585 second-depth readings that do not occur on the other trade day are the ones made with it; time-naming columns are
  clock stand-ins. Record: DEC L10790-10802, L11054-11056, L11204-11205.

## 6. THE 32 RULES (things to build from)

- R-01 THE CL RULES RUN FROM THEIR FILES GIVE THE SAME SIGNALS AS THE KEPT JOURNAL (2026-11-30, the half hour of 2023-10-02): 418 signals, 415 the
  same; the three that differ are closes of CL03 (two) and CL15 (one). Record: DEC L11027-11035.
- R-02 THE MAP OF A WHOLE TRADE DAY (2023-10-02 only, 2026-11-30). The 32 rules fire 44,220 times (CL03 8,651; CL06 8,650; CL14 5,646; CL09 4,118;
  CL15 4,085; and on: DEC L11210-11218). 35,615 fire while a historic trade is open; only 27 of the 1,794 historic trades have no rule firing during
  their run. Same side / other side: CL03 2,831 / 4,251; CL06 2,865 / 4,063; CL14 1,826 / 3,003; CL11 973 / 640; CL15 1,826 / 1,401. 8,605 FIRES COME
  WITH NO HISTORIC TRADE OPEN: a second group of trades the base does not speak to (N-07). Read as it stands: the 32 are mostly pieces that mark
  moments INSIDE a trade. Record: DEC L11117-11124, L11206-11218. Data: `afterwards/rules-say/`.
- R-03 WHERE EACH CL RULE STANDS ON ITS OWN COUNT (2026-11-23): nearly every rule stands on "no count" or "not counted yet" at the moment it acts;
  the open question of each is listed in OPENQ L14-27 and VERS (N-08).
- R-04 WHERE A RULE'S WORDS AND ITS CODE DIFFER (2026-11-30; HIS TO SAY, not mended): the close "at the run's first step back"; "no trade if the run
  has already stepped back by then"; CL16 and CL17's skips. Record: DEC L11035-11038.
- R-05 WITHDRAWN AND TO BE READ AGAIN: that CX13 and CX14 are not pieces, and every count of how many starts a CX rule holds at. Record: DEC
  L11257-11262, L11302-11305.
- R-06 THE CODEX RULES' FOUR PASSAGES (2026-11-23): the price stepped up inside a single exchange event while both quotes stood still (2023-10-02); a
  seller printed lower while the bid stepped up (2023-10-17). Record: `strategy-20261123-codex/EVIDENCE.md` L3-19.
- R-07 OTHER COUNTS OF THE EVIDENCE (2026-11-23): the book crossed at 1,858 | 2,084 | 1,886 ticks; orders with size put back (refills) 383 | 404 |
  357, not counted against the moves; exchange events holding a trade 37,238 | 40,517 | 32,728, most price levels filled in one event 13 | 7 | 6.
  Record: EVID L187-204, L305-334.

## 7. THE DATA AND THE CAUTIONS THAT GO WITH EVERY READING

- M-01 THE DAILY FILES: rows 820,670 | 879,497 | 846,158 (one a tick, every MBO message, 408 columns); the full book at each trade message
  47.1 | 51.1 | 42.5 million order lines; 323 outside columns; the stored program's historic trades 1,794 | 1,895 | 1,672; the stored moves
  33,131 | 36,454 | 34,337; the humps 4,459 | 4,579 | 4,103. The workbook holds nothing the daily files do not. The book carried through the
  platform's own book equals the stored pictures on all three trade days. Record: DEC L10533-10538, L10657-10661, L10690-10699, L11306-11309.
- M-02 THE INFORMATION MEASURE is in the data, marked, and feeds no strategy until it is compared with the original dipole equations (N-10).
  Record: PAPER L108-114; FRL item 1.
- M-03 THE SLID RESULTS PART AS EASILY: with many columns together, three to six columns part the real results in a cell and the slid results part
  with as few or fewer. A split found in a small group is not a finding. Record: DEC L10484-10491, L10801-10802.
- M-04 THE PROGRAM'S OWN RULE SEEN FROM INSIDE: the stored program starts and ends its trades on turns of the same lines, so a reading of those lines
  against the program's own trades is partly by construction. THE TEST THAT IS NOT CIRCULAR: the same reading against what the quote did next.
  Record: DEC L10901-10906, L10952-10965.
- M-05 SETTINGS CARRIED FROM THE CRYPTO WORK (the 30-second wait; the 20 and 60 seconds read from the crypto scripts) are said beside any finding that
  rests on them. THE FLOOR OF FIVE TRADES FOR EACH VALUE OF A CELL is the main session's choice, written in each read-first. Record: DEC L10851-10861,
  L11386.
- M-06 THE VALUE IS KNOWN AT THE TICK; THE CHOICE OF WHICH COLUMNS GO TOGETHER IS NOT, on the trade day it was made from. Record: DEC L10743-10751.

## 8. WHAT IS NEXT (open questions, planned research, directions; each under the job it serves)

Under way or with his go:
- N-01 (START, DIRECTION) THE WHOLE START RUN, his go of 2026-12-01: at the tick before the first step of every stored move (33,131 | 36,454 |
  34,337), every layer (the book by level, the MBO messages of the stretch before, the calculations, the clock, the outside columns), the pre-birth
  readings (the dipole, the 20-second line, the flow, momentum) and THE SHAPE OF THE EXHAUSTION LINE (the hump under way, the hump before, the
  crossings of zero); laid for START (went on against over at the first step) and in its own table for DIRECTION (up against down). Waits for the
  builder's fixes of the reviewer's points. Then: ticks where no move starts beside ticks where one does (starts against non-starts).
- N-02 (all four) EACH RULE'S AND EACH PIECE'S COUNT AGAINST THE QUOTE'S NEXT CHANGE, from `afterwards/rules-say` and `afterwards/research-after`.
- N-03 (HOLD) THE EXCEPTIONS OF THE LINE-WITH-THE-DIPOLE BASE (by ticks 524 | 428 | 463 lines) are where the layers are laid: no reading is credited
  with what the line and the dipole already tell.

Open questions already written down (each stays here until a finding answers it):
- N-04 (EXIT) DO LARGE MOVES COME BACK? Needs the moves that follow a move. FRL item 4; CL15 rests on it.
- N-05 (START) HOW MANY QUOTE STEPS THAT FOLLOW A HUMP ARE IN THE SAME EXCHANGE EVENT AS THE HUMP'S OWN TRADE (the column is stored; not counted).
  FRL item 6. And the same for a run's later steps: first counted in S-11 (FRL item 18).
- N-06 (the reasons) WHAT DIFFERS, IN THE FULL BOOK AND THE MBO MESSAGES, BETWEEN THE TRADE DAYS WHERE A PIECE HOLDS AND WHERE IT DOES NOT: starts
  from the 1,091 cells of H-11 and from K-02, K-03.
- N-07 (START) THE 8,605 FIRES OF THE 32 RULES WITH NO HISTORIC TRADE OPEN: a group of trades of their own to be looked for.
- N-08 THE OPEN QUESTION OF EACH CL RULE (OPENQ L14-27): after an eaten first level, does a third step come in a LATER exchange event (CL01); after a
  level only pulled, does the run step back first (CL02); does a first step made by a fill take a second step more than one made by a cancel (CL03,
  CL09); how often a level that has only been eaten gives way (CL04); whether the quotes have moved at a trade leg's FIRST step (CL05); what comes
  after both quotes have stepped (CL06); the split of trade-begun humps by where the dipole stood just before the trade (CL07, CL08); which side of
  a run going against the dipole is right, cell by cell, at the SECOND step (CL10, CL11); whether a reloaded level holds (CL12); whether the quote
  goes on after an aggressor paid up (CL13); whether the first print on the other side at a run's top step is followed by the step back (CL14);
  whether a move comes again after a one-step pause (CL15).
- N-09 WHERE THE NEW FILES GO IN THE DAILY FILES (his to say): the four afterwards questions (which readings are known at their tick and belong
  beside the rows; where what the 32 rules say goes; how a file that holds both kinds is split; whether the nine research branches go). The L1 layers
  run and the START run stay on the machine until then. Record: DEC L11391.
- N-10 THE REST OF THE FURTHER-RESEARCH LIST (FRL; each is a question, not a result): 1 the crypto operator against the original dipole equations
  (needs `DavisAI1974/Basic_equations`); 2 the information ratio where trading is on both sides; 3 deeper than the first step of a move (every step
  in between; how far the lines stood, not only which side); 5 the orders at every level of a move, and one order's life after a part fill; 7 is a
  move better marked by the quote's own runs or by trade legs of two steps and more; 8 the outside figures against the tape; 9 where in the trade day
  things happen (never on a time grid); 10 native's record; 11 the crypto dipole read before an entry; 12 the five-step process, which two streams;
  13 his stacked-pair question (do the price and the dipole line move at the same moments); 14 the best bid and the best offer as their own graphs;
  15 should a brief dip through zero end a hump; 16 the full every-tick workbooks, at a slow time; 17 the crypto and ng program's own trades;
  19 a better quote stepping in front; 20 the orders of a standing best level followed from the tick it became the best; and THE PRE-BIRTH OF A TRADE
  (his item of 2026-11-30: the stretch before the start in seconds, ticks, tape trades and the line's own humps; the trade before and its tail).
- N-11 (the reasons) WHAT IS NOT HELD, put to him, nothing pulled: natural gas options (trades, open interest and the strike list: under 20 cents;
  every strike's best quotes about 21 dollars; every order message about 30 dollars); the exchange's status messages; the other months' full book;
  trade at settlement; Henry Hub financial futures; crude, gasoline, heating oil, the S&P; weather beyond GFS and NAM; the street estimate; physical
  flows and cash prices; power; LNG; news with their times; daily fund flows. Not yet laid though held: the time of the trade day and the calendar;
  the full book away from the best price as a layer of its own; the other contract months' trades and statistics. Record: DEC L11403.
- N-12 THE 592 PAIRS OF CLAIMS THAT DIFFER get the combining process (neither is set aside; the other pieces are laid on them to find what explains
  each); the step as builder 484 wrote it is put to him before it is built. Record: DEC L11375, L11394.
- N-13 STILL HIS: the skip criteria and the loop's measure, after the research; how the decider picks; when the test on 2023-10-18 is made; whether
  more trade days are brought in; the many-columns runs wait for the end of the research.

## 9. OLDER BODIES OF RESEARCH (listed so nothing is overlooked; pointers only)

By his rule of 2026-11-30 strategies and rules come only from three sources (the agent building, the list of 32, what was found from 2026-11-30 on),
and the research paper says the older research documents are not used to form a version. They are listed here as places a NEW RESEARCH DIRECTION may
be drawn from, each to be counted afresh on the daily files before anything rests on it. WHETHER ANY OF THEM IS BROUGHT INTO THE SECTIONS ABOVE IS HIS
TO SAY.
- The peak research of 2026-11-17 (`root-redesign-20261116/peak-research-20261117/`); two of its count files are cited in EVID (OPENQ L54-57).
- The crypto-era dipole research, formulas only (Markets `CLAUDE.md`, "Dipole research"; branch `archive/crypto`). No crypto figure is data here.
- The natural gas forecaster work of sessions S84 to S93 on other data (the release-window moves; direction from order-flow imbalance; the magnitude
  staircase; the turning point as far-side liquidity recruitment): Markets `CLAUDE.md`, "Recent arc", and the `SESSION_HANDOFF_*` files named there.
- The earlier sessions of the decisions file (before L10,347, the thirty-fifth session): not yet read into this file. OWED: a read of them for
  findings and open questions, entered here under their jobs.
