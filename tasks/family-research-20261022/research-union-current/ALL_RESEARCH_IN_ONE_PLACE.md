# ALL RESEARCH IN ONE PLACE

Greg, 2026-12-01 (thirty-eighth session): "we need to make sure all of our research is kept in one spot so things don't get overlooked. Like the stuff we
found with the 7 of 10 trades, the things since then and what we will be doing in the future along with our original findings. Everything should be in one
place to draw from for strategies and new research topics or directions."

Greg, the same day: "And whatever file they go into should be the only file that we use for the research results so we don't waste time and effort
relitigating things."

THIS FILE IS THAT PLACE, AND IT IS THE ONLY FILE USED FOR RESEARCH RESULTS. It is the first thing read before any research is planned and before any
strategy is drawn, and no other document is drawn from for a result. It is arranged by THE FOUR JOBS (START, DIRECTION, HOLD, EXIT), then THE STACKS (the pieces laid together), what tells
one trade day from another, the 32 rules, the data, the cautions, WHAT IS NEXT, and at its end THE FULL COUNT TABLES.

## How this file is kept (the rule)

0. THE ONLY FILE. A research result is written ONCE, HERE. The decisions file keeps his words and what was decided and names the entry here by its
   id (S-10, H-08); it does not carry the result a second time. The documents the results used to lie in (the research paper, the strategy evidence
   and its counts, the open questions, the further-research list) each say at their head that their results are kept here and that they are no longer
   drawn from. An agent's brief for research names this file and no other for results. A report of a run (a builder's, a scout's, a reviewer's) is
   the record of that run, kept word for word; what it found is entered here by the main session before it is used.
   NOT RELITIGATED: an entry here is not counted again and not argued again. It is opened again only for one of three things, written into the entry
   itself: NEW DATA (another trade day, a new layer), A NAMED FAULT in how it was counted, or HIS WORD. Laying a new piece ON an entry to explain its
   exceptions is not relitigating it: the entry stands and the new piece is joined to it.
0b. A FINDING IS A PIECE ON ITS OWN AND A MEMBER OF A STACK (Greg, 2026-12-01: "don't forget that the findings can act as a single piece but we
   should also be looking to stack them together to better explain trades like we did when we got to 7 of 10 trades a couple of days ago"). Every
   entry stands as a single piece the deciders can be offered. AND every entry is laid on the stacks of its job (section 4b, THE STACKS): does it
   explain trades the stack leaves unexplained, on each trade day. A new finding is not finished until both are written: its entry, and what it did
   to the stacks (the count of unexplained trades before and after, each trade day its own). Stacking follows the process page (PROCESS): a piece's
   exceptions are taken out and what explains them is joined to it; nothing is disqualified for not carrying; no ranking.
0c. RESEARCH KNOWS WHAT CAME AFTER; A TEST DOES NOT (Greg, 2026-12-01: "when we're doing research we can know things after the tick, when we test
   things things should only be known at the tick. We want to use the things realized later to figure research things out, reverse engineering
   things, etc. When we don't want that look ahead is to test what we've found"). Research works back from results: how a move ended, a hump's
   whole life, what the quote did next are all used to find what explains a trade. What each entry and each stored column must carry is WHEN ITS
   VALUE IS KNOWN, so that when a piece is tested, run on paper or handed to a decider, only what is known at the tick goes in. An entry found by
   looking back is as valid as any other; its test is made without the look back.
1. EVERY FINDING IS ENTERED HERE WHEN IT IS RECORDED, in the same commit as its entry in the decisions file. A finding that is not here is not yet kept.
2. EVERY OPEN QUESTION AND EVERY PLANNED PIECE OF RESEARCH IS ENTERED HERE under the job it serves. When it is answered, its answer is entered as a
   finding and the question's line says which finding answers it. Nothing is deleted from this file: an entry that is corrected or withdrawn stays, with
   what corrected it.
3. NO RANKING. The order inside a job is the order found. No entry is set over another; where two differ both stand, each with where it holds.
4. EACH TRADE DAY ITS OWN. Counts are written 2023-10-02 | 2023-10-03 | 2023-10-17. Nothing is pooled or averaged. Gross only.
5. AN ENTRY SAYS: what was found; its counts; where it holds and where it does not; what it leaves open; where it came from (file and lines, as its
   proof of origin, not as a second place to read); and where its stored data is in THE DAILY FILES. THE FIGURES ARE HERE: an entry's headline counts
   are in the entry and its whole tables are in THE FULL COUNT TABLES at the end of this file. WHERE AN ENTRY OF SECTIONS 1 TO 7 STILL SAYS "and on"
   OR NAMES A TABLE BY ITS LINES ONLY, those figures are owed here and are copied in before that entry is next drawn from (the list: OWED, at the end).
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
| START | The whole run and its laying are made (S-12). First leads at the tick before a first step: the larger size behind the move, the other side's flow just risen, how new the quote and its newest order are, how busy the tape is (S-13 to S-17). STACKED (ST-06): for START the readings at the tick do not yet explain the exceptions; most single second pieces are what chance gives. |
| DIRECTION | The larger size at the best quote goes with the quote's next change, about two to one, on all six pairs of trade days. The dipole's side at a start does not say the direction. THE STACKING (ST-07, as corrected the same day): the readings at the tick sort up from down beyond the slid results by about four to ten times on the bases that are not the other quote's run; a first count thirty to forty times was inflated by the move's own direction laid as a reading. |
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
- S-11 A MOVE'S LATER STEPS ARE SELDOM IN THE SAME EXCHANGE EVENT AS THE STEP BEFORE (2026-12-01; CONFIRMED BY THE WHOLE RUN on 2026-12-02: the same
  counts from the run's own steps tables, every second step agreeing with the stored moment, none differing. ADDED BY IT: the second steps in the
  same event are nearly all on the side being EATEN: best bid down 48 | 36 | 58 and best ask up 35 | 49 | 86, against best bid up 0 | 0 | 0 and
  best ask down 1 | 0 | 0: one order trading through several levels). Second steps in the same event: best bid 48 of 2,734 | 36 of 2,810
  | 58 of 3,382; best ask 36 of 2,856 | 49 of 2,792 | 86 of 3,194; trade legs 117 of 2,240 | 146 of 2,327 | 151 of 2,379. Third steps: 32 of 914,
  19 of 960, 77 of 841 | 22 of 842, 31 of 810, 57 of 809 | 29 of 1,091, 29 of 1,053, 88 of 988. So nearly every second step came in a later exchange
  event: a second step did follow something. Answers FRL item 18 in a first count. Record: DEC, thirty-eighth session ("BUILDER 916 ON THE JOB START").

- S-12 THE START RUN AND ITS LAYING (2026-12-01 and 2026-12-02; on his go; Markets `136bb70`). What stands at the tick before the first step of
  EVERY stored move (33,131 | 36,454 | 34,337, each with its line, none without): every layer (the full book by level, 13,033,284 | 15,130,054 |
  15,846,544 lines; the MBO messages of the stretch before, 5,095,870 | 5,549,886 | 5,298,213 lines; every calculation; the clock; the outside
  columns), the pre-birth readings and the shape of the exhaustion line, BOTH READS OF THE LINE (M-09), and in afterwards files what is known later
  (how each move ended, the whole life of the hump under way). All three receipts clean. THE LAYING sets the moves that took a second step against
  those over at their first step (and a third step against a stop at two), each kind, direction and trade day its own, 18,190 readings, inside the
  states of the size at the best quote and of the 20-second line's side: 14,403,160 lines; and up against down for DIRECTION: 3,600,790 lines.
  THE MOVES THEMSELVES, went on / over at the first step: best bid up 1,366 / 5,299 | 1,474 / 5,915 | 1,693 / 5,713; best bid down 1,320 / 5,298 |
  1,300 / 6,054 | 1,631 / 5,717; best ask up 1,342 / 5,462 | 1,373 / 5,961 | 1,434 / 5,411; best ask down 1,478 / 5,361 | 1,370 / 6,013 |
  1,674 / 5,258; trade leg up 1,049 / 1,964 | 1,102 / 2,265 | 1,103 / 1,629; trade leg down 1,074 / 1,914 | 1,078 / 2,315 | 1,124 / 1,652. Of the
  38,127 | 41,410 | 33,703 tape trades no move's first step falls on 32,008 | 34,503 | 28,043 (the ticks for starts against non-starts).
  Data: ON THE DAILY FILES since 2026-12-02 (his word: "Put them on the daily files ... Must survive after this session"): each trade day's
  branch `root-rows-<trade day>` of markets-data, folder `afterwards/start-run/` (63 | 69 | 66 files; its `columns-by-when-known.csv` says for
  every column when its value is known; its README says how it was made). The laying and the stacking are made again after the mend of
  ST-07 and placed then; until then they are on the machine only.
- S-13 TO S-17 ARE A FIRST READ OF THE LAYING (2026-12-02, the main session's; `reasons-20261201/scratch-first-look/start_laid_first_look.py` and
  `.out`; not a kept program). SAID WITH ALL FIVE: each is written as went on / over for the moves that hold the value, to be set beside S-12's
  counts for all moves of that kind and direction; every one leans the same way on all three trade days; NO SLID RESULTS HAVE BEEN LAID YET, and of
  about 127,000 reading-values a kind and direction some 22,000 lean the same way on three trade days by their sign alone, so each is a LEAD; the
  stacking (N-14) with its guards is what tests them. All five are read AT THE TICK BEFORE THE FIRST STEP (the read just before it gives the same
  counts to within a few moves).
- S-13 THE LARGER SIZE BEHIND A MOVE GOES WITH ITS GOING ON. Best bid up: bid larger 904 / 3,052 | 983 / 3,476 | 1,084 / 3,210 against ask larger
  361 / 1,933 | 408 / 2,096 | 477 / 2,086. Best ask down: ask larger 877 / 2,853 | 861 / 3,045 | 1,083 / 3,122 against bid larger 492 / 2,150 |
  447 / 2,605 | 497 / 1,747. Trade leg up: bid larger 591 / 863 | 679 / 1,237 | 560 / 733 against ask larger 384 / 1,001 | 348 / 908 | 449 / 768.
  Trade leg down: ask larger 646 / 942 | 533 / 971 | 648 / 815 against bid larger 369 / 860 | 466 / 1,218 | 386 / 714. It is D-01 seen from the
  START side. BY CONSTRUCTION, said: a run of the best bid DOWN starts with the ask the larger side on nearly every move (bid larger on only 32 | 20
  | 58 of them) and a run of the best ask UP with the bid the larger (ask larger on 52 | 49 | 57): a quote steps away when its own side has been
  eaten, so the size state does not sort those two.
- S-14 A STEP AWAY MADE JUST AS THE FLOW ON THE OTHER SIDE ROSE IS MORE OFTEN OVER AT ONCE. Best ask up, the 20-second sold flow rose at the read
  before: 91 / 854 | 124 / 1,050 | 170 / 1,157 (all best ask up moves: 1,342 / 5,462 | 1,373 / 5,961 | 1,434 / 5,411). Best bid down, the bought
  flow rose: 134 / 973 | 89 / 940 | 177 / 1,143 (all: 1,320 / 5,298 | 1,300 / 6,054 | 1,631 / 5,717). The 60-second dipole moving away from the
  move at the read before gives nearly the same counts (best ask up: 100 / 968 | 139 / 1,131 | 195 / 1,257). About half as often going on.
- S-15 HOW NEW THE QUOTE IS. A run that began a short time ago is over at its first step more often: best ask down, the ask's run young (lowest
  third of `ask_run_since_start_ns`): 291 / 1,988 | 322 / 2,139 | 389 / 1,921; best bid up, the bid's run young: 297 / 1,925 | 304 / 2,159 |
  400 / 2,068. The age of the NEWEST order at the best level: trade leg down, the best bid's newest order old (highest third): 468 / 526 |
  470 / 658 | 474 / 458 (all trade legs down: 1,074 / 1,914 | 1,078 / 2,315 | 1,124 / 1,652); MANY ORDERS at the best bid: 275 / 739 | 272 / 869 |
  311 / 621. Trade leg up, the best ask's newest order old: 427 / 578 | 433 / 690 | 434 / 479.
- S-16 A BUSY TAPE BEFORE A TRADE LEG GOES WITH ITS BEING OVER AT ONE STEP. Trade leg up, many tape trades in the last 100 ticks (highest third):
  255 / 750 | 292 / 834 | 304 / 611; few in the last 50 ticks (lowest third): 430 / 566 | 435 / 683 | 423 / 482 (all trade legs up: 1,049 / 1,964
  | 1,102 / 2,265 | 1,103 / 1,629). The tape's speed again (H-08), now on the START side.
- S-17 THE LAST RESTING-ORDER FACT BEFORE THE TICK. Where it marks a turn at a NEW FURTHEST PRICE, a run of the quote that improves goes on more
  often: best ask down 244 / 463 | 197 / 517 | 237 / 479; best bid up 198 / 487 | 204 / 471 | 327 / 629. Where no open story stands on the move's
  side (`calc-open_stories ... high_position` = none): best ask down 263 / 670 | 273 / 754 | 299 / 618; best bid up 261 / 681 | 273 / 687 |
  311 / 712. What these two calculations mark in the book is to be said in plain words before they are leaned on.
- S-18 (START; DIRECTION beside it) WHAT THE QUOTE DID AFTER EVERY KIND OF START: THE FIRST COUNT OF A START'S RESULT IN PRICE (2026-12-25,
  thirty-ninth session; builder 966's `tools/decider/research_cases.py --part price` and `--part starts`, Markets `35cfc17`; READ BY REVIEWER 992,
  who counted every line of the seven kinds' files again from the stored rows with its own script: none differs; its report word for word and its
  scripts and tables: `paper-trading-20261123/reviews-20261124/REVIEW_RUN_992_TICKET_48_THE_READ_OF_THE_PRICE_TABLES.md` and `run-992-files/`;
  PROVISIONAL AND GROSS: no order, fill, spread, fee or slippage; the best bid's change and the best ask's change, in steps of price, signed with
  the trade). Counts are with the trade / no change / against it, each trade day its own (2023-10-02; 2023-10-03; 2023-10-17). HIS CONDITION (N-18:
  "use the exhaustion starts if the price table shows they carry") IS ANSWERED HERE.
  (a) THE STORED PROGRAM'S EXHAUSTION STARTS DO NOT CARRY IN THE PROGRAM'S DIRECTION. From the start tick at the 200th tick, up starts, the bid:
  187/246/455; 209/283/454; 192/207/436; the ask 211/266/411; 232/322/392; 227/218/390; down starts, the bid 231/289/386; 224/324/401;
  204/243/390; the ask 203/274/429; 185/300/464; 189/223/425. Against at the 50th, 100th, 400th and 800th tick too, and at the end of the hold
  state; at the program's own end (observation only) about five to one against (up, bid 110/192/586; 136/243/567; 129/174/532). The exit state
  (X-04) is mixed (downs on the bid lean with the trade on 2023-10-02 and 2023-10-17). The builder's hand-back said "with the trade": that
  sentence misread its own column and is wrong; the tables are right.
  (b) WHAT A PROGRAM START IS: every `buy` starts on a SELL trade and every `sell` on a BUY trade (the program's own rule, `crypto_ng/tick.py:15`);
  the buy starts trade at the bid 882 of 888; 942 of 946; 820 of 835. The 20-second line is still on the other side at 389; 407; 338 of the buys.
  (c) THE START TICK'S OWN STEP. THE STORED BEST PRICES AT A START STAND BEFORE THE START TRADE'S OWN EFFECT (the order leaves and the best price
  steps on later rows of the same exchange event, at the middle start about 145 microseconds later). From the start tick to the end of its own
  event the quote that was hit steps against the start at 297 of 888; 281 of 946; 286 of 835 up starts and never with it. COUNTED FROM THE END OF
  THE START'S OWN EVENT the lean against is smaller and still there at the 50th and 200th tick on all three trade days (200th, up, bid:
  266/265/357; 283/292/371; 264/213/358; down, ask: 264/284/358; 272/319/358; 266/233/338); at the 800th it is no longer so everywhere; at the
  exit state it does not hold on the quote that was hit. A count from the start tick uses a price that was gone by the end of the event for
  about a third of the starts.
  (d) THE GUARD FOR A KIND'S STARTS BY THEMSELVES (the builder's slid results cannot guard `every start`: rolled within one direction they give
  the same counts back). The reviewer's three, each moved along the trade day by a quarter, a half and three quarters: any ticks; like ticks (the
  same action and side with the same step of the best prices); every other trade of the same side. THE PROGRAM'S STARTS DIFFER FROM TICKS TAKEN
  ANYWHERE BUT HARDLY FROM OTHER TRADES HITTING THE SAME SIDE (up, bid, 200th tick from the event's end, 2023-10-02: real 266/265/357; like ticks
  270/296/322, 242/307/339, 241/313/334; every other trade of the side 4,572/5,573/6,330). With both quotes read together the lean against
  stands beyond all three like counts at none of the four exits read, in neither direction, on none of the trade days: THE TURN OF THE LINE ADDS
  NOTHING VISIBLE TO IT IN THIS COUNT. (The reviewer's supposition, labelled as one: the program's start waits for a trade to hit its side, and
  that alone could give the lean against it.)
  (e) THE OTHER KINDS, both quotes read together, at the 200th tick from the event's end. TRADE LEGS, first step: up 1,380/626/1,053;
  1,591/739/1,124; 1,392/462/976; down 1,430/631/998; 1,497/792/1,164; 1,388/430/1,012 (mostly inside what like trades give); SECOND STEP: up
  567/199/329; 590/252/347; 626/179/395; down 597/203/345; 528/236/374; 605/190/383 (beyond all three like counts at the 50th and 200th tick,
  except down on 2023-10-03). HUMP STARTS (the hump of the 20-second line begun on a trade of its own side): up 606/188/403; 602/232/377;
  597/181/374; down 596/184/349; 561/230/414; 577/136/327 (in most cells like trades give nearly the same; the quote they hit steps WITH them
  inside the start's own event, so a count from the start tick flatters them: the main session's first read of "seven to one at the 50th tick"
  was that). RUNS OF THE BEST BID AND OF THE BEST ASK: a quote's step TOWARD the other quote mostly goes back; a step AWAY is about even with
  both quotes together; the two say different things and do not share a table.
  (f) THE 32 RULES. The bid going one way whatever the direction (CL03, CL09, CL01, CL02, CL08, CL13) IS THE GAP BETWEEN BID AND ASK CLOSING,
  not a direction (after a CL03 fire the bid rises and the ask falls; the gap narrowed in 3,123 of 4,483; 3,262 of 4,658; 2,686 of 4,029 up
  fires); the `buy+sell` fires are 1; 5; 7 and explain nothing. BOTH QUOTES WITH THE TRADE, up and down, on all three trade days, each quote
  alone too: CL04 (up 280/156/185; 241/96/149; 263/76/127; down 258/80/108; 334/158/185; 259/88/150), CL07 (264/92/165; 238/90/143; 255/77/177;
  217/53/130; 230/105/180; 199/51/130), CL14 (1,375/790/836; 1,335/741/763; 1,110/503/731; 1,282/632/731; 1,441/824/838; 1,172/444/740), CL17
  (264/141/185; 237/96/120; 472/156/249; 435/179/230; 383/148/238; 442/137/287). CL14 AND CL17 STAND BEYOND ALL SIX MOVED-ALONG COUNTS at the
  four exits read (50th, 200th, 800th tick, the exit state), on every trade day, both directions. AGAINST THE TRADE: CL06 (1,386/895/2,055;
  1,523/1,019/2,068; 1,619/807/1,983; down 1,466/960/1,886; 1,419/993/2,175; 1,731/789/1,989) and CL15. SAID WITH IT: 32 rules, four exits
  and two directions were looked at to see this; most CX rules fire too seldom to say anything. CL01 and CL02 DO fire in the stored rules table
  (CL01 257; 298; 399; CL02 359; 235; 346).
  (g) OVERLAP. A start is not counted again while the one before it in the same direction is still open: left at the 200th tick, up | down:
  program 844; 890; 786 | 865; 897; 790; CL14 1,830; 1,837; 1,569 | 1,675; 1,901; 1,573; CL17 481; 369; 662 | 642; 620; 676. THE LEANS HOLD ON
  WHAT IS LEFT (CL14, both quotes: up 858/469/503; 848/493/496; 731/336/502; down 820/378/477; 871/526/504; 772/301/500; CL17 from the start
  tick: up 230/133/118; 193/102/74; 369/140/153; down 351/153/138; 326/139/155; 378/134/164).
  (h) KNOWN AT THE START TICK: the kind, the direction, the trade's side, both lines, the best prices and sizes BEFORE the trade's own effect.
  ABOUT 145 MICROSECONDS LATER at the middle start: the best prices after it. ONLY AFTERWARDS: every count here, and which rules lean (a lean
  from 2023-10-02 and 2023-10-03 is earlier in time only for 2023-10-17).
  NOT COUNTED AGAIN BY THE REVIEWER: the cells laid on the program's starts (N-03, ST-01, ST-03 in price) and the builder's "beats the slides"
  counts; they were made from the start tick, so the start's own event is in them: NOT QUOTED until made from the event's end. LEFT OUT WITHOUT
  A LINE (to mend): the humps that began on no trade, 2,133; 2,163; 1,911 of 4,459; 4,579; 4,103. Starts inside the settlement window are not
  marked (program 4; 4; 4; humps 8; 9; 16; move first steps 560; 933; 676). HIS TO SAY: whether "carry" means the program's direction only, or
  also a steady lean against it. NEXT: N-20.
  HIS WORD ON THIS ENTRY (Greg, 2026-12-25, written into the entry itself): "We don't want hardcoded tick times. The rule has always been
  letting the data decide that. And nothing is observation. We test everything in papertrades and let that be the decider" (Markets `CLAUDE.md`,
  `2a84c8f`). SO: (1) THE FIXED MARKS HERE (the 50th to the 800th tick) ARE A RECORD OF WHAT WAS COUNTED AND ARE CARRIED INTO NOTHING: no plan, piece
  or further table uses a fixed count of ticks; results are counted to ends the data gives (of this entry's exits those are the exit state, the
  end of the hold state and the program's own end; the end of a hump and the end of a move are to be added). (2) NO KIND OF START HERE IS SET
  ASIDE: "stay observation" in (a) and in N-18 no longer holds. The program's starts and its endings, the hump starts, every rule and every
  move's step are VALID PIECES TESTED IN PAPER TRADES whichever way these counts lean; the counts stay beside them as their record, not a gate.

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
- H-10 CORRECTED, A NAMED FAULT IN HOW IT WAS COUNTED (2026-12-25, thirty-ninth session; found by builder 966, its cause by reviewer 920, who measured
  the stored marks; the entry above stays as it was written, and THIS is what stands; ST-02 the same). (1) THE QUOTE'S 281, 306, 242 ARE NOT THE TRADE
  DAY'S OWN COUNTS: they are ANOTHER trade day's leans laid on the trade day (builder 463's laid figures, set beside the program's as if they were the
  day's own). The trade day's OWN counts for the quote's next change at 200 ticks, ups: 284 of 466, 308 of 502, 248 of 446. Laid from another trade
  day (found on, laid on): on 2023-10-02 282 (from 2023-10-03) and 281 (from 2023-10-17); on 2023-10-03 306 and 306; on 2023-10-17 242 (from
  2023-10-02) and 245 (from 2023-10-03): the base loses 2 or 3, 2, and 3 or 6 trades when its leans come from another trade day. The program's
  285, 288, 262 are the same whichever trade day's leans are used. (2) ALL THESE COUNTS ARE OF THE UPS ONLY, and the entry did not say so. The
  downs: for the program right 288 of 495, 303 of 524, 274 of 461; for the quote 268 of 495, 275 of 524, 258 of 461 (one cell of the quote's downs is
  a tie on 2023-10-03 and one on 2023-10-17, 4 trades each). (3) AT 200 TICKS CX03 IS SILENT: relative to the trade it reads `none` on 961 of 961,
  1,026 of 1,026 and 906 of 907 trades with a place, and right and wrong are the same with it and without it, ups and downs, program and quote. So
  at 200 ticks the base is THE DIPOLE'S SIDE WITH THE BID'S RUN DIRECTION; this says nothing of CX03 elsewhere. A trade that had ended by the 200th
  tick after its start has no place there: 833 | 869 | 765 trades. Record: the decisions file's thirty-ninth session; the reviewer's read
  `reviews-20261124/REVIEW_RUN_920_TICKET_48_THE_READ_OF_THE_MEND.md`.
- H-11 THE PRE-BIRTH COMBINED (2026-11-30, builder 470). 891 second pieces laid; 109 move the base's split the same way on all six pairs of trade days
  (ticks: 14 up, 17 down; tape trades: 25 up, 15 down; seconds: 21 up, 17 down; 18 of those were the base's own values read again). Exceptions by
  ticks: unexplained 208 | 230 | 115, explained 309 | 309 | 349. 1,091 cells (501 readings) hold at least fifteen trades on each trade day and move
  the split differently on at least one: THOSE ARE WHERE WHAT DIFFERS BETWEEN THE TRADE DAYS IS LOOKED FOR. Record: DEC L11386.
  Data: `afterwards/` pre-birth combine tables; `research-prebirth-combine-unexplained.csv`.
  OPENED 2026-12-25 (see ST-03 OPENED): the 891 second pieces and the 109 that carry are of the laying with each trade day's first twenty pieces
  and the 32 block only; with every reading laid more carry, readings of the 20-second exhaustion line among them. The sentence above that none
  of the exhaustion line's readings is among those that carry does not stand for the full laying.
- H-12 HOLD AND EXIT PIECES OF THE 32 TOGETHER GO WITH THE LONGEST THIRD (2026-11-30): CX11's hold with CL06's close, shortest | middle | longest
  3 | 12 | 59, 6 | 9 | 57, 7 | 13 | 73. A hold piece stands on a trade's side while it is open in 156 | 163 | 168 trades. Record: DEC L11334-11337.
- H-13 BASES LAID AGAIN FROM THE CORRECTED OUTPUTS (2026-11-30, a scratch read, not leaned on until a kept program): base "the tape's speed" ups
  43 of 169, 56 of 180, 36 of 148; base "the early movement" 46 of 174, 62 of 178, 28 of 154; base "the exhaustion line" 76 of 277, 39 of 133,
  34 of 114; it fills a quarter to four in ten of the gaps; most are still open. By seconds the dipole's side under the base "the tape's speed":
  ups 172 of 285, 189 of 291, 153 of 246. Record: DEC L11250-11269.
- H-14 FIRST LOOK AT THE LAYERS AGAINST LENGTH (2026-12-01, a scratch read; laid on raw length before the frame, so it is to be read again inside the
  states of H-03): the first five levels of the book show no lean by length; size pulled at the best in the last 20 seconds: ups with more pulled from
  the bid lean to the longest third on 2023-10-03 (113 | 109 | 133) and 2023-10-17 (125 | 124 | 149), little on 2023-10-02. Record: DEC L11429.
- H-15 THE TRADES EACH HOLD STACK LEAVES ARE MOSTLY DIFFERENT TRADES (2026-12-25, thirty-ninth session; builder 966's `tools/decider/research_cases.py`,
  Markets `afa54e3`, local; read by reviewer 920, who counted every place, cell and lean again trade by trade from the stored files: no line
  differs; PROVISIONAL AND GROSS; N-17's first part). One line a historic trade (1,794 | 1,895 | 1,672) with what each stack makes of it, rebuilt
  with the kept programs' own functions: ST-01's base and N-03's base (with the lean, in the middle, an exception moved by the best second piece, an
  exception still unexplained), ST-03 (its stored list), ST-02 at 200 ticks (right or wrong for the program). A CASE: still unexplained (ST-01,
  ST-03); on the wrong side for the program (ST-02). BY TICKS, both directions: a case of ALL THREE 7 | 15 | 5 trades; of ST-02 only 290 | 340 |
  316; of ST-01 only 147 | 117 | 104; of ST-03 only 92 | 98 | 63; of ST-01 and ST-02 29 | 33 | 44; of ST-01 and ST-03 47 | 70 | 41; of ST-02 and
  ST-03 62 | 47 | 6; of none 1,120 | 1,175 | 1,093. (By tape trades and by seconds: the builder's report holds the table whole.) ST-03's
  still-unexplained by ticks are nearly all UPS on two trade days and not on the third (up and down 196 and 12 | 208 and 22 | 62 and 53). ST-01's
  still-unexplained by ticks, a short trade in a cell leaning long against a long trade in a cell leaning short: ups 80 and 35 | 82 and 45 | 39
  and 56; downs 48 and 67 | 33 and 75 | 42 and 57. N-03's still-unexplained, up and down: by ticks 85 and 94 | 86 and 50 | 71 and 65. SAID WITH
  IT (the reviewer's four cautions): (a) "moved" is two tests: in ST-01 and N-03 by the ONE best second piece of the trade day, in ST-03 by ANY
  piece that leans the same way on all six pairs; (b) the best piece can be a tie (the count is the same, WHICH trades are listed can change:
  ST-01's downs by ticks on all three trade days); (c) SOME BEST PIECES ARE READ AFTER THE START (the seconds the first 10 reads took; the line's
  movement over them): a trade explained by one of these is not explained at its start; (d) "of none" is not "explained": it holds with the lean,
  the middle third, moved, no lean and tie together (N-03's cells with no lean hold 4 | 232 | 10 trades outside the middle by ticks). WHEN EACH IS
  KNOWN: N-03's cell at the start tick; ST-02's at the 200th tick; ST-03's just before the start; ST-01's cell ONLY AFTERWARDS as stored (the tape's
  speed word is placed among the whole trade day's trades); every lean, place and result only afterwards. Data: on the machine
  (`/home/user/out/cases/A/`), to be placed in the daily files. LEFT: the layers laid on the cases (the builder's Part B: stopped unfinished on his
  word of 2026-12-25, see N-18).
- H-16 A LEAN FOUND ON ONE TRADE DAY AND TRIED ON THE OTHERS, EACH BASE IN A FORM KNOWN AT THE TICK: WHAT THE HOLD PIECES GIVE A PLAN, ON LENGTH
  (2026-12-25, thirty-ninth session; builder 966's `tools/decider/research_cases.py --part plan`, Markets `ab80903`, local; read by reviewer 920, who
  counted all 168 lines of the small table again with its own script: none differs; PROVISIONAL AND GROSS; N-18's first table). The trades of a
  trade day that stand in a cell whose lean is the same on BOTH other trade days; cells of at least 15 trades on each of those two (the laid
  program's figure, a choice of ours); BY TICKS; with the lean | in the middle third | against it (taken of all trades of that direction), each trade
  day its own (2023-10-02; 2023-10-03; 2023-10-17). With no reading at all each third holds a third.
  N-03 (the line's side with the dipole's side at the start tick): ups 331 | 286 | 256 (873 of 888); 343 | 309 | 255 (907 of 946); 300 | 269 | 232
  (801 of 835); downs 196 | 188 | 152 (536 of 906); 335 | 304 | 277 (916 of 949); 217 | 178 | 140 (535 of 837).
  ST-01 WITH THE TAPE'S SPEED PLACED AMONG THE TRADE DAY'S TRADES SO FAR (known at the start tick): ups 374 | 247 | 151 (772 of 888); 375 | 288 | 177
  (840 of 946); 355 | 236 | 131 (722 of 835); downs 412 | 287 | 165 (864 of 906); 417 | 293 | 158 (868 of 949); 375 | 247 | 124 (746 of 837).
  BETWEEN THE TWO ENDS ABOUT SEVEN IN TEN GO WITH THE LEAN, on every trade day and both directions, with leans that do not use the trade day itself;
  counting the middle third, a little under half of the trades taken.
  ST-03 (the dipole's side just before the start): ups 334 | 290 | 248 (872 of 888); 353 | 309 | 263 (925 of 946); 307 | 274 | 241 (822 of 835);
  downs 323 | 300 | 269 (892 of 906); 344 | 313 | 276 (933 of 949); 323 | 275 | 223 (821 of 837).
  ST-02 AT THE 200TH TICK, right | wrong (no middle): the program's ended-or-still-open, ups 278 | 179; 282 | 214; 257 | 181; downs 279 | 210;
  240 | 166; 228 | 158. THE QUOTE'S NEXT CHANGE, ups 278 | 179; 303 | 193; 241 | 197; DOWNS 118 | 98; 195 | 187; 169 | 180 (about even, and below
  even on 2023-10-17).
  THE TAPE'S SPEED AS STORED IS KNOWN ONLY AFTERWARDS (placed among the whole trade day's trades): placed among the trades so far, the word changes
  for 240 of 888 | 262 of 946 | 183 of 835 ups and 241 of 906 | 274 of 949 | 179 of 837 downs; the as-stored figures put fewer trades against the
  lean in every line and ARE NOT QUOTED FOR A PLAN.
  SAID WITH IT (the reviewer's): (a) WHAT THIS CALLS IS HOLD, NOT START: every trade in it starts where the stored program started it, on the
  program's side; nothing here says when to start, which way, or when to get out; (b) a third is a place among the trade day's trades, not a number
  of ticks a plan can act on until it is turned into one from other trade days; (c) no line says what a trade gained: the quote's result over a
  whole trade is not stored (N-18's price table makes it); (d) hardly anything is skipped by most bases: this does not pick out a small group of
  good trades; (e) the lean is known IN TIME only for 2023-10-17 (for 2023-10-02 both leans come from later trade days, for 2023-10-03 one does):
  allowed in research; only the 2023-10-17 lines are what a plan could have done on the day; (f) ST-03's cell is said own or other against the
  trade's SIDE, so a plan can use it only from the start tick. By tape trades and by seconds, and every cell with no floor: the builder's report
  and `/home/user/out/cases/plan/` (on the machine; to be placed in the daily files).

- H-17 "THE TAPE'S SPEED" OF H-08, H-13, H-16 AND ST-01 IS THE SIZE TRADED IN THE LAST 20 SECONDS, NOT A NUMBER OF TRADES: A NAMED FAULT IN HOW THE
  PIECE WAS LABELLED, AND ITS FIGURE AS STORED IS NOT STRICTLY AT THE TICK (2026-12-25, fortieth session; found by reviewer 1002 and builder 993 while
  the starts of N-20 were counted; PROVISIONAL AND GROSS). (1) THE LABEL: the program names the piece "trades in the last 20 seconds at the start
  read" (`tools/decider/research_combine.py:66`), and its figure is the 20-second line's own bought plus sold at that read, which is SIZE (contracts),
  not a count of tape trades. Reviewer 1002, against the tape-trades file on every program start: the figure equals the size bought and sold in
  1,794 of 1,794 | 1,895 of 1,895 | 1,672 of 1,672, and equals the number of trades in only 115 | 106 | 84 (one start on 2023-10-17: figure 47,
  5 trades, size 47). NO FIGURE OF H-08, H-13, H-16 OR ST-01 CHANGES BY THIS and no trade moves between few, middle and many: what changes is what
  the piece is said to measure. Where those entries say "fast tape", "slow tape" or "the tape's speed", read: much or little SIZE traded in the last
  20 seconds. A count of trades in the same 20 seconds is another piece, not yet laid (entered under N-20 as a thing to count beside it). (2) AT THE
  TICK: the figure H-16 stored is the line's last read of the start tick's own NANOSECOND, so where more trades of that nanosecond stand at later
  places on the tape it holds them: builder 993 found 26 | 28 | 33 program starts with such trades; made strictly at the start tick (the read at or
  before the start's own place on the tape) the WORD few, middle or many differs on 11 | 11 | 9 of them (the builder's check and reviewer 1002's own
  count agree). Both are kept in the starts files of N-20, each labelled as what it is (the stored one: known at the end of the start tick's
  nanosecond; the strict one: known at the start tick); a decider is handed the strict one. H-16's own counts were made with the stored figure and
  are not made again for 11 | 11 | 9 words: N-20's point 5 counts ST-01's cells with both, side by side. The entries above stand as written, with
  this joined to them.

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

## 4b. THE STACKS (pieces laid together to explain more trades than any one does; each trade day its own)

What each stack is made of, what it reaches, and what it still leaves unexplained. A stack is entered here when it is laid; a piece added to it
later is written under it with the count it moved. The pieces stay entries of their own above.

- ST-01 (HOLD, at the start and while open) THE "7 OF 10" STACK (2026-11-30). Pieces: the 20-second line's side with the 60-second dipole's side
  (H-03), the tape's speed (H-08), length read in ticks and in seconds side by side (H-06), the line with the dipole while the trade is open (H-07).
  Reaches: from about even to about seven in ten either way, on the three trade days and both directions (H-08). Left: about three in ten; and most
  of its strength against the program's own ending is the program's own rule (M-04), so it is counted against the quote's next change too (X-04).
- ST-02 (HOLD, while open, at 200 ticks) THE BASE OF THREE AND THE SIX PIECES (2026-11-30). Pieces: the dipole's side, the bid's run direction,
  CX03; then three more found on one trade day. Reaches: the base 285 of 466, 288 of 502, 262 of 446 for the program (281, 306, 242 for the quote);
  six pieces 334 of 466 on the trade day they were found on and fewer on the others (H-10). Left: why the added pieces do not carry (K-03, N-06).
  CORRECTED 2026-12-25 (see H-10 CORRECTED): the counts are of the UPS; the quote's own counts are 284, 308, 248 (281, 306, 242 are another trade
  day's leans laid on the day); at 200 ticks CX03 is silent, so the base is the dipole's side with the bid's run direction.
- ST-03 (HOLD, from before the start) THE PRE-BIRTH BASE WITH A SECOND PIECE (2026-11-30). Pieces: the dipole's side at the tick before the start
  (S-08), then each of 891 second pieces. Reaches: 109 second pieces move the split the same way on all six pairs of trade days; by ticks explained
  309 | 309 | 349, unexplained 208 | 230 | 115 (H-11). Left: those unexplained, listed trade by trade (`research-prebirth-combine-unexplained.csv`).
  OPENED 2026-12-25 UNDER A NAMED FAULT IN HOW IT WAS COUNTED (found by builder 966, confirmed by reviewer 920 with its own count; the entry above
  stays as written): THE STORED UNEXPLAINED LIST (208 | 230 | 115 by ticks, 86 | 106 | 101 by tape trades, 417 | 409 | 353 by seconds) WAS MADE WITH
  ONLY EACH TRADE DAY'S FIRST TWENTY SECOND PIECES AND THE 32 BLOCK LAID ON THE OTHER TRADE DAYS (the program was changed to lay every reading in
  Markets `02a4f95`, 2026-12-01, after this was made; the stored output was not made again). WITH EVERY READING LAID (183 for each measure and
  direction): still unexplained by ticks 6 | 16 | 18 of 517 | 539 | 464 exceptions; by tape trades 4 | 16 | 12 of 538 | 559 | 466; by seconds
  385 | 407 | 317 of 463 | 434 | 375. Pieces leaning the same way on all six pairs, up / down: by ticks 44 / 41 (stored 14 / 17), by tape trades
  47 / 38 (25 / 15), by seconds 24 / 18 (21 / 17); none that qualified before is lost. THE GUARD (the readings slid against the results by a quarter,
  a half and three quarters of the trade day): by ticks 2 to 14 pieces qualify when slid, against 41 to 44, and 307 to 535 exceptions stay
  unexplained; by tape trades 4 to 10 pieces and 283 to 496: THE FALL IS NOT MOSTLY CHANCE. By seconds the slid counts lie close to the real ones
  on the first two trade days: little is shown there. BUT 6 | 16 | 18 IS NOT "EXPLAINED": an exception counts as moved when ANY ONE qualifying
  piece moves it, and with over 40 pieces almost every exception meets one; THE OTHER SIDE, which the program does not write: of the trades the
  base has RIGHT, at least one qualifying piece turns the wrong way 590 of 657 | 622 of 697 | 535 of 630 by ticks (with the stored pieces 277 |
  265 | 299), by tape trades 588 of 640 | 593 of 673 | 536 of 627. So it means "some piece leans the right way for it", not "the stack calls it".
  WHAT THE PIECES GIVE TOGETHER ON EACH TRADE, found on one trade day and tried on the others, IS NOT COUNTED YET (N-19). AMONG THE PIECES NOW
  QUALIFYING, which H-11's record said were absent: the 20-second exhaustion line's side and change at the tick before the start and at the hump
  the trade began in (ticks, ups), its change at the end of the trade before (ticks and tape trades); the bid's and the ask's run directions; the
  20-second flow; how the trade before ended and the gap since it. They speak to how LONG a trade lasts, not to when one starts. H-15's ST-03
  places and its ups-against-downs counts rest on the stored list and are read with this.
- ST-04 (HOLD with EXIT) A HOLD PIECE AND A CLOSE PIECE OF THE 32 TOGETHER (2026-11-30): CX11's hold with CL06's close goes with the longest third
  (3 | 12 | 59, 6 | 9 | 57, 7 | 13 | 73; H-12). Left: only this one pair of the 32 has been laid together.
- ST-05 (EXIT) THE LINE BACK AGAINST ONCE THE DIPOLE IS WITH THE TRADE (2026-11-30, 2026-12-01): two pieces read together tick by tick (X-04).
  Reaches: strong against the program's own ending, a modest lean against the quote's next change. Left: an exit piece that holds against the quote.
- ST-06 (START) THE STACKING OF THE MOVES FOR THE JOB START (2026-12-02; on his go; Markets `1a96302`; every step exit 0; a first read by the main
  session, `reasons-20261201/scratch-first-look/stacking_first_read.py` and `.out`). What was laid: on each of five bases at the tick before the
  first step (the larger size at the best quote; the 20-second line's side; the 60-second dipole's side; the hump under way and its side; the other
  quote running the same way), the moves the base gets wrong (its EXCEPTIONS, each on its own line), and on them EVERY other reading as a second
  piece (15,651 to 18,174 readings a trade day laid; 140 set aside, each by a rule that says why), each kind of move, direction and trade day its
  own, the six pairs of trade days, with three SLID results as the guard. WHAT IT SHOWS, SAID AS IT IS: FOR START THE READINGS AT THE TICK DO NOT
  YET EXPLAIN THE EXCEPTIONS. Exceptions | of them moved by NO reading: trade legs 17,322 | 8,592, 17,586 | 13,660, 18,726 | 3,523; runs of the
  best bid 17,840 | 15,596, 17,970 | 17,160, 21,924 | 20,210; runs of the best ask 18,803 | 15,951, 17,608 | 16,797, 20,660 | 18,893. So for the
  quote's runs about nine exceptions in ten are moved by nothing laid. AND THE GUARD: the second pieces that lean the same way on all six pairs
  of trade days number, with the real results against the three slid ones: trade legs 1,318 against 762, 949, 712; best bid 6,602 against 2,794,
  1,949, 1,431; best ask 2,423 against 2,662, 1,098, 1,227. For the best ask's runs the real results carry no more second pieces than a slid
  result does; for the best bid's and the trade legs there is an excess of about one and a half to four times. So most single second pieces for
  START are what chance gives, and the leads S-13 to S-17 are to be read against the slid counts one by one before any is leaned on (N-16). The
  largest family among the carrying second pieces is THE FULL BOOK BY LEVEL (537 of 762 distinct readings for the trade legs, 1,830 of 3,034 for
  the best bid), then the MBO messages of the stretch before and the outside columns. Data: on the machine, `/home/user/out/start/STACK` (3.8 GB).
- ST-06 MADE AGAIN FROM THE MENDED PROGRAM (2026-12-25, thirty-ninth session; Markets `d7fe0a7`: the key fields of the lines never laid as readings,
  the two hump sentences set aside, reviewer 920's points A to D; nine heavy steps and three merges, each alone, every one exit 0, 48 minutes of the
  machine's clock with the waits; the main session's read of the merge's own tables,
  `reasons-20261201/scratch-first-look/stacking_start_read_20261225.out`; PROVISIONAL AND GROSS). THE SAME PICTURE AS THE FIRST, a little thinner
  (14,732 to 17,081 readings a trade day laid, 136 set aside by rule, 23 key fields set aside): EXCEPTIONS | MOVED BY NO READING: trade legs
  17,322 | 8,592, 17,586 | 13,660, 18,726 | 3,523 (as before); runs of the best bid 17,840 | 15,632, 17,970 | 17,178, 21,924 | 20,266; runs of the
  best ask 18,803 | 15,973, 17,608 | 16,815, 20,660 | 18,965. THE GUARD: second pieces leaning the same way on all six pairs, real against the
  three slid: trade legs 1,203 against 715, 721, 558; best bid 6,426 against 2,577, 1,528, 1,025; best ask 2,166 against 2,230, 736, 885. SO FOR
  START IT STANDS AS WRITTEN: about nine exceptions in ten of the quote's runs are moved by nothing laid, and for the best ask's runs the real
  results carry no more second pieces than one slid result does. WHERE THE REAL COUNT STANDS WELL CLEAR OF ALL THREE SLID ONES, by base (the
  comparison: took a second step against over at its first step): RUNS OF THE BEST BID on the base THE LARGER SIZE AT THE BEST QUOTE 1,135
  against 271, 181, 65, and on the base THE BEST ASK'S RUN THE SAME WAY 3,886 against 1,190, 457, 181; TRADE LEGS on the base the best ask's run
  289 against 104, 84, 96, the larger size 49 against 10, 19, 22, the 20-second line's side 46 against 15, 20, 20. Where it does not: the best
  ask's runs on every base but the dipole's side (195 against 46, 41, 103); trade legs on the best bid's run (229 against 297, 175, 117); "took a
  third step against stopped at two" for the quote's runs. NOT YET READ: which readings those second pieces are, each START lead S-13 to S-17
  against its own slid counts (N-16), the third piece. Data: ON THE DAILY FILES (see the ledger for the branch tips) and on the machine,
  `/home/user/out/start/STACK` (2.3 GB). THE DIRECTION HALF (ST-07) IS NOT MADE AGAIN YET.
- ST-07 (DIRECTION) THE SAME STACKING FOR THE JOB DIRECTION: THE READINGS AT THE TICK DO SORT UP FROM DOWN, FAR BEYOND WHAT THE SLID RESULTS GIVE
  (2026-12-02, the same run and first read). Second pieces leaning the same way on all six pairs, real against the three slid: trade legs 3,331
  against 201, 1,752, 206; best bid 2,913 against 1,090, 517, 161; best ask 3,767 against 154, 308, 2,835. By base for the trade legs: on the
  larger size at the best quote 451 against 11, 13, 11; on the 20-second line's side 536 against 18, 32, 13; on the dipole's side 447 against 10,
  87, 69. Exceptions: 16,435 | 18,536 | 15,286 (trade legs), 28,542 | 31,422 | 31,981 (best bid), 29,779 | 32,265 | 29,729 (best ask); every one is
  moved by at least one reading, which with fifteen thousand readings laid says little by itself. SAID WITH IT: (1) ONE SLIDE IN EACH KIND IS HIGH
  (1,752; 1,090; 2,835), nearly all of it on the base "the other quote running the same way": the direction of one move goes with the direction
  of its neighbours along the tape, so that base and that slide are to be understood before the base is leaned on; (2) for the QUOTE'S RUNS part
  of the direction is by construction: a quote steps away when its own side has been eaten (S-13), so the book just before the step nearly gives
  the direction; the TRADE LEGS are where the direction reading is not built in. This is D-01 and S-13 widened: what stands in the book, the MBO
  messages and the lines at the tick says WHICH WAY far better than it says WHETHER A MOVE GOES ON. The stack is not yet joined into a rule:
  which second pieces are joined to which base is the next step (N-16).
- ST-07 CORRECTED, A NAMED FAULT IN HOW IT WAS COUNTED (2026-12-02, found by the main session the same day while it made ready the third piece;
  the entry above stays as it was written, and THIS is what stands). THE MOVE'S OWN DIRECTION WAS LAID AS A READING. Every book line and MBO line
  of the START run carries the move's key beside its figures (`move`, `move_direction`, `trade_side`), and the laying and the stacking laid those
  key fields as readings, one for every level of the book (`book | A | level 0 | move_direction` and about 1,090 like it). For the job DIRECTION
  that is the answer handed in as a reading. WHAT IT DID TO THE COUNTS of second pieces leaning the same way on all six pairs (real against the
  three slid): of the trade legs' 3,331, 2,182 were those key fields; of the best bid's 2,913, 1,811; of the best ask's 3,767, 1,837. WITHOUT
  THEM: trade legs 1,149 against 168, 1,724, 177; best bid 1,102 against 698, 487, 145; best ask 1,930 against 134, 263, 1,027. By base for the
  trade legs: on the larger size at the best quote 88 against 9, 13, 11 (not 451 against 11, 13, 11); on the 20-second line's side 174 against
  18, 27, 12; on the dipole's side 91 against 10, 87, 69. SO WHAT STANDS: the readings at the tick still sort up from down beyond what the slid
  results give, on the bases that are not "the other quote running the same way", by about four to ten times and not by thirty to forty; the
  high slide on that one base stands as written; the full book by level is NOT shown to be the largest family for DIRECTION (most of that
  family's count was the key fields). ST-06 (START) is nearly unchanged by it: without the key fields, trade legs 1,214 against 718, 723, 566;
  best bid 6,432 against 2,580, 1,529, 1,025; best ask 2,171 against 2,232, 738, 887. The laid tables (S-12) hold the same key-field readings;
  the leads S-13 to S-17 are not among them. ADDED THE SAME DAY (builder 916, on the real files): THREE MORE LAID READINGS ARE THE MOVE'S OWN
  DIRECTION BY ANOTHER NAME, one a kind: the direction of the trade leg under way at the tick (trade legs), the best bid's run direction (runs
  of the best bid), the best ask's run direction (runs of the best ask): every value of each holds moves of one direction only, on every trade
  day. They too were in the first DIRECTION count, so the counts "without them" above are still too high by whatever those three carried; the
  mended run says by how much. THE MEND: the key fields of the book and MBO lines are set aside by rule, the stacking is made
  again whole, and this entry is written again from the mended run (N-16). The reviewer's reads, the builder's own list of what is set aside
  and the main session's reading of that list all missed it: the list was searched for places and numbers, not for the move's own key.
- NOT YET STACKED, SAID SO: (1) the START and DIRECTION stacking is run at its second piece (ST-06, ST-07); THE THIRD PIECE IS NOT LAID: there are
  81,409 joint bases for the trade legs' START job alone (43,912 and 49,039 for the runs; 87,652, 67,010 and 75,441 for DIRECTION), every one
  listed with how it carries, and laying all of them is not possible as one run (about 10 seconds a base a trade day): which are laid is named (N-16). (2) DIRECTION has pieces that have not
  been laid together: the larger size at the best quote (D-01), the size at the best price at a trade's start (S-10, which reads the other way),
  the line's and the dipole's side at a first step (D-03, D-04), the other quote running the same way (S-06). (3) NO STACK YET RUNS ACROSS THE JOBS:
  one strategy from a trade's start to its end (START, then DIRECTION, then HOLD, then EXIT) is what the four jobs are for. See N-14.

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
- R-02 THE MAP OF A WHOLE TRADE DAY (2026-11-30; first read on 2023-10-02; THE WHOLE TABLE FOR ALL THREE TRADE DAYS IS TABLE D at the end of this file,
  copied from the daily files on 2026-12-01: the 32 fire 44,220 | 46,895 | 46,146 times, 8,605 | 8,081 | 9,424 of them with no historic trade open). On 2023-10-02 the 32 rules fire 44,220 times (CL03 8,651; CL06 8,650; CL14 5,646; CL09 4,118;
  CL15 4,085; every rule and every trade day: table D). 35,615 fire while a historic trade is open; only 27 of the 1,794 historic trades have no rule firing during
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

- M-07 WHAT THE STORED HUMPS, EVENTS AND MOVES ARE, PROVED ON THE FILES (2026-12-01, read by the main session for the reviewer's questions on the
  START programs). THE HUMPS (4,459 | 4,579 | 4,103) are stored in the order of their beginning and of their end; none begins before the one before
  it ends; the next begins exactly at the end of the one before 1,779 | 1,913 | 1,672 times and after a gap 2,679 | 2,665 | 2,430 times; a hump has
  the same side as the one before it 1,061 | 1,100 | 1,029 times; one a trade day is still open at its end; 2,133 | 2,163 | 1,911 began at a moment
  with no tick (trades leaving the span). NO HUMP RUNS THROUGH A ZERO OR AN EMPTY READ of the 20-second line: of the 63,967 | 71,077 | 54,738 reads
  strictly inside a hump none is empty, zero or on the other side (the line has 71,220 | 78,454 | 61,425 reads, 827 | 809 | 817 of them empty and
  1,865 | 1,862 | 1,624 zero, every one outside a hump). THE ROWS' EXCHANGE EVENT is a whole number that never falls along the tape and changes
  exactly after each row that ends an exchange event (2023-10-02: 820,670 rows, 609,671 events): equal numbers are the same exchange event. THE MOVES
  are stored in the order of their first steps. A CAUTION FOR ANY PROGRAM: a time column with one empty value read through pandas turns to rounded
  numbers and loses the nanoseconds; such columns are read as whole numbers. Data: `research-threads/research-humps-<day>.parquet`,
  `crypto-ng-tick/crypto-ng-tick-line-20s-<day>.parquet`, the rows, `research-threads/research-moves-<day>.parquet`.

- M-08 EVERY STORED HUMP IS EXACTLY ONE RUN OF ONE SIDE OF THE STORED 20-SECOND LINE, IN THE LINE'S OWN ORDER OF READS (2026-12-01, proved on the
  files by the main session, on Greg's word "If we need to put the hump info on the tape then do so"). The runs of one side in the line number
  4,459 | 4,579 | 4,103, the same as the stored humps, and for EVERY hump the beginning moment, the side, the end moment and the beginning's place on
  the tape are equal (4,459 of 4,459 | 4,579 of 4,579 | 4,103 of 4,103 on each of the four). So each hump's beginning and its end ARE a numbered read
  of the line, and the line's own order of reads says which came first where two things share a nanosecond: nothing has to be guessed. How often it
  matters: the line has 71,220 | 78,454 | 61,425 reads, 35,323 | 38,914 | 30,369 of them at a moment with no tick (old trades leaving the span);
  569 | 621 | 684 pairs of reads share one nanosecond; 88 | 108 | 111 humps begin and 58 | 82 | 87 end at a nanosecond another read shares. A read
  with no tick sits on the tape after the last read before it that has a place. Data: `crypto-ng-tick/crypto-ng-tick-line-20s-<day>.parquet`
  (its `read` number), `research-threads/research-humps-<day>.parquet`. To be written as a table of its own by the START run (each hump's beginning
  read, end read and place on the tape).

- M-09 "THE READ BEFORE A FIRST STEP" IS NOT ALWAYS "THE READ AT THE TICK BEFORE IT" (2026-12-01, measured by reviewer 912 on the stored line, the
  moves and the rows). The 20-second line is also read at moments with no tick, when old trades leave the span. For a stored move, the last read of
  the line before its first step has no place on the tape on 3,780 | 3,973 | 3,994 of the 33,131 | 36,454 | 34,337 moves, and on 765 | 952 | 756
  moves that read's moment is LATER than the tick before the first step (it falls between that tick and the first step). It is still before the
  first step, and its value is known as time passes with no new data; but it is not what stood at the tick. HELD FROM HERE: both are written and
  each is named for what it is: the line AT THE TICK BEFORE THE FIRST STEP (the last read no later than that tick: his rule that a span of time is
  read at each tick's own nanosecond; what a decider asked at that tick would see) and the line JUST BEFORE THE FIRST STEP (the last read before it),
  with the moves where the two differ marked. A CAUTION ON EARLIER ENTRIES: the pre-birth readings of 2026-11-30 (S-08, S-09, ST-03, H-11) were
  made with the same "last read before" and may be of the second kind on some trades; how many is not measured yet (N-15). Inside one nanosecond
  the stored line is in tape order: 486 | 555 | 592 nanoseconds hold several reads, in none do reads with a place fall out of tape order, and none
  mixes reads with a place and reads without.

## 8. WHAT IS NEXT (open questions, planned research, directions; each under the job it serves)

Under way or with his go:
- N-01 (START, DIRECTION) DONE FOR THE RUN AND THE LAYING (S-12); WHAT IS LEFT OF IT: the stacking (N-14, his go given), the same reading at the
  32,008 | 34,503 | 28,043 tape trades where no move starts (starts against non-starts), and the DIRECTION table read. As it was written, the whole START run, his go of 2026-12-01: at the tick before the first step of every stored move (33,131 | 36,454 |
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
- N-07 (START) THE 8,605 | 8,081 | 9,424 FIRES OF THE 32 RULES WITH NO HISTORIC TRADE OPEN (table D): a group of trades of their own to be looked for.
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
- N-14 (all four) THE STACKING THAT IS OWED: (a) the DIRECTION pieces laid together, on the quote's next change, each trade day its own; (b) every
  START piece the whole run finds laid on the others the same way; (c) ONE STACK ACROSS THE JOBS: for the same trade, what the START pieces said at
  the tick before, what the DIRECTION pieces said, the HOLD stack while it was open and the EXIT stack at its end, counted trade by trade, with the
  trades no stack explains listed; (d) each layer of the full book and the MBO messages laid on what the stacks leave unexplained (N-03, N-06).
- N-15 (START, HOLD) FOR THE HISTORIC TRADES OF THE STORED PROGRAM: on how many is the read taken as "the tick before the start" in the pre-birth
  work of 2026-11-30 a read made after that tick (M-09)? Counted per trade day; where it is, the entries S-08, S-09, H-11 and ST-03 are read again
  with both readings side by side (a named fault in how they were counted, written into those entries).
  ANSWERED IN PART (2026-12-25, reviewer 920, measured): for the 60-second dipole's base read of ST-03 the read falls later than the tick before the
  start on 101 | 99 | 105 trades, and at that tick the side reads otherwise on 5 | 12 | 12 of them (one of these is a still-unexplained case by
  ticks, on 2023-10-02). The counts of ST-03 stand; its cell is "just before the start (the last read before it)". The other pre-birth readings
  are not measured.
- N-16 (START, DIRECTION) AFTER THE STACKING: (0) FIRST: the key fields of the book and MBO lines set aside by rule, the stacking made again whole, ST-06 and ST-07 written again from it, and only then the third piece; (a) each lead S-13 to S-17 read from the stacking's tables against its three slid counts, and said
  as carrying beyond chance or not; (b) THE THIRD PIECE on joint bases NAMED (put to him: the main session's lean is the joint bases made of the
  five named bases with the full-book readings that carry under no slide, DIRECTION on the trade legs first, where the reading is not built in);
  (c) the high slide on "the other quote running the same way" understood (which share of the trade day it slides by, and what repeats at that
  distance); (d) whether an open story stands at all on a side, as a reading of its own (S-17 read it from a position column, now set aside);
  (e) starts against non-starts: the same readings at the 32,008 | 34,503 | 28,043 tape trades where no move starts.
- N-17 (all four; HIS WORD FOR THE NEXT SESSION, 2026-12-02: "So next session we need to dig into the 4 of 10 cases") THE TRADES THE STACKS DO NOT
  EXPLAIN, TRADE BY TRADE. The main session's reading of "the 4 of 10", his to correct: the stacks put about six in ten right at the base of
  three (ST-02) and about seven in ten at best (ST-01); the remaining three to four in ten are the cases. For each: its own line (the stored
  lists exist: `research-prebirth-combine-unexplained.csv` for ST-03, 208 | 230 | 115 by ticks; the exceptions of ST-01 and ST-02 in
  `afterwards/combine/` and `afterwards/exhaustion-hold/`; the stacking's still-unexplained moves once it is made again), everything that stood
  at its tick and what came after (research may know what came after), and the other pieces and layers laid on them to find what differs:
  the full book by level, the MBO messages, the tape's speed, the trade before, the kind of trade day. None is called random; what is still
  unexplained after that is listed and said.
  WHERE IT STANDS (2026-12-25): its first part is H-15 (the cases, one line a trade; H-10 corrected on the way). The layers laid on the cases are
  NOT made: set down on his word of the same day (N-18), to be taken up from the ledger.
- N-18 (all four; HIS WORD, 2026-12-25: "just focus on the trades that we can already predict and get a functioning trading plan going with the
  hundreds of trades that we are good with. That and finish any tickets to get the new agent plan finish so we can start trading ASAP") THE TRADING
  PLAN FIRST, ON THE TRADES THE FOUND PIECES ALREADY CALL; the trades they do not call are skipped, not researched first. UNDER WAY: the trades a
  plan could take, from stored files (each base in a form KNOWN AT THE TICK; a lean found on one trade day and tried on another, the six pairs; the
  trades of a trade day standing in a cell whose lean is the same on both other trade days; the quote's own result beside the program's). HIS TO
  SAY: what "predict" is counted on (the trade's length, as the stacks were found, or the quote's own result in price); whether the stored
  program's own starts are the plan's starts for now (nothing is found yet for the job START). SET DOWN FOR IT: N-16, N-17's second part, the
  stacking made again (ST-06, ST-07: the mend is in, Markets `37656c1` and its follow-up; the run is not made).
  HIS WORDS THE SAME DAY, WHICH STAND OVER THE LINES ABOVE WHERE THEY DIFFER: "We want to know when to start a trade. That's essential. I thought we
  had a 6 in 10 group that we know start, hold and exit times. And by predict I mean when to start it, how long to hold and when to exit"; "If we
  can't do all those things yet, what are we missing and what do we need to do to find it?" SAID TO HIM: no group is found yet for which start,
  hold and exit are all known; the "6 in 10" is H-10 / ST-02 (a HOLD reading at the 200th tick of a trade the stored program started). MISSING,
  each an open question of its job: START: a reading at or before a first step (S-05, ST-06); ALL FOUR: A RESULT IN PRICE (every hold count is of
  how long the program's trade ran; the quote's own result over a whole trade is not stored); ALL FOUR: one rule from start to exit known at the
  tick (N-14 c); and the path in the code (the registers of the found pieces are read by no running program: scout 991's report,
  `paper-trading-20261123/scout-20261124/SCOUT_RUN_991_THE_TRADING_PATH_AS_THE_CODE_HAS_IT_TODAY.md`). UNDER WAY: the START stacking made again
  from the mended commit (Markets `d7fe0a7`), the tables each START lead S-13 to S-17 is read against (N-16); THE RESULT IN PRICE OF EVERY START
  AT EVERY EXIT A PLAN COULD USE (builder 966: the 50th to 800th tick, the exit state of X-04, the end of the hold state; the bid's and the ask's
  change each its own, no fill assumed; the readings known at the start tick on the same line; the six pairs counted in price; slid results as
  the guard). FIRST COUNTS FOR THE PLAN, ON LENGTH ONLY (builder 966's plan tables; being read by the reviewer; not yet an entry): nearly every
  trade stands in a cell whose lean agrees on both other trade days, and the leans are modest.
  HIS WORD ON THE STARTS (2026-12-25): "Yes, use the exhaustion starts if the price table shows they carry": the stored program's own starts
  may be the plan's starts ON THAT CONDITION (Markets `CLAUDE.md`, the rule of 2026-11-23 amended); its own endings, its price and result figures
  and its fee marks stay observation only.
  AND (the same hour): "And we did new calcs that aren't based on crypto": the price table is made for EVERY KIND OF START, each its own: the
  stored program's exhaustion starts; every stored move of the natural gas calculations at its first step and at its second step (runs of the
  best bid, runs of the best ask, trade legs); the 32 rules' own openings; the beginning of each hump of the 20-second line begun on a trade.
  ANSWERED IN PART 2026-12-25 BY S-18: the stored program's exhaustion starts do not carry in the program's direction (the quote leans against
  them, and no more than after any trade hitting the same side); the starts where both quotes go with the trade on all three trade days are the
  second step of a trade leg and the rules CL04, CL07, CL14 and CL17 (CL14 and CL17 beyond every moved-along count). What is next: N-20.
- N-19 (HOLD; then all four) WHAT ST-03'S PIECES GIVE TOGETHER ON EACH TRADE (2026-12-25; reviewer 920's point): the qualifying second pieces read
  as ONE call a trade (a rule a decider can follow: any-one-piece is not one), found on one trade day and tried on the others, the trades the base
  had right that the pieces turn away counted beside the exceptions they move. After the price table (N-18).
- N-20 (START, then EXIT and HOLD on those starts) THE STARTS THAT CARRY IN PRICE, TAKEN FURTHER (2026-12-25; from S-18 and reviewer 992's open
  points): (a) the price tables made again FROM THE END OF THE START'S OWN EVENT, the two quotes read together beside each alone, the three
  move kinds each its own table, a guard that moves the starts along the tape, the humps left out given a line (builder; reviewer 992's five
  points for the program); (b) CL14 and CL17 (and CL04, CL07, the second step of a trade leg) AS STARTS: what each is at its tick (both fire on a
  trade at a quote that has recently stepped: one mechanism or two), how far the quote goes and for how long, each trade day its own, a lean
  found on one trade day tried on the others; (c) on those starts the HOLD pieces (H-16: the tape's speed so far) and the EXIT state (X-04)
  counted in price from the event's end; (d) the cells of N-03, ST-01 and ST-03 on any start, in price, from the event's end. HIS TO SAY FIRST:
  whether a steady lean AGAINST the program's starts counts as carrying.
  AMENDED BY HIS WORD OF 2026-12-25 (S-18's last lines): the question "HIS TO SAY FIRST" is answered (nothing is observation: every kind of
  start is tested in paper trades; none waits on a count), and (a), (b) and (c) are counted ONLY TO ENDS THE DATA GIVES (the exit state, the end
  of the hold state, the end of the hump, the end of the move, the program's own end), never to a fixed count of ticks; "how long" in (b) is read
  off those ends. ADDED: (e) every piece that reads at a fixed tick (ST-02 "at the 200th tick", the marks of H-10 and H-15) is listed and read
  again where the data says.
  (e) THE LIST IS MADE (2026-12-25, fortieth session; scout 999, locate only, nothing judged by it; word for word with every file and line:
  `paper-trading-20261123/scout-20261124/SCOUT_RUN_999_EVERY_PIECE_THAT_READS_AT_A_FIXED_TICK_LOCATED.md`; this file read whole, the two
  registers of pieces read whole, the 32 rule files each read whole, the rest of the decider folder by search). THE READING AGAIN IS STILL OPEN.
  A FIXED COUNT STANDS, AS A PLACE A READING IS TAKEN OR AN END A RESULT IS COUNTED TO, IN:
  - THE MARKS (the 50th, 100th, 200th, 400th and 800th tick after a start): entries S-18, H-07, H-08, H-10 and its correction, H-15, H-16, X-04
    (its counts against the program's ending "at 200 ticks"), ST-02 (read at the 200th tick; "a trade that had ended by the 200th tick has no
    place there"), N-18; in code `research_cases.py` (`MARK = 200`, the exits `mark_N`, `FROM_200`, `exit_state_from_50`), `research_combine.py`
    and `research_exhaustion_hold.py` (`MARKS`), and the record text of two entries of the pieces' register (piece 16 hold: "at 50 ticks", "50 and
    100 ticks"; piece 16 exit: "at 200 ticks", "at 400 ticks"; piece 17: "half the trades end by 211 to 231 ticks"). THE SAYING FUNCTIONS OF
    THOSE PIECES SET NO COUNT: they read the state of the two lines at the tick; only their record text carries the marks.
  - SPANS OF THE LAST N TICKS as a reading (S-16: the last 50 and 100 ticks; `research_layers.py` `TICK_SPANS`, the last 50 to 800 ticks).
  - "THE FIRST TEN READS" of the 20-second line after a start (piece 20, H-15 (c); `research_combine.py` `early_reads=10`, written there as his
    to change): a piece read AFTER the start over a fixed count of reads.
  - "WITHIN 10 SECONDS" (X-03: the first tick back within 10 seconds for 335 of 534 trades).
  - THE STORED PROGRAM'S 30-SECOND WAIT (H-02, piece 27): the program's own setting, which two of its three kinds of ending rest on.
  NO FIXED COUNT OF TICKS, TAPE TRADES OR SECONDS STANDS IN ANY OF THE 32 RULES' OWN WORDS (each file read whole): a rule starts and ends at a
  STEP OF THE DATA (a run's first or second step, its first step back, the end of a hump, the first breach of a quote). THREE CARRY A LIMIT ON
  STEPS OF THE QUOTE in a key: CL02 and CL11 `max_steps` 2, CL09 `max_steps` 1 (CL14's is the run's own count); these are steps the data makes,
  not ticks counted. The platform's give-back is a fraction of the best open result, not a count.
  NOT A FIXED TICK TIME, LISTED APART: the 20 seconds of the exhaustion line and the 60 seconds of the dipole line (the lines' own formulas);
  "the tick before the start" and "the read just before the first step" (a place by position, not by a number); the run clock of the platform
  (the exchange's halt). FOUND BESIDE IT, HIS TO SAY: CL16's specification text still carries two counts from the tastytrade sandbox's
  recordings (the sandbox's results were taken out everywhere else on his word of 2026-11-30; no rule text was touched then).
  WHAT IS READ AGAIN WHERE THE DATA SAYS, IN THIS ORDER OF THE WORK: ST-02 (the dipole's side and the best bid's run at a place the data gives,
  the ends of N-20 (a)), then H-10, H-15 and H-16 on that read; X-04's counts to the ends of N-20 (a) in place of "at 200 ticks"; piece 20 at a
  place the data gives in place of ten reads. Builder 993's tables (N-20 a to d) are the first of these.
  (f) THE TABLES OF (a) AND (b) ARE MADE, READ AND PLACED (2026-12-25T17:11:32Z, fortieth session; builder 993, `tools/decider/research_ends.py`, Markets `a46a1c1`;
  reviewer 1002 counted every cell again from the stored rows with its own script: 12,182,179 | 13,025,173 | 12,684,287 cells of the starts files,
  569,700 table cells and 1,709,100 how-long cells a trade day, NO CELL DIFFERS; every column description read to its last line, no label false).
  WHERE THE DATA IS: the daily files, `afterwards/ends-20261225/` on each of the three research trade days' branches (`starts/` one line a start of
  every kind for that trade day; `all-three-trade-days/tables/` the counts by end and how long, each trade day its own lines;
  `all-three-trade-days/guard/` the same with the starts moved along the tape; `e1-two-readings.csv`; its READ-FIRST says what to read before a
  figure is used). WHAT THE TABLES SHOW IS NOT ENTERED HERE YET: it is entered by the main session from the placed tables before it is used (the
  plan page of the next session is made from them). KEPT WITH IT: (1) the exit state E1 is counted from the end of the start's own event (as built);
  the reading from the start tick, with the starts whose exit tick falls before the event's end left out, is beside it in `e1-two-readings.csv`.
  (2) The columns that place a start of ANOTHER kind among the program's trades so far read stored program figures (H-17): the starts this can
  touch are 1 | 1 | 2 (reviewer 1002), labelled as known at the end of the start tick's nanosecond; whether they are made strict is not decided.
  (3) The flag that a hump had ended at its start tick gives the same answer read by place and by nanosecond on every line (718 | 739 | 633 yes).
  NOT MADE OR NOT PLACED: (c) the cells on every start in price and in how long (the program's point 5: code and checks committed, its full run
  NOT made, its time, memory and size unmeasured); what CL14 and CL17 are at their tick (made, not yet read by a reviewer, not placed: CL17's
  start rows are all trades at or through a best quote; CL14's on 2023-10-02 are all rows that are not trades, as builder 993 measured it; the two
  stand on the same tick 0 times on all three trade days). (d) and (e), the reading again where the data says, are still open.
  (g) WHAT THE PLACED TABLES SHOW (2026-12-25, forty-first session; read by the main session from the placed tables of (f), nothing made again;
  PROVISIONAL AND GROSS; each trade day its own, 2023-10-02; 2023-10-03; 2023-10-17; counts are with the trade / no change / against it, BOTH QUOTES
  TOGETHER unless said, from the end of the start's own event to the end named). HOW IT WAS READ: one line for each kind of start, direction, end and
  quote (1,728 lines; 576 with both quotes together), saying whether with outnumbers against on each trade day, the same with overlap taken out, and
  against how many of the guard's moved-along sets the real starts stand beyond (nine sets a trade day; ten for the program, with every other trade
  of the same side). "BEYOND A SET" is the main session's way of reading the guard, a choice of ours: the real with-to-against stands beyond the
  set's with-to-against in the lean's direction, compared by cross-multiplying the four counts (an order between two pairs of counts; no rate is
  written). The scripts and the whole digest: `paper-trading-20261123/main-20261225/n20_digest_1_load.py`, `n20_digest_2_lean_and_guard.py`,
  `n20_digest.csv` (COUNTED AGAIN BY REVIEWER 1007, 2026-12-25: all 34,560 cells of the digest, none differs; SIX SENTENCES BELOW ARE CORRECTED BY IT, in "(g) CORRECTED" after this part, and are read with it). EVERY END IS A STATE OR A STEP OF THE DATA KNOWN AT ITS OWN
  TICK (a hump's end between ticks at the next tick): the exit state and its beginning and the end of the hold state are states of the two lines;
  a move's stored end is the tick of its first step back (the stored `end_price` is the furthest price, `best_bid_at_end` the quote after the step
  back: read from the moves file's own rows), so a count to a move's end is a count to the quote AFTER the give-back.
  THE 576 LINES: with on all three trade days 215; against on all three 114; with and against equal on all three 99 (kinds with no such end, or a
  handful of starts); the lean differs between trade days 148. The same lean on all three AND with overlap taken out: 313; of those, beyond EVERY
  moved-along set on all three trade days: 132, of which 8 are a move kind's own end (with the trade by construction, the guard not like for like)
  and 124 are not.
  CL14 AND CL17 ARE WITH THE TRADE AT EVERY END, BOTH DIRECTIONS, ON ALL THREE TRADE DAYS, WITH OVERLAP TAKEN OUT, BEYOND ALL NINE MOVED-ALONG SETS
  (28 lines of the 124). CL14, up: the exit state 1,258/902/840; 1,301/846/691; 993/702/649; the end of the hold state 1,313/677/1,011;
  1,511/648/680; 960/437/947; the end of the hump 1,165/1,051/702; 1,246/994/530; 968/725/600; down: the exit state 1,323/746/576; 1,301/1,035/767;
  1,285/567/504; the end of the hold state 1,375/597/673; 1,397/735/971; 1,218/453/685; the end of the hump 1,225/851/502; 1,268/1,115/643;
  1,066/707/517. CL17, up: the exit state 247/167/175; 228/94/129; 406/223/248; the end of the hold state 240/112/238; 248/72/133; 408/108/361; the
  end of the hump 226/164/176; 207/116/107; 395/209/234; down: the exit state 440/219/185; 297/232/240; 490/175/201; the end of the hold state
  471/133/234; 347/133/288; 472/105/289; the end of the hump 412/220/183; 337/200/206; 400/160/248. WITH OVERLAP TAKEN OUT (a start not counted
  while the one before it is open to that end), the exit state: CL14 up 272/484/152; 280/421/137; 260/419/149; down 277/404/109; 283/550/153;
  252/310/113; CL17 up 107/118/79; 118/64/65; 168/157/100; down 155/144/69; 148/152/95; 176/121/66. EACH QUOTE ALONE the lean is the same but for
  two lines at the end of the hold state: CL14 up on the bid on 2023-10-17 (875/537/932) and CL17 up on the ask on 2023-10-02 and 2023-10-17
  (210/145/235; 343/181/353).
  HOW LONG, AND WHAT THE LENGTH SAYS (the how-long tables: thirds by place among that kind's starts of the trade day and direction, known only
  afterwards; a length is a result, never a rule). CL14 to the exit state, by seconds, up, 2023-10-02: the shortest third 0 to 16.8 s
  256/604/140; the middle 16.8 to 60.7 s 588/196/216; the longest 60.7 to 4,683 s 414/102/484; the other trade days and down alike (the middle
  third: 598/179/169; 425/148/209; down 573/144/166; 542/224/269; 570/94/122; the longest third: up 438/112/396; 387/70/324; down 478/95/308;
  514/134/386; 448/71/266). THE SHORTEST THIRD MOSTLY ENDS WITH NO CHANGE, THE MIDDLE THIRD HOLDS MOST OF THE LEAN, THE LONGEST THIRD IS NEAR EVEN
  FOR UPS AND STILL WITH FOR DOWNS. To the end of the hump the thirds end at about 7 s and 19 s (the longest runs to about 95 to 116 s); to the end of the hold state at about
  24 s and 60 to 72 s. CL17 reads the same way (to the exit state, the middle third, up 123/25/49; 96/22/33; 150/44/99; down 176/47/59;
  128/47/82; 210/25/55).
  THE OTHER KINDS WITH THE SAME LEAN ON ALL THREE TRADE DAYS, OVERLAP OUT, BEYOND EVERY MOVED-ALONG SET (the rest of the 124, by end). AT THE EXIT
  STATE OR ITS BEGINNING, with: CL07 up (271/117/131; 257/108/106; 261/116/132), CL09 up (986/299/808; 1,070/245/579; 1,234/350/967), the second
  step of a trade leg up at the exit state's beginning (526/170/375; 623/181/369; 629/153/397). AT THE END OF THE HOLD STATE: with, CL10 up
  (417/184/381; 521/256/354; 403/191/376); AGAINST, CL06 up (1,459/753/2,125; 1,756/965/1,889; 1,451/630/2,328) and CL15 up (722/252/1,012;
  898/340/1,020; 767/236/1,300). AT THE END OF THE HUMP, with: a hump begun on a trade, both directions (up 614/413/163; 615/444/141; 557/423/159;
  down 595/378/149; 573/462/166; 556/328/144), a hump begun with no trade down, the first step of a trade leg up, the second step of a trade leg
  up, of an ask run up and of a bid run down, CL02 up, CL03, CL04, CL05, CL07, CL09 both directions, CL08 both; AGAINST: the first step of a bid
  run up and of an ask run down, CL06 and CL15 both directions, CX06 down (a handful). AT A MOVE'S END (the quote after the give-back): with, CL01
  down, CL03, CL04, CL05, CL07, CL09, CL13 on the leg's end, CX13 up and CX14 down on the leg's end; against, CL06 on every move's end both
  directions, CL11 up and CL12 up on the leg's end, CL15, CL16 on a run's end. CL03 leans with on one quote's run and against on the other's
  (S-18 (f): the gap between bid and ask closing, not a direction); CL10 and CL11 have lines both ways on the runs' ends. Every line with its
  counts: the digest.
  THE STORED PROGRAM'S OWN STARTS: AGAINST the program's direction on all three trade days at the end of the hold state (up 275/142/469;
  343/215/386; 245/152/436; down 337/192/372; 303/195/449; 335/149/351), the end of the hump, each move's end and the program's own end (up
  159/138/589; 196/182/566; 184/122/527; down 181/160/563; 163/172/612; 184/141/510); at the exit state the lean differs between trade days (up
  289/219/377; 366/232/346; 291/199/343; down 353/207/344; 322/226/399; 382/162/291). Beyond all ten sets on all three trade days only at the ask
  run's end for downs; at the end of the hold state for ups 9, 10 and 10 of 10. As S-18 found from the fixed marks: the program's starts do not
  carry in the program's direction; they are valid pieces all the same and are tested in paper trades (his word of 2026-12-25).
  A HUMP BEGUN ON A TRADE is with the trade at every end but one line (down, the bid run's end on 2023-10-03) and stands beyond every set only at
  the hump's own end; at the exit state 613/212/364; 668/217/321; 603/196/345 (up) and 629/179/318; 635/224/342; 620/150/262 (down), beyond 8, 9
  and 9 of 9 and 7, 9 and 7 of 9.
  SAID WITH IT: (1) 576 lines were looked at to see these; a lean that holds on three trade days is still three trade days of one month.
  (2) NOTHING HERE GATES: every kind of start and every end is a valid piece offered to the deciders; the counts are each piece's record. (3) A
  lean found on two trade days is earlier in time only for 2023-10-17. (4) The size of a change is in the tables (one step, two to four, five and
  more) and is not read here. (5) What is known at the tick and what only afterwards: S-18 (h) holds; every count here is known only afterwards.
  (g) CORRECTED (2026-12-25, the same session; reviewer 1007's count of the digest from the placed tables with its own script: every count, triple
  and total of (g) is right; its report word for word: `paper-trading-20261123/reviews-20261124/REVIEW_RUN_1007_TICKET_48_N20_THE_READ_OF_POINTS_4_AND_5_BEFORE_POINT_5S_FULL_RUN.md`,
  hand-back 2). WHAT (g) SAYS WRONGLY OR TOO SHORTLY, each sentence left above as written:
  (1) "EACH QUOTE ALONE the lean is the same but for two lines": FOUR lines. The two more lean AGAINST on all three trade days on the one quote:
  CL14 up, the bid, at the ask run's end 208/2,208/585; 207/2,155/477; 165/1,666/513; CL14 down, the ask, at the bid run's end 33/2,073/539;
  49/2,428/626; 66/1,817/473: at those two ends the both-quotes lean comes only from the quote whose own run ended.
  (2) "99 equal (kinds with no such end, or a handful of starts)": 98 of the 99 are 14 kinds and directions with NO START AT ALL on any of the three
  trade days (CX01, CX03, CX05, CX07, CX10, CX11, CX13 down; CX02, CX04, CX06, CX08, CX09, CX12, CX14 up), seven ends each; the other is CX15
  down at the hump's end (0/1/0; 0/1/0; 0/0/0).
  (3) "a count to a move's end is a count to the quote AFTER the give-back": right for the two quote runs (the quote steps back on the end row in
  every one); WRONG FOR A TRADE LEG: a leg ends on a trade row and neither quote steps on that row in any of the 6,118 | 6,906 | 5,659 ended legs,
  so a count to the leg's end is to the quote BEFORE the ending trade's own effect.
  (4) "CL17 reads the same way": PARTLY. The middle third holds the largest lean on 5 of the 6 lines (on 2023-10-17 up the longest does: 169/20/103
  against the middle's 150/44/99); the shortest third ends with no change for less than half on 2023-10-03 up (62 of 150) and 2023-10-17 down (131
  of 288); the longest third is not near even on 2023-10-17 up and is near even on 2023-10-03 down (117/24/115). And "near even" for CL14's longest
  third, up, covers 414/102/484, 438/112/396 and 387/70/324: the first leans against, the other two with.
  (5) "CL10 and CL11 have lines both ways on the runs' ends": NO. CL10 on the runs' ends is only AGAINST (down at the bid run's, up at the ask
  run's); its line with is down on the leg's end. CL11 on the runs' ends is only WITH (up at the bid run's, down at the ask run's); its line against
  is up on the leg's end.
  (6) "The rest of the 124, by end" LEFT LINES OUT. Also among the 124: at the exit state, against: CX06 down (a handful); at the leg's end, with:
  CL08 up, CL10 down, the ask run's second step up, the bid run's second step down; against: the bid run's first step up, the ask run's first step
  down; at the bid run's end, with: CL11 up, CL13 up, the ask run's first step up; against: CL12 down, CL10 down; at the ask run's end, with: CL02
  up, CL11 down, CL13 down, the bid run's first step down; against: CL10 up. CL07 up and CL09 up stand at both the exit state and its beginning
  (CL09's quoted counts are the exit state's). Every line: `afterwards/ends-20261225/all-three-trade-days/digest/` of the daily files.
  "BEYOND A SET" IS READ WITH THESE (the reviewer's): the nine sets of a trade day are three places along the tape for three ways of choosing
  ticks, not nine separate tests; any margin counts, the no-change starts are left out; it is made on all starts: with overlap out on both sides
  119 of the 124 still stand beyond every set (not: CL09 up and the leg's second step up at the exit state's beginning; CL02 up and the leg's first
  step up at the hump's end; the ask run's first step up at the bid run's end). IT IS NOT LIKE FOR LIKE AT MORE ENDS THAN THE 8 SET APART: a hump
  begun on a trade at the hump's end (the hump under way is with the trade for every real start, either way for a moved tick; 2 of the 124), CL14
  at the end of the run it stands against (up at the ask run's end, down at the bid run's end; 2 of the 28 and of the 124), and every kind's
  move-end and hump-end lines depend on which way the move or hump under way runs. THE STATE ENDS DO NOT HAVE THIS: of the 28 lines of CL14 and
  CL17, the 12 at the exit state, its beginning and the end of the hold state are the cleaner evidence, and all 12 stay beyond all nine sets with
  overlap out.
  (h) POINTS 4 AND 5 ARE MADE, COUNTED AGAIN AND PLACED (2026-12-25T18:04:29Z, forty-first session; Markets `a46a1c1`; PROVISIONAL AND GROSS).
  WHERE THE DATA IS: the daily files, `afterwards/ends-20261225/at-tick/` (this trade day's starts), `all-three-trade-days/at-tick/`,
  `all-three-trade-days/cells/` and `READ-FIRST-ADDED-20261225-points-4-and-5.txt` on each of the three research trade days' branches (tips
  `b89cd4ca`, `e59e2d80`, `45915816`). Point 4 was made and counted by reviewer 1007 (2,034,610 cells, none differs); point 5's full run was made
  ONCE by the main session after the reviewer's read of the code (380 seconds, peak 1,796 MB, 142 files) and every cell counted again by the
  reviewer: 196,759,260 cells, NONE DIFFERS.
  WHAT CL14 AND CL17 ARE AT THEIR TICK (answers (b); the words of (b) above, "both fire on a trade at a quote that has recently stepped", are not so
  for CL14's start row). CL14 IS A START AGAINST A QUOTE RUN'S LATEST STEP AND WITH THE SIDE OF THE TRADE THAT HAS JUST PRINTED AT IT, TAKEN AT THE
  LAST ROW OF THAT EXCHANGE EVENT: for an up start the ask's last step was down in 3,001 of 3,001 | 2,839 of 2,839 | 2,344 of 2,344, for a down
  start the bid's last step was up in all 2,645 | 3,103 | 2,356; all 5,646 | 5,942 | 4,700 start rows are the event's last row and none is a trade
  (the event holds the trade); the other quote's last step is also against the trade in most (ups 2,766 | 2,587 | 2,069); the larger size at the
  best quote is on the trade's side for 2,506 | 2,394 | 1,831 ups and 2,190 | 2,579 | 1,909 downs. CL17 IS A START WITH THE SIDE OF THE QUOTE AN
  UNSIDED PRINT HIT, taken at the print itself (all 1,434 | 1,222 | 1,743 start rows are trades with no side; at the ask 590 | 454 | 877, at the
  bid 844 | 768 | 866; one start on 2023-10-03 stands in a crossed book), MOST OFTEN A QUOTE THAT HAD LAST STEPPED AGAINST THAT SIDE (ups, against
  / with: 428 / 161; 294 / 159; 599 / 278; downs 568 / 276; 546 / 222; 617 / 249). The two never stand on the same tick and share an exchange event
  once. What they share: both take the side of a print at a quote that mostly last stepped the other way; whether that is one mechanism or two is
  not shown by these files. CL14 stands on CL04's own tick 593 | 588 | 467 times and on CL07's 118 | 115 | 93 times, and in the same exchange
  event as a program start 882 | 922 | 735 times; CL17 stands on a leg's first step 340 | 254 | 355 times and on its second 106 | 83 | 126 times.
  BESIDE IT: the rules that go WITH a move's steps lean against the trade in (g) (CL06: both quotes stepped the same way; CL15: the return after
  one step back), the ones that take a print's side at a quote that stepped the other way lean with it.
  THE CELLS ON EVERY KIND OF START (answers (c) and (d); bases: every start; N-03's cell; ST-01's cell with the size traded placed among the
  program's starts so far by their stored figures, and among the kind's own starts so far, and for the program's file made strictly at the tick;
  ST-03's cell; the larger size at the best quote at the start tick and at the origin; a cell's lean found on one trade day and tried on another,
  all six pairs; and what the cells leaning the same way on BOTH other trade days would take, with a floor of 15 starts a cell on each, a choice of
  ours). READ SO FAR BY THE MAIN SESSION, CL14, CL17 and the program, both quotes, the real starts (with | no change | against of the starts
  taken; each trade day its own):
  TO THE EXIT STATE AND TO THE HUMP'S END THE CELLS DO NOT PICK OUT A BETTER GROUP OF CL14'S OR CL17'S STARTS: no cell with a lean on both other
  trade days leans against (but for 22 to 44 of CL17's ups on 2023-10-17), and the starts taken go as the whole does: CL14 up to the exit state by
  N-03's cells 1,222|868|825 (85 skipped); 1,272|831|684 (51); 975|675|640 (54), against every start 1,258/902/840; 1,301/846/691; 993/702/649.
  TO THE END OF THE HOLD STATE THE DIPOLE'S SIDE JUST BEFORE THE START (ST-03) SPLITS THE UPS: dipole on the OTHER side, CL14 up 733/432/415;
  841/401/302; 526/264/292 and CL17 up 146/71/87; 138/44/60; 201/58/94 (with on all three); dipole on the trade's OWN side, CL14 up 567/232/578;
  643/237/364; 422/167/637 and CL17 up 88/38/143; 106/25/68; 191/46/257 (against on two of the three). For the downs both cells lean with (CL14
  other 720/388/287; 709/472/354; 778/322/321, own 630/197/374; 660/249/605; 421/126/355). N-03's cell "own & own" reads alike (CL14 up
  413/134/439; 462/167/288; 290/105/479). This is the HOLD finding of H-16 seen in price on other starts: the dipole against the trade before
  the start goes with a longer hold that ends with the trade.
  THE PROGRAM'S OWN STARTS: the cells with a lean on both other trade days lean mostly AGAINST the program's direction; taken whole to the end of
  the hold state, against the program | no change | with it: ups 469|142|275; 386|215|343; 436|152|245; downs 372|192|337; 449|195|303;
  351|149|335.
  NOT READ YET: the other 38 kinds' cells, the lengths (ticks, tape trades, seconds), each quote alone, the guard's sets of the cells. KEPT WITH
  IT (the reviewer's fifteen wording points for a builder; none is a wrong figure): the READ-FIRST placed with the files says them.
- N-13 STILL HIS: the skip criteria and the loop's measure, after the research; how the decider picks; when the test on 2023-10-18 is made; whether
  more trade days are brought in; the many-columns runs wait for the end of the research.

- PT-01 (ALL FOUR JOBS; PAPER) THE SHORT RUN OF THE FIRST PAPER TEST, MADE ONCE ON HIS GO (2026-12-26, forty-first session; his words of
  2026-12-25: "You have my go for paper test"; "And we test every possibility. Nothing is observed. We will have to test the exits after we
  do the starts"). PROVISIONAL AND GROSS; one half hour of one trade day; nothing here is a finding about a rule yet, it is the first paper
  record and it is kept so the next runs are laid beside it. WHAT WAS RUN: `tools.decider.paper_from_rows` from the stored rows over 18:30 to
  19:00 Eastern of trade day 2023-10-02 (2,271 rows), every rule's starts sending an order, the program `decider_take_where_readable` (it skips
  nothing it can read), THE EXIT STATE ALONE (X-04) CLOSING AN ORDER'S TRADE, every other exit journaled at every tick of every open trade,
  every kind of start laid beside every exit. Markets `d2d5c6a`, the platform `7cf28a1`; the claims of the 82 entries and of the program
  registered before it (markets-data `fb984a89`). WHERE IT IS: markets-data `paper-trading/13dd4a06e157480988cb1aa6a07a76b2/` (the journal and
  the hold calls in parts, `FILES.json` their sha256; `program-header.json` the run's own counts); the two tables made from it by the main
  session: `readings-s41/order-trades-each-its-own.csv` (each order's trade its own) and
  `readings-s41/laid-counts-by-start-kind-direction-and-exit.csv` (the laid lines counted by kind of start, direction and exit; the bid's
  change and the ask's each its own).
  (a) THE MECHANICS HELD: the count said before the run was 217 starts and 868 trades (the platform lays three managers' trades beside every
  start); the run asked 217 questions, answered take 217 times, kept 868 opening records; the row-for-row comparison of the packets differs
  nowhere; 34 minutes, 3,361 MB.
  (b) THE ORDERS: 868 opening orders, 845 filled, 23 cancelled unfilled (CL09 13, CL02 4, CL03 3, CL06 2, CX01 1). Of the 845 trades THE
  EXIT STATE CLOSED 496; 349 were still open at the half hour's end and were closed by the platform at the end of its input.
  (c) THE EXIT STATE ALONE IS NOT A WAY OUT OF A TRADE THE DIPOLE NEVER COMES WITH (EXIT; joined to X-04): EVERY SELL of the half hour was
  closed by the exit state (none open at its end); OF THE BUYS the exit state closed 32 of the rules' own and LEFT 82 OPEN TO THE END (the
  managers' buys: 102 closed, 267 left open), and a buy left open stood as far as 9 price steps against at the end (a manager's as far as
  29). The exit state says close only once the dipole is with the trade and the line is back against it: where the dipole never comes with
  the trade it never speaks. This is one half hour; it is what the EXITS runs (each exit piece in turn the one that closes) are for.
  (d) AN ORDER'S RESULT BETWEEN ITS TWO FILLS CARRIES THE PAPER VENUE'S OWN FILL: 1,664 of the 1,690 fills took the far quote (an opening
  buy at the ask, its close at the bid), and the spread at the fills was 1 to 7 price steps (2 steps most often, 4 next). So between its two
  fills nearly every order's trade ends against: the rules' own trades the exit state closed: buys 32, all against; sells 80: 6 with, 9 no
  change, 65 against. THAT IS THE VENUE'S FILL, NOT A GROSS COUNT AT THE QUOTE, and by the standing rule no fill enters a research figure:
  the gross lines of this run are the LAID lines (the bid's change and the ask's, each its own, from the origin to the exit). WHICH OF THE
  TWO A PAPER RESULT IS READ BY IS HIS TO SAY (put to him 2026-12-26).
  (e) THE LAID LINES: 524 starts laid, 22,532 result lines (3,129 closed, 2,041 open at the half hour's end, the rest no reading with its
  reason on the line). Counted by kind of start, direction and exit in the table; no kind leans one way at every exit in one half hour, and
  the counts are small (the largest kind, the first step of a run of the ask, 96 starts). Not ranked, not summed across kinds.
  (f) NOT IN THIS RUN: THE STORED PROGRAM'S OWN STARTS AND THEIR OTHER SIDE WERE NOT LAID (the run's header still says the known-at table
  keeps the program's trades out; the table was changed on his word, the laying of those starts was not yet built to follow it): a
  builder's, before the next run. Four journal rows say "not scored: the feed lacks t.exhaustion" (the first start, CX01, and its three
  managers): to be read. TO BE READ FROM THE KEPT JOURNAL, NOT RUN AGAIN: every other exit at every tick of every open trade (which exit
  would have closed each trade, and where), which is the first reading for THE EXITS.

- BS-01 (START, DIRECTION, EXIT; THE BIGGER SWINGS) PRICE'S OWN SWINGS, WITH NO FIXED SIZE, EACH ITS OWN LINE (2026-12-26, forty-second session; the plan
  `GAMEPLAN_THE_BIGGER_SWINGS_20261226.md` steps 1 and 1b; his words: "buy it at the bottom of a valley and then ride it to the top of the peak and then sell
  before it flips"; "And yes we want the bigger swings"). PROVISIONAL AND GROSS; a list, not yet a finding about a line or a rule. WHAT IT IS: for every low of
  the TRADE PRINTS of a trade day, how far price rose before it traded below that low, and how long that took (seconds, tape trades, ticks); the same for every
  high, turned over; no least size, no least time; a swing not traded back through by the last print is kept and marked. Markets `root/price_swings.py` (`72d77a0`),
  its check 11 passed on each trade day's real tape; read by reviewer 1035 (the list is what step 1 says; its own recount and 340 spot figures agree).
  THREE THINGS THAT GO WITH EVERY COUNT MADE ON IT: (a) A LINE IS NOT A TURN: a low price came back to without breaking it has a line each time (`touch` 1, 2, ...);
  a count of turns takes touch 1. (b) EVERY TURN HAS TWO SIDES, both carried: how far price CAME into the low and how far it WENT from it; a low price fell one step
  into is a pause inside a move however far price went on. The first-look pictures were laid by the SMALLER of the two (the main session's choice, put to him; in
  counts both figures are carried, neither folded into the other). (c) NO LINE EXISTS AT ITS LOW'S OWN TICK: that a price was a low is known only at the print that
  leaves it (`left_received_ns`); the whole list is known only afterwards and is never handed to a decider.
  THE COUNTS OF THE LIST (lines | first touches | first touches whose two sides are both more than one step), up then down: 
  2023-10-02 (38,127 prints): 3,059 | 1,161 | 337; 3,060 | 1,165 | 342. 2023-10-03 (41,410 prints): 3,454 | 1,215 | 294; 3,453 | 1,193 | 317. 2023-10-17 (33,703 prints): 2,830 | 1,210 | 394; 2,830 | 1,250 | 397.
  HIS LOOK: 36 pictures a trade day (up and down; the farthest turns, the middle of the farthest third, the middle of the list), each with the trade prints and
  the best bid and ask above and the stored 20-second and 60-second lines below, three frames (the whole swing, the turn it began at, the turn it ended at). His
  words: "The pictures look good to me"; "For my eyes it's easiest for me to look at the top row and see that you have the right idea"; "Don't drop any other
  info from other graphs because of those". WHERE: `afterwards/price-swings/` of each research trade day's daily files (`root-rows-20231002` `dcd68ae`,
  `root-rows-20231003` `dee7959`, `root-rows-20231017` `5431690`): the list, the receipt (every column, what it holds, when it is known), the pictures.

- BS-02 [CORRECTED BY BS-02b BELOW (2026-12-26): its tables took the last trade of a nanosecond where several share one, and four of its sentences said more than
  their figures (reviewer run 1037, points 3a, 1a, 7a to 7d). It stays as it was written; its figures are not drawn from.]
  (START, DIRECTION, EXIT; THE BIGGER SWINGS) STEP 2: AT THE BIGGER TURNS THE TWO LINES DO NOT TURN BEFORE THE PRICE; THEY COME OVER AFTER IT, SOON, WITH
  LITTLE OF THE SWING GONE; AND A LINE COMING OVER IS, FAR MORE OFTEN THAN NOT, NOT A TURN (2026-12-26, forty-second session; his word: "Go ahead with step 2").
  PROVISIONAL AND GROSS; three research trade days, each its own; price is the trade prints; NOT YET READ BY A REVIEWER (Markets `root/swing_turns.py`, `3c66bb6`;
  its check 9 passed on each trade day's real tape: both tables counted again read by read and print by print, the 20-second humps equal to the stored humps table
  line for line, shown red once). It answers the plan's step 2 and stands beside D-05, D-06, S-05 (which it agrees with, now on every turn and by size) and H-03
  (the lines against a trade at its start go with the longer trades: here, at the turns that went furthest the lines are against the new swing at its first print).
  THE LINES are the stored 20-second line (exhaustion) and 60-second line (dipole); a line is WITH an up swing above zero, with a down swing below.
  (1) THE TURNS, first touches only. For each trade day, direction and line, by the smaller of the turn's two sides in price steps (the rows are joined here for
  reading; the receipt on the daily files holds every size its own row): turns | the line came over to the swing's side BEFORE OR AT the turn's first print |
  AFTER it and by the furthest print | after the furthest print | only after the break || at the turn's first print the line stood WITH | AGAINST | NEITHER:
  2023-10-02 up, 20-second line. 1: 824 | 494 | 162 | 66 | 102 || 494 | 306 | 24. 2 to 4: 262 | 91 | 119 | 28 | 24 || 91 | 161 | 10. 5 to 9: 52 | 9 | 37 | 3 | 3 || 9 | 43 | 0. 10 to 19: 16 | 3 | 13 | 0 | 0 || 3 | 13 | 0. 20 or more: 7 | 2 | 4 | 1 | 0 || 2 | 5 | 0.
  2023-10-02 up, 60-second line. 1: 824 | 482 | 130 | 69 | 143 || 482 | 328 | 14. 2 to 4: 262 | 114 | 85 | 23 | 40 || 114 | 140 | 8. 5 to 9: 52 | 8 | 34 | 4 | 6 || 8 | 43 | 1. 10 to 19: 16 | 3 | 13 | 0 | 0 || 3 | 13 | 0. 20 or more: 7 | 2 | 4 | 1 | 0 || 2 | 5 | 0.
  2023-10-02 down, 20-second line. 1: 823 | 500 | 157 | 51 | 114 (never: 1) || 500 | 299 | 24. 2 to 4: 278 | 107 | 130 | 23 | 18 || 107 | 160 | 11. 5 to 9: 45 | 11 | 32 | 2 | 0 || 11 | 32 | 2. 10 to 19: 14 | 3 | 11 | 0 | 0 || 3 | 10 | 1. 20 or more: 5 | 0 | 5 | 0 | 0 || 0 | 3 | 2.
  2023-10-02 down, 60-second line. 1: 823 | 479 | 136 | 60 | 148 || 479 | 328 | 16. 2 to 4: 278 | 126 | 97 | 27 | 28 || 126 | 148 | 4. 5 to 9: 45 | 16 | 27 | 2 | 0 || 16 | 27 | 2. 10 to 19: 14 | 3 | 11 | 0 | 0 || 3 | 11 | 0. 20 or more: 5 | 0 | 5 | 0 | 0 || 0 | 3 | 2.
  2023-10-03 up, 20-second line. 1: 921 | 555 | 197 | 65 | 104 || 555 | 341 | 25. 2 to 4: 246 | 102 | 104 | 28 | 12 || 102 | 135 | 9. 5 to 9: 31 | 1 | 30 | 0 | 0 || 1 | 29 | 1. 10 to 19: 10 | 0 | 10 | 0 | 0 || 0 | 10 | 0. 20 or more: 7 | 0 | 7 | 0 | 0 || 0 | 7 | 0.
  2023-10-03 up, 60-second line. 1: 921 | 524 | 160 | 78 | 159 || 524 | 373 | 24. 2 to 4: 246 | 115 | 70 | 24 | 37 || 115 | 123 | 8. 5 to 9: 31 | 5 | 25 | 1 | 0 || 5 | 26 | 0. 10 to 19: 10 | 0 | 10 | 0 | 0 || 0 | 10 | 0. 20 or more: 7 | 0 | 7 | 0 | 0 || 0 | 6 | 1.
  2023-10-03 down, 20-second line. 1: 876 | 486 | 190 | 76 | 124 || 486 | 361 | 29. 2 to 4: 259 | 102 | 102 | 30 | 24 (never: 1) || 102 | 147 | 10. 5 to 9: 40 | 5 | 32 | 3 | 0 || 5 | 34 | 1. 10 to 19: 10 | 1 | 9 | 0 | 0 || 1 | 9 | 0. 20 or more: 8 | 2 | 6 | 0 | 0 || 2 | 6 | 0.
  2023-10-03 down, 60-second line. 1: 876 | 504 | 126 | 75 | 171 || 504 | 350 | 22. 2 to 4: 259 | 125 | 62 | 33 | 39 || 125 | 126 | 8. 5 to 9: 40 | 12 | 21 | 4 | 3 || 12 | 28 | 0. 10 to 19: 10 | 0 | 10 | 0 | 0 || 0 | 9 | 1. 20 or more: 8 | 2 | 6 | 0 | 0 || 2 | 6 | 0.
  2023-10-17 up, 20-second line. 1: 816 | 535 | 129 | 55 | 97 || 535 | 255 | 26. 2 to 4: 321 | 140 | 136 | 25 | 20 || 140 | 170 | 11. 5 to 9: 55 | 9 | 46 | 0 | 0 || 9 | 45 | 1. 10 to 19: 12 | 1 | 11 | 0 | 0 || 1 | 11 | 0. 20 or more: 6 | 0 | 6 | 0 | 0 || 0 | 6 | 0.
  2023-10-17 up, 60-second line. 1: 816 | 549 | 112 | 41 | 114 || 549 | 254 | 13. 2 to 4: 321 | 166 | 91 | 27 | 37 || 166 | 150 | 5. 5 to 9: 55 | 18 | 34 | 1 | 2 || 18 | 36 | 1. 10 to 19: 12 | 2 | 10 | 0 | 0 || 2 | 9 | 1. 20 or more: 6 | 0 | 6 | 0 | 0 || 0 | 6 | 0.
  2023-10-17 down, 20-second line. 1: 853 | 440 | 173 | 95 | 145 || 440 | 386 | 27. 2 to 4: 327 | 108 | 157 | 30 | 32 || 108 | 207 | 12. 5 to 9: 53 | 4 | 44 | 4 | 1 || 4 | 49 | 0. 10 to 19: 12 | 2 | 10 | 0 | 0 || 2 | 9 | 1. 20 or more: 5 | 0 | 5 | 0 | 0 || 0 | 5 | 0.
  2023-10-17 down, 60-second line. 1: 853 | 412 | 154 | 78 | 209 || 412 | 424 | 17. 2 to 4: 327 | 127 | 111 | 28 | 61 || 127 | 193 | 7. 5 to 9: 53 | 5 | 38 | 4 | 6 || 5 | 48 | 0. 10 to 19: 12 | 0 | 12 | 0 | 0 || 0 | 12 | 0. 20 or more: 5 | 0 | 5 | 0 | 0 || 0 | 5 | 0.
  WHAT THAT SAYS, the same way on all three trade days and both directions: AT A ONE-STEP TURN the line was already on the new side more often than not (a pause
  inside a move: the line never left). AT THE TURNS OF 5 STEPS OR MORE it was AGAINST the new swing at the turn's first print in most, and came over AFTER the
  turn, during the swing; hardly ever only after the swing was over. So no look-ahead of the price's turn by either line is seen at the bigger turns.
  (2) HOW SOON AND HOW MUCH WAS GONE, at the turns whose smaller side is 10 steps or more, where the line came over after the turn and by the furthest print
  (turns of that size | of them so | seconds from the turn's first print: least, middle, most | how many at the line's own span (the last trade of the old side
  leaving its 20 or 60 seconds) | price steps gone when it came over: least to most, the middle | steps of the swing still left then: least, middle):
  2023-10-02. up, 20-second: 23 | 17 | 0.1, 18.7, 31.0 | 2 | 0 to 10, 2 | 5, 17. up, 60-second: 23 | 17 | 0.0, 22.5, 71.0 | 1 | 0 to 12, 2 | 3, 13. down, 20-second: 19 | 16 | 0.0, 17.0, 35.6 | 3 | 0 to 25, 2.5 | 7, 26. down, 60-second: 19 | 16 | 0.1, 47.8, 111.6 | 3 | 0 to 25, 3 | 7, 25.
  2023-10-03. up, 20-second: 17 | 17 | 0.0, 20.0, 56.8 | 10 | 1 to 6, 3 | 6, 36. up, 60-second: 17 | 17 | 0.0, 43.0, 195.6 | 4 | 1 to 9, 3 | 1, 34. down, 20-second: 18 | 15 | 0.3, 20.0, 27.8 | 9 | 0 to 6, 2 | 9, 16. down, 60-second: 18 | 16 | 3.3, 59.8, 132.7 | 6 | 0 to 9, 2.5 | 4, 14.
  2023-10-17. up, 20-second: 18 | 17 | 0.0, 18.8, 39.4 | 4 | 1 to 7, 2 | 8, 38. up, 60-second: 18 | 16 | 0.3, 36.9, 78.6 | 3 | 1 to 9, 4.5 | 2, 36.5. down, 20-second: 17 | 15 | 0.0, 14.7, 66.9 | 5 | 0 to 3, 1 | 9, 23. down, 60-second: 17 | 17 | 4.4, 40.5, 109.5 | 3 | 0 to 11, 2 | 6, 16.
  A middle value is given here only to say where the lines of the table lie; every turn has its own line in the placed table. THE 20-SECOND LINE came over a
  middle 15 to 20 seconds after the turn's first print with 1 to 5 steps gone in nearly every case; THE 60-SECOND LINE later (a middle 23 to 60 seconds) with a
  little more gone. Many stand at exactly the line's span: the line comes over when the last trade of the old side leaves its 20 (60) seconds, which is the
  formula at work, not a reading of the turn. (His answer of 2026-12-26 stands beside this: "It's totally fine to get in a little after.")
  (3) THE FADE INTO THE TURN (swing 896 of 2023-10-02, read with him: the 60-second line was past its most one-sided before the peak). At the turns of 10 steps
  or more where the line stood against the new swing: its most one-sided value was AT the turn's own first print | earlier:
  2023-10-02. up, 20-second: 6 | 12. up, 60-second: 7 | 11. down, 20-second: 2 | 11. down, 60-second: 4 | 10.
  2023-10-03. up, 20-second: 6 | 11. up, 60-second: 7 | 9. down, 20-second: 4 | 11. down, 60-second: 3 | 12.
  2023-10-17. up, 20-second: 5 | 12. up, 60-second: 3 | 12. down, 20-second: 5 | 9. down, 60-second: 5 | 12.
  In about two of three the line was already past its most one-sided when the price turned; in about one of three it was at its most one-sided at the turn
  itself. NOT YET COUNTED: the same at the lows that did not turn (step 3), without which the fade says nothing.
  (4) THE HUMPS: EVERY TIME A LINE CAME OVER, TURN OR NO TURN. For every hump of each line: the low it came out of (the lowest print since the line was last on
  that side) and how far price went on, from the print at the hump's beginning, before it traded beyond that low (or by the last print). Humps | of them price
  went on 0 steps | 1 | 2 to 4 | 5 to 9 | 10 to 19 | 20 or more:
  2023-10-02. 20-second, buying humps: 2,307 | 984 | 402 | 462 | 234 | 113 | 112. 20-second, selling humps: 2,152 | 918 | 391 | 370 | 175 | 161 | 137. 60-second, buying humps: 1,311 | 554 | 227 | 259 | 130 | 67 | 74. 60-second, selling humps: 1,235 | 495 | 221 | 202 | 111 | 101 | 105.
  2023-10-03. 20-second, buying humps: 2,321 | 962 | 422 | 438 | 191 | 132 | 176. 20-second, selling humps: 2,258 | 1035 | 393 | 420 | 187 | 151 | 72. 60-second, buying humps: 1,269 | 486 | 266 | 239 | 103 | 67 | 108. 60-second, selling humps: 1,310 | 560 | 229 | 276 | 118 | 83 | 44.
  2023-10-17. 20-second, buying humps: 2,057 | 864 | 341 | 392 | 207 | 120 | 133. 20-second, selling humps: 2,046 | 839 | 319 | 385 | 194 | 131 | 178. 60-second, buying humps: 1,168 | 475 | 171 | 263 | 111 | 63 | 85. 60-second, selling humps: 1,142 | 423 | 175 | 232 | 114 | 78 | 120.
  WHAT THAT SAYS: a line comes over thousands of times a trade day, and in about four of ten price goes no further at all before the low breaks; in about one
  of eight it goes 10 steps or more. THE CAUTION THAT GOES WITH THE LARGE END: the humps are not separate moments. Inside one long rise the line comes over many
  times, each out of a small dip that the rise never breaks, so each of those humps is credited with the rest of that one rise (of the humps with 10 or more
  still to go, price had come 0 or 1 step from their low in about three of four, and dipped back 0 or 1 step first in about nine of ten). So the line coming
  over is a usable "a little after" marker AT a real turn and says nothing alone about whether the low is one: THAT IS STEP 3 (the real valley against the false
  one), now with the table to count it on: every hump's line holds what was known at its beginning (how long and how one-sided the other side had been, how far
  price had come from the low, the quote) beside what came.
  WHERE: `afterwards/swing-turns/` of each research trade day's daily files (the same three commits as BS-01): the turns, the humps, the receipt (every column;
  for the humps, whether each is known at the hump's beginning or only afterwards; the counts by every size). NOT YET: a reviewer's read; step 3; the same
  counted at the quote; the 300-second flow he allowed beside the 60-second line ("You can try for #2").

- BS-02b (START, DIRECTION, EXIT; THE BIGGER SWINGS) STEP 2 MADE AGAIN AFTER THE REVIEWER'S READ: WHERE EACH LINE STOOD AT EVERY TURN, AND WHAT CAME EVERY TIME A LINE CAME
  OVER (2026-12-26, forty-second session). IT CORRECTS BS-02, which stays above as it was written. WHAT CHANGED: reviewer run 1037 (its read word for word:
  `paper-trading-20261123/reviews-20261124/REVIEW_RUN_1037_THE_BIGGER_SWINGS_STEP_2_ONE_SHORT_READ.md`) found that where several trades are received in one
  nanosecond BS-02's tables took the last of them, which can stand later on the tape than the read of the line it was laid beside (357 of 20,576 humps; the value of a
  line "at the origin" on 14 to 25 turns a trade day). Now every read is laid among the prints BY ITS PLACE ON THE TAPE (Markets `d0cf01b`, `root/swing_turns.py`; the check
  makes that order by a walk of its own and holds the 20-second line at every origin against the stored tape table's own columns: 11 passed on each of the three research
  trade days, shown red once with the old choice put back). The reviewer also found four sentences of BS-02 that said more than their figures; they are not repeated here.
  HIS WORDS ON HOW THIS IS READ (Greg, 2026-12-26): "There is no right or wrong answers in this portion. There is only why and how"; "we don't want to count anything
  'right' or 'wrong'. We want explains it. That's it. And something might only explain 1 of them." So this entry says WHAT STOOD, each way it stood, with its count; no way is
  an answer and none is set aside. PROVISIONAL AND GROSS; price is the trade prints; each trade day its own; the lines are the stored 20-second (exhaustion) and 60-second (dipole).
  (1) THE TURNS, first touches only, by the smaller of a turn's two sides in price steps (rows joined here for reading; the receipt holds every size its own row; the trade
  day's first stay has one side only and is sized by it). Turns | the line had come over to the swing's side BY the turn's first print (by place on the tape) | it came over
  AFTER that print and by the furthest print | after the furthest print, before any break | only after the break || at the turn's first print the line stood WITH | AGAINST | NEITHER:
  2023-10-02 up, 20-second line. 1: 824 | 494 | 162 | 66 | 102 || 494 | 306 | 24. 2 to 4: 262 | 91 | 119 | 28 | 24 || 91 | 161 | 10. 5 to 9: 52 | 9 | 37 | 3 | 3 || 9 | 43 | 0. 10 to 19: 16 | 3 | 13 | 0 | 0 || 3 | 13 | 0. 20 or more: 7 | 2 | 4 | 1 | 0 || 2 | 5 | 0.
  2023-10-02 up, 60-second line. 1: 824 | 482 | 130 | 69 | 143 || 482 | 328 | 14. 2 to 4: 262 | 114 | 85 | 23 | 40 || 114 | 140 | 8. 5 to 9: 52 | 8 | 34 | 4 | 6 || 8 | 43 | 1. 10 to 19: 16 | 3 | 13 | 0 | 0 || 3 | 13 | 0. 20 or more: 7 | 2 | 4 | 1 | 0 || 2 | 5 | 0.
  2023-10-02 down, 20-second line. 1: 823 | 499 | 158 | 51 | 114 (never: 1) || 499 | 299 | 25. 2 to 4: 278 | 107 | 130 | 23 | 18 || 107 | 160 | 11. 5 to 9: 45 | 11 | 32 | 2 | 0 || 11 | 32 | 2. 10 to 19: 14 | 3 | 11 | 0 | 0 || 3 | 10 | 1. 20 or more: 5 | 0 | 5 | 0 | 0 || 0 | 3 | 2.
  2023-10-02 down, 60-second line. 1: 823 | 479 | 136 | 60 | 148 || 479 | 328 | 16. 2 to 4: 278 | 126 | 97 | 27 | 28 || 126 | 148 | 4. 5 to 9: 45 | 16 | 27 | 2 | 0 || 16 | 27 | 2. 10 to 19: 14 | 3 | 11 | 0 | 0 || 3 | 11 | 0. 20 or more: 5 | 0 | 5 | 0 | 0 || 0 | 3 | 2.
  2023-10-03 up, 20-second line. 1: 921 | 555 | 197 | 65 | 104 || 555 | 341 | 25. 2 to 4: 246 | 102 | 104 | 28 | 12 || 102 | 135 | 9. 5 to 9: 31 | 1 | 30 | 0 | 0 || 1 | 29 | 1. 10 to 19: 10 | 0 | 10 | 0 | 0 || 0 | 10 | 0. 20 or more: 7 | 0 | 7 | 0 | 0 || 0 | 7 | 0.
  2023-10-03 up, 60-second line. 1: 921 | 524 | 160 | 78 | 159 || 524 | 373 | 24. 2 to 4: 246 | 115 | 70 | 24 | 37 || 115 | 123 | 8. 5 to 9: 31 | 5 | 25 | 1 | 0 || 5 | 26 | 0. 10 to 19: 10 | 0 | 10 | 0 | 0 || 0 | 10 | 0. 20 or more: 7 | 0 | 7 | 0 | 0 || 0 | 6 | 1.
  2023-10-03 down, 20-second line. 1: 876 | 486 | 190 | 76 | 124 || 486 | 361 | 29. 2 to 4: 259 | 102 | 102 | 30 | 24 (never: 1) || 102 | 147 | 10. 5 to 9: 40 | 5 | 32 | 3 | 0 || 5 | 34 | 1. 10 to 19: 10 | 1 | 9 | 0 | 0 || 1 | 9 | 0. 20 or more: 8 | 2 | 6 | 0 | 0 || 2 | 6 | 0.
  2023-10-03 down, 60-second line. 1: 876 | 504 | 126 | 75 | 171 || 504 | 350 | 22. 2 to 4: 259 | 125 | 62 | 33 | 39 || 125 | 126 | 8. 5 to 9: 40 | 12 | 21 | 4 | 3 || 12 | 28 | 0. 10 to 19: 10 | 0 | 10 | 0 | 0 || 0 | 9 | 1. 20 or more: 8 | 2 | 6 | 0 | 0 || 2 | 6 | 0.
  2023-10-17 up, 20-second line. 1: 816 | 535 | 129 | 55 | 97 || 535 | 255 | 26. 2 to 4: 321 | 140 | 136 | 25 | 20 || 140 | 170 | 11. 5 to 9: 55 | 9 | 46 | 0 | 0 || 9 | 45 | 1. 10 to 19: 12 | 1 | 11 | 0 | 0 || 1 | 11 | 0. 20 or more: 6 | 0 | 6 | 0 | 0 || 0 | 6 | 0.
  2023-10-17 up, 60-second line. 1: 816 | 548 | 113 | 41 | 114 || 548 | 254 | 14. 2 to 4: 321 | 166 | 91 | 27 | 37 || 166 | 150 | 5. 5 to 9: 55 | 17 | 35 | 1 | 2 || 17 | 37 | 1. 10 to 19: 12 | 2 | 10 | 0 | 0 || 2 | 9 | 1. 20 or more: 6 | 0 | 6 | 0 | 0 || 0 | 6 | 0.
  2023-10-17 down, 20-second line. 1: 853 | 440 | 173 | 95 | 145 || 440 | 386 | 27. 2 to 4: 327 | 108 | 157 | 30 | 32 || 108 | 207 | 12. 5 to 9: 53 | 4 | 44 | 4 | 1 || 4 | 49 | 0. 10 to 19: 12 | 2 | 10 | 0 | 0 || 2 | 9 | 1. 20 or more: 5 | 0 | 5 | 0 | 0 || 0 | 5 | 0.
  2023-10-17 down, 60-second line. 1: 853 | 412 | 154 | 78 | 209 || 412 | 424 | 17. 2 to 4: 327 | 127 | 111 | 28 | 61 || 127 | 193 | 7. 5 to 9: 53 | 5 | 38 | 4 | 6 || 5 | 48 | 0. 10 to 19: 12 | 0 | 12 | 0 | 0 || 0 | 12 | 0. 20 or more: 5 | 0 | 5 | 0 | 0 || 0 | 5 | 0.
  WHAT STANDS IN THOSE ROWS: at the one-step turns the line was already on the new side in more than half of eleven of the twelve rows (not 2023-10-17 down, 60-second
  line). At the turns of 5 steps or more the line stood AGAINST the new swing at the turn's first print in most and came over during the swing; in a smaller number it had
  already come over. BOTH KINDS ARE KEPT: the turns where the line was already over are their own group to be explained, as are the ones where it came over late. THIS IS
  ONE MEASURE (which side of zero, at the FIRST print of the FIRST touch). Reviewer 1037 laid two more beside it on the tables before the mend: of 198 turn-and-line cases of
  10 steps or more where the line was not yet with the swing at the first print, it came over before price left that low for the LAST time in 127; and in 183 of the 198 the
  line had already come over at least once on the way in and gone back. So "before or after the price" depends on which touch of the low is meant; that is a piece to lay
  on, not settled here.
  (2) HOW SOON AND HOW MUCH WAS GONE, at the turns whose smaller side is 10 steps or more where the line came over after the first print and by the furthest print. Turns of
  that size | of them so | seconds from the turn's first print: least, the middle one, most | of them at exactly the line's own span to the nanosecond | price steps gone when
  it came over: least to most, the middle one | steps of the swing still left then: least, the middle one:
  2023-10-02. up, 20-second: 23 | 17 | 0.1, 18.7, 31.0 | 1 | 0 to 10, 2 | 5, 17. up, 60-second: 23 | 17 | 0.0, 22.5, 71.0 | 1 | 0 to 12, 2 | 3, 13. down, 20-second: 19 | 16 | 0.0, 17.0, 35.6 | 1 | 0 to 25, 2.5 | 7, 26. down, 60-second: 19 | 16 | 0.1, 47.8, 111.6 | 2 | 0 to 25, 3 | 7, 25.
  2023-10-03. up, 20-second: 17 | 17 | 0.0, 20.0, 56.8 | 4 | 1 to 6, 3 | 6, 36. up, 60-second: 17 | 17 | 0.0, 43.0, 195.6 | 2 | 1 to 9, 3 | 1, 34. down, 20-second: 18 | 15 | 0.3, 20.0, 27.8 | 3 | 0 to 6, 2 | 9, 16. down, 60-second: 18 | 16 | 3.3, 59.8, 132.7 | 0 | 0 to 9, 2.5 | 4, 14.
  2023-10-17. up, 20-second: 18 | 17 | 0.0, 18.8, 39.4 | 2 | 1 to 6, 2 | 8, 38. up, 60-second: 18 | 16 | 0.3, 36.9, 78.6 | 0 | 1 to 9, 4.5 | 2, 36.5. down, 20-second: 17 | 15 | 0.0, 14.7, 66.9 | 3 | 0 to 3, 1 | 9, 23. down, 60-second: 17 | 17 | 4.4, 40.5, 109.5 | 1 | 0 to 11, 2 | 6, 16.
  A middle one is named only to say where the lines of the table lie; every turn has its own line in the placed table. Where the seconds are exactly the span, the read that
  brought the line over was made as a trade of the turn's own moment left the 20 (60) seconds: the formula at work. (His answer of 2026-12-26 on timing: "It's totally fine to
  get in a little after.")
  (3) THE LINE AGAINST THE SWING AT THE TURN: at the turns of 10 steps or more where the line stood against the new swing at the first print, its most one-sided value was AT
  that print | earlier (the line had already faded some):
  2023-10-02. up, 20-second: 6 | 12. up, 60-second: 7 | 11. down, 20-second: 2 | 11. down, 60-second: 4 | 10.
  2023-10-03. up, 20-second: 6 | 11. up, 60-second: 7 | 9. down, 20-second: 4 | 11. down, 60-second: 3 | 12.
  2023-10-17. up, 20-second: 5 | 12. up, 60-second: 3 | 12. down, 20-second: 5 | 9. down, 60-second: 5 | 12.
  Both kinds occur on every trade day. NOT YET LAID BESIDE IT: the same reading at the lows price went on through (step 3).
  (4) THE HUMPS: EVERY TIME A LINE CAME OVER. For every hump of each line: the low it came out of (the lowest print since the line was last on that side) and how far price
  went on, from the print that made the hump's first read, before it traded beyond that low (or by the last print). Humps | of them the low is an origin of the swing list |
  nothing had printed in the stretch (the low is then the one print standing before it) || price went on 0 steps | 1 | 2 to 4 | 5 to 9 | 10 to 19 | 20 or more:
  2023-10-02. 20-second, buying humps: 2,307 | 1,195 | 397 || 970 | 412 | 463 | 236 | 114 | 112. 20-second, selling humps: 2,152 | 1,122 | 368 || 900 | 401 | 377 | 174 | 162 | 138. 60-second, buying humps: 1,311 | 728 | 249 || 546 | 234 | 258 | 132 | 67 | 74. 60-second, selling humps: 1,235 | 709 | 219 || 485 | 228 | 202 | 112 | 102 | 106.
  2023-10-03. 20-second, buying humps: 2,321 | 1,228 | 397 || 942 | 437 | 441 | 190 | 135 | 176. 20-second, selling humps: 2,258 | 1,212 | 380 || 1021 | 403 | 422 | 189 | 150 | 73. 60-second, buying humps: 1,269 | 732 | 232 || 478 | 270 | 241 | 104 | 68 | 108. 60-second, selling humps: 1,310 | 759 | 240 || 556 | 232 | 275 | 120 | 83 | 44.
  2023-10-17. 20-second, buying humps: 2,057 | 1,062 | 342 || 854 | 344 | 392 | 213 | 121 | 133. 20-second, selling humps: 2,046 | 1,070 | 308 || 834 | 317 | 391 | 195 | 131 | 178. 60-second, buying humps: 1,168 | 635 | 206 || 471 | 170 | 263 | 113 | 66 | 85. 60-second, selling humps: 1,142 | 639 | 189 || 415 | 180 | 235 | 114 | 78 | 120.
  WHAT STANDS IN THOSE ROWS: a line comes over thousands of times a trade day; price went on by every amount from nothing to more than 20 steps, and each amount is a
  group of its own. THE HUMPS ARE NOT SEPARATE MOMENTS: inside one long rise a line comes over many times, each out of a small dip the rise never breaks, so many humps
  share the rest of one rise. The humps with 10 or more steps still to go end at few different furthest prints (2023-10-02: 875 humps, 42 furthest prints; 2023-10-03: 837 humps, 46 furthest prints; 2023-10-17: 912 humps, 56 furthest prints).
  WHAT THIS GIVES STEP 3: every hump's line holds what was known at its beginning (how long and how one-sided the other side had been, how far price had come from the low,
  the best bid and ask on that tick's own row, whether anything had printed) beside what came. Step 3 lays on it what else stood at the tick and looks for what EXPLAINS each
  group, a piece at a time; a piece that explains one hump is kept as that.
  WHERE: `afterwards/swing-turns/` of each research trade day's daily files, placed again from Markets `d0cf01b` (the branch tips are in the ledger's line for this entry).

- BS-03 (START, DIRECTION; THE BIGGER SWINGS) STEP 3: EVERY CANDIDATE FOR A TURN, WITH EVERYTHING THAT STOOD AT ITS TICK BESIDE HOW FAR PRICE THEN WENT. WHAT STOOD
  WHERE PRICE CAME AWAY AT ALL LEANS THE SAME WAY ON ALL THREE TRADE DAYS; NOTHING LAID SO FAR SPEAKS TO HOW FAR IT THEN GOES (2026-12-26, forty-second session; his
  words: "Go ahead with step 3", then, after the agent build documents were read on his directive, "Yes go ahead with step 3"). READ HIS WAY (the decisions file, the same
  session): nothing here is right or wrong and nothing is an answer; it says what stood and what came; further is better. PROVISIONAL AND GROSS; price is the trade
  prints; each trade day and each way its own; the lines are the stored 20-second (exhaustion) and 60-second (dipole).
  THE TABLE (Markets `root/swing_candidates.py`, `876e5a2`; built at `18e0ab8`, extended `d89d3c6`, mended `5c614dd` and `876e5a2` after reviewer runs 1038 and 1039, both
  kept word for word in `paper-trading-20261123/reviews-20261124/`). ONE LINE A CANDIDATE, two kinds, both ways, none left out: "a new price" (every first print at a
  price different from the print before: a lower one is a candidate for a turn up, a higher one for a turn down) and "a line came over" (every hump of step 2's table at
  its own first read). 16,850 | 17,730 | 16,286 lines on 2023-10-02 | 2023-10-03 | 2023-10-17, 703 columns: the candidate's own (the way in: how far, how long, how many
  prints; each line as it stood and how long it had stood so; what was traded and what was done to the book over the last 20 and 60 seconds and since each line left the
  candidate's side) and, as `at.<layer>.<column>`, EVERY column of every stored per-tick layer that the known-at table places at the row's own tick (19 layers), on the
  row that stood. Beside them, marked afterwards: how far price went before it printed beyond the candidate, whether it did, the swing of step 1 it stands on.
  THE CHECK (11 tests on the real tape, each a recount by a second method: plain walks print by print, a merged walk of reads and prints, the stored per-tick columns
  `exhaustion_20s`, `dipole_60s` and the 20-second sizes of `calc-flow_peak`, all 24 book columns of all four stretches against the stored totals): 11 passed on each of the
  three research trade days at `876e5a2` (31 to 33 s, 2,236 MB at most: it takes the heavy lock); shown red once (3 failed) on two deliberate mistakes.
  FOUND BY THE READS AND MENDED: (a) reviewer 1038, A: ONE COLUMN THE KNOWN-AT TABLE PLACES AT THE TICK IS FILLED ONLY WHEN THE NEXT ROW ARRIVES
  (`calc-research_columns.humps_begun_between_ticks`: its writer counts humps begun after this tick and before the next). It is not laid; `LATER_THAN_ITS_TICK` names
  it. THE KNOWN-AT TABLE ITSELF IS NOT YET CHANGED: that is owed by a builder BEFORE ANY RUN, with a look at whether the column reaches a decider's packet by a
  whole-layer path (entered under "what is next"). (b) THE ROW OF A TRADE SHOWS THE BOOK BEFORE THE TRADE TOOK FROM IT (the fills of the same exchange event are counted
  on the rows that follow, thousandths of a second later): at a new low the best bid, its size and orders are those the trade met where the print is at the best bid
  (4,374 of 5,000 up candidates on 2023-10-02; the others print below it, at the ask or between). (c) a stretch that reaches back before the trade day's first tick has
  empty book cells and tape sums of what printed since that tick only. (d) what is NOT laid is said whole in the receipt (`not_laid_in_this_step`): the lines of the
  facts layers, the deeper levels of the book, the tables known only at a hump's or a move's end, everything under `afterwards/`, the crypto and ng program's own
  trades. THOSE ARE GONE BACK TO in a later pass.
  HOW FAR PRICE WENT FROM "A NEW PRICE" CANDIDATES before printing beyond the candidate (price steps: 0 | 1 | 2 to 4 | 5 to 9 | 10 to 19 | 20 or more):
  2023-10-02 up 5,000: 1,941 | 1,156 | 1,083 | 405 | 246 | 169. down 4,845: 1,786 | 1,062 | 1,109 | 422 | 210 | 256.
  2023-10-03 up 5,229: 1,776 | 1,243 | 1,223 | 440 | 257 | 290. down 5,343: 1,890 | 1,371 | 1,160 | 509 | 295 | 118.
  2023-10-17 up 4,977: 2,147 | 936 | 999 | 425 | 191 | 279. down 4,896: 2,067 | 1,013 | 949 | 368 | 232 | 267.
  (the same rows for the two lines coming over are in each receipt, `how_far_they_went`.)
  A FIRST LOOK, BY SCRATCH SCRIPTS OF THE MAIN SESSION, NOT COUNTED A SECOND WAY AND NOT READ BY A REVIEWER (it is a look to see where to lay pieces, on the tables as
  they were at `d89d3c6`; the columns it uses are unchanged since). "A new price" candidates; "went no further" is 0 steps; in 100, in the order 2023-10-02 up, down,
  2023-10-03 up, down, 2023-10-17 up, down:
  (1) THE SIZE AT THE BEST QUOTE UNDER THE CANDIDATE (the bid at a low, the ask at a high), three equal groups by the amount: went no further, the least third 49, 48,
  42, 44, 49, 46; the middle third 39, 36, 34, 35, 44, 43; the most third 29, 27, 25, 27, 36, 38. The same order in all six. This is D-01 (the larger size at the best
  quote against the quote's next change) seen at a candidate.
  (2) THE SECONDS OF THE WAY IN (from the print price fell from to the candidate), three equal groups: went no further, the fastest third 31, 29, 27, 29, 36, 36; the
  middle 42, 40, 35, 38, 45, 45; the slowest 43, 42, 40, 39, 48, 46. The same order in all six. The STEPS of the way in show no steady order (40, 39, 36, 38, 44, 44
  against 39, 37, 35, 36, 46, 43).
  (3) STACKED: both lines on the candidate's side and the larger size under it: 676, 749, 928, 677, 741, 548 candidates, of them went no further 31, 25, 25, 31, 32, 32
  in 100. Both lines against the candidate and the larger size ahead of it: 1,195, 1,048, 971, 1,301, 986, 1,192 candidates, went no further 46, 45, 44, 38, 47, 50.
  (4) HOW FAR, ONCE IT CAME AWAY: the share that went 5 steps or more is 14 to 24 in 100 in every group of (1), (2) and (3) on every trade day and way, in no steady
  order (in (3): 21, 23, 21, 22, 24, 22 against 14, 16, 16, 13, 16, 16: a lean, small). NOTHING LAID SO FAR TELLS A CANDIDATE THAT GOES ONE STEP FROM ONE THAT GOES
  TWENTY. That is the group still to be explained, and it is where step 4 and the things not yet laid come in.
  WHAT THIS SETS ASIDE, HIS WAY: the pieces of (1), (2), (3) explain part of WHETHER price comes away from a candidate at all; they are kept as pieces (options for the
  register, each with its counts as its record, never a gate). THE REST IS TAKEN UP: how far; the candidates with both lines against and the larger size ahead that
  came away all the same (about half of them); the facts layers, the deeper book and the outside figures laid on; and what happens after the first step (BS-04).
  WHERE: `afterwards/swing-candidates/` of each research trade day's daily files: `root-rows-20231002` `1e0ce88`, `root-rows-20231003` `69bb5a3`, `root-rows-20231017`
  `1cd0887` (the table, its receipt with every column's text and when it is known, READ-FIRST.txt). The first look's scripts and tables: this machine only
  (`/home/user/out/swings/look/`), not kept: a look is made again from the placed table in a minute.

- BS-04 (HOLD, EXIT; THE BIGGER SWINGS) STEP 4, THE RIDE: EVERY PRINT AT A NEW PRICE THROUGH EVERY SWING'S WHOLE LIFE, ON THE WAY UP AND ON THE WAY BACK. A NEW HIGH MADE
  WHILE BOTH LINES STILL STAND AGAINST THE RIDE IS SELDOM THE PEAK; ON THE WAY BACK, A NEW HIGH IS STILL TO COME MORE OFTEN WHERE THE 20-SECOND LINE IS STILL WITH THE
  RIDE AND WHERE PRICE HAS COME BACK HALF OR LESS OF THE WAY UP; ALL OF IT ON ALL THREE TRADE DAYS AND BOTH WAYS (2026-12-26, forty-second session; his word: "Go ahead
  with step 4"). READ HIS WAY: what stood and what came, no right or wrong; further is better. PROVISIONAL AND GROSS; price is the trade prints; each trade day and way
  its own. IT STANDS ON WHAT IS FOUND FOR HOLD AND EXIT (H-03: line and dipole against the trade at its start, longer; H-07: the hold state; X-04: the line back
  against the trade once the dipole is with it) and reads the same two lines at the prints of price's own swings instead of at the stored program's trades.
  THE TABLE (Markets `root/swing_rides.py`, `c8800f4`; first built at `5c614dd` with lines up to the peak only, extended `876e5a2`). A swing of step 1's list (BS-01) is read from its low
  side, a swing down mirrored. Its LIFE runs from the last print at its low to the print that breaks that low (or the trade day's end); its RIDE is the part up to the
  first print at the furthest price: THE PEAK. ONE LINE for every print inside the life whose price differs from the print before: a HIGHER print (is this the peak?)
  and a LOWER print (is this a dip inside the ride, or is the high so far the peak?). 1,145,076 | 1,507,530 | 927,436 lines on 2023-10-02 | 2023-10-03 | 2023-10-17, 29
  columns. EVERY SIZE OF SWING IS KEPT and the small ones sit inside the big ones, so ONE PRINT HAS A LINE IN EVERY SWING IT IS INSIDE: lines are not prints (the
  receipt gives, cell by cell, the swings, the lines, the distinct prints and the distinct peak prints; on 2023-10-02 the 169 up swings of 20 steps or more hold 143,236
  lines on 7,552 distinct prints and end at 9 distinct peak prints). WHAT STOOD AT EACH PRINT IS NOT COPIED: it is step 3's line of the same print (BS-03), joined by
  `print_position_on_tape`, candidate "a new price" and `step_3_direction`; reviewer 1039 counted that join on all three trade days for the first table (every line
  finds exactly one, and the dip that followed equals step 3's own figure on every line).
  WHEN A COLUMN IS KNOWN: to one who took this low as his start, the columns marked so (how far the ride has come, how long, whether this print is a new high of the
  ride, how far below the high so far, how many new highs before, the deepest dip so far) hold nothing later than the print; the low is known as a low from the first
  print away from it, never at the low itself; many unbroken lows stand at once and NOTHING AT THE TICK SAYS WHICH IS THE BIGGER SWING'S. Afterwards, at three moments
  said column by column: when the swing is over (which swing, its size, the peak, how far it still went), when price has printed above the print (what followed it),
  whichever comes first (whether that went below the low). The table lies in `afterwards/` and is never handed to a decider as it is.
  THE CHECK (8 tests on the real tape): every line of every swing's life by a plain walk print by print; what followed each print by a plain walk forward; the dip
  after a higher print held to step 1's own swing list; THE TAPE CUT AT 41 PRINTS, each a print at a new price (the program's own making on the cut tape gives, for every print up to the cut, the
  very lines and rider's columns of the whole table: neither that a line is there nor a rider's column uses a later print); each cell of the receipt's counts. 8 passed
  on each of the three research trade days at `c8800f4` (51 to 74 s, 2,696 MB at most: it takes the heavy lock); shown red once (2 failed) on two deliberate mistakes. FOUND BY
  REVIEWER 1039 ON THE FIRST TABLE AND SETTLED BY THE SECOND: cut at the peak, a print below the high so far had a line only where the ride later went higher, so "it
  stands below its high" would have seemed to say "the ride goes on" every time; now every print to the low's break has its line.
  A FIRST LOOK, BY A SCRATCH SCRIPT OF THE MAIN SESSION ON THE TABLE, NOT COUNTED A SECOND WAY AND NOT READ BY A REVIEWER. Swings of 5 steps or more; COUNTED BY DISTINCT
  PRINT, each print once a way, for the swing whose low is nearest; in the order 2023-10-02 up, down, 2023-10-03 up, down, 2023-10-17 up, down.
  (1) AT A NEW HIGH OF THE RIDE: WAS IT THE PEAK (peaks of the prints; in 1,000)?
  the 20-second line with the ride: 84 of 1,384 (61), 75 of 1,587 (47), 71 of 1,556 (46), 100 of 1,417 (71), 108 of 1,788 (60), 94 of 1,539 (61).
  the 20-second line against the ride: 18 of 664 (27), 14 of 660 (21), 20 of 791 (25), 3 of 687 (4), 4 of 594 (7), 21 of 862 (24).
  both lines against the ride: 11 of 495 (22), 7 of 486 (14), 9 of 603 (15), 3 of 496 (6), 0 of 414 (0), 17 of 705 (24).
  both lines with the ride: 72 of 1,116 (65), 64 of 1,302 (49), 59 of 1,203 (49), 87 of 1,181 (74), 99 of 1,504 (66), 75 of 1,109 (68).
  the larger size at the best quote AHEAD of the ride: 51 of 884 (58), 52 of 966 (54), 49 of 960 (51), 60 of 1,089 (55), 57 of 1,056 (54), 58 of 930 (62).
  the larger size BEHIND the ride: 49 of 1,077 (45), 30 of 1,193 (25), 38 of 1,296 (29), 34 of 955 (36), 45 of 1,179 (38), 52 of 1,377 (38).
  stacked, both lines against and the larger size behind: 2 of 248, 1 of 231, 2 of 336, 2 of 216, 0 of 198, 7 of 395 (14 peaks of 1,624 new highs on the three trade days).
  stacked, both lines with and the larger size ahead: 32 of 462 (69), 35 of 514 (68), 25 of 473 (53), 50 of 579 (86), 49 of 634 (77), 42 of 429 (98).
  WHAT STANDS: a new high made while both lines are still against the ride (the ride is young: the lines have not come over yet) is the peak in 0 to 24 of 1,000, and
  with the larger size behind it almost never; where both lines are with the ride it is the peak in 49 to 74 of 1,000. The same order in all six for each piece. This
  is H-03 seen from price's own swings. AND WHAT IT DOES NOT SAY: where both lines are with the ride and the larger size is ahead, 902 to 947 of 1,000 new highs are
  STILL not the peak: nothing laid yet tells the peak from the other new highs there.
  (2) AT A LOWER PRINT (THE WAY BACK): WAS A NEW HIGH OF THE RIDE STILL TO COME (in 100)?
  the 20-second line still with the ride: 1,080 of 1,837 (59), 1,347 of 1,991 (68), 1,477 of 2,218 (67), 1,149 of 2,026 (57), 1,253 of 2,137 (59), 1,021 of 1,622 (63).
  the 20-second line against the ride: 847 of 2,619 (32), 1,168 of 2,702 (43), 1,195 of 2,774 (43), 1,047 of 2,728 (38), 858 of 2,427 (35), 1,224 of 3,099 (39).
  both lines with: 61, 72, 69, 60, 60, 65. both against: 29, 39, 39, 36, 34, 38. (20-second against, 60-second with: 44, 57, 57, 44, 39, 46; 20-second with,
  60-second against: 53, 55, 57, 45, 54, 60.)
  price has come back HALF OR LESS of the way up from the low: 1,212 of 1,797 (67), 1,552 of 2,054 (76), 1,655 of 2,299 (72), 1,305 of 1,881 (69), 1,285 of 1,850
  (69), 1,411 of 2,075 (68). MORE THAN HALF: 784 of 2,820 (28), 1,052 of 2,791 (38), 1,096 of 2,840 (39), 969 of 3,023 (32), 901 of 2,897 (31), 910 of 2,790 (33).
  stacked: back half or less, whatever the lines: 58 to 81 in every one of the 24 cells (both against 59, 72, 67, 73, 71, 68; both with 71, 79, 74, 68, 69, 69).
  back more than half and both lines against: 21, 29, 30, 26, 25, 28. back more than half and both lines with: 42, 57, 60, 46, 45, 52.
  the larger size at the best quote behind the ride against ahead of it: 46, 57, 53, 49, 51, 50 against 41, 51, 53, 45, 42, 46 (the same way in five, equal in one).
  WHAT STANDS: on the way back the line having come over against the ride goes with fewer new highs to come (the exit state X-04, seen at price's own swings), and how
  far back price has come says more than the lines do while it is half or less; once price is back more than half, the lines part the cases (21 to 30 against 42 to
  60). SAID PLAINLY: "back more than half" is nearer the low, so part of that is the distance itself and not a reading of the market; and it is a share of the ride's
  own way up, read from the data, not a fixed count. THE GROUPS STILL TO BE EXPLAINED: the deep ways back with both lines against that made a new high all the same
  (21 to 30 in 100); the shallow ways back that were the end (19 to 42 in 100); and at the new highs, which one is the peak.
  THE PIECES THIS GIVES (options for the register, each with these counts as its record, never a gate; valid, not proven; tested in paper trades): HOLD: both lines
  still against the trade at a new high: stay. HOLD: on a way back, the 20-second line still with the trade and price back half or less: stay. EXIT (to be tried
  beside X-04): on a way back, both lines against the trade and price back more than half of the way up. None is coded; no cut-off is made from these counts.
  WHERE: `afterwards/swing-rides/` of each research trade day's daily files: `root-rows-20231002` `1e0ce88`, `root-rows-20231003` `69bb5a3`, `root-rows-20231017` `1cd0887`
  (the table, its receipt, READ-FIRST.txt). The look's script: this machine only (`/home/user/out/swings/look/ride_table_look.py`).

- N-21 (START, DIRECTION, HOLD, EXIT; THE BIGGER SWINGS) WHAT STEPS 3 AND 4 LEAVE TO BE EXPLAINED, AND WHAT IS OWED FROM THEIR READS (2026-12-26, forty-second session;
  from BS-03 and BS-04; nothing here is started). (a) OWED BY A BUILDER BEFORE ANY RUN: the known-at table (`tools/kgraph/known_at.py`) places
  `calc-research_columns.humps_begun_between_ticks` at the tick, and its writer fills it only when the next row arrives (reviewer 1038, A): give it its own afterwards
  entry, with a look at whether it reaches a decider's packet by a whole-layer path (`signal_packet.py`, `feed_rows.py`, `row_deciders.py`). (b) HOW FAR a candidate goes
  once it comes away (BS-03 (4)): nothing laid yet speaks to it. (c) WHICH NEW HIGH IS THE PEAK where both lines are already with the ride (BS-04 (1)). (d) THE DEEP WAYS
  BACK with both lines against that made a new high all the same, and the shallow ways back that were the end (BS-04 (2)). (e) LAID ON NEXT, each named in the step 3
  receipt as not laid: the lines of the facts layers, the deeper levels of the book, the outside figures for why a trade day differs. (f) THE GAMEPLAN'S STEP 5 (the way
  out when wrong) and STEP 6 (a start piece and an exit piece for paper trades, their claims registered before any result is seen): on his word. (g) A LOOK'S COUNTS
  ARE NOT A SECOND-METHOD COUNT: the figures under "a first look" in BS-03 and BS-04 are made again by a checked program before a piece is registered from them.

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

---

## THE FULL COUNT TABLES (the whole tables behind the entries above; three research trade days)

Copied by script on 2026-12-01 from the three documents the counts of 2026-11-23 were written in, EVERY TABLE, with the column of trade day 2023-10-18
(the test, kept unseen) taken out and no figure changed. The words standing just above a table are kept as its caption, unless they speak of the test
trade day or of four trade days. Each count is a count of lines of that trade day alone; nothing is added across trade days; no test of chance was made.

### A. Every stored count of the research tables (from `strategy-20261123-claude/EVIDENCE_COUNTS.md`; the receipts `research-threads/RESEARCH-THREADS-<trade day>.json` of each trade day's daily files)

**how a hump began | buy**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| a trade was received; trades inside: one or more | 1,197 | 1,211 | 1,152 |
| trades left the span at a moment with no tick; trades inside: none | 695 | 664 | 521 |
| trades left the span at a moment with no tick; trades inside: one or more | 415 | 446 | 384 |

**how a hump began | sell**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| a trade was received; trades inside: one or more | 1,129 | 1,205 | 1,040 |
| trades left the span at a moment with no tick; trades inside: none | 629 | 626 | 627 |
| trades left the span at a moment with no tick; trades inside: one or more | 394 | 427 | 379 |

**how much of a move was left at its first step | run of the best ask down**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| 1 steps in all | 5,361 | 6,013 | 5,258 |
| 2 steps in all | 1,024 | 1,006 | 1,177 |
| 3 steps in all | 312 | 258 | 331 |
| 4 steps in all | 92 | 78 | 106 |
| 5 steps in all | 34 | 19 | 38 |
| 6 steps in all | 9 | 7 | 11 |
| 7 steps in all | 4 | 1 | 6 |
| 8 steps in all | 4 | 1 | 4 |
| 9 steps in all | none | none | 1 |
| 10 steps in all | none | none | none |

**how much of a move was left at its first step | run of the best ask up**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| 1 steps in all | 5,462 | 5,961 | 5,411 |
| 2 steps in all | 872 | 976 | 964 |
| 3 steps in all | 341 | 302 | 337 |
| 4 steps in all | 94 | 95 | 116 |
| 5 steps in all | 42 | 30 | 69 |
| 6 steps in all | 21 | 11 | 25 |
| 7 steps in all | 4 | 6 | 5 |
| 8 steps in all | 2 | 1 | 2 |
| 9 steps in all | 1 | none | 1 |
| 12 steps in all | none | none | 1 |
| 14 steps in all | none | 1 | none |

**how much of a move was left at its first step | run of the best bid down**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| 1 steps in all | 5,298 | 6,054 | 5,717 |
| 2 steps in all | 882 | 902 | 1,104 |
| 3 steps in all | 297 | 272 | 377 |
| 4 steps in all | 114 | 105 | 123 |
| 5 steps in all | 47 | 37 | 55 |
| 6 steps in all | 10 | 14 | 17 |
| 7 steps in all | 8 | 4 | 7 |
| 8 steps in all | 8 | 1 | 3 |
| 9 steps in all | 1 | none | 2 |
| 10 steps in all | none | none | 1 |
| 12 steps in all | 1 | 1 | none |

**how much of a move was left at its first step | run of the best bid up**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| 1 steps in all | 5,299 | 5,915 | 5,713 |
| 2 steps in all | 938 | 1,066 | 1,187 |
| 3 steps in all | 305 | 302 | 346 |
| 4 steps in all | 77 | 79 | 107 |
| 5 steps in all | 31 | 21 | 34 |
| 6 steps in all | 9 | 4 | 13 |
| 7 steps in all | 2 | none | 6 |
| 8 steps in all | 2 | 1 | none |
| 9 steps in all | 1 | none | none |
| 11 steps in all | 1 | none | none |
| 12 steps in all | none | 1 | none |

**how much of a move was left at its first step | trade leg down**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| 1 steps in all | 1,914 | 2,315 | 1,652 |
| 2 steps in all | 706 | 756 | 677 |
| 3 steps in all | 255 | 229 | 271 |
| 4 steps in all | 100 | 89 | 116 |
| 5 steps in all | 43 | 35 | 59 |
| 6 steps in all | 19 | 21 | 28 |
| 7 steps in all | 13 | 6 | 16 |
| 8 steps in all | 4 | 2 | 3 |
| 9 steps in all | 1 | none | 1 |
| 10 steps in all | 2 | none | 3 |
| 11 steps in all | none | none | 1 |
| 12 steps in all | 1 | none | 1 |
| 14 steps in all | none | none | 1 |
| 15 steps in all | 1 | none | none |
| 19 steps in all | none | none | 1 |

**how much of a move was left at its first step | trade leg up**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| 1 steps in all | 1,964 | 2,265 | 1,629 |
| 2 steps in all | 693 | 762 | 713 |
| 3 steps in all | 248 | 269 | 258 |
| 4 steps in all | 76 | 92 | 136 |
| 5 steps in all | 46 | 34 | 55 |
| 6 steps in all | 19 | 18 | 28 |
| 7 steps in all | 5 | 7 | 4 |
| 8 steps in all | 5 | 5 | 5 |
| 9 steps in all | 2 | 1 | none |
| 10 steps in all | 1 | none | 1 |

**how the first level emptied by the second step | run of the best ask down**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| every order filled: took a third step | 84 | 70 | 82 |
| every order filled: two steps only | 222 | 193 | 210 |
| every order pulled: took a third step | 59 | 43 | 74 |
| every order pulled: two steps only | 146 | 164 | 179 |
| other (an order still rested or changed price): took a third step | 312 | 251 | 341 |
| other (an order still rested or changed price): two steps only | 656 | 649 | 788 |

**how the first level emptied by the second step | run of the best ask up**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| every order filled: took a third step | 53 | 39 | 91 |
| every order filled: two steps only | 70 | 111 | 137 |
| every order pulled: took a third step | 63 | 20 | 24 |
| every order pulled: two steps only | 149 | 81 | 111 |
| other (an order still rested or changed price): took a third step | 27 | 19 | 22 |
| other (an order still rested or changed price): two steps only | 56 | 53 | 38 |
| some filled, some pulled: took a third step | 362 | 368 | 419 |
| some filled, some pulled: two steps only | 597 | 731 | 678 |

**how the first level emptied by the second step | run of the best bid down**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| every order filled: took a third step | 60 | 51 | 60 |
| every order filled: two steps only | 75 | 98 | 113 |
| every order pulled: took a third step | 37 | 26 | 43 |
| every order pulled: two steps only | 107 | 100 | 153 |
| other (an order still rested or changed price): took a third step | 6 | 36 | 21 |
| other (an order still rested or changed price): two steps only | 23 | 78 | 54 |
| some filled, some pulled: took a third step | 383 | 321 | 461 |
| some filled, some pulled: two steps only | 677 | 626 | 784 |

**how the first level emptied by the second step | run of the best bid up**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| every order filled: took a third step | 76 | 89 | 84 |
| every order filled: two steps only | 187 | 229 | 177 |
| every order pulled: took a third step | 65 | 53 | 73 |
| every order pulled: two steps only | 139 | 136 | 161 |
| other (an order still rested or changed price): took a third step | 287 | 266 | 349 |
| other (an order still rested or changed price): two steps only | 612 | 701 | 849 |

**the dipole_60s line at the first step | run of the best ask down**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| the line stood at zero: one step only | 107 | 83 | 105 |
| the line stood at zero: took a second step | 35 | 23 | 45 |
| the line was against the move: one step only | 2,487 | 2,862 | 2,995 |
| the line was against the move: took a second step | 694 | 617 | 916 |
| the line was empty: one step only | 24 | 29 | 54 |
| the line was empty: took a second step | 28 | 7 | 20 |
| the line was on the move's side: one step only | 2,743 | 3,039 | 2,104 |
| the line was on the move's side: took a second step | 722 | 723 | 693 |

**the dipole_60s line at the first step | run of the best ask up**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| the line stood at zero: one step only | 110 | 97 | 110 |
| the line stood at zero: took a second step | 39 | 39 | 30 |
| the line was against the move: one step only | 2,838 | 2,969 | 2,220 |
| the line was against the move: took a second step | 621 | 730 | 584 |
| the line was empty: one step only | 6 | 3 | 18 |
| the line was empty: took a second step | 2 | 2 | 3 |
| the line was on the move's side: one step only | 2,508 | 2,892 | 3,063 |
| the line was on the move's side: took a second step | 715 | 651 | 903 |

**the dipole_60s line at the first step | run of the best bid down**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| the line stood at zero: one step only | 99 | 121 | 85 |
| the line stood at zero: took a second step | 39 | 24 | 44 |
| the line was against the move: one step only | 2,554 | 2,886 | 3,303 |
| the line was against the move: took a second step | 634 | 571 | 911 |
| the line was empty: one step only | 9 | 9 | 30 |
| the line was empty: took a second step | 5 | 3 | 4 |
| the line was on the move's side: one step only | 2,636 | 3,038 | 2,299 |
| the line was on the move's side: took a second step | 690 | 738 | 730 |

**the dipole_60s line at the first step | run of the best bid up**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| the line stood at zero: one step only | 94 | 121 | 84 |
| the line stood at zero: took a second step | 36 | 33 | 38 |
| the line was against the move: one step only | 2,623 | 2,943 | 2,339 |
| the line was against the move: took a second step | 639 | 771 | 665 |
| the line was empty: one step only | 13 | 19 | 40 |
| the line was empty: took a second step | 11 | 9 | 15 |
| the line was on the move's side: one step only | 2,569 | 2,832 | 3,250 |
| the line was on the move's side: took a second step | 680 | 661 | 975 |

**the dipole_60s line at the first step | trade leg down**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| the line stood at zero: one step only | 45 | 56 | 38 |
| the line stood at zero: took a second step | 31 | 21 | 33 |
| the line was against the move: one step only | 937 | 1,214 | 975 |
| the line was against the move: took a second step | 547 | 519 | 665 |
| the line was empty: one step only | none | 1 | 1 |
| the line was empty: took a second step | 3 | none | none |
| the line was on the move's side: one step only | 932 | 1,044 | 638 |
| the line was on the move's side: took a second step | 564 | 598 | 480 |

**the dipole_60s line at the first step | trade leg up**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| the line stood at zero: one step only | 33 | 62 | 26 |
| the line stood at zero: took a second step | 25 | 29 | 24 |
| the line was against the move: one step only | 1,041 | 1,089 | 713 |
| the line was against the move: took a second step | 520 | 573 | 473 |
| the line was empty: one step only | none | 1 | 1 |
| the line was empty: took a second step | 1 | none | 1 |
| the line was on the move's side: one step only | 890 | 1,113 | 889 |
| the line was on the move's side: took a second step | 549 | 586 | 702 |

**the exhaustion_20s line at the first step | run of the best ask down**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| the line stood at zero: one step only | 131 | 138 | 147 |
| the line stood at zero: took a second step | 44 | 42 | 50 |
| the line was against the move: one step only | 2,464 | 2,899 | 2,783 |
| the line was against the move: took a second step | 651 | 619 | 814 |
| the line was empty: one step only | 92 | 92 | 133 |
| the line was empty: took a second step | 72 | 22 | 59 |
| the line was on the move's side: one step only | 2,674 | 2,884 | 2,195 |
| the line was on the move's side: took a second step | 712 | 687 | 751 |

**the exhaustion_20s line at the first step | run of the best ask up**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| the line stood at zero: one step only | 145 | 140 | 131 |
| the line stood at zero: took a second step | 54 | 56 | 46 |
| the line was against the move: one step only | 2,731 | 2,788 | 2,338 |
| the line was against the move: took a second step | 598 | 682 | 571 |
| the line was empty: one step only | 35 | 27 | 53 |
| the line was empty: took a second step | 9 | 3 | 10 |
| the line was on the move's side: one step only | 2,551 | 3,006 | 2,889 |
| the line was on the move's side: took a second step | 716 | 681 | 893 |

**the exhaustion_20s line at the first step | run of the best bid down**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| the line stood at zero: one step only | 152 | 178 | 144 |
| the line stood at zero: took a second step | 49 | 37 | 71 |
| the line was against the move: one step only | 2,485 | 2,826 | 2,992 |
| the line was against the move: took a second step | 595 | 566 | 808 |
| the line was empty: one step only | 30 | 28 | 71 |
| the line was empty: took a second step | 16 | 9 | 16 |
| the line was on the move's side: one step only | 2,631 | 3,022 | 2,510 |
| the line was on the move's side: took a second step | 708 | 724 | 794 |

**the exhaustion_20s line at the first step | run of the best bid up**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| the line stood at zero: one step only | 158 | 149 | 158 |
| the line stood at zero: took a second step | 39 | 45 | 48 |
| the line was against the move: one step only | 2,559 | 2,865 | 2,535 |
| the line was against the move: took a second step | 629 | 709 | 659 |
| the line was empty: one step only | 68 | 87 | 112 |
| the line was empty: took a second step | 41 | 34 | 54 |
| the line was on the move's side: one step only | 2,514 | 2,814 | 2,908 |
| the line was on the move's side: took a second step | 657 | 686 | 932 |

**the exhaustion_20s line at the first step | trade leg down**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| the line stood at zero: one step only | 69 | 77 | 63 |
| the line stood at zero: took a second step | 36 | 33 | 44 |
| the line was against the move: one step only | 943 | 1,244 | 928 |
| the line was against the move: took a second step | 508 | 523 | 620 |
| the line was empty: one step only | 3 | 1 | 3 |
| the line was empty: took a second step | 3 | 2 | 2 |
| the line was on the move's side: one step only | 899 | 993 | 658 |
| the line was on the move's side: took a second step | 598 | 580 | 512 |

**the exhaustion_20s line at the first step | trade leg up**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| the line stood at zero: one step only | 58 | 75 | 54 |
| the line stood at zero: took a second step | 41 | 36 | 29 |
| the line was against the move: one step only | 1,029 | 1,003 | 738 |
| the line was against the move: took a second step | 507 | 542 | 470 |
| the line was empty: one step only | 1 | 3 | 4 |
| the line was empty: took a second step | 1 | 3 | 6 |
| the line was on the move's side: one step only | 876 | 1,184 | 833 |
| the line was on the move's side: took a second step | 546 | 607 | 695 |

**the print against the quote | trade leg down**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| 1 steps in all: the best bid and the best offer both stood where they were | 1,121 | 1,466 | 834 |
| 1 steps in all: the best bid and the best offer were not both where they were | 793 | 849 | 818 |
| 2 steps in all: the best bid and the best offer both stood where they were | 60 | 79 | 78 |
| 2 steps in all: the best bid and the best offer were not both where they were | 646 | 677 | 599 |
| 3 steps in all: the best bid and the best offer both stood where they were | 2 | 2 | 1 |
| 3 steps in all: the best bid and the best offer were not both where they were | 253 | 227 | 270 |
| 4 steps in all: the best bid and the best offer were not both where they were | 100 | 89 | 116 |
| 5 steps in all: the best bid and the best offer were not both where they were | 43 | 35 | 59 |
| 6 steps in all: the best bid and the best offer were not both where they were | 19 | 21 | 28 |
| 7 steps in all: the best bid and the best offer were not both where they were | 13 | 6 | 16 |
| 8 steps in all: the best bid and the best offer were not both where they were | 4 | 2 | 3 |
| 9 steps in all: the best bid and the best offer were not both where they were | 1 | none | 1 |
| 10 steps in all: the best bid and the best offer were not both where they were | 2 | none | 3 |
| 11 steps in all: the best bid and the best offer were not both where they were | none | none | 1 |
| 12 steps in all: the best bid and the best offer were not both where they were | 1 | none | 1 |
| 14 steps in all: the best bid and the best offer were not both where they were | none | none | 1 |
| 15 steps in all: the best bid and the best offer were not both where they were | 1 | none | none |
| 19 steps in all: the best bid and the best offer were not both where they were | none | none | 1 |

**the print against the quote | trade leg up**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| 1 steps in all: the best bid and the best offer both stood where they were | 1,202 | 1,313 | 856 |
| 1 steps in all: the best bid and the best offer were not both where they were | 762 | 952 | 773 |
| 2 steps in all: the best bid and the best offer both stood where they were | 54 | 67 | 83 |
| 2 steps in all: the best bid and the best offer were not both where they were | 639 | 695 | 630 |
| 3 steps in all: the best bid and the best offer both stood where they were | 2 | 2 | none |
| 3 steps in all: the best bid and the best offer were not both where they were | 246 | 267 | 258 |
| 4 steps in all: the best bid and the best offer were not both where they were | 76 | 92 | 136 |
| 5 steps in all: the best bid and the best offer were not both where they were | 46 | 34 | 55 |
| 6 steps in all: the best bid and the best offer were not both where they were | 19 | 18 | 28 |
| 7 steps in all: the best bid and the best offer were not both where they were | 5 | 7 | 4 |
| 8 steps in all: the best bid and the best offer were not both where they were | 5 | 5 | 5 |
| 9 steps in all: the best bid and the best offer were not both where they were | 2 | 1 | none |
| 10 steps in all: the best bid and the best offer were not both where they were | 1 | none | 1 |

**what a move gave back | run of the best ask down**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| 1 steps in all, gave back +0.001 | 5,317 | 5,966 | 5,224 |
| 1 steps in all, gave back +0.002 | 38 | 43 | 32 |
| 1 steps in all, gave back +0.003 | 4 | 4 | 2 |
| 1 steps in all, gave back +0.004 | 2 | none | none |
| 2 steps in all, gave back +0.001 | 1,007 | 996 | 1,168 |
| 2 steps in all, gave back +0.002 | 14 | 10 | 9 |
| 2 steps in all, gave back +0.003 | 1 | none | none |
| 2 steps in all, gave back +0.005 | 1 | none | none |
| 2 steps in all, gave back +0.008 | 1 | none | none |
| 3 steps in all, gave back +0.001 | 310 | 257 | 327 |
| 3 steps in all, gave back +0.002 | 2 | 1 | 3 |
| 3 steps in all, gave back +0.004 | none | none | 1 |
| 4 steps in all, gave back +0.001 | 88 | 77 | 106 |
| 4 steps in all, gave back +0.002 | 4 | 1 | none |
| 5 steps in all, gave back +0.001 | 34 | 19 | 36 |
| 5 steps in all, gave back +0.002 | none | none | 2 |
| 6 steps in all, gave back +0.001 | 8 | 7 | 11 |
| 6 steps in all, gave back +0.002 | 1 | none | none |
| 7 steps in all, gave back +0.001 | 3 | 1 | 6 |
| 7 steps in all, gave back +0.003 | 1 | none | none |
| 8 steps in all, gave back +0.001 | 4 | 1 | 4 |
| 9 steps in all, gave back +0.001 | none | none | 1 |
| 10 steps in all, gave back +0.001 | none | none | none |

**what a move gave back | run of the best ask up**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| 1 steps in all, gave back -0.001 | 5,388 | 5,877 | 5,351 |
| 1 steps in all, gave back -0.002 | 61 | 75 | 58 |
| 1 steps in all, gave back -0.003 | 6 | 7 | 2 |
| 1 steps in all, gave back -0.004 | 6 | 1 | none |
| 1 steps in all, gave back -0.005 | 1 | none | none |
| 1 steps in all, gave back -0.007 | none | 1 | none |
| 2 steps in all, gave back -0.001 | 854 | 946 | 951 |
| 2 steps in all, gave back -0.002 | 15 | 29 | 13 |
| 2 steps in all, gave back -0.003 | 1 | 1 | none |
| 2 steps in all, gave back -0.004 | 1 | none | none |
| 2 steps in all, gave back -0.009 | 1 | none | none |
| 3 steps in all, gave back -0.001 | 333 | 294 | 335 |
| 3 steps in all, gave back -0.002 | 7 | 3 | none |
| 3 steps in all, gave back -0.003 | none | 5 | 2 |
| 3 steps in all, gave back -0.007 | 1 | none | none |
| 4 steps in all, gave back -0.001 | 89 | 90 | 113 |
| 4 steps in all, gave back -0.002 | 5 | 5 | 2 |
| 4 steps in all, gave back -0.004 | none | none | 1 |
| 5 steps in all, gave back -0.001 | 41 | 27 | 67 |
| 5 steps in all, gave back -0.002 | 1 | 3 | 2 |
| 6 steps in all, gave back -0.001 | 21 | 11 | 23 |
| 6 steps in all, gave back -0.002 | none | none | 2 |
| 6 steps in all, gave back -0.003 | none | none | none |
| 7 steps in all, gave back -0.001 | 4 | 4 | 5 |
| 7 steps in all, gave back -0.002 | none | 1 | none |
| 7 steps in all, gave back -0.003 | none | 1 | none |
| 8 steps in all, gave back -0.001 | 1 | none | 2 |
| 8 steps in all, gave back -0.002 | 1 | 1 | none |
| 9 steps in all, gave back -0.001 | 1 | none | 1 |
| 12 steps in all, gave back -0.001 | none | none | 1 |
| 14 steps in all, gave back -0.001 | none | 1 | none |

**what a move gave back | run of the best bid down**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| 1 steps in all, gave back +0.001 | 5,242 | 5,996 | 5,641 |
| 1 steps in all, gave back +0.002 | 51 | 55 | 69 |
| 1 steps in all, gave back +0.003 | 4 | 3 | 6 |
| 1 steps in all, gave back +0.004 | none | none | none |
| 1 steps in all, gave back +0.005 | none | none | 1 |
| 1 steps in all, gave back +0.006 | 1 | none | none |
| 2 steps in all, gave back +0.001 | 861 | 882 | 1,074 |
| 2 steps in all, gave back +0.002 | 17 | 17 | 29 |
| 2 steps in all, gave back +0.003 | 3 | 3 | 1 |
| 2 steps in all, gave back +0.005 | 1 | none | none |
| 3 steps in all, gave back +0.001 | 292 | 267 | 372 |
| 3 steps in all, gave back +0.002 | 3 | 4 | 5 |
| 3 steps in all, gave back +0.003 | 1 | 1 | none |
| 3 steps in all, gave back +0.004 | 1 | none | none |
| 4 steps in all, gave back +0.001 | 108 | 99 | 117 |
| 4 steps in all, gave back +0.002 | 5 | 5 | 6 |
| 4 steps in all, gave back +0.003 | 1 | none | none |
| 4 steps in all, gave back +0.004 | none | 1 | none |
| 5 steps in all, gave back +0.001 | 42 | 35 | 53 |
| 5 steps in all, gave back +0.002 | 3 | 2 | 2 |
| 5 steps in all, gave back +0.003 | 1 | none | none |
| 5 steps in all, gave back +0.004 | 1 | none | none |
| 6 steps in all, gave back +0.001 | 10 | 14 | 17 |
| 6 steps in all, gave back +0.002 | none | none | none |
| 7 steps in all, gave back +0.001 | 5 | 2 | 7 |
| 7 steps in all, gave back +0.002 | 3 | 2 | none |
| 8 steps in all, gave back +0.001 | 7 | none | 3 |
| 8 steps in all, gave back +0.002 | none | 1 | none |
| 8 steps in all, gave back +0.003 | 1 | none | none |
| 9 steps in all, gave back +0.001 | 1 | none | 2 |
| 9 steps in all, gave back +0.002 | none | none | none |
| 10 steps in all, gave back +0.001 | none | none | 1 |
| 12 steps in all, gave back +0.001 | 1 | 1 | none |

**what a move gave back | run of the best bid up**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| 1 steps in all, gave back -0.001 | 5,267 | 5,882 | 5,682 |
| 1 steps in all, gave back -0.002 | 28 | 33 | 31 |
| 1 steps in all, gave back -0.003 | 2 | none | none |
| 1 steps in all, gave back -0.004 | 1 | none | none |
| 1 steps in all, gave back -0.005 | 1 | none | none |
| 2 steps in all, gave back -0.001 | 930 | 1,058 | 1,172 |
| 2 steps in all, gave back -0.002 | 7 | 7 | 15 |
| 2 steps in all, gave back -0.003 | 1 | none | none |
| 2 steps in all, gave back -0.005 | none | 1 | none |
| 3 steps in all, gave back -0.001 | 301 | 300 | 344 |
| 3 steps in all, gave back -0.002 | 2 | 2 | 2 |
| 3 steps in all, gave back -0.003 | 1 | none | none |
| 3 steps in all, gave back -0.004 | 1 | none | none |
| 4 steps in all, gave back -0.001 | 76 | 79 | 107 |
| 4 steps in all, gave back -0.002 | 1 | none | none |
| 5 steps in all, gave back -0.001 | 31 | 21 | 34 |
| 6 steps in all, gave back -0.001 | 7 | 4 | 13 |
| 6 steps in all, gave back -0.002 | 1 | none | none |
| 6 steps in all, gave back -0.003 | 1 | none | none |
| 7 steps in all, gave back -0.001 | 2 | none | 6 |
| 8 steps in all, gave back -0.001 | 2 | 1 | none |
| 9 steps in all, gave back -0.001 | 1 | none | none |
| 11 steps in all, gave back -0.001 | 1 | none | none |
| 12 steps in all, gave back -0.001 | none | 1 | none |

**what a move gave back | trade leg down**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| 1 steps in all, gave back +0.001 | 1,816 | 2,207 | 1,540 |
| 1 steps in all, gave back +0.002 | 95 | 106 | 109 |
| 1 steps in all, gave back +0.003 | 2 | 2 | 2 |
| 1 steps in all, gave back +0.005 | none | none | 1 |
| 1 steps in all, gave back +0.024 | 1 | none | none |
| 2 steps in all, gave back +0.001 | 645 | 712 | 628 |
| 2 steps in all, gave back +0.002 | 56 | 44 | 48 |
| 2 steps in all, gave back +0.003 | 4 | none | 1 |
| 2 steps in all, gave back +0.005 | 1 | none | none |
| 3 steps in all, gave back +0.001 | 231 | 213 | 251 |
| 3 steps in all, gave back +0.002 | 23 | 15 | 19 |
| 3 steps in all, gave back +0.003 | 1 | 1 | 1 |
| 4 steps in all, gave back +0.001 | 86 | 83 | 103 |
| 4 steps in all, gave back +0.002 | 7 | 5 | 12 |
| 4 steps in all, gave back +0.003 | 6 | 1 | 1 |
| 4 steps in all, gave back +0.004 | 1 | none | none |
| 5 steps in all, gave back +0.001 | 40 | 30 | 53 |
| 5 steps in all, gave back +0.002 | 2 | 4 | 5 |
| 5 steps in all, gave back +0.003 | 1 | 1 | 1 |
| 6 steps in all, gave back +0.001 | 16 | 20 | 27 |
| 6 steps in all, gave back +0.002 | 3 | 1 | none |
| 6 steps in all, gave back +0.004 | none | none | 1 |
| 7 steps in all, gave back +0.001 | 11 | 5 | 15 |
| 7 steps in all, gave back +0.002 | 1 | 1 | none |
| 7 steps in all, gave back +0.003 | 1 | none | 1 |
| 8 steps in all, gave back +0.001 | 4 | 2 | 2 |
| 8 steps in all, gave back +0.002 | none | none | 1 |
| 9 steps in all, gave back +0.001 | 1 | none | 1 |
| 9 steps in all, gave back +0.002 | none | none | none |
| 10 steps in all, gave back +0.001 | 2 | none | 1 |
| 10 steps in all, gave back +0.002 | none | none | 1 |
| 10 steps in all, gave back +0.003 | none | none | 1 |
| 11 steps in all, gave back +0.001 | none | none | 1 |
| 12 steps in all, gave back +0.001 | 1 | none | 1 |
| 14 steps in all, gave back +0.001 | none | none | 1 |
| 15 steps in all, gave back +0.001 | 1 | none | none |
| 19 steps in all, gave back +0.001 | none | none | 1 |

**what a move gave back | trade leg up**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| 1 steps in all, gave back -0.001 | 1,851 | 2,172 | 1,539 |
| 1 steps in all, gave back -0.002 | 105 | 90 | 84 |
| 1 steps in all, gave back -0.003 | 5 | 3 | 5 |
| 1 steps in all, gave back -0.004 | 2 | none | 1 |
| 1 steps in all, gave back -0.006 | 1 | none | none |
| 2 steps in all, gave back -0.001 | 642 | 713 | 663 |
| 2 steps in all, gave back -0.002 | 45 | 47 | 50 |
| 2 steps in all, gave back -0.003 | 4 | 1 | none |
| 2 steps in all, gave back -0.004 | 2 | 1 | none |
| 3 steps in all, gave back -0.001 | 235 | 251 | 236 |
| 3 steps in all, gave back -0.002 | 10 | 17 | 21 |
| 3 steps in all, gave back -0.003 | 2 | 1 | 1 |
| 3 steps in all, gave back -0.005 | 1 | none | none |
| 4 steps in all, gave back -0.001 | 73 | 82 | 124 |
| 4 steps in all, gave back -0.002 | 3 | 9 | 11 |
| 4 steps in all, gave back -0.003 | none | 1 | 1 |
| 5 steps in all, gave back -0.001 | 41 | 31 | 54 |
| 5 steps in all, gave back -0.002 | 5 | 3 | 1 |
| 5 steps in all, gave back -0.003 | none | none | none |
| 6 steps in all, gave back -0.001 | 17 | 15 | 27 |
| 6 steps in all, gave back -0.002 | 1 | 1 | none |
| 6 steps in all, gave back -0.003 | 1 | 1 | none |
| 6 steps in all, gave back -0.004 | none | 1 | none |
| 6 steps in all, gave back -0.005 | none | none | 1 |
| 7 steps in all, gave back -0.001 | 5 | 4 | 4 |
| 7 steps in all, gave back -0.002 | none | 3 | none |
| 8 steps in all, gave back -0.001 | 4 | 5 | 5 |
| 8 steps in all, gave back -0.002 | 1 | none | none |
| 9 steps in all, gave back -0.001 | 2 | 1 | none |
| 9 steps in all, gave back -0.003 | none | none | none |
| 10 steps in all, gave back -0.001 | 1 | none | 1 |

**what came first after a hump began | buy, began on: a trade was received**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| a step of the best bid | 145 | 154 | 155 |
| a step of the best offer | 534 | 452 | 509 |
| a trade on the hump's side | 438 | 496 | 403 |
| a trade on the other side | 80 | 109 | 85 |

**what came first after a hump began | buy, began on: trades left the span at a moment with no tick**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| a step of the best bid | 127 | 172 | 128 |
| a step of the best offer | 146 | 110 | 131 |
| a trade on the hump's side | 433 | 424 | 317 |
| a trade on the other side | 404 | 404 | 328 |

**what came first after a hump began | sell, began on: a trade was received**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| a step of the best bid | 521 | 537 | 551 |
| a step of the best offer | 70 | 81 | 81 |
| a trade on the hump's side | 442 | 490 | 357 |
| a trade on the other side | 96 | 97 | 51 |

**what came first after a hump began | sell, began on: trades left the span at a moment with no tick**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| a step of the best bid | 115 | 149 | 150 |
| a step of the best offer | 114 | 108 | 171 |
| a trade on the hump's side | 412 | 386 | 367 |
| a trade on the other side | 382 | 410 | 318 |


### B. The tables of the seven findings (from `RESEARCH_PAPER_20261123.md`)

**How to read it**

**What was found**

1. MOST MOVES ARE OVER AT THE MOMENT THEY CAN FIRST BE KNOWN.

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| Runs of the quote that ended | 27,010 | 29,545 | 28,675 |
| ... one step only | 21,420 | 23,943 | 22,099 |
| ... two steps | 3,716 | 3,950 | 4,432 |
| ... three or more | 1,874 | 1,652 | 2,144 |
| Trade legs that ended | 6,118 | 6,906 | 5,659 |
| ... one step only | 3,878 | 4,580 | 3,281 |
| ... two steps | 1,399 | 1,518 | 1,390 |
| ... three or more | 841 | 808 | 988 |

2. A ONE-STEP TRADE LEG IS MOSTLY THE PRINT BOUNCING BETWEEN BID AND OFFER. Trade legs at whose end the best bid and the best offer both stood where they were at the leg's first trade:

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| One-step legs | 2,323 of 3,878 | 2,779 of 4,580 | 1,690 of 3,281 |
| Two-step legs | 114 of 1,399 | 146 of 1,518 | 161 of 1,390 |
| Three or more | 4 of 841 | 4 of 808 | 1 of 988 |

3. WHERE THE EXHAUSTION LINE STANDS AT A MOVE'S FIRST STEP SAYS LITTLE ABOUT WHETHER A RUN OF THE QUOTE GOES ON, AND SOMEWHAT MORE FOR A TRADE LEG. Moves that took a second step, the line on the move's side ("with") against the line against it:

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| Best offer up, with | 716 of 3,267 | 681 of 3,687 | 893 of 3,782 |
| Best offer up, against | 598 of 3,329 | 682 of 3,470 | 571 of 2,909 |
| Best offer down, with | 712 of 3,386 | 687 of 3,571 | 751 of 2,946 |
| Best offer down, against | 651 of 3,115 | 619 of 3,518 | 814 of 3,597 |
| Best bid up, with | 657 of 3,171 | 686 of 3,500 | 932 of 3,840 |
| Best bid up, against | 629 of 3,188 | 709 of 3,574 | 659 of 3,194 |
| Best bid down, with | 708 of 3,339 | 724 of 3,746 | 794 of 3,304 |
| Best bid down, against | 595 of 3,080 | 566 of 3,392 | 808 of 3,800 |
| Trade leg up, with | 546 of 1,422 | 607 of 1,791 | 695 of 1,528 |
| Trade leg up, against | 507 of 1,536 | 542 of 1,545 | 470 of 1,208 |
| Trade leg down, with | 598 of 1,497 | 580 of 1,573 | 512 of 1,170 |
| Trade leg down, against | 508 of 1,451 | 523 of 1,767 | 620 of 1,548 |

4. A LEVEL THAT WAS EATEN LEADS ON MORE OFTEN THAN A LEVEL THAT WAS ONLY PULLED. Runs of the quote that took a second step, by what became of the orders at the first level, and how many then took a third step:

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| Offer up, every order filled | 53 of 123 | 39 of 150 | 91 of 228 |
| Offer up, some filled, some pulled | 362 of 959 | 368 of 1,099 | 419 of 1,097 |
| Offer up, every order pulled | 63 of 212 | 20 of 101 | 24 of 135 |
| Bid down, every order filled | 60 of 135 | 51 of 149 | 60 of 173 |
| Bid down, some filled, some pulled | 383 of 1,060 | 321 of 947 | 461 of 1,245 |
| Bid down, every order pulled | 37 of 144 | 26 of 126 | 43 of 196 |

5. ABOUT THREE HUMPS IN TEN ARE MADE BY THE 20-SECOND SPAN, NOT BY THE MARKET.

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| Began on a trade | 2,326 | 2,416 | 2,192 |
| Began as old trades left, no trade inside at all | 1,324 | 1,290 | 1,148 |
| Began as old trades left, trades came later | 809 | 873 | 763 |

6. WHAT COMES FIRST AFTER A HUMP BEGINS.

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| Began on a trade: the quote it was hitting stepped | 1,055 | 989 | 1,060 |
| Began on a trade: another trade on its side | 880 | 986 | 760 |
| Began on a trade: the other quote stepped | 215 | 235 | 236 |
| Began on a trade: a trade on the other side | 176 | 206 | 136 |
| Began as old trades left: a trade on its side | 845 | 810 | 684 |
| Began as old trades left: a trade on the other side | 786 | 814 | 646 |

7. THE INFORMATION MEASURE (Codex's measure: the crypto information dipole operator on twenty one-second pieces counted back from each read of the exhaustion line). Its first figure equals the stored exhaustion line at every read. Where all the trading of the 20 seconds is on one side its ratio is made by the division.

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| Reads with figures | 70,393 | 77,645 | 60,608 |
| Nothing traded in the 20 seconds | 827 | 809 | 817 |
| All trading on one side (ratio made by the division) | 4,594 | 4,869 | 4,360 |
| Reads standing on one piece of twenty | 3,750 | 3,611 | 3,699 |
| Reads standing on two pieces | 5,068 | 4,856 | 4,627 |

**What was not found, and what is not answered**

**One fault found and corrected**

**Where it is stored**


### C. The tables behind each rule's evidence (from `strategy-20261123-claude/EVIDENCE.md`)

**How to read it**

**CL01. The eaten level: with the run. CL02. The abandoned level: not followed**

**Runs of the quote that took a second step, by what became of the orders at the first level, and whether a third step followed**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| Best offer up, every order filled: took a third step | 53 | 39 | 91 |
| Best offer up, every order filled: two steps only | 70 | 111 | 137 |
| Best offer up, some filled, some pulled: took a third step | 362 | 368 | 419 |
| Best offer up, some filled, some pulled: two steps only | 597 | 731 | 678 |
| Best offer up, every order pulled: took a third step | 63 | 20 | 24 |
| Best offer up, every order pulled: two steps only | 149 | 81 | 111 |
| Best bid down, every order filled: took a third step | 60 | 51 | 60 |
| Best bid down, every order filled: two steps only | 75 | 98 | 113 |
| Best bid down, some filled, some pulled: took a third step | 383 | 321 | 461 |
| Best bid down, some filled, some pulled: two steps only | 677 | 626 | 784 |
| Best bid down, every order pulled: took a third step | 37 | 26 | 43 |
| Best bid down, every order pulled: two steps only | 107 | 100 | 153 |

**The same runs: how many, how many took a third step, how many took a fifth step**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| Best offer up, every order filled: moves | 123 | 150 | 228 |
| Best offer up, every order filled: took a third step | 53 | 39 | 91 |
| Best offer up, every order filled: took a fifth step | 10 | 3 | 17 |
| Best offer up, some filled, some pulled: moves | 959 | 1,099 | 1,097 |
| Best offer up, some filled, some pulled: took a third step | 362 | 368 | 419 |
| Best offer up, some filled, some pulled: took a fifth step | 45 | 42 | 81 |
| Best offer up, every order pulled: moves | 212 | 101 | 135 |
| Best offer up, every order pulled: took a third step | 63 | 20 | 24 |
| Best offer up, every order pulled: took a fifth step | 12 | 3 | 2 |
| Best bid down, every order filled: moves | 135 | 149 | 173 |
| Best bid down, every order filled: took a third step | 60 | 51 | 60 |
| Best bid down, every order filled: took a fifth step | 8 | 10 | 8 |
| Best bid down, some filled, some pulled: moves | 1,060 | 947 | 1,245 |
| Best bid down, some filled, some pulled: took a third step | 383 | 321 | 461 |
| Best bid down, some filled, some pulled: took a fifth step | 61 | 42 | 68 |
| Best bid down, every order pulled: moves | 144 | 126 | 196 |
| Best bid down, every order pulled: took a third step | 37 | 26 | 43 |
| Best bid down, every order pulled: took a fifth step | 6 | 0 | 9 |

**Best offer down and best bid up: the same read**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| Best offer down, every order filled: took a third step | 84 | 70 | 82 |
| Best offer down, every order filled: two steps only | 222 | 193 | 210 |
| Best offer down, some filled, some pulled: took a third step | none | none | none |
| Best offer down, some filled, some pulled: two steps only | none | none | none |
| Best offer down, every order pulled: took a third step | 59 | 43 | 74 |
| Best offer down, every order pulled: two steps only | 146 | 164 | 179 |
| Best bid up, every order filled: took a third step | 76 | 89 | 84 |
| Best bid up, every order filled: two steps only | 187 | 229 | 177 |
| Best bid up, some filled, some pulled: took a third step | none | none | none |
| Best bid up, some filled, some pulled: two steps only | none | none | none |
| Best bid up, every order pulled: took a third step | 65 | 53 | 73 |
| Best bid up, every order pulled: two steps only | 139 | 136 | 161 |

**CL03. The first step made by a fill. CL04. A level that has only been eaten, before it gives. CL09 (v2). The first step made by a cancel**

**Runs of the best offer up and of the best bid down, by how many steps they made in all**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| Best offer up: 1 step in all | 5,462 | 5,961 | 5,411 |
| Best offer up: 2 steps in all | 872 | 976 | 964 |
| Best offer up: 3 steps in all | 341 | 302 | 337 |
| Best offer up: 4 steps in all | 94 | 95 | 116 |
| Best offer up: 5 steps in all | 42 | 30 | 69 |
| Best bid down: 1 step in all | 5,298 | 6,054 | 5,717 |
| Best bid down: 2 steps in all | 882 | 902 | 1,104 |
| Best bid down: 3 steps in all | 297 | 272 | 377 |
| Best bid down: 4 steps in all | 114 | 105 | 123 |
| Best bid down: 5 steps in all | 47 | 37 | 55 |

**CL05. A first step with the exhaustion line on its side (v2: trade legs only)**

**Moves by where the exhaustion line stood at their first step, and whether they took a second step**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| Best offer up, line on its side: took a second step | 716 | 681 | 893 |
| Best offer up, line on its side: one step only | 2,551 | 3,006 | 2,889 |
| Best offer up, line against it: took a second step | 598 | 682 | 571 |
| Best offer up, line against it: one step only | 2,731 | 2,788 | 2,338 |
| Best offer down, line on its side: took a second step | 712 | 687 | 751 |
| Best offer down, line on its side: one step only | 2,674 | 2,884 | 2,195 |
| Best offer down, line against it: took a second step | 651 | 619 | 814 |
| Best offer down, line against it: one step only | 2,464 | 2,899 | 2,783 |
| Best bid up, line on its side: took a second step | 657 | 686 | 932 |
| Best bid up, line on its side: one step only | 2,514 | 2,814 | 2,908 |
| Best bid up, line against it: took a second step | 629 | 709 | 659 |
| Best bid up, line against it: one step only | 2,559 | 2,865 | 2,535 |
| Best bid down, line on its side: took a second step | 708 | 724 | 794 |
| Best bid down, line on its side: one step only | 2,631 | 3,022 | 2,510 |
| Best bid down, line against it: took a second step | 595 | 566 | 808 |
| Best bid down, line against it: one step only | 2,485 | 2,826 | 2,992 |
| Trade leg up, line on its side: took a second step | 546 | 607 | 695 |
| Trade leg up, line on its side: one step only | 876 | 1,184 | 833 |
| Trade leg up, line against it: took a second step | 507 | 542 | 470 |
| Trade leg up, line against it: one step only | 1,029 | 1,003 | 738 |
| Trade leg down, line on its side: took a second step | 598 | 580 | 512 |
| Trade leg down, line on its side: one step only | 899 | 993 | 658 |
| Trade leg down, line against it: took a second step | 508 | 523 | 620 |
| Trade leg down, line against it: one step only | 943 | 1,244 | 928 |

**Trade legs: where both quotes stood at the leg's END against the leg's first trade**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| Trade leg up, 1 step: both quotes where they were | 1,202 | 1,313 | 856 |
| Trade leg up, 1 step: not both where they were | 762 | 952 | 773 |
| Trade leg up, 2 steps: both quotes where they were | 54 | 67 | 83 |
| Trade leg up, 2 steps: not both where they were | 639 | 695 | 630 |
| Trade leg down, 1 step: both quotes where they were | 1,121 | 1,466 | 834 |
| Trade leg down, 1 step: not both where they were | 793 | 849 | 818 |
| Trade leg down, 2 steps: both quotes where they were | 60 | 79 | 78 |
| Trade leg down, 2 steps: not both where they were | 646 | 677 | 599 |

**CL06. Both quotes have stepped the same way**

**How often the quote was touched or crossed (no stance is taken then)**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| Ticks with the book crossed | 1,858 | 2,084 | 1,886 |
| Times the quote touched or crossed | 587 | 636 | 553 |
| Runs of the best bid started | 13,332 | 14,780 | 14,813 |
| Runs of the best offer started | 13,680 | 14,767 | 13,864 |

**CL07. Fresh trading on the dipole's side. CL08. Fresh trading against the dipole. Rule 6 of all fifteen (v1's CL09): a change of side made by the span**

**Humps of the exhaustion line, by how they began**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| Humps in all | 4,459 | 4,579 | 4,103 |
| Buy hump, began on a trade | 1,197 | 1,211 | 1,152 |
| Sell hump, began on a trade | 1,129 | 1,205 | 1,040 |
| Buy hump, began as old trades left, no trade inside | 695 | 664 | 521 |
| Sell hump, began as old trades left, no trade inside | 629 | 626 | 627 |
| Buy hump, began as old trades left, trades came later | 415 | 446 | 384 |
| Sell hump, began as old trades left, trades came later | 394 | 427 | 379 |
| Humps holding one trade | 881 | 928 | 827 |

**What came first after a hump that began ON A TRADE (CL07 and CL08 together: not yet split by the dipole)**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| buy hump: a step of the best offer (the quote it hits) | 534 | 452 | 509 |
| buy hump: a trade on its side | 438 | 496 | 403 |
| buy hump: a step of the best bid (the other quote) | 145 | 154 | 155 |
| buy hump: a trade on the other side | 80 | 109 | 85 |
| sell hump: a step of the best bid (the quote it hits) | 521 | 537 | 551 |
| sell hump: a trade on its side | 442 | 490 | 357 |
| sell hump: a step of the best offer (the other quote) | 70 | 81 | 81 |
| sell hump: a trade on the other side | 96 | 97 | 51 |

**What came first after a hump that began AS OLD TRADES LEFT (rule 6; v1's CL09)**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| buy hump: a step of the best offer (the quote it hits) | 146 | 110 | 131 |
| buy hump: a trade on its side | 433 | 424 | 317 |
| buy hump: a step of the best bid (the other quote) | 127 | 172 | 128 |
| buy hump: a trade on the other side | 404 | 404 | 328 |
| sell hump: a step of the best bid (the quote it hits) | 115 | 149 | 150 |
| sell hump: a trade on its side | 412 | 386 | 367 |
| sell hump: a step of the best offer (the other quote) | 114 | 108 | 171 |
| sell hump: a trade on the other side | 382 | 410 | 318 |

**CL10 and CL11. The price runs against the dipole (with the price; against the price)**

**Runs of the quote by where the dipole line stood at their FIRST step, and whether they took a second step**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| Best offer up, line on its side: took a second step | 715 | 651 | 903 |
| Best offer up, line on its side: one step only | 2,508 | 2,892 | 3,063 |
| Best offer up, line against it: took a second step | 621 | 730 | 584 |
| Best offer up, line against it: one step only | 2,838 | 2,969 | 2,220 |
| Best offer down, line on its side: took a second step | 722 | 723 | 693 |
| Best offer down, line on its side: one step only | 2,743 | 3,039 | 2,104 |
| Best offer down, line against it: took a second step | 694 | 617 | 916 |
| Best offer down, line against it: one step only | 2,487 | 2,862 | 2,995 |
| Best bid up, line on its side: took a second step | 680 | 661 | 975 |
| Best bid up, line on its side: one step only | 2,569 | 2,832 | 3,250 |
| Best bid up, line against it: took a second step | 639 | 771 | 665 |
| Best bid up, line against it: one step only | 2,623 | 2,943 | 2,339 |
| Best bid down, line on its side: took a second step | 690 | 738 | 730 |
| Best bid down, line on its side: one step only | 2,636 | 3,038 | 2,299 |
| Best bid down, line against it: took a second step | 634 | 571 | 911 |
| Best bid down, line against it: one step only | 2,554 | 2,886 | 3,303 |

**CL12. The reloaded level**

**Filled orders with size put back, by what the order's row says happened**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| Stayed (same place in line) | 1,232 | 1,195 | 976 |
| Lost its place: size raised | 321 | 223 | 270 |
| Lost its place: price changed | 126 | 116 | 107 |
| Shrank by fill | 60 | 60 | 47 |
| Left by fill | 121 | 133 | 122 |
| Orders with size put back | 383 | 404 | 357 |
| Most times on one order | 70 | 66 | 99 |

**CL13. Paying up through more than one level**

**Trade events**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| Exchange events holding a trade | 37,238 | 40,517 | 32,728 |
| Most price levels filled in one event | 13 | 7 | 6 |

**CL14. The other side arrives at the top step of a run**

**Runs of trades on one side, by where their last trade sat in a move of the quote**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| At the END of a move: how many | 1,837 | 1,876 | 1,900 |
| At the END: pushing with the move | 506 | 522 | 556 |
| At the END: the side pushed into was the thinner at the best price | 1,345 | 1,361 | 1,338 |
| IN BETWEEN: how many | 1,339 | 1,241 | 1,310 |
| IN BETWEEN: pushing with the move | 854 | 825 | 912 |
| IN BETWEEN: the side pushed into was the thinner | 846 | 782 | 835 |
| At the BEGINNING: how many | 2,599 | 2,869 | 2,429 |
| At the BEGINNING: pushing with the move | 1,681 | 1,889 | 1,656 |
| At the BEGINNING: the side pushed into was the thinner | 1,707 | 1,829 | 1,543 |
| A ONE-STEP move: how many | 5,792 | 6,698 | 4,762 |
| A ONE-STEP move: pushing with the move | 1,252 | 1,422 | 891 |
| A ONE-STEP move: the side pushed into was the thinner | 4,614 | 5,340 | 3,755 |

**CL15. The step back and the return**

**Runs of two and of three steps: what the first step back was**

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| Best offer up, 2 steps: gave back one tick | 854 | 946 | 951 |
| Best offer up, 2 steps in all | 872 | 976 | 964 |
| Best offer up, 3 steps: gave back one tick | 333 | 294 | 335 |
| Best offer up, 3 steps in all | 341 | 302 | 337 |
| Best bid down, 2 steps: gave back one tick | 861 | 882 | 1,074 |
| Best bid down, 2 steps in all | 882 | 902 | 1,104 |
| Best bid down, 3 steps: gave back one tick | 292 | 267 | 372 |
| Best bid down, 3 steps in all | 297 | 272 | 377 |


### D. What the 32 rules do through a whole trade day (entry R-02; from the daily files, `afterwards/rules-coverage/research-rules-coverage-<trade day>.csv` and `...-trades-<trade day>.csv`; copied by script on 2026-12-01, no figure changed)

Each cell: 2023-10-02 | 2023-10-03 | 2023-10-17. A rule with no line on a trade day shows `none`.

| rule | fires in the trade day | fires while a historic trade is open | on the trade's side | on the other side | at a trade's own start tick | fires with no historic trade open |
|---|---|---|---|---|---|---|
| CL01 | 257 \| 298 \| 399 | 184 \| 239 \| 275 | 74 \| 106 \| 117 | 110 \| 133 \| 158 | 0 \| 0 \| 0 | 73 \| 59 \| 124 |
| CL02 | 359 \| 235 \| 346 | 195 \| 136 \| 235 | 112 \| 72 \| 134 | 83 \| 64 \| 101 | 0 \| 0 \| 0 | 164 \| 99 \| 111 |
| CL03 | 8,651 \| 9,651 \| 8,302 | 7,082 \| 8,089 \| 6,787 | 2,831 \| 3,309 \| 2,746 | 4,251 \| 4,780 \| 4,041 | 0 \| 0 \| 0 | 1,569 \| 1,562 \| 1,515 |
| CL04 | 1,067 \| 1,161 \| 959 | 882 \| 991 \| 757 | 359 \| 394 \| 325 | 523 \| 597 \| 432 | 0 \| 0 \| 0 | 185 \| 170 \| 202 |
| CL05 | 1,259 \| 1,532 \| 1,341 | 950 \| 1,226 \| 1,021 | 483 \| 629 \| 541 | 467 \| 597 \| 480 | 0 \| 0 \| 0 | 309 \| 306 \| 320 |
| CL06 | 8,650 \| 9,200 \| 8,919 | 6,928 \| 7,582 \| 7,022 | 2,865 \| 3,194 \| 2,964 | 4,063 \| 4,388 \| 4,058 | 0 \| 0 \| 0 | 1,722 \| 1,618 \| 1,897 |
| CL07 | 921 \| 986 \| 889 | 611 \| 612 \| 570 | 200 \| 183 \| 145 | 411 \| 429 \| 425 | 0 \| 0 \| 0 | 310 \| 374 \| 319 |
| CL08 | 639 \| 652 \| 616 | 428 \| 438 \| 398 | 199 \| 175 \| 175 | 229 \| 263 \| 223 | 0 \| 0 \| 0 | 211 \| 214 \| 218 |
| CL09 | 4,118 \| 4,249 \| 4,908 | 3,165 \| 3,441 \| 3,782 | 1,656 \| 1,759 \| 1,859 | 1,509 \| 1,682 \| 1,923 | 0 \| 0 \| 0 | 953 \| 808 \| 1,126 |
| CL10 | 1,984 \| 2,027 \| 2,473 | 1,620 \| 1,710 \| 2,037 | 642 \| 677 \| 862 | 978 \| 1,033 \| 1,175 | 0 \| 0 \| 0 | 364 \| 317 \| 436 |
| CL11 | 1,976 \| 2,023 \| 2,467 | 1,613 \| 1,707 \| 2,033 | 973 \| 1,031 \| 1,172 | 640 \| 676 \| 861 | 0 \| 0 \| 0 | 363 \| 316 \| 434 |
| CL12 | 288 \| 281 \| 260 | 237 \| 239 \| 216 | 152 \| 146 \| 139 | 85 \| 93 \| 77 | 0 \| 0 \| 0 | 51 \| 42 \| 44 |
| CL13 | 454 \| 499 \| 530 | 370 \| 417 \| 429 | 144 \| 174 \| 188 | 226 \| 243 \| 241 | 0 \| 0 \| 0 | 84 \| 82 \| 101 |
| CL14 | 5,646 \| 5,942 \| 4,700 | 4,829 \| 5,126 \| 3,924 | 1,826 \| 1,934 \| 1,496 | 3,003 \| 3,192 \| 2,428 | 0 \| 0 \| 0 | 817 \| 816 \| 776 |
| CL15 | 4,085 \| 4,266 \| 4,750 | 3,227 \| 3,511 \| 3,726 | 1,826 \| 2,049 \| 2,090 | 1,401 \| 1,462 \| 1,636 | 0 \| 0 \| 0 | 858 \| 755 \| 1,024 |
| CL16 | 611 \| 524 \| 925 | 509 \| 447 \| 734 | 226 \| 209 \| 304 | 283 \| 238 \| 430 | 0 \| 0 \| 0 | 102 \| 77 \| 191 |
| CL17 | 1,434 \| 1,222 \| 1,743 | 1,221 \| 1,032 \| 1,407 | 580 \| 485 \| 648 | 641 \| 547 \| 759 | 0 \| 0 \| 0 | 213 \| 190 \| 336 |
| CX01 | 5 \| 1 \| 3 | 1 \| 1 \| 1 | 1 \| 0 \| 0 | 0 \| 1 \| 1 | 0 \| 1 \| 0 | 4 \| 0 \| 2 |
| CX02 | 2 \| 4 \| 4 | 1 \| 0 \| 1 | 0 \| 0 \| 1 | 1 \| 0 \| 0 | 0 \| 0 \| 0 | 1 \| 4 \| 3 |
| CX03 | 2 \| 2 \| 2 | 0 \| 0 \| 0 | 0 \| 0 \| 0 | 0 \| 0 \| 0 | 0 \| 0 \| 0 | 2 \| 2 \| 2 |
| CX04 | 1 \| 2 \| 1 | 1 \| 1 \| 0 | 0 \| 0 \| 0 | 1 \| 1 \| 0 | 0 \| 0 \| 0 | 0 \| 1 \| 1 |
| CX05 | 21 \| 15 \| 30 | 15 \| 13 \| 24 | 8 \| 9 \| 11 | 7 \| 4 \| 13 | 1 \| 1 \| 3 | 6 \| 2 \| 6 |
| CX06 | 21 \| 46 \| 27 | 17 \| 42 \| 20 | 9 \| 23 \| 12 | 8 \| 19 \| 8 | 1 \| 2 \| 1 | 4 \| 4 \| 7 |
| CX07 | 138 \| 25 \| 81 | 106 \| 6 \| 72 | 40 \| 0 \| 38 | 66 \| 6 \| 34 | 2 \| 0 \| 2 | 32 \| 19 \| 9 |
| CX08 | 1 \| 299 \| 30 | 0 \| 264 \| 21 | 0 \| 97 \| 10 | 0 \| 167 \| 11 | 0 \| 3 \| 0 | 1 \| 35 \| 9 |
| CX09 | 4 \| 2 \| 7 | 2 \| 1 \| 5 | 0 \| 0 \| 1 | 2 \| 1 \| 4 | 1 \| 0 \| 0 | 2 \| 1 \| 2 |
| CX10 | 7 \| 5 \| 5 | 5 \| 4 \| 4 | 3 \| 1 \| 1 | 2 \| 3 \| 3 | 2 \| 0 \| 0 | 2 \| 1 \| 1 |
| CX11 | 247 \| 272 \| 298 | 212 \| 232 \| 250 | 135 \| 140 \| 148 | 77 \| 92 \| 102 | 35 \| 38 \| 31 | 35 \| 40 \| 48 |
| CX12 | 245 \| 254 \| 227 | 212 \| 214 \| 195 | 130 \| 129 \| 120 | 82 \| 85 \| 75 | 30 \| 26 \| 35 | 33 \| 40 \| 32 |
| CX13 | 611 \| 568 \| 339 | 539 \| 501 \| 303 | 193 \| 173 \| 119 | 346 \| 328 \| 184 | 41 \| 38 \| 26 | 72 \| 67 \| 36 |
| CX14 | 514 \| 651 \| 564 | 453 \| 591 \| 473 | 157 \| 206 \| 194 | 296 \| 385 \| 279 | 42 \| 43 \| 45 | 61 \| 60 \| 91 |
| CX15 | 2 \| 1 \| 1 | 0 \| 1 \| 0 | 0 \| 0 \| 0 | 0 \| 1 \| 0 | 0 \| 0 \| 0 | 2 \| 0 \| 1 |
| all 32 | 44,220 \| 46,895 \| 46,146 | 35,615 \| 38,814 \| 36,722 | 15,824 \| 17,304 \| 16,560 | 19,791 \| 21,510 \| 20,162 | 155 \| 152 \| 143 | 8,605 \| 8,081 \| 9,424 |

The historic trades by how many fires fall in their run:

| | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---:|---:|---:|
| no fire | 27 | 32 | 26 |
| 1 to 3 | 231 | 240 | 215 |
| 4 or more | 1,536 | 1,623 | 1,431 |
| historic trades in all | 1,794 | 1,895 | 1,672 |

## OWED (what is still to be copied into this file so that no other file is read for a result)

- The whole tables of the thirty-fifth to thirty-seventh sessions that an entry above names by its lines only: S-06 (the step-line tables of the three trade days), D-01 (every first-depth and second-depth group of the six pairs), H-02, H-04, H-05, H-07 and H-13 (the downs and the other marks beside the ups given), X-05. Their stored tables are in the daily files' `afterwards/` folders; the figures are copied here from those tables, not from the decisions file's prose.
- The sessions of the decisions file before the thirty-fifth: read for findings and open questions, entered under their jobs (section 9).
- A check that fails when a finding recorded in the decisions file names no entry of this file.
- This file read into the graph, so the text built for a research task comes from it.
