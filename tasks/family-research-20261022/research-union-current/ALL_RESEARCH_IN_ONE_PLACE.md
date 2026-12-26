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
- D-08 (START, DIRECTION; a layer to stack, never a lone signal) THE NATURAL GAS LOOK-AHEAD, COUNTED FRESH: THE READINGS LEAN WITH THE QUOTE'S NEXT MOVE FOR MILLISECONDS
  TO TENTHS OF A SECOND, AND NO SINGLE LOOK-AHEAD TIME STANDS IN IT (2026-12-26, forty-fifth session; answers N-24; his go: "Take recommendations and you have my go").
  HIS WORDS ON HOW IT IS USED (2026-12-26, on being told what it shows): "But it doesn't have to be a lone signal. Stacking this with other things is huge. And that goes
  for everything that we discover. These aren't this or that, they are this and that. Make sense? They are just additional layers that we use". SO IT IS ENTERED AS A
  LAYER: what a reading says for the next fraction of a second is laid ON the other pieces (the starts and bails of BS-06, the two lines, D-01), never read in their
  place. NOTHING WAS CARRIED IN: no span, lag or cut-off of an earlier count (the crypto work, an older handoff, a remembered figure) is in the program, in the distances
  or in how anything is said here, and none was laid beside the result. HOW IT WAS COUNTED: the crypto STEPS only (a reading that leans, set against price's next move,
  the distance in time looked at both ways, beside the same count with the two slid apart), at the tick, to the nanosecond, no grid. THE READINGS, each up, down or none:
  the size at the best bid against the best ask; the best 2, 3, 5 and 10 levels; the whole book (all read at the settled quote, the last row of an exchange event); the
  side of zero and the last turn of the 20-second line, of the 60-second line and of THE FLOW OVER 300 SECONDS (under its own name; no turn amount set). PRICE'S MOVES,
  each its own: the settled best bid, the settled best ask, the print. A reading that changes in the same exchange event as the price is TOGETHER, never before. SLID: the
  same count with the moments turned along the trade day, 20 times; a count is said by its side beside its 20 slid counts (above, below, inside): THAT IS NOT A VERDICT
  AND NAMES NO CAUSE (one count among 21 like ones lies at an end about 2 times in 21; neighbouring distances are not separate evidence). Each trade day its own, in the
  order 2023-10-02 | 2023-10-03 | 2023-10-17; gross; provisional.
  (1) THE MOVES (one line each): bid up 8,658 | 9,418 | 9,844; bid down 8,721 | 9,337 | 9,907; ask up 8,916 | 9,373 | 9,245; ask down 8,992 | 9,262 | 9,368; print up
  4,845 | 5,343 | 4,896; print down 5,000 | 5,229 | 4,977. Rows of the trade day 819,783 | 878,671 | 845,246; exchange events 609,484 | 653,851 | 638,269; prints 38,127 |
  41,410 | 33,703. The moves table 45,132 | 47,962 | 48,237 lines, 108 columns; the readings table 210,864 | 222,375 | 222,132 lines, 39 columns. Nearly every move is ONE
  price step and nearly every move is undone before the trade day ends (undone: bid up 8,653 | 9,298 | 9,808; bid down 8,613 | 9,312 | 9,830; ask up 8,910 | 9,251 |
  9,209; ask down 8,883 | 9,239 | 9,294; print up 4,840 | 5,224 | 4,859; print down 4,890 | 5,206 | 4,902).
  (2) JUST BEFORE THE MOVE, where each reading stood (with the move, against it; those with no reading are in section H). BID UP: size_at_the_best_quote 4,862 with, 3,221
  against | 5,419 with, 3,444 against | 5,335 with, 3,775 against; size_of_the_best_2_levels 5,068 with, 3,219 against | 5,179 with, 3,870 against | 5,785 with, 3,677
  against; size_of_the_best_3_levels 5,059 with, 3,395 against | 4,789 with, 4,384 against | 6,157 with, 3,432 against; size_of_the_best_5_levels 5,130 with, 3,368
  against | 5,026 with, 4,227 against | 6,403 with, 3,291 against; size_of_the_best_10_levels 5,023 with, 3,552 against | 4,552 with, 4,769 against | 6,165 with, 3,594
  against; size_of_the_whole_book 7,925 with, 730 against | 9,415 with, 3 against | 9,381 with, 457 against; line_20s_side 4,517 with, 3,738 against | 4,828 with, 4,179
  against | 5,567 with, 3,765 against; line_20s_turn 5,365 with, 2,614 against | 5,551 with, 3,183 against | 5,512 with, 3,496 against; line_60s_side 4,458 with, 3,983
  against | 4,680 with, 4,505 against | 5,900 with, 3,710 against; line_60s_turn 5,692 with, 2,728 against | 5,905 with, 3,331 against | 5,876 with, 3,675 against;
  flow_300s_side 4,407 with, 4,144 against | 4,466 with, 4,884 against | 6,586 with, 3,195 against; flow_300s_turn 5,826 with, 2,831 against | 6,020 with, 3,396 against |
  6,046 with, 3,787 against. BID DOWN: size_at_the_best_quote 7,939 with, 413 against | 8,547 with, 464 against | 8,905 with, 475 against; size_of_the_best_2_levels 7,032
  with, 1,397 against | 7,631 with, 1,468 against | 7,746 with, 1,773 against; size_of_the_best_3_levels 6,374 with, 2,090 against | 7,107 with, 2,016 against | 6,775
  with, 2,850 against; size_of_the_best_5_levels 5,534 with, 3,040 against | 6,401 with, 2,792 against | 5,663 with, 4,028 against; size_of_the_best_10_levels 4,791 with,
  3,850 against | 5,999 with, 3,248 against | 4,998 with, 4,798 against; size_of_the_whole_book 752 with, 7,964 against | 4 with, 9,333 against | 528 with, 9,369 against;
  line_20s_side 4,346 with, 3,901 against | 4,664 with, 4,249 against | 4,456 with, 4,907 against; line_20s_turn 4,881 with, 3,117 against | 5,525 with, 3,117 against |
  5,500 with, 3,502 against; line_60s_side 4,383 with, 4,108 against | 4,794 with, 4,310 against | 4,116 with, 5,528 against; line_60s_turn 5,159 with, 3,306 against |
  5,825 with, 3,321 against | 5,758 with, 3,826 against; flow_300s_side 4,350 with, 4,268 against | 4,939 with, 4,330 against | 3,365 with, 6,468 against; flow_300s_turn
  5,283 with, 3,436 against | 5,891 with, 3,443 against | 5,943 with, 3,957 against. ASK UP: size_at_the_best_quote 8,197 with, 361 against | 8,594 with, 408 against |
  8,088 with, 661 against; size_of_the_best_2_levels 7,631 with, 1,047 against | 7,747 with, 1,346 against | 7,352 with, 1,572 against; size_of_the_best_3_levels 7,207
  with, 1,468 against | 7,104 with, 2,058 against | 7,257 with, 1,753 against; size_of_the_best_5_levels 6,491 with, 2,279 against | 6,557 with, 2,683 against | 7,079
  with, 2,037 against; size_of_the_best_10_levels 5,758 with, 3,074 against | 5,560 with, 3,718 against | 6,474 with, 2,683 against; size_of_the_whole_book 8,161 with,
  752 against | 9,371 with, 2 against | 8,799 with, 441 against; line_20s_side 4,189 with, 4,204 against | 4,565 with, 4,419 against | 4,968 with, 3,752 against;
  line_20s_turn 5,217 with, 2,780 against | 5,361 with, 3,388 against | 4,964 with, 3,469 against; line_60s_side 4,229 with, 4,427 against | 4,448 with, 4,717 against |
  5,310 with, 3,661 against; line_60s_turn 5,538 with, 3,087 against | 5,543 with, 3,666 against | 5,248 with, 3,711 against; flow_300s_side 4,302 with, 4,484 against |
  4,327 with, 4,972 against | 5,981 with, 3,183 against; flow_300s_turn 5,677 with, 3,237 against | 5,727 with, 3,642 against | 5,433 with, 3,805 against. ASK DOWN:
  size_at_the_best_quote 4,854 with, 3,507 against | 4,975 with, 3,745 against | 5,405 with, 3,294 against; size_of_the_best_2_levels 4,447 with, 4,224 against | 4,873
  with, 4,081 against | 4,714 with, 4,267 against; size_of_the_best_3_levels 4,142 with, 4,613 against | 4,802 with, 4,267 against | 4,096 with, 5,019 against;
  size_of_the_best_5_levels 4,264 with, 4,564 against | 4,694 with, 4,430 against | 4,004 with, 5,202 against; size_of_the_best_10_levels 4,219 with, 4,680 against |
  5,128 with, 4,043 against | 4,016 with, 5,243 against; size_of_the_whole_book 770 with, 8,212 against | 4 with, 9,258 against | 507 with, 8,856 against; line_20s_side
  4,830 with, 3,660 against | 4,867 with, 4,027 against | 4,494 with, 4,356 against; line_20s_turn 5,140 with, 2,952 against | 5,697 with, 2,977 against | 5,547 with,
  2,998 against; line_60s_side 4,804 with, 3,920 against | 4,983 with, 4,100 against | 4,093 with, 4,976 against; line_60s_turn 5,565 with, 3,148 against | 6,018 with,
  3,081 against | 5,910 with, 3,149 against; flow_300s_side 4,693 with, 4,181 against | 4,973 with, 4,226 against | 3,369 with, 5,919 against; flow_300s_turn 5,734 with,
  3,255 against | 6,085 with, 3,175 against | 6,078 with, 3,285 against. PRINT UP: size_at_the_best_quote 2,327 with, 2,231 against | 2,902 with, 2,126 against | 2,266
  with, 2,229 against; size_of_the_best_2_levels 2,500 with, 2,143 against | 2,935 with, 2,232 against | 2,492 with, 2,204 against; size_of_the_best_3_levels 2,642 with,
  2,056 against | 2,832 with, 2,378 against | 2,737 with, 2,033 against; size_of_the_best_5_levels 2,710 with, 2,033 against | 2,911 with, 2,342 against | 2,968 with,
  1,835 against; size_of_the_best_10_levels 2,771 with, 2,019 against | 2,779 with, 2,503 against | 2,983 with, 1,856 against; size_of_the_whole_book 4,364 with, 480
  against | 5,341 with, 2 against | 4,649 with, 245 against; line_20s_side 2,204 with, 2,256 against | 2,494 with, 2,465 against | 2,578 with, 1,915 against;
  line_20s_turn 1,706 with, 2,646 against | 1,750 with, 3,107 against | 1,719 with, 2,639 against; line_60s_side 2,316 with, 2,340 against | 2,524 with, 2,658 against |
  2,794 with, 1,918 against; line_60s_turn 1,848 with, 2,820 against | 1,894 with, 3,304 against | 1,895 with, 2,820 against; flow_300s_side 2,410 with, 2,386 against |
  2,557 with, 2,749 against | 3,128 with, 1,710 against; flow_300s_turn 1,896 with, 2,948 against | 1,956 with, 3,382 against | 1,982 with, 2,908 against. PRINT DOWN:
  size_at_the_best_quote 2,535 with, 2,144 against | 2,228 with, 2,667 against | 2,624 with, 1,954 against; size_of_the_best_2_levels 2,502 with, 2,294 against | 2,447
  with, 2,588 against | 2,628 with, 2,107 against; size_of_the_best_3_levels 2,379 with, 2,470 against | 2,540 with, 2,537 against | 2,364 with, 2,484 against;
  size_of_the_best_5_levels 2,383 with, 2,505 against | 2,501 with, 2,644 against | 2,199 with, 2,680 against; size_of_the_best_10_levels 2,429 with, 2,525 against |
  2,703 with, 2,475 against | 2,222 with, 2,679 against; size_of_the_whole_book 488 with, 4,507 against | 4 with, 5,225 against | 312 with, 4,662 against; line_20s_side
  2,363 with, 2,247 against | 2,386 with, 2,514 against | 2,143 with, 2,477 against; line_20s_turn 1,642 with, 2,837 against | 1,786 with, 2,986 against | 1,893 with,
  2,551 against; line_60s_side 2,495 with, 2,328 against | 2,565 with, 2,492 against | 2,060 with, 2,765 against; line_60s_turn 1,816 with, 2,997 against | 1,959 with,
  3,125 against | 2,064 with, 2,717 against; flow_300s_side 2,513 with, 2,428 against | 2,666 with, 2,525 against | 1,750 with, 3,180 against; flow_300s_turn 1,899 with,
  3,098 against | 1,988 with, 3,236 against | 2,151 with, 2,823 against.
  (3) HOW FAR BEFORE THE MOVE THE COUNT STANDS CLEAR OF ALL 20 OF ITS SLID COUNTS, counted outward from the nearest distance read (0.0001 second) without a break
  ("above": more with the move than any slid count; "below": more against; "inside": already inside at the nearest distance; every distance, both sides and the slid
  counts' ends are in section H). BID UP: size_at_the_best_quote above to 0.005 s | above to 0.005 s | above to 0.001 s; size_of_the_best_2_levels above to 1 s | inside |
  inside; size_of_the_best_3_levels above to 2 s | inside | above to 0.002 s; size_of_the_best_5_levels above to 0.002 s | inside | inside; size_of_the_best_10_levels
  inside | inside | inside; size_of_the_whole_book below to 600 s | below to 0.1 s | below to 10 s; line_20s_side above to 0.0002 s | above to 0.0005 s | above to 0.002
  s; line_20s_turn above to 0.005 s | above to 0.02 s | above to 0.005 s; line_60s_side inside | inside | above to 0.001 s; line_60s_turn above to 0.005 s | above to 0.02
  s | above to 0.002 s; flow_300s_side inside | inside | above to 0.0005 s; flow_300s_turn above to 0.002 s | above to 0.005 s | above to 0.002 s. BID DOWN:
  size_at_the_best_quote above to 0.5 s | above to 0.01 s | above to 20 s; size_of_the_best_2_levels above to 0.02 s | above to 0.001 s | above to 2 s;
  size_of_the_best_3_levels above to 0.02 s | above to 0.002 s | above to 0.01 s; size_of_the_best_5_levels above to 0.005 s | above to 0.0002 s | above to 0.0002 s;
  size_of_the_best_10_levels above to 0.01 s | above to 0.001 s | inside; size_of_the_whole_book above to 600 s | above to 0.1 s | above to 2 s; line_20s_side above to
  0.5 s | inside | inside; line_20s_turn above to 0.002 s | above to 0.005 s | above to 0.002 s; line_60s_side above to 0.0005 s | inside | inside; line_60s_turn above to
  0.002 s | above to 0.005 s | above to 0.001 s; flow_300s_side inside | inside | inside; flow_300s_turn above to 0.002 s | above to 0.005 s | above to 0.001 s. ASK UP:
  size_at_the_best_quote above to 0.1 s | above to 2 s | above to 0.01 s; size_of_the_best_2_levels above to 1 s | above to 0.02 s | above to 0.005 s;
  size_of_the_best_3_levels above to 0.5 s | above to 0.002 s | above to 0.01 s; size_of_the_best_5_levels above to 0.01 s | above to 0.0002 s | above to 0.0005 s;
  size_of_the_best_10_levels inside | inside | inside; size_of_the_whole_book below to 600 s | below to 1 s | below to 10 s; line_20s_side inside | inside | inside;
  line_20s_turn above to 0.005 s | above to 0.005 s | above to 0.002 s; line_60s_side inside | inside | inside; line_60s_turn above to 0.002 s | above to 0.002 s | above
  to 0.001 s; flow_300s_side inside | inside | inside; flow_300s_turn above to 0.002 s | above to 0.001 s | above to 0.001 s. ASK DOWN: size_at_the_best_quote above to
  0.01 s | inside | above to 2 s; size_of_the_best_2_levels inside | inside | inside; size_of_the_best_3_levels inside | inside | inside; size_of_the_best_5_levels inside
  | inside | inside; size_of_the_best_10_levels above to 0.2 s | inside | inside; size_of_the_whole_book above to 600 s | above to 1 s | above to 5 s; line_20s_side above
  to 2 s | above to 0.0002 s | inside; line_20s_turn above to 0.01 s | above to 0.005 s | above to 0.01 s; line_60s_side above to 2 s | inside | inside; line_60s_turn
  above to 0.01 s | above to 0.01 s | above to 0.005 s; flow_300s_side above to 0.02 s | inside | inside; flow_300s_turn above to 0.005 s | above to 0.01 s | above to
  0.002 s. PRINT UP: size_at_the_best_quote inside | above to 0.0002 s | inside; size_of_the_best_2_levels inside | inside | inside; size_of_the_best_3_levels inside |
  inside | inside; size_of_the_best_5_levels inside | inside | inside; size_of_the_best_10_levels inside | inside | inside; size_of_the_whole_book below to 600 s | below
  to 2 s | below to 60 s; line_20s_side inside | inside | inside; line_20s_turn below to 2 s | below to 2 s | below to 2 s; line_60s_side inside | inside | inside;
  line_60s_turn below to 1 s | below to 2 s | below to 0.5 s; flow_300s_side inside | inside | inside; flow_300s_turn below to 1 s | below to 2 s | below to 0.01 s. PRINT
  DOWN: size_at_the_best_quote inside | inside | above to 0.0002 s; size_of_the_best_2_levels inside | inside | above to 0.002 s; size_of_the_best_3_levels inside |
  inside | inside; size_of_the_best_5_levels inside | inside | inside; size_of_the_best_10_levels above to 0.01 s | inside | inside; size_of_the_whole_book above to 120 s
  | above to 1 s | above to 20 s; line_20s_side above to 0.01 s | inside | inside; line_20s_turn below to 1 s | below to 2 s | below to 1 s; line_60s_side above to 0.02 s
  | inside | inside; line_60s_turn below to 1 s | below to 5 s | below to 2 s; flow_300s_side inside | inside | inside; flow_300s_turn below to 0.01 s | below to 1 s |
  below to 0.5 s.
  (4) THE SAME AFTER THE MOVE (the reading as it stood at the end of the move's event plus the distance). BID UP: size_at_the_best_quote below to 1 s | below to 0.1 s |
  below to 2 s; size_of_the_best_2_levels below to 0.02 s | below to 0.002 s | below to 0.02 s; size_of_the_best_3_levels below to 0.01 s | below to 0.002 s | below to
  0.01 s; size_of_the_best_5_levels below to 0.002 s | below to 0.001 s | below to 0.002 s; size_of_the_best_10_levels below to 0.002 s | below to 0.001 s | inside;
  size_of_the_whole_book below to 300 s | below to 0.1 s | below to 0.01 s; line_20s_side above to 0.01 s | above to 0.2 s | above to 10 s; line_20s_turn above to 0.005 s
  | above to 0.002 s | above to 0.005 s; line_60s_side inside | inside | above to 2 s; line_60s_turn above to 0.005 s | above to 0.005 s | above to 0.005 s;
  flow_300s_side inside | inside | above to 30 s; flow_300s_turn above to 0.005 s | above to 0.002 s | above to 0.005 s. BID DOWN: size_at_the_best_quote below to 0.01 s
  | below to 0.005 s | below to 0.005 s; size_of_the_best_2_levels below to 0.02 s | inside | below to 0.002 s; size_of_the_best_3_levels below to 0.01 s | inside | below
  to 0.005 s; size_of_the_best_5_levels below to 0.005 s | inside | inside; size_of_the_best_10_levels inside | inside | inside; size_of_the_whole_book above to 300 s |
  above to 0.1 s | above to 20 s; line_20s_side above to 10 s | above to 10 s | above to 5 s; line_20s_turn above to 1 s | above to 1 s | above to 5 s; line_60s_side
  above to 30 s | above to 30 s | inside; line_60s_turn above to 2 s | above to 1 s | above to 10 s; flow_300s_side above to 0.005 s | inside | inside; flow_300s_turn
  above to 2 s | above to 1 s | above to 5 s. ASK UP: size_at_the_best_quote below to 0.01 s | inside | below to 0.01 s; size_of_the_best_2_levels below to 0.005 s |
  inside | below to 0.005 s; size_of_the_best_3_levels below to 0.005 s | inside | below to 0.005 s; size_of_the_best_5_levels inside | inside | inside;
  size_of_the_best_10_levels below to 0.002 s | inside | inside; size_of_the_whole_book below to 300 s | below to 0.02 s | below to 10 s; line_20s_side above to 10 s |
  above to 10 s | above to 10 s; line_20s_turn above to 10 s | above to 5 s | above to 1 s; line_60s_side inside | inside | above to 5 s; line_60s_turn above to 5 s |
  above to 5 s | above to 2 s; flow_300s_side inside | inside | inside; flow_300s_turn above to 2 s | above to 5 s | above to 1 s. ASK DOWN: size_at_the_best_quote below
  to 2 s | below to 2 s | below to 0.2 s; size_of_the_best_2_levels below to 2 s | below to 0.02 s | below to 0.01 s; size_of_the_best_3_levels below to 0.1 s | below to
  0.005 s | below to 0.01 s; size_of_the_best_5_levels below to 0.005 s | below to 0.001 s | below to 0.002 s; size_of_the_best_10_levels inside | inside | inside;
  size_of_the_whole_book above to 300 s | above to 0.05 s | above to 20 s; line_20s_side above to 10 s | above to 0.02 s | above to 0.0005 s; line_20s_turn above to 0.005
  s | above to 0.005 s | above to 0.005 s; line_60s_side above to 30 s | inside | inside; line_60s_turn above to 0.005 s | above to 0.005 s | above to 0.005 s;
  flow_300s_side above to 30 s | inside | inside; flow_300s_turn above to 0.002 s | above to 0.005 s | above to 0.005 s. PRINT UP: size_at_the_best_quote inside | inside
  | inside; size_of_the_best_2_levels inside | inside | below to 0.005 s; size_of_the_best_3_levels inside | inside | below to 0.005 s; size_of_the_best_5_levels inside |
  inside | inside; size_of_the_best_10_levels inside | inside | inside; size_of_the_whole_book below to 300 s | below to 0.1 s | below to 0.1 s; line_20s_side above to 10
  s | above to 10 s | above to 10 s; line_20s_turn above to 5 s | above to 5 s | above to 1 s; line_60s_side inside | above to 30 s | above to 30 s; line_60s_turn above
  to 2 s | above to 5 s | above to 2 s; flow_300s_side inside | inside | above to 5 s; flow_300s_turn above to 2 s | above to 5 s | above to 2 s. PRINT DOWN:
  size_at_the_best_quote inside | inside | inside; size_of_the_best_2_levels inside | inside | inside; size_of_the_best_3_levels inside | inside | inside;
  size_of_the_best_5_levels inside | inside | inside; size_of_the_best_10_levels inside | inside | inside; size_of_the_whole_book above to 300 s | above to 0.05 s | above
  to 30 s; line_20s_side above to 20 s | above to 20 s | above to 10 s; line_20s_turn above to 5 s | above to 2 s | above to 10 s; line_60s_side above to 30 s | above to
  30 s | inside; line_60s_turn above to 5 s | above to 1 s | above to 10 s; flow_300s_side above to 10 s | inside | inside; flow_300s_turn above to 5 s | above to 2 s |
  above to 5 s.
  (5) AFTER A READING CAME OVER TO A SIDE, WHAT EACH KIND OF PRICE DID NEXT AND WHEN (seconds given as a tenth / half / nine tenths of them under). SIZE_AT_THE_BEST_QUOTE
  CAME UP (times 17,317 | 17,459 | 20,088; it stood, in seconds, a tenth / half / nine tenths of the times under 0.00053/0.0115/4.28 | 0.000519/0.0124/4.25 |
  0.000489/0.00833/2.74); the bid: moved together with it 26 | 20 | 40, together against it 4,969 | 5,220 | 5,778; its next move with the reading 11,811 | 12,166 |
  13,205, against 5,506 | 5,293 | 6,878 (above | above | above beside the slid counts); the next move WITH it came after, in seconds, 0.00146/0.312/13.4 |
  0.00151/0.347/11.2 | 0.00119/0.134/9.31, the next AGAINST it after 0.0113/2.18/23.5 | 0.0113/1.85/18.1 | 0.00923/1.36/15.6; the ask: moved together with it 48 | 69 |
  87, together against it 5,137 | 5,213 | 5,644; its next move with the reading 9,109 | 9,251 | 10,583, against 8,207 | 8,208 | 9,505 (above | above | above beside the
  slid counts); the next move WITH it came after, in seconds, 0.000716/0.0423/10.4 | 0.000774/0.0948/11.3 | 0.000653/0.0384/8.44, the next AGAINST it after
  0.000643/0.59/13.6 | 0.000598/0.353/11.6 | 0.00103/0.742/12.3; the print: moved together with it 435 | 468 | 516, together against it 686 | 592 | 868; its next move
  with the reading 8,637 | 8,465 | 9,484, against 8,679 | 8,994 | 10,599 (inside | inside | below beside the slid counts); the next move WITH it came after, in seconds,
  0.00855/2.15/26 | 0.00893/2.47/22.5 | 0.00775/1.78/21, the next AGAINST it after 0.0128/2.48/21.1 | 0.0102/1.65/18.4 | 0.0129/2/18.9. SIZE_AT_THE_BEST_QUOTE CAME DOWN
  (times 17,300 | 17,477 | 20,093; it stood, in seconds, a tenth / half / nine tenths of the times under 0.000515/0.0103/4.12 | 0.000481/0.00973/3.91 |
  0.00049/0.00925/3.4); the bid: moved together with it 69 | 54 | 57, together against it 5,084 | 5,663 | 5,607; its next move with the reading 9,294 | 9,566 | 11,017,
  against 8,005 | 7,910 | 9,071 (above | above | above beside the slid counts); the next move WITH it came after, in seconds, 0.000769/0.075/11.5 | 0.000577/0.0295/9.58 |
  0.000745/0.0783/9.29, the next AGAINST it after 0.000677/0.637/15.6 | 0.000924/0.686/14.6 | 0.000744/0.374/11.2; the ask: moved together with it 35 | 16 | 33, together
  against it 4,918 | 4,900 | 5,359; its next move with the reading 12,016 | 12,254 | 13,537, against 5,282 | 5,222 | 6,555 (above | above | above beside the slid counts);
  the next move WITH it came after, in seconds, 0.00154/0.315/11.7 | 0.00128/0.183/10.9 | 0.00135/0.449/11, the next AGAINST it after 0.0106/1.95/20.4 | 0.0114/2.43/20.9
  | 0.00902/1.27/15.3; the print: moved together with it 469 | 451 | 504, together against it 614 | 701 | 824; its next move with the reading 8,456 | 8,843 | 10,489,
  against 8,842 | 8,633 | 9,599 (inside | inside | above beside the slid counts); the next move WITH it came after, in seconds, 0.00834/2.3/20.2 | 0.00836/1.57/19.4 |
  0.00893/1.89/19.2, the next AGAINST it after 0.0107/2.19/25 | 0.0123/2.75/23.6 | 0.0113/2.04/21.7. SIZE_OF_THE_BEST_2_LEVELS CAME UP (times 14,979 | 14,618 | 16,062; it
  stood, in seconds, a tenth / half / nine tenths of the times under 0.000463/0.0113/4.88 | 0.000449/0.012/4.55 | 0.000441/0.00891/3.76); the bid: moved together with it
  11 | 9 | 11, together against it 4,208 | 3,957 | 4,674; its next move with the reading 9,958 | 9,892 | 10,211, against 5,021 | 4,726 | 5,845 (above | above | above
  beside the slid counts); the next move WITH it came after, in seconds, 0.00148/0.363/12.8 | 0.00179/0.419/11.7 | 0.00121/0.13/9.34, the next AGAINST it after
  0.00806/1.89/19 | 0.00871/1.62/16.3 | 0.00692/1.19/14.5; the ask: moved together with it 29 | 31 | 38, together against it 3,873 | 3,946 | 3,822; its next move with the
  reading 7,587 | 7,693 | 8,024, against 7,392 | 6,925 | 8,038 (above | above | above beside the slid counts); the next move WITH it came after, in seconds,
  0.000756/0.0627/10.7 | 0.000813/0.151/11.1 | 0.000734/0.0535/9.12, the next AGAINST it after 0.00065/0.616/13.2 | 0.000669/0.378/11.5 | 0.000824/0.714/12.4; the print:
  moved together with it 315 | 294 | 294, together against it 539 | 423 | 695; its next move with the reading 7,611 | 7,117 | 7,702, against 7,368 | 7,501 | 8,354 (inside
  | inside | below beside the slid counts); the next move WITH it came after, in seconds, 0.00995/2.25/26.1 | 0.0112/2.51/19.9 | 0.00838/1.84/19.6, the next AGAINST it
  after 0.0125/2.51/19.5 | 0.0111/1.8/16.3 | 0.0149/2.16/19.1. SIZE_OF_THE_BEST_2_LEVELS CAME DOWN (times 14,793 | 14,685 | 15,956; it stood, in seconds, a tenth / half /
  nine tenths of the times under 0.000421/0.00931/4.4 | 0.000416/0.00922/4.03 | 0.000423/0.00847/3.95); the bid: moved together with it 35 | 33 | 28, together against it
  4,286 | 4,282 | 4,588; its next move with the reading 7,937 | 7,816 | 8,944, against 6,856 | 6,869 | 7,005 (above | above | above beside the slid counts); the next move
  WITH it came after, in seconds, 0.000717/0.0758/11.4 | 0.000575/0.0386/9.48 | 0.000676/0.0768/8.94, the next AGAINST it after 0.000688/0.725/15.6 | 0.000994/0.758/14.9
  | 0.000897/0.389/10.9; the ask: moved together with it 14 | 6 | 16, together against it 3,808 | 3,896 | 3,652; its next move with the reading 9,976 | 9,901 | 10,450,
  against 4,817 | 4,784 | 5,505 (above | above | above beside the slid counts); the next move WITH it came after, in seconds, 0.00161/0.359/11.6 | 0.00142/0.249/10.2 |
  0.00145/0.497/10.8, the next AGAINST it after 0.00877/1.56/18 | 0.00951/2.15/19.4 | 0.00725/1.09/13.6; the print: moved together with it 304 | 296 | 317, together
  against it 451 | 601 | 605; its next move with the reading 7,203 | 7,495 | 8,337, against 7,590 | 7,190 | 7,613 (inside | inside | above beside the slid counts); the
  next move WITH it came after, in seconds, 0.00924/2.35/19.5 | 0.00951/1.7/16.5 | 0.00987/2/18.5, the next AGAINST it after 0.0128/2.35/24.6 | 0.0161/2.87/21.6 |
  0.011/2.01/19.5. SIZE_OF_THE_BEST_3_LEVELS CAME UP (times 13,703 | 13,274 | 14,180; it stood, in seconds, a tenth / half / nine tenths of the times under
  0.000462/0.0124/5.73 | 0.000432/0.0108/4.58 | 0.000459/0.0109/5.08); the bid: moved together with it 10 | 4 | 4, together against it 3,769 | 3,361 | 4,215; its next
  move with the reading 9,110 | 8,903 | 8,813, against 4,593 | 4,371 | 5,358 (above | above | above beside the slid counts); the next move WITH it came after, in seconds,
  0.0016/0.553/13.1 | 0.00192/0.495/11.1 | 0.00128/0.187/9.98, the next AGAINST it after 0.00782/2.23/18.5 | 0.00697/1.44/14.8 | 0.00568/1.11/14.7; the ask: moved
  together with it 15 | 11 | 17, together against it 3,127 | 3,254 | 2,914; its next move with the reading 6,814 | 6,896 | 6,631, against 6,889 | 6,378 | 7,546 (above |
  inside | above beside the slid counts); the next move WITH it came after, in seconds, 0.000803/0.191/11.6 | 0.000801/0.264/11.5 | 0.000821/0.1/10.3, the next AGAINST it
  after 0.000647/0.753/13.9 | 0.000654/0.352/10.2 | 0.000817/0.715/12.1; the print: moved together with it 225 | 205 | 207, together against it 483 | 419 | 623; its next
  move with the reading 7,247 | 6,444 | 6,802, against 6,456 | 6,830 | 7,369 (inside | inside | inside beside the slid counts); the next move WITH it came after, in
  seconds, 0.0115/2.57/27.3 | 0.0115/2.69/19.8 | 0.00998/2.08/20.9, the next AGAINST it after 0.0146/2.75/20.3 | 0.0113/1.65/15.4 | 0.0158/2.21/19.4.
  SIZE_OF_THE_BEST_3_LEVELS CAME DOWN (times 13,554 | 13,204 | 13,993; it stood, in seconds, a tenth / half / nine tenths of the times under 0.000417/0.00877/4.13 |
  0.000415/0.0109/4.38 | 0.000397/0.00742/3.59); the bid: moved together with it 24 | 12 | 13, together against it 3,623 | 3,324 | 4,110; its next move with the reading
  6,885 | 6,514 | 7,810, against 6,669 | 6,690 | 6,177 (above | inside | above beside the slid counts); the next move WITH it came after, in seconds, 0.000736/0.132/12.9
  | 0.000648/0.0666/9.69 | 0.00064/0.11/9.65, the next AGAINST it after 0.000637/0.689/13.5 | 0.000823/0.735/13.1 | 0.000908/0.419/12; the ask: moved together with it 7 |
  5 | 8, together against it 3,511 | 3,504 | 3,139; its next move with the reading 8,905 | 8,602 | 9,158, against 4,649 | 4,602 | 4,834 (inside | above | inside beside
  the slid counts); the next move WITH it came after, in seconds, 0.00177/0.501/13 | 0.00153/0.271/9.92 | 0.00149/0.587/11.3, the next AGAINST it after 0.00845/1.63/17.1
  | 0.00943/2.13/19.1 | 0.00644/1.1/14.4; the print: moved together with it 240 | 214 | 186, together against it 447 | 520 | 565; its next move with the reading 6,360 |
  6,754 | 7,279, against 7,194 | 6,450 | 6,709 (inside | inside | inside beside the slid counts); the next move WITH it came after, in seconds, 0.0109/2.52/19.5 |
  0.0106/1.66/15.8 | 0.0113/2.16/20, the next AGAINST it after 0.0131/2.52/25.9 | 0.0157/2.84/20.7 | 0.0115/2.09/20.8. SIZE_OF_THE_BEST_5_LEVELS CAME UP (times 12,385 |
  13,426 | 15,218; it stood, in seconds, a tenth / half / nine tenths of the times under 0.000393/0.0109/5.27 | 0.000377/0.0101/3.94 | 0.000443/0.0107/4.38); the bid:
  moved together with it 4 | 2 | 1, together against it 2,525 | 2,547 | 2,877; its next move with the reading 7,676 | 8,590 | 8,922, against 4,709 | 4,836 | 6,296 (inside
  | above | inside beside the slid counts); the next move WITH it came after, in seconds, 0.00189/0.702/15.3 | 0.00238/0.84/12.9 | 0.00191/0.865/23.2, the next AGAINST it
  after 0.00542/1.88/20.3 | 0.0059/1.39/15.1 | 0.0061/1.54/30.9; the ask: moved together with it 11 | 16 | 5, together against it 2,434 | 2,503 | 2,538; its next move
  with the reading 6,000 | 6,825 | 6,800, against 6,385 | 6,601 | 8,418 (inside | inside | above beside the slid counts); the next move WITH it came after, in seconds,
  0.00092/0.377/12.8 | 0.00118/0.807/14.2 | 0.00131/0.497/17.5, the next AGAINST it after 0.00135/1.07/15.8 | 0.00106/0.556/12.3 | 0.00218/1.82/34.3; the print: moved
  together with it 162 | 175 | 153, together against it 330 | 269 | 427; its next move with the reading 6,239 | 6,596 | 7,186, against 6,146 | 6,830 | 8,032 (inside |
  inside | inside beside the slid counts); the next move WITH it came after, in seconds, 0.012/2.63/25.6 | 0.0165/3.26/22.1 | 0.0129/3.09/28, the next AGAINST it after
  0.018/2.88/23 | 0.0134/1.91/18.1 | 0.023/3.15/35.8. SIZE_OF_THE_BEST_5_LEVELS CAME DOWN (times 12,325 | 13,477 | 15,739; it stood, in seconds, a tenth / half / nine
  tenths of the times under 0.000341/0.0078/4.38 | 0.000363/0.00931/4.13 | 0.000405/0.0125/2.72); the bid: moved together with it 19 | 10 | 13, together against it 2,651
  | 2,758 | 3,009; its next move with the reading 6,337 | 6,567 | 7,967, against 5,988 | 6,910 | 7,772 (above | inside | inside beside the slid counts); the next move
  WITH it came after, in seconds, 0.00092/0.341/14.9 | 0.000832/0.173/11.5 | 0.00103/0.553/21, the next AGAINST it after 0.00115/0.924/17.2 | 0.00175/1.26/14.9 |
  0.00264/2.1/38.3; the ask: moved together with it 8 | 3 | 2, together against it 2,333 | 2,469 | 2,381; its next move with the reading 7,872 | 8,274 | 10,226, against
  4,453 | 5,203 | 5,513 (inside | inside | inside beside the slid counts); the next move WITH it came after, in seconds, 0.00202/0.799/14.2 | 0.00188/0.39/11.2 |
  0.00269/1.71/35.9, the next AGAINST it after 0.00666/1.69/18.1 | 0.00784/2.38/19.6 | 0.0072/1.91/21.3; the print: moved together with it 183 | 148 | 144, together
  against it 292 | 362 | 427; its next move with the reading 6,138 | 6,849 | 8,255, against 6,187 | 6,628 | 7,484 (inside | inside | inside beside the slid counts); the
  next move WITH it came after, in seconds, 0.0119/2.77/24 | 0.0116/1.84/18.7 | 0.0173/3.22/36.2, the next AGAINST it after 0.0153/2.66/25.7 | 0.0211/3.46/23.3 |
  0.0173/3.86/28. SIZE_OF_THE_BEST_10_LEVELS CAME UP (times 7,923 | 9,711 | 10,532; it stood, in seconds, a tenth / half / nine tenths of the times under
  0.000401/0.0116/7.7 | 0.000385/0.0103/4.79 | 0.000418/0.0105/4.85); the bid: moved together with it 2 | 1 | 2, together against it 1,282 | 1,369 | 1,542; its next move
  with the reading 4,748 | 5,958 | 6,061, against 3,175 | 3,753 | 4,471 (inside | inside | inside beside the slid counts); the next move WITH it came after, in seconds,
  0.00239/0.937/17.4 | 0.00309/1.01/14.8 | 0.00265/1.13/36.2, the next AGAINST it after 0.00537/2.02/21.1 | 0.00635/1.8/15.5 | 0.00647/1.87/29.3; the ask: moved together
  with it 6 | 9 | 5, together against it 1,268 | 1,644 | 1,535; its next move with the reading 3,793 | 4,973 | 4,822, against 4,130 | 4,738 | 5,710 (inside | inside |
  inside beside the slid counts); the next move WITH it came after, in seconds, 0.00125/0.591/16.6 | 0.00123/0.809/15.8 | 0.00155/0.682/19.8, the next AGAINST it after
  0.00196/1.43/18.2 | 0.00194/0.862/13.9 | 0.00271/2.19/34.2; the print: moved together with it 70 | 108 | 85, together against it 185 | 163 | 258; its next move with the
  reading 3,982 | 4,885 | 4,757, against 3,941 | 4,826 | 5,775 (inside | inside | below beside the slid counts); the next move WITH it came after, in seconds,
  0.0143/3.44/29 | 0.0177/3.52/23.4 | 0.0156/3.4/40.1, the next AGAINST it after 0.0153/3.13/27 | 0.0128/2.03/18.7 | 0.0422/3.7/40.7. SIZE_OF_THE_BEST_10_LEVELS CAME DOWN
  (times 7,879 | 9,626 | 10,189; it stood, in seconds, a tenth / half / nine tenths of the times under 0.000331/0.0089/5.97 | 0.000344/0.00987/4.84 |
  0.00032/0.0103/3.61); the bid: moved together with it 17 | 4 | 9, together against it 1,362 | 1,495 | 1,519; its next move with the reading 3,993 | 4,650 | 5,290,
  against 3,886 | 4,976 | 4,899 (above | inside | above beside the slid counts); the next move WITH it came after, in seconds, 0.00117/0.581/16.3 | 0.0011/0.458/13.2 |
  0.00138/0.923/16.7, the next AGAINST it after 0.00152/1.17/19.2 | 0.00218/1.25/15.3 | 0.00232/1.7/34.2; the ask: moved together with it 3 | 1 | 4, together against it
  1,147 | 1,594 | 1,382; its next move with the reading 4,901 | 5,780 | 6,402, against 2,978 | 3,846 | 3,787 (inside | inside | inside beside the slid counts); the next
  move WITH it came after, in seconds, 0.00215/0.997/16.3 | 0.00205/0.545/12.4 | 0.00242/1.69/30.1, the next AGAINST it after 0.00568/1.9/20.9 | 0.00714/2.15/20.7 |
  0.00629/1.69/21.2; the print: moved together with it 91 | 93 | 93, together against it 164 | 228 | 232; its next move with the reading 4,029 | 4,793 | 5,759, against
  3,850 | 4,833 | 4,430 (inside | inside | above beside the slid counts); the next move WITH it came after, in seconds, 0.0119/2.88/25.9 | 0.012/1.98/18.6 |
  0.0226/3.5/38.7, the next AGAINST it after 0.0188/3.56/29.3 | 0.0227/3.77/24.5 | 0.0176/3.39/33.2. SIZE_OF_THE_WHOLE_BOOK CAME UP (times 682 | 7 | 424; it stood, in
  seconds, a tenth / half / nine tenths of the times under 0.000386/0.0412/13 | 0.000126/0.000215/3.95e+04 | 0.0004/0.0496/36.6); the bid: moved together with it 8 | 0 |
  6, together against it 0 | 0 | 0; its next move with the reading 374 | 3 | 233, against 308 | 4 | 191 (inside | inside | inside beside the slid counts); the next move
  WITH it came after, in seconds, 0.00229/0.382/10.1 | 0.00168/0.0111/0.0183 | 0.0019/0.206/5.86, the next AGAINST it after 0.00684/1.34/10.3 | 0.00116/0.00548/0.027 |
  0.00259/0.21/5.59; the ask: moved together with it 15 | 0 | 9, together against it 0 | 0 | 0; its next move with the reading 300 | 5 | 200, against 382 | 2 | 224
  (inside | inside | inside beside the slid counts); the next move WITH it came after, in seconds, 0.00229/0.525/10.1 | 0.00292/0.0208/0.0335 | 0.00126/0.107/5.26, the
  next AGAINST it after 0.00816/1.29/9.7 | 0.00225/0.00225/0.0147 | 0.00448/0.631/11.7; the print: moved together with it 10 | 0 | 8, together against it 0 | 0 | 0; its
  next move with the reading 329 | 2 | 175, against 353 | 5 | 249 (inside | inside | inside beside the slid counts); the next move WITH it came after, in seconds,
  0.01/0.847/5.99 | 0.00292/0.00292/0.03 | 0.00547/0.747/6.94, the next AGAINST it after 0.0104/1.48/8.82 | 0.00548/0.01/0.0227 | 0.00772/1.06/12.3.
  SIZE_OF_THE_WHOLE_BOOK CAME DOWN (times 682 | 7 | 434; it stood, in seconds, a tenth / half / nine tenths of the times under 0.000276/0.0228/4 | 0.000611/0.00296/0.052
  | 0.000204/0.0148/3.06); the bid: moved together with it 21 | 0 | 15, together against it 0 | 0 | 0; its next move with the reading 326 | 4 | 229, against 356 | 3 | 205
  (inside | inside | inside beside the slid counts); the next move WITH it came after, in seconds, 0.00272/1.25/10.2 | 0.0012/0.00447/0.0269 | 0.00119/0.0666/4.22, the
  next AGAINST it after 0.00618/0.521/11.2 | 0.00146/0.0024/0.0133 | 0.00362/0.35/7.48; the ask: moved together with it 21 | 0 | 8, together against it 0 | 0 | 0; its
  next move with the reading 401 | 3 | 258, against 281 | 4 | 176 (inside | inside | inside beside the slid counts); the next move WITH it came after, in seconds,
  0.00338/1.01/8.98 | 0.000197/0.00209/0.00563 | 0.00173/0.0886/7.54, the next AGAINST it after 0.00308/0.49/10 | 0.0207/0.0238/0.0356 | 0.00295/0.541/5.48; the print:
  moved together with it 19 | 0 | 8, together against it 1 | 0 | 0; its next move with the reading 341 | 7 | 274, against 341 | 0 | 160 (inside | inside | inside beside
  the slid counts); the next move WITH it came after, in seconds, 0.0119/1.49/8.31 | 0.0012/0.00992/0.0249 | 0.00894/0.961/12.5, the next AGAINST it after 0.00877/0.813/6
  | none/none/none | 0.00684/0.803/5.85. LINE_20S_SIDE CAME UP (times 2,307 | 2,321 | 2,057; it stood, in seconds, a tenth / half / nine tenths of the times under
  0.014/6.95/26.9 | 0.0175/5.85/27 | 0.0215/8.42/29.5); the bid: moved together with it 66 | 77 | 93, together against it 4 | 4 | 2; its next move with the reading 1,613
  | 1,591 | 1,333, against 694 | 730 | 723 (above | above | above beside the slid counts); the next move WITH it came after, in seconds, 0.000648/1.48/32.8 |
  0.000795/1.51/32.2 | 0.000655/0.493/31.2, the next AGAINST it after 0.21/6.53/42.4 | 0.0844/5.35/50.8 | 0.0461/4.92/42.8; the ask: moved together with it 572 | 527 |
  593, together against it 0 | 0 | 0; its next move with the reading 1,221 | 1,245 | 1,014, against 1,086 | 1,076 | 1,042 (above | above | above beside the slid counts);
  the next move WITH it came after, in seconds, 0.000988/2.06/29.8 | 0.0011/2.99/33.8 | 0.000618/1.43/29.1, the next AGAINST it after 0.0151/4.5/40.9 | 0.02/4.39/51.2 |
  0.0134/4.35/42.7; the print: moved together with it 501 | 591 | 519, together against it 39 | 29 | 37; its next move with the reading 1,132 | 1,109 | 982, against 1,175
  | 1,212 | 1,074 (inside | below | inside beside the slid counts); the next move WITH it came after, in seconds, 0.025/5.27/55.5 | 0.0403/6.24/42.1 | 0.0201/5.51/52.9,
  the next AGAINST it after 0.203/7.01/52 | 0.0447/5.37/57.1 | 0.0637/5.4/49.3. LINE_20S_SIDE CAME DOWN (times 2,152 | 2,258 | 2,046; it stood, in seconds, a tenth / half
  / nine tenths of the times under 0.0134/6.11/25.4 | 0.0221/6.9/28.1 | 0.0238/6.11/25.4); the bid: moved together with it 522 | 523 | 519, together against it 0 | 0 | 0;
  its next move with the reading 1,109 | 1,075 | 1,124, against 1,043 | 1,183 | 922 (above | above | above beside the slid counts); the next move WITH it came after, in
  seconds, 0.000863/1.88/26.3 | 0.000779/1.74/31.9 | 0.000838/1.98/29, the next AGAINST it after 0.02/5.4/42.5 | 0.0258/4.15/42.3 | 0.0135/3.19/40.4; the ask: moved
  together with it 82 | 75 | 53, together against it 5 | 2 | 5; its next move with the reading 1,448 | 1,456 | 1,423, against 704 | 802 | 623 (above | above | above
  beside the slid counts); the next move WITH it came after, in seconds, 0.000671/1.31/24.5 | 0.000685/1.04/29.5 | 0.00076/1.44/29.8, the next AGAINST it after
  0.0886/6.18/39 | 0.262/5.87/48.8 | 0.17/5.1/36.4; the print: moved together with it 517 | 463 | 451, together against it 29 | 17 | 33; its next move with the reading
  1,012 | 1,010 | 1,034, against 1,140 | 1,248 | 1,012 (inside | inside | inside beside the slid counts); the next move WITH it came after, in seconds, 0.0259/4.73/35.3 |
  0.0216/4.31/37.6 | 0.0294/4.47/45.9, the next AGAINST it after 0.036/5.68/51.1 | 0.218/7.05/55 | 0.0801/6.6/57. LINE_20S_TURN CAME UP (times 11,204 | 12,654 | 9,909; it
  stood, in seconds, a tenth / half / nine tenths of the times under 0.0046/0.359/5.72 | 0.00499/0.324/4.91 | 0.00491/0.46/5.62); the bid: moved together with it 207 |
  273 | 216, together against it 14 | 9 | 10; its next move with the reading 7,269 | 8,144 | 6,185, against 3,935 | 4,510 | 3,724 (above | inside | above beside the slid
  counts); the next move WITH it came after, in seconds, 0.000947/0.973/13.2 | 0.00122/1.21/13.7 | 0.000813/0.673/10.5, the next AGAINST it after 0.0368/2.92/18.2 |
  0.0373/2.94/16.3 | 0.0296/2.58/17.1; the ask: moved together with it 1,875 | 2,268 | 2,104, together against it 2 | 0 | 1; its next move with the reading 5,746 | 6,554
  | 4,656, against 5,458 | 6,100 | 5,253 (above | inside | above beside the slid counts); the next move WITH it came after, in seconds, 0.000922/1.24/14.1 |
  0.00115/1.48/14.3 | 0.000893/0.99/12, the next AGAINST it after 0.00671/2.16/15.1 | 0.00882/1.96/15.1 | 0.00651/1.98/13.3; the print: moved together with it 2,471 |
  2,861 | 2,287, together against it 65 | 42 | 61; its next move with the reading 5,403 | 5,877 | 4,369, against 5,801 | 6,777 | 5,540 (inside | inside | below beside the
  slid counts); the next move WITH it came after, in seconds, 0.0499/3.17/21.3 | 0.128/3.58/20.7 | 0.0551/3.12/20.6, the next AGAINST it after 0.0186/2.78/17 |
  0.0173/2.19/16.1 | 0.0276/2.93/18.3. LINE_20S_TURN CAME DOWN (times 11,149 | 12,659 | 9,959; it stood, in seconds, a tenth / half / nine tenths of the times under
  0.00452/0.322/5.38 | 0.00519/0.335/4.8 | 0.00509/0.477/5.94); the bid: moved together with it 2,009 | 2,109 | 2,157, together against it 4 | 3 | 1; its next move with
  the reading 5,525 | 6,172 | 5,035, against 5,624 | 6,487 | 4,924 (inside | inside | above beside the slid counts); the next move WITH it came after, in seconds,
  0.000993/1.23/13.8 | 0.00103/1.26/12.6 | 0.000915/1.2/13.5, the next AGAINST it after 0.00892/2.18/16 | 0.00779/2.17/16.1 | 0.00452/1.47/13; the ask: moved together
  with it 235 | 229 | 218, together against it 12 | 14 | 13; its next move with the reading 7,071 | 7,893 | 6,553, against 4,078 | 4,766 | 3,406 (inside | inside | above
  beside the slid counts); the next move WITH it came after, in seconds, 0.00105/1.08/12.5 | 0.00097/0.889/12.3 | 0.000874/1.07/11.8, the next AGAINST it after
  0.0307/3.21/18.6 | 0.0439/3.01/17.7 | 0.0154/2.18/14.8; the print: moved together with it 2,504 | 2,777 | 2,330, together against it 68 | 50 | 45; its next move with
  the reading 5,020 | 5,903 | 5,016, against 6,129 | 6,756 | 4,943 (inside | inside | inside beside the slid counts); the next move WITH it came after, in seconds,
  0.0882/3.24/17.4 | 0.0411/2.63/16.9 | 0.0848/3.26/19.5, the next AGAINST it after 0.0183/2.69/19.9 | 0.027/2.97/19.3 | 0.0183/2.68/19.9. LINE_60S_SIDE CAME UP (times
  1,311 | 1,269 | 1,168; it stood, in seconds, a tenth / half / nine tenths of the times under 0.0165/8.81/75.9 | 0.0146/7.69/75.6 | 0.0331/10.9/77.4); the bid: moved
  together with it 40 | 49 | 37, together against it 1 | 1 | 1; its next move with the reading 926 | 890 | 770, against 384 | 379 | 398 (above | above | above beside the
  slid counts); the next move WITH it came after, in seconds, 0.000617/1.56/42.7 | 0.000723/1.58/40.2 | 0.000685/0.439/38.3, the next AGAINST it after 0.145/7.66/52.8 |
  0.0312/5.71/60.3 | 0.125/6.07/58.1; the ask: moved together with it 326 | 320 | 321, together against it 0 | 0 | 0; its next move with the reading 671 | 646 | 580,
  against 639 | 623 | 588 (above | above | above beside the slid counts); the next move WITH it came after, in seconds, 0.000967/2.33/36.3 | 0.0011/2.2/37.4 |
  0.000703/1.56/37.1, the next AGAINST it after 0.0147/5.57/52.8 | 0.0129/4.03/61.3 | 0.0174/5.55/62.9; the print: moved together with it 269 | 295 | 269, together
  against it 22 | 14 | 17; its next move with the reading 623 | 624 | 570, against 687 | 645 | 598 (below | inside | inside beside the slid counts); the next move WITH it
  came after, in seconds, 0.0237/5.89/70.2 | 0.0333/6.58/59 | 0.0175/6.02/73.7, the next AGAINST it after 0.197/7.64/58.5 | 0.0241/5.03/60.4 | 0.0582/6.05/63.1.
  LINE_60S_SIDE CAME DOWN (times 1,235 | 1,310 | 1,142; it stood, in seconds, a tenth / half / nine tenths of the times under 0.013/7.9/65.9 | 0.0202/8.68/75.9 |
  0.0239/8.53/73.1); the bid: moved together with it 309 | 286 | 270, together against it 0 | 0 | 0; its next move with the reading 588 | 629 | 605, against 647 | 681 |
  537 (inside | above | above beside the slid counts); the next move WITH it came after, in seconds, 0.000756/1.81/35 | 0.000924/2.47/36.9 | 0.000829/2.26/39.9, the next
  AGAINST it after 0.0122/5.01/52.1 | 0.0205/5.28/52.2 | 0.011/4.21/46.1; the ask: moved together with it 40 | 28 | 19, together against it 2 | 1 | 5; its next move with
  the reading 791 | 900 | 791, against 444 | 410 | 351 (above | above | above beside the slid counts); the next move WITH it came after, in seconds, 0.000755/1.14/33.1 |
  0.000685/1.48/43.8 | 0.000841/1.44/38.7, the next AGAINST it after 0.0456/6.43/50.6 | 0.243/6.72/57.2 | 0.223/6.08/38.4; the print: moved together with it 266 | 248 |
  227, together against it 15 | 15 | 14; its next move with the reading 590 | 614 | 590, against 645 | 696 | 552 (inside | inside | inside beside the slid counts); the
  next move WITH it came after, in seconds, 0.0268/6.1/41.1 | 0.0247/4.82/49.2 | 0.04/5.57/48.2, the next AGAINST it after 0.0189/5.67/78.3 | 0.19/7.43/68.7 |
  0.175/7.51/60. LINE_60S_TURN CAME UP (times 11,703 | 13,036 | 10,434; it stood, in seconds, a tenth / half / nine tenths of the times under 0.00481/0.392/6.59 |
  0.00506/0.394/5.73 | 0.00531/0.535/6.53); the bid: moved together with it 206 | 279 | 238, together against it 14 | 10 | 13; its next move with the reading 7,601 |
  8,405 | 6,457, against 4,101 | 4,631 | 3,976 (above | above | above beside the slid counts); the next move WITH it came after, in seconds, 0.000924/1.04/14.2 |
  0.00121/1.35/16.2 | 0.000824/0.773/12.8, the next AGAINST it after 0.0386/3.13/21.4 | 0.0382/3.01/18.6 | 0.0315/2.82/19.8; the ask: moved together with it 1,981 | 2,372
  | 2,172, together against it 1 | 0 | 1; its next move with the reading 6,019 | 6,685 | 4,871, against 5,683 | 6,351 | 5,563 (above | inside | above beside the slid
  counts); the next move WITH it came after, in seconds, 0.000912/1.38/15.3 | 0.00121/1.65/17.2 | 0.000928/1.18/15.2, the next AGAINST it after 0.00719/2.41/18.8 |
  0.00946/2.08/18.4 | 0.00699/2.24/17.7; the print: moved together with it 2,541 | 2,957 | 2,347, together against it 70 | 50 | 69; its next move with the reading 5,561 |
  6,109 | 4,690, against 6,141 | 6,926 | 5,743 (inside | inside | below beside the slid counts); the next move WITH it came after, in seconds, 0.0487/3.43/23.1 |
  0.172/4/23.9 | 0.0592/3.59/26.3, the next AGAINST it after 0.0216/2.93/20.2 | 0.0179/2.39/18.6 | 0.0296/3.16/20.3. LINE_60S_TURN CAME DOWN (times 11,687 | 13,033 |
  10,455; it stood, in seconds, a tenth / half / nine tenths of the times under 0.00477/0.404/6.62 | 0.00519/0.388/5.75 | 0.00535/0.552/7.07); the bid: moved together
  with it 2,086 | 2,163 | 2,257, together against it 4 | 2 | 2; its next move with the reading 5,763 | 6,371 | 5,293, against 5,923 | 6,662 | 5,162 (inside | inside |
  above beside the slid counts); the next move WITH it came after, in seconds, 0.0011/1.53/16.7 | 0.00105/1.26/14.4 | 0.000926/1.37/16.2, the next AGAINST it after
  0.00921/2.36/18 | 0.00833/2.53/20.5 | 0.00493/1.83/15.8; the ask: moved together with it 254 | 231 | 218, together against it 12 | 14 | 10; its next move with the
  reading 7,355 | 8,113 | 6,871, against 4,330 | 4,920 | 3,584 (inside | inside | above beside the slid counts); the next move WITH it came after, in seconds,
  0.00109/1.25/14.9 | 0.000991/0.983/14.6 | 0.000919/1.2/14.6, the next AGAINST it after 0.0312/3.24/19.7 | 0.0416/3.4/21.9 | 0.0177/2.7/17.5; the print: moved together
  with it 2,570 | 2,821 | 2,387, together against it 72 | 54 | 51; its next move with the reading 5,394 | 6,059 | 5,216, against 6,291 | 6,973 | 5,239 (inside | inside |
  inside beside the slid counts); the next move WITH it came after, in seconds, 0.109/3.47/21.3 | 0.0462/2.8/19.8 | 0.079/3.54/21.1, the next AGAINST it after
  0.018/2.9/22.1 | 0.0302/3.23/21.7 | 0.022/3.23/25.2. FLOW_300S_SIDE CAME UP (times 503 | 456 | 431; it stood, in seconds, a tenth / half / nine tenths of the times
  under 0.0193/12.4/300 | 0.0185/9.26/300 | 0.026/16.7/353); the bid: moved together with it 15 | 16 | 15, together against it 2 | 1 | 1; its next move with the reading
  342 | 324 | 285, against 161 | 132 | 146 (above | above | above beside the slid counts); the next move WITH it came after, in seconds, 0.00066/1.06/55.5 |
  0.000852/1.17/57.5 | 0.000755/0.389/68.2, the next AGAINST it after 0.0177/6.33/57.5 | 0.0166/6.63/65.3 | 0.136/8.99/123; the ask: moved together with it 149 | 122 |
  125, together against it 0 | 0 | 0; its next move with the reading 239 | 218 | 220, against 264 | 238 | 211 (above | inside | above beside the slid counts); the next
  move WITH it came after, in seconds, 0.0013/2.14/56 | 0.001/3.19/76.2 | 0.00123/1.82/48.4, the next AGAINST it after 0.0067/4.31/47.7 | 0.00905/4.87/63.8 |
  0.00882/4.92/93; the print: moved together with it 90 | 91 | 108, together against it 9 | 5 | 7; its next move with the reading 255 | 222 | 218, against 248 | 234 | 213
  (inside | inside | inside beside the slid counts); the next move WITH it came after, in seconds, 0.0185/7.81/82.7 | 0.0233/8.61/71 | 0.0164/7.75/141, the next AGAINST
  it after 0.0203/6.06/55.9 | 0.024/6.62/85.2 | 0.106/4.82/65.6. FLOW_300S_SIDE CAME DOWN (times 487 | 443 | 410; it stood, in seconds, a tenth / half / nine tenths of
  the times under 0.0109/9.03/300 | 0.0167/9.94/303 | 0.0469/10.9/302); the bid: moved together with it 137 | 97 | 95, together against it 0 | 0 | 0; its next move with
  the reading 242 | 201 | 229, against 245 | 242 | 181 (inside | inside | above beside the slid counts); the next move WITH it came after, in seconds, 0.00103/2.23/39.1 |
  0.000714/1.13/44.1 | 0.000719/4.87/75.2, the next AGAINST it after 0.00973/4.45/66.2 | 0.0183/4.56/71.4 | 0.0151/3.98/80.3; the ask: moved together with it 18 | 11 |
  10, together against it 3 | 1 | 0; its next move with the reading 334 | 291 | 272, against 153 | 152 | 138 (above | above | above beside the slid counts); the next move
  WITH it came after, in seconds, 0.000537/0.701/32.1 | 0.000559/0.126/39.8 | 0.00102/1.41/58.4, the next AGAINST it after 0.0209/6.87/54.2 | 0.116/5.44/73.5 |
  0.335/7.28/94.9; the print: moved together with it 108 | 78 | 92, together against it 9 | 1 | 1; its next move with the reading 237 | 201 | 187, against 250 | 242 | 223
  (inside | inside | inside beside the slid counts); the next move WITH it came after, in seconds, 0.0174/5.48/49.3 | 0.0121/4.13/46.5 | 0.0215/5.99/68.3, the next
  AGAINST it after 0.0267/6.95/60.7 | 0.0151/5.84/69.7 | 0.0401/8.53/92.7. FLOW_300S_TURN CAME UP (times 11,803 | 12,983 | 10,606; it stood, in seconds, a tenth / half /
  nine tenths of the times under 0.00488/0.447/7.09 | 0.00521/0.451/6.65 | 0.00546/0.585/7.55); the bid: moved together with it 218 | 280 | 239, together against it 12 |
  11 | 11; its next move with the reading 7,566 | 8,596 | 6,502, against 4,237 | 4,387 | 4,103 (above | above | above beside the slid counts); the next move WITH it came
  after, in seconds, 0.000909/1.05/17.7 | 0.00123/1.51/17.2 | 0.000841/0.837/14.2, the next AGAINST it after 0.0443/3.74/27.1 | 0.0348/3.53/25.2 | 0.0382/3.41/24.2; the
  ask: moved together with it 2,032 | 2,331 | 2,183, together against it 1 | 0 | 1; its next move with the reading 5,904 | 6,833 | 4,984, against 5,899 | 6,150 | 5,621
  (above | above | above beside the slid counts); the next move WITH it came after, in seconds, 0.000944/1.4/18.5 | 0.00117/1.86/18.7 | 0.000955/1.32/16.6, the next
  AGAINST it after 0.00742/2.62/22.6 | 0.00926/2.39/23 | 0.0077/2.73/20.7; the print: moved together with it 2,626 | 2,979 | 2,393, together against it 78 | 50 | 74; its
  next move with the reading 5,617 | 6,117 | 4,807, against 6,186 | 6,865 | 5,798 (inside | inside | below beside the slid counts); the next move WITH it came after, in
  seconds, 0.0589/4.15/28.8 | 0.183/4.38/26 | 0.0639/3.95/29.3, the next AGAINST it after 0.0228/3.16/22.7 | 0.0167/2.68/20.5 | 0.0296/3.62/23.6. FLOW_300S_TURN CAME DOWN
  (times 11,801 | 12,982 | 10,607; it stood, in seconds, a tenth / half / nine tenths of the times under 0.00481/0.451/7.36 | 0.0051/0.446/6.44 | 0.00539/0.56/7.55); the
  bid: moved together with it 2,093 | 2,198 | 2,289, together against it 5 | 2 | 1; its next move with the reading 5,896 | 6,094 | 5,419, against 5,905 | 6,888 | 5,187
  (inside | inside | above beside the slid counts); the next move WITH it came after, in seconds, 0.00109/1.71/20.9 | 0.000999/1.44/18 | 0.000899/1.61/19.4, the next
  AGAINST it after 0.00953/2.72/23.3 | 0.00825/2.8/21.7 | 0.00493/1.91/16.4; the ask: moved together with it 239 | 232 | 224, together against it 17 | 14 | 15; its next
  move with the reading 7,564 | 7,943 | 6,944, against 4,237 | 5,039 | 3,663 (inside | inside | inside beside the slid counts); the next move WITH it came after, in
  seconds, 0.0011/1.41/18.5 | 0.000938/1.01/18.1 | 0.000887/1.3/16.5, the next AGAINST it after 0.0329/3.68/25.2 | 0.0519/3.96/24.6 | 0.0194/2.9/20.2; the print: moved
  together with it 2,590 | 2,862 | 2,420, together against it 75 | 49 | 57; its next move with the reading 5,420 | 5,951 | 5,291, against 6,381 | 7,031 | 5,315 (inside |
  inside | inside beside the slid counts); the next move WITH it came after, in seconds, 0.128/3.91/24.9 | 0.0433/3.22/22.7 | 0.0823/4.03/25.4, the next AGAINST it after
  0.0195/3.45/26.9 | 0.0331/3.57/23.8 | 0.022/3.37/26.4.
  (6) THINGS TO READ BESIDE EVERY COUNT ABOVE (what could explain it; the first five are the reading of reviewer run 1051, whose own counts are in its hand-back kept word
  for word, `paper-trading-20261123/reviews-20261124/REVIEW_RUN_1051_THE_NATURAL_GAS_LOOK_AHEAD_PROGRAM_BEFORE_ITS_TABLES_ARE_PLACED.md`). (a) THE SIZE AT THE BEST QUOTE
  BEFORE A BID DOWN OR AN ASK UP IS MOSTLY THAT QUOTE EMPTYING: the side about to give way is the small one, and the reading is young (in (2): bid down 7,939 with, 413
  against on 2023-10-02; the reviewer's count: half of them under 12 thousandths of a second old). It says a quote is about to go; by itself it does not say price goes
  on. (b) A READING OF THE BOOK COMES OVER MOSTLY BY THE QUOTE MOVING: in (5) the size at the best quote came up TOGETHER with a bid move AGAINST it 4,969 | 5,220 | 5,778
  times (the bid stepped down onto a fuller level), and the bid's next move was then up about two to one: much of that is THE BOUNCE (the reviewer's count: a bid move
  goes opposite to the bid move before it in 13,330 of 17,379 | 14,779 of 18,755 | 14,810 of 19,751). (c) THE PRINT CROSSES THE GAP: before a print's move the three turns
  stand AGAINST it (in (3), below): the 20-second line's turn out to 1 to 2 seconds on all three trade days, the 60-second line's to 0.5 to 5 seconds, the flow over 300
  seconds' to between 0.01 and 2 seconds; a print at the ask after prints at the bid; the print's next move after a reading came over stands inside its slid counts nearly
  everywhere. (d) AFTER A MOVE THE LINES FOLLOW IT: in (4) the side and the turn of the lines stand with the move for seconds after it on all three trade days, which is
  the move's own trade in the line; and at a line's own span after the move (20, 60, 300 seconds; section H) the count swings the other way, the same trade leaving the
  span: both are arithmetic, not a reading of what comes. (e) THE WHOLE BOOK stands on one side through most of a trade day (2023-10-03 nearly all of it): that is the
  trade day's tilt, not a look-ahead. (f) MANY MOVES OF THE QUOTE DO NOT LAST (the reviewer's count: 4,555 of the 8,658 bid moves up of 2023-10-02 were undone within a
  tenth of a second); nearly every move is one price step ((1)). (g) No quote was crossed, locked or empty at any exchange event's end of the three trade days, and no
  side ever had fewer than 114 | 127 | 140 price levels.
  (7) WHAT STOOD, IN PLAIN WORDS, FOR THE JOBS IT SERVES. WHERE IT SHOWS: at THE QUOTE (the bid's and the ask's next change), in the size at the best quote and the best 2
  to 3 levels and in the last turn of the three flow lines. WHERE IT DOES NOT: the print's next move; which side of zero a line is on (small, and not on every trade day);
  the best 10 levels. HOW FAR, BEFORE A MOVE OF THE QUOTE (from (3)): at a thousandth of a second before it the three turns stand clear of every slid count for every kind
  of quote move on all three trade days, and stay clear to between 1 and 20 thousandths of a second; the size at the best quote does so before a bid up, a bid down and an
  ask up on all three trade days and before an ask down on two of the three (2023-10-03 is inside), and stays clear longer before a bid down (to 0.5 s | 0.01 s | 20 s)
  and an ask up (to 0.1 s | 2 s | 0.01 s). AFTER A READING COMES OVER (from (5), the bid and the ask, both ways, the three trade days): half of the quote's next moves
  WITH it come within 0.03 to 0.45 second for the size at the best quote and within 0.67 to 1.86 seconds for a turn of a line; nine in ten within 8.4 to 13.4 seconds and
  within 10.5 to 20.9 seconds; the next move AGAINST it comes later (by the half) in 136 of the 144 pairs of reading, way, quote and trade day. THE LEAN FADES WITH
  DISTANCE AND DOES NOT PEAK AT A LAG: no single look-ahead time is written. START: it reads the next fraction of a second at the quote; it is a layer for WHEN INSIDE A
  START the entry is taken (his: "We want to get in as low or high as possible"), laid on a start the other pieces already call. DIRECTION: it joins D-01 (the larger size
  at the best quote, about two to one) and puts a time on it. HOLD and EXIT: not read here.
  (8) WHERE IT LIES AND WHAT IT STANDS ON. The daily files, `afterwards/look-ahead/` (READ-FIRST.txt; `research-look-ahead-moves-<trade day>.parquet`;
  `research-look-ahead-readings-<trade day>.parquet`; `LOOK-AHEAD-<trade day>.json` with every column's known-at and every count), one signed commit a branch:
  `root-rows-20231002` `4f2d556`, `root-rows-20231003` `3b55567`, `root-rows-20231017` `822a018`. The whole counts: section H of this file. Program: Markets
  `root/look_ahead.py` with `tests/root/test_look_ahead.py` (`1a397e1`, `e2f7ed4`; mended `9a114ad`: 12 checks passed on each of the three trade days, among them every
  count made again from the two written tables alone, and the best K levels found afresh at every exchange event's end from a stored picture on). REVIEWER RUN 1051 read
  the program at `e2f7ed4`: no count and no cell differed in anything it counted again; six musts on the WORDS of columns and on the slid count after a move, mended in
  `9a114ad` (the two tables of `9a114ad` are byte for byte those of `e2f7ed4`; the receipt is the mended one). THE MEND WAS READ BY NO LATER REVIEWER. It is a count made
  afterwards on stored files: nothing of it is handed to a decider as it is; the readings themselves (the sizes, the lines' turns) are known at their own tick. NOT A
  PIECE YET: nothing is registered from it. NEXT: N-25 (the layer laid on the starts).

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

- PT-02 (EXIT; PAPER) THE EXITS FROM THE KEPT JOURNAL OF THE SHORT RUN: FOR EVERY TRADE AND EVERY EXIT PIECE, THE FIRST HOLD CALL ON WHICH THE PIECE SAID CLOSE, AND THE
  QUOTE OF THE STORED ROWS STANDING THERE. ONE HALF HOUR; 845 TRADES FROM 217 PARENT STARTS ON 777 DISTINCT MOMENTS; 33 OF THE 58 PIECE NAMES EVER SAID CLOSE.
  NOTHING HERE IS A FINDING ABOUT AN EXIT YET: IT IS THE RECORD OF WHICH PIECE SPOKE WHERE, KEPT TO BE LAID BESIDE THE NEXT RUNS (2026-12-26, forty-second and
  forty-third sessions; his words of 2026-12-25: "We will have to test the exits after we do the starts"). PROVISIONAL AND GROSS. No run was made for it: it reads
  the kept journal of PT-01's run (`paper-trading/13dd4a06e157480988cb1aa6a07a76b2/`, the half hour 18:30 to 19:00 Eastern of trade day 2023-10-02) and the stored rows.
  WHAT WAS MADE. (i) Markets `tools/decider/exits_from_holds.py` (builder run 1034, `a7ab5f8`; read by reviewer 1035): from `holds.jsonl.gz`, for every trade
  and every piece, the first hold call on which the piece said close, its reason and its reading; 845 trades, 49,010 trade-and-piece lines. (ii) Markets
  `tools/decider/exits_at_the_quote.py` (builder runs 1041 and 1043, `b6da690`, `8d0dfee`, `e35bca1`; read by reviewer 1042): beside every first close the best bid
  and ask of the stored rows standing at that tick and the bid's and the ask's change from the trade's first hold call, each its own, in whole price steps, counted
  with the trade as plus; and every MOMENT once beside its trades (a piece, a side, a tick: 777). THE CHECKS, on the real kept run and the real stored rows:
  `tests/agent_program/test_exits_at_the_quote.py` 9 passed (11 s, 434 MB, no lock; shown red twice by the builders); `tests/agent_program/test_exits_from_holds.py`
  9 passed at builder 1041's commit `488611e`, brought in as `8d0dfee` (261 s, 418 MB; it unpacks 12 GB of journal: not run again unless its files change). REVIEWER 1042 counted 84 figures of the second table
  and 30 of the moments table again from the stored files by its own walk: 0 differed; three pieces' own journaled quotes (743, 547 and 74 trades) agreed with the
  tables on every trade. THE TABLES AND BOTH RECEIPTS are placed beside the kept run: `paper-trading/13dd4a06e157480988cb1aa6a07a76b2/readings-s43/` (READ-FIRST.txt).
  WHAT THE RECEIPT HOLDS. The run's own picking ended 496 trades on the exit state and 349 were open at the end of the half hour. Of the 58 piece
  names 33 said close on at least one trade and 25 never did before the trade ended (all 9 `(hold)` pieces among them: a hold piece does not say close).
  EACH PIECE THAT SAID CLOSE, ITS OWN LINE, AS THE RECEIPT HOLDS IT (plain counts; nothing averaged, ranked or summed across pieces):
  rule_close: said close on 179 trades; distinct moments buy 78, sell 53; the earliest alone 0, with others 53; went on saying close 174, fell silent again 0, its first close was the trade's last hold call 5. The closing side's quote from the trade's first hold call to the piece's first close, steps:trades, buys by the bid [-3:1 -2:6 -1:16 0:68 1:12 2:2 3:3], sells by the ask [-3:1 -2:3 -1:19 0:32 1:9 2:3 4:1 5:3].
  give_back: said close on 224 trades; distinct moments buy 5, sell 8; the earliest alone 0, with others 6; went on saying close 1, fell silent again 223, its first close was the trade's last hold call 0. The closing side's quote from the trade's first hold call to the piece's first close, steps:trades, buys by the bid [0:7 1:17 2:31 3:55 4:24 5:23 6:10 7:6 8:3], sells by the ask [-1:2 0:3 1:14 2:8 3:5 4:13 5:3].
  give_back_also_before_profit: said close on 739 trades; distinct moments buy 23, sell 43; the earliest alone 0, with others 340; went on saying close 89, fell silent again 650, its first close was the trade's last hold call 0. The closing side's quote from the trade's first hold call to the piece's first close, steps:trades, buys by the bid [-2:8 -1:203 0:122 1:43 2:31 3:28 4:7], sells by the ask [-3:4 -2:8 -1:137 0:82 1:38 2:17 3:8 4:3].
  second_decider_ground_2_same_run: said close on 1 trades; distinct moments buy 0, sell 1; the earliest alone 1, with others 0; went on saying close 1, fell silent again 0, its first close was the trade's last hold call 0. The closing side's quote from the trade's first hold call to the piece's first close, steps:trades, buys by the bid [none], sells by the ask [0:1].
  second_decider_ground_3_crossed_quote: said close on 74 trades; distinct moments buy 2, sell 2; the earliest alone 0, with others 0; went on saying close 0, fell silent again 74, its first close was the trade's last hold call 0. The closing side's quote from the trade's first hold call to the piece's first close, steps:trades, buys by the bid [-2:2 -1:2 0:10 1:14 2:21 3:4 4:4 5:5 6:1], sells by the ask [0:4 1:5 2:2].
  o3a_line20_against_the_trade: said close on 111 trades; distinct moments buy 20, sell 28; the earliest alone 5, with others 29; went on saying close 0, fell silent again 83, its first close was the trade's last hold call 28. The closing side's quote from the trade's first hold call to the piece's first close, steps:trades, buys by the bid [-8:2 -7:1 -5:1 -2:2 0:35 1:20 2:4], sells by the ask [-3:2 -2:1 -1:1 0:26 1:13 2:2 3:1].
  o3b_leader_weakening: said close on 85 trades; distinct moments buy 7, sell 6; the earliest alone 4, with others 1; went on saying close 0, fell silent again 85, its first close was the trade's last hold call 0. The closing side's quote from the trade's first hold call to the piece's first close, steps:trades, buys by the bid [-2:2 0:14 1:9 2:15 3:5 4:5 5:3 6:1], sells by the ask [-5:1 -4:2 -2:2 -1:1 0:3 1:3 2:1 3:4 4:5 5:4 7:1 8:2 9:2].
  o3c_dipole_against_the_trade: said close on 69 trades; distinct moments buy 13, sell 16; the earliest alone 5, with others 26; went on saying close 0, fell silent again 69, its first close was the trade's last hold call 0. The closing side's quote from the trade's first hold call to the piece's first close, steps:trades, buys by the bid [-1:3 0:20 1:9 2:12 3:3], sells by the ask [0:19 1:3].
  o3d_first_level_against_the_trade: said close on 106 trades; distinct moments buy 37, sell 32; the earliest alone 47, with others 26; went on saying close 5, fell silent again 100, its first close was the trade's last hold call 1. The closing side's quote from the trade's first hold call to the piece's first close, steps:trades, buys by the bid [-3:2 -2:2 -1:5 0:43 1:8 2:1], sells by the ask [-2:2 -1:1 0:29 1:8 2:2 4:3].
  o4_step_against: said close on 743 trades; distinct moments buy 24, sell 45; the earliest alone 30, with others 343; went on saying close 0, fell silent again 743, its first close was the trade's last hold call 0. The closing side's quote from the trade's first hold call to the piece's first close, steps:trades, buys by the bid [-2:8 -1:199 0:129 1:43 2:28 3:28 4:7], sells by the ask [-3:4 -2:8 -1:133 0:93 1:38 2:17 3:8].
  o5_step_against_with_the_dipole: said close on 547 trades; distinct moments buy 9, sell 29; the earliest alone 0, with others 125; went on saying close 0, fell silent again 547, its first close was the trade's last hold call 0. The closing side's quote from the trade's first hold call to the piece's first close, steps:trades, buys by the bid [-2:4 -1:58 0:94 1:58 2:32 3:68 4:19 5:4], sells by the ask [-2:19 -1:83 0:63 1:23 2:14 3:8].
  step_with_the_20s_line_on_its_side (exit): said close on 546 trades; distinct moments buy 14, sell 28; the earliest alone 33, with others 103; went on saying close 0, fell silent again 544, its first close was the trade's last hold call 2. The closing side's quote from the trade's first hold call to the piece's first close, steps:trades, buys by the bid [-1:60 0:92 1:24 2:28 3:68 4:19 5:23 6:7 7:8 8:4 9:4], sells by the ask [-2:8 -1:77 0:71 1:39 2:14].
  line_against_the_trade_once_the_dipole_is_with (exit): said close on 496 trades; distinct moments buy 2, sell 11; the earliest alone 18, with others 27; went on saying close 0, fell silent again 0, its first close was the trade's last hold call 496. The closing side's quote from the trade's first hold call to the piece's first close, steps:trades, buys by the bid [-8:12 -7:26 -5:24 -4:4 -2:12 0:41 1:15], sells by the ask [-3:16 -2:22 -1:53 0:126 1:56 2:56 3:8 4:14 5:8 6:3].
  hump_of_the_line_has_ended (exit): said close on 676 trades; distinct moments buy 32, sell 24; the earliest alone 206, with others 61; went on saying close 626, fell silent again 0, its first close was the trade's last hold call 50. The closing side's quote from the trade's first hold call to the piece's first close, steps:trades, buys by the bid [-2:8 -1:22 0:272 1:95 2:23 3:7], sells by the ask [-3:4 -2:8 -1:20 0:127 1:40 2:35 3:3 4:12].
  hold_state_has_ended (exit): said close on 426 trades; distinct moments buy 9, sell 3; the earliest alone 22, with others 28; went on saying close 66, fell silent again 360, its first close was the trade's last hold call 0. The closing side's quote from the trade's first hold call to the piece's first close, steps:trades, buys by the bid [-2:8 -1:50 0:106 1:51 2:100 3:30 4:4], sells by the ask [-2:8 -1:8 0:9 1:19 2:4 4:4 5:14 6:8 7:3].
  rule_CL01_close (exit): said close on 5 trades; distinct moments buy 4, sell 1; the earliest alone 0, with others 1; went on saying close 0, fell silent again 5, its first close was the trade's last hold call 0. The closing side's quote from the trade's first hold call to the piece's first close, steps:trades, buys by the bid [-1:1 0:2 1:1], sells by the ask [5:1].
  rule_CL02_close (exit): said close on 8 trades; distinct moments buy 4, sell 4; the earliest alone 0, with others 6; went on saying close 0, fell silent again 7, its first close was the trade's last hold call 1. The closing side's quote from the trade's first hold call to the piece's first close, steps:trades, buys by the bid [-1:1 0:3], sells by the ask [-1:1 0:3].
  rule_CL03_close (exit): said close on 27 trades; distinct moments buy 21, sell 6; the earliest alone 0, with others 5; went on saying close 0, fell silent again 27, its first close was the trade's last hold call 0. The closing side's quote from the trade's first hold call to the piece's first close, steps:trades, buys by the bid [-2:1 -1:4 0:14 1:1 3:1], sells by the ask [0:2 1:3 5:1].
  rule_CL04_close (exit): said close on 2 trades; distinct moments buy 2, sell 0; the earliest alone 0, with others 2; went on saying close 0, fell silent again 2, its first close was the trade's last hold call 0. The closing side's quote from the trade's first hold call to the piece's first close, steps:trades, buys by the bid [0:2], sells by the ask [none].
  rule_CL05_close (exit): said close on 7 trades; distinct moments buy 5, sell 2; the earliest alone 0, with others 0; went on saying close 0, fell silent again 7, its first close was the trade's last hold call 0. The closing side's quote from the trade's first hold call to the piece's first close, steps:trades, buys by the bid [-2:1 0:3 2:1], sells by the ask [-1:1 0:1].
  rule_CL06_close (exit): said close on 30 trades; distinct moments buy 17, sell 13; the earliest alone 0, with others 1; went on saying close 0, fell silent again 30, its first close was the trade's last hold call 0. The closing side's quote from the trade's first hold call to the piece's first close, steps:trades, buys by the bid [-2:1 -1:1 0:12 1:2 2:1], sells by the ask [-3:1 -2:1 -1:4 0:5 1:2].
  rule_CL07_close (exit): said close on 10 trades; distinct moments buy 10, sell 0; the earliest alone 0, with others 5; went on saying close 0, fell silent again 9, its first close was the trade's last hold call 1. The closing side's quote from the trade's first hold call to the piece's first close, steps:trades, buys by the bid [0:5 1:5], sells by the ask [none].
  rule_CL08_close (exit): said close on 5 trades; distinct moments buy 3, sell 2; the earliest alone 0, with others 3; went on saying close 0, fell silent again 5, its first close was the trade's last hold call 0. The closing side's quote from the trade's first hold call to the piece's first close, steps:trades, buys by the bid [0:2 3:1], sells by the ask [0:1 2:1].
  rule_CL09_close (exit): said close on 17 trades; distinct moments buy 3, sell 8; the earliest alone 0, with others 16; went on saying close 0, fell silent again 14, its first close was the trade's last hold call 3. The closing side's quote from the trade's first hold call to the piece's first close, steps:trades, buys by the bid [0:4], sells by the ask [-1:1 0:12].
  rule_CL10_close (exit): said close on 17 trades; distinct moments buy 8, sell 9; the earliest alone 0, with others 0; went on saying close 0, fell silent again 17, its first close was the trade's last hold call 0. The closing side's quote from the trade's first hold call to the piece's first close, steps:trades, buys by the bid [-2:2 -1:2 0:2 1:2], sells by the ask [-1:5 0:2 2:1 4:1].
  rule_CL11_close (exit): said close on 17 trades; distinct moments buy 9, sell 8; the earliest alone 0, with others 7; went on saying close 0, fell silent again 17, its first close was the trade's last hold call 0. The closing side's quote from the trade's first hold call to the piece's first close, steps:trades, buys by the bid [-3:1 -2:1 0:7], sells by the ask [-2:1 0:4 1:2 2:1].
  rule_CL13_close (exit): said close on 2 trades; distinct moments buy 1, sell 1; the earliest alone 0, with others 0; went on saying close 0, fell silent again 2, its first close was the trade's last hold call 0. The closing side's quote from the trade's first hold call to the piece's first close, steps:trades, buys by the bid [-1:1], sells by the ask [5:1].
  rule_CL14_close (exit): said close on 7 trades; distinct moments buy 5, sell 2; the earliest alone 0, with others 4; went on saying close 0, fell silent again 7, its first close was the trade's last hold call 0. The closing side's quote from the trade's first hold call to the piece's first close, steps:trades, buys by the bid [-1:1 0:4], sells by the ask [0:2].
  rule_CL15_close (exit): said close on 19 trades; distinct moments buy 11, sell 8; the earliest alone 0, with others 2; went on saying close 0, fell silent again 19, its first close was the trade's last hold call 0. The closing side's quote from the trade's first hold call to the piece's first close, steps:trades, buys by the bid [-1:4 0:6 3:1], sells by the ask [-2:1 -1:5 1:2].
  rule_CX03_close (exit): said close on 2 trades; distinct moments buy 2, sell 0; the earliest alone 0, with others 0; went on saying close 0, fell silent again 2, its first close was the trade's last hold call 0. The closing side's quote from the trade's first hold call to the piece's first close, steps:trades, buys by the bid [0:1 1:1], sells by the ask [none].
  rule_CX04_close (exit): said close on 2 trades; distinct moments buy 0, sell 2; the earliest alone 0, with others 0; went on saying close 0, fell silent again 2, its first close was the trade's last hold call 0. The closing side's quote from the trade's first hold call to the piece's first close, steps:trades, buys by the bid [none], sells by the ask [-1:2].
  rule_CX07_close (exit): said close on 1 trades; distinct moments buy 1, sell 0; the earliest alone 0, with others 0; went on saying close 0, fell silent again 1, its first close was the trade's last hold call 0. The closing side's quote from the trade's first hold call to the piece's first close, steps:trades, buys by the bid [-1:1], sells by the ask [none].
  rule_CX10_close (exit): said close on 1 trades; distinct moments buy 1, sell 0; the earliest alone 0, with others 1; went on saying close 0, fell silent again 1, its first close was the trade's last hold call 0. The closing side's quote from the trade's first hold call to the piece's first close, steps:trades, buys by the bid [0:1], sells by the ask [none].
  THE NAMES THAT NEVER SAID CLOSE BEFORE THE TRADE ENDED (a zero here is not a finding about an exit): second_decider_ground_1_suspended_additions, stop_end_of_the_stretch, rule_CL12_close (exit), rule_CL16_close (exit), rule_CL17_close (exit), rule_CX01_close (exit), rule_CX02_close (exit), rule_CX05_opening (exit), rule_CX06_opening (exit), rule_CX08_close (exit), rule_CX09_close (exit), rule_CX11_close (exit), rule_CX12_close (exit), rule_CX13_close (exit), rule_CX14_close (exit), rule_CX15_close (exit), line_with_the_trade_while_the_dipole_is_against (hold), ticks_held_since_the_start (hold), line_on_the_other_side_at_the_start (hold), line_and_dipole_both_against_at_the_start (hold), dipole_against_at_the_start (hold), dipole_against_at_the_tick_before_the_start (hold), line_has_crossed_zero_since_the_start (hold), rule_CX11_opening (hold), rule_CX12_opening (hold).
  CAUTIONS THAT GO WITH EVERY READING OF IT (reviewer 1035's points 5a to 5j and reviewer 1042's read; both kept word for word, `reviews-20261124/REVIEW_RUN_1035_*.md`,
  `REVIEW_RUN_1042_*.md`). (a) A TRADE'S ROWS END WHERE THE RUN CLOSED IT OR THE HALF HOUR ENDED: "never said close" means "not before the trade ended"; the piece the
  run itself acted on (`line_against_the_trade_once_the_dipole_is_with`) has its first close on the trade's last hold call on all 496 trades it closed, so nothing
  after it was seen. (b) "EVERY CALL NO READING" IS SEVERAL DIFFERENT THINGS (the state did not hold; a measure that is not a saying; another rule's close; the rule has
  no written close; a ground read only for its listed rules; no hump under way at the origin; does not speak on the trade's side): section F holds each piece's reasons
  word for word. (c) THE 845 TRADES COME FROM 217 PARENT STARTS AND SHARE TICKS: a count of trades is not a count of separate market moments; the moments are counted
  beside every piece. (d) `rule_close` AND THE TRADE'S OWN `rule_<rule>_close` ARE ONE READING UNDER TWO NAMES: either has a first close on 179 trades, both at
  the same tick on 179, differing on 0; CX05 (123 trades) and CX06 (94) have no such piece of their own; every "with others" count of
  these names holds the other name of the same reading. (e) "FELL SILENT AGAIN" means at least one later call was not a close, not that the piece stopped for good.
  (f) 155 trades have a first close on their first hold call and 21 have one hold call only (reviewer 1042). (g) THE SECONDS to a first close are counted from the
  trade's first hold call, not from its opening. (h) THE ROW OF A TRADE SHOWS THE BOOK BEFORE THAT TRADE TOOK FROM IT: of the 410 ticks the tables name, 65 are trade
  or fill rows, and on 37 of those the next other row shows a different quote (reviewer 1042). (i) ONE HALF HOUR of one trade day.
  (j) THE GIVE-BACK RESTS ON A FILL, NOT ON THE QUOTE. `give_back` and `give_back_also_before_profit` read their open profit as the paper venue's cash plus what is
  held at the quote (the platform's `paper_execution.py`), so WHICH TICK is their first close rests on the venue's opening fill. Reviewer 1042 took the implied
  opening price back from each first close: on 612 of the 739 trades it is the far side of the quote at the fill's nanosecond; on 127 it is not (107 stand 1 or 2
  steps worse for the trade, 20 stand 1 to 4 steps better; why is not shown: the venue's code was not read for it). NO FEE IS IN ANY FIGURE: every such profit is a
  whole number of price steps, and the kept run's maker and taker fee are 0. No other of the 58 names carries a fill. A give-back counted from the quote at the
  trade's first tick, as its own piece beside these two, is his call (his open question: which figure a paper result is read by).
  THE WHOLE PER-PIECE COUNTS (all 58 names, both sides, the bid's and the ask's change each its own, every reason of "no reading") are in THE FULL COUNT TABLES,
  section F.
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

- BS-05 (EXIT, HOLD; THE BIGGER SWINGS) STEP 5, THE WAY OUT WHEN WRONG: FOR EVERY CANDIDATE OF STEP 3, WHERE EACH OF THREE BAILS WOULD HAVE CLOSED ITS TRADE, WHAT STOOD
  THERE AND WHAT CAME. ALMOST EVERY LOW IS BROKEN BEFORE THE TRADE DAY ENDS, OFTEN LONG AFTER PRICE HAD GONE THE TRADE'S WAY; AT A NEW PRICE THE LOW IS THE ENTRY, SO THE BREAK
  IS ONE STEP AGAINST; THE SELLERS ARE BACK AT THE BREAK'S OWN PRINT ON MORE THAN HALF; BAIL 3 NEVER CLOSES LESS THAN 2 STEPS AGAINST; WHERE PRICE THEN WENT ON, BAIL 2 HAD
  MOSTLY ALREADY FIRED AND BAIL 3 MOSTLY HAD NOT; NEITHER THE TWO LINES AT THE BREAK NOR THE DEPTH AND LENGTH OF THE STAY BELOW THE LOW TELLS THE BREAK THAT GOES ON FROM THE
  ONE THAT DOES NOT; ALL OF IT ON ALL THREE TRADE DAYS AND BOTH WAYS (2026-12-26, forty-third session; his word: "Yes go ahead with step 5"). READ HIS WAY: what stood and
  what came, no right or wrong, no line drawn; THE THREE BAILS ARE THREE OPTIONS, each with its record, never a gate; a trade that goes further is better. PROVISIONAL AND
  GROSS (no fee, fill, slippage or other cost in any figure); each trade day and way its own. IT STANDS ON X-04 (the line back against the trade once the dipole is with
  it), H-03 and H-07 (the two lines against the trade and the hold state) and on BS-03 and BS-04, and reads the same two lines at the break of price's own low instead of
  at the stored program's trades.
  THE TABLE (Markets `root/swing_bails.py`, `db2f831`; built `9dc8a24`, mended `6bfe94d`, words `db2f831`). ONE LINE FOR EVERY CANDIDATE OF STEP 3'S TABLE, LINE FOR LINE
  (16,850 | 17,730 | 16,286 lines on 2023-10-02 | 2023-10-03 | 2023-10-17, 112 columns). The trade: bought at the candidate; THE LOW WE BOUGHT is the candidate's
  `low_price` (for a first print at a new price the low is the print before, so the entry stands one step from it or is the turn itself; for a line coming over it is the
  lowest print of the hump's stretch). A candidate for a turn down is the same trade turned over. THE THREE BAILS (WHERE WE BAIL: Greg, 2026-12-26, the forty-second
  session's page): BAIL 1 the low breaks (the first print after the entry below the low). BAIL 2 the low breaks AND THE SELLERS ARE BACK: the first place on the tape
  where the print standing is below the low while the 20-second line is below zero and the 60-second dipole is not above zero (below, at zero or empty), read at every
  print and at every moment trades leave a line's span: THIS ONE CLOSES THE TRADE. BAIL 3 a second lower low: after bail 1 a print above the lowest print so far (a bounce
  of any size, its size carried), then a print below that lowest print: THE BACKSTOP. A dip that stays at or above the low is never a bail. ALL THREE ARE WRITTEN DOWN ON
  EVERY TRADE; `closed_by` is his rule (bail 2 or bail 3, whichever fires first on the tape). Beside each bail: its place on the tape, its print, the best bid and ask
  standing there and the bid's and the ask's change from the entry (each its own; the row of a trade shows the book before that trade took from it; no fill is assumed, so
  neither change is a trade's result at the quote), how far price had gone and how far against before it, the seconds and the tape trades from the entry, each line's
  value and side there, whether it fired in the first stay below the low or a later one, and AFTERWARDS how far price came back, the first stay below the low (its end,
  length, deepest print, each line's most with and most against in it) and how far price then went on past the entry before a print below that deepest print.
  WHEN A COLUMN IS KNOWN: everything of a bail but `bail<n>_steps_came_back` and `bail<n>_before_it_went_on` holds nothing later than the place where the bail fires (the
  check cuts the tape at eight bails and the program's own making on the cut tape gives the same columns); that a bail did NOT fire is known only at the trade day's end.
  The table lies in `afterwards/swing-bails/` of each research trade day's daily files (`root-rows-20231002` `403cea2`, `root-rows-20231003` `13545e0`,
  `root-rows-20231017` `ccea3b7`, each with READ-FIRST.txt and its receipt) and is never handed to a decider as it is.
  THE CHECK (7 tests on the real tape): the table is step 3's placed table line for line; the three bails by a plain walk from each entry over the stored reads of the
  two lines; the first stay and how far price went on by a plain walk; the quote at the entry and at each bail through the rows gate; every column says when it is known
  and every count of the receipt recounted; the tape cut at eight bails. 7 passed on each of the three research trade days at `db2f831` (31 to 35 s, 642 MB at most: no
  lock); shown red on SIX deliberate mistakes, none committed. READ TWICE BY REVIEWER 1040 (kept word for word, `reviews-20261124/REVIEW_RUN_1040_*.md`): no wrong figure
  found in the tables (its own count from the stored rows: 2,040 figures of 20 lines agreed, then 100 of the ten new columns, 0 differed); its two must-mend points were
  both in the receipt (a key marked known at the entry; lines falling out of one group of counts) and were mended; its second read: nothing must be mended.
  LINES ARE NOT SEPARATE TRADES: many candidates stand on one low and share what came after it. The lines whose low broke stand on far fewer distinct first breaks:
  16,467 on 4,579 | 17,229 on 4,581 | 15,942 on 4,960 on the three trade days. Every count below is of LINES, cell by cell; the receipt gives each cell's distinct first breaks.
  WHAT THE RECEIPT HOLDS (counted by the program and counted again by the check). CANDIDATES AT A NEW PRICE, in the order 2023-10-02 up, down, 2023-10-03 up, down, 2023-10-17 up, down.
  (1) THE LOW NEVER BROKE BEFORE THE TRADE DAY'S END on 17, 151, 188, 50, 74, 97 of 5,000, 4,845, 5,229, 5,343, 4,977, 4,896 candidates; it broke on all the others. HOW FAR PRICE HAD
  GONE THE TRADE'S WAY BEFORE THE LOW BROKE (lines): no print between the entry and the break 508, 450, 418, 457, 629, 608; 0 steps 1,432, 1,336, 1,358, 1,432, 1,518, 1,458; 1 step
  1,156, 1,061, 1,243, 1,371, 936, 1,013; 2 to 4 1,078, 1,109, 1,221, 1,157, 994, 947; 5 to 9 404, 410, 432, 504, 425, 362; 10 to 19 243, 193, 257, 276, 181, 218; 20 or more
  162, 135, 112, 96, 220, 193. So a bail alone does not describe a trade: the low of a trade that went 20 steps is broken too, later; the way out when right and the
  bail are read together (step 6).
  (2) BAIL 2 fired AT BAIL 1'S OWN PRINT on 3,134, 3,056, 3,261, 3,141, 2,665, 3,347 lines; in the first stay below the low (that print among them) on
  3,836, 3,601, 3,780, 3,994, 3,468, 3,946; only in a later stay, after price had been back at or above the low, on 1,139, 1,048, 1,229, 1,281, 1,427, 814; never on
  8, 45, 32, 18, 8, 39.
  (3) BAIL 3 fired in the first stay on 836, 769, 747, 957, 992, 1,010; only in a later stay on 4,108, 3,695, 3,937, 4,259, 3,833, 3,628; never on
  39, 230, 357, 77, 78, 161.
  (4) HIS RULE: closed by bail 2 4,526, 4,212, 4,502, 4,653, 4,105, 4,342; by bail 3 416, 393, 483, 596, 723, 395; by both at one print 33, 44, 29, 26, 67, 31; by
  neither before the trade day's end 8, 45, 27, 18, 8, 31.
  (5) WHAT CAME AFTER THE FIRST STAY BELOW THE LOW: how far price then went on past the entry before a print below the stay's deepest print; for each group the lines,
  and in brackets (bail 2 had fired before that print; bail 3 had; neither had). Not back to the entry before that lower print: 121 (121; 121; 0), 2 (2; 2; 0), 17 (17; 17; 0), 136 (136; 133; 0), 102 (102; 102; 0), 33 (32; 32; 1).
  0 steps: 1,556 (1,210; 139; 346), 1,381 (1,035; 91; 343), 1,415 (1,043; 53; 371), 1,693 (1,270; 76; 423), 1,283 (851; 95; 426), 1,340 (1,052; 126; 285). 1 step: 801 (591; 85; 209), 734 (575; 63; 159), 809 (571; 70; 238), 841 (654; 117; 180), 793 (560; 57; 225), 689 (535; 95; 153). 2 to 4: 1,111 (902; 144; 209), 954 (797; 97; 154), 1,008 (779; 123; 224), 1,136 (921; 185; 208), 1,065 (763; 180; 300), 1,005 (811; 133; 192). 5 to 9: 631 (547; 89; 77), 471 (392; 120; 79), 635 (543; 86; 92), 638 (536; 189; 102), 605 (457; 121; 134), 506 (463; 146; 43). 10 to 19:
  390 (354; 112; 36), 439 (391; 142; 48), 357 (269; 56; 84), 602 (462; 180; 134), 422 (337; 156; 83), 450 (432; 113; 18). 20 or more: 373 (317; 146; 56), 713 (608; 254; 99), 800 (739; 342; 60), 247 (212; 77; 35), 633 (541; 281; 86), 776 (703; 365; 64). So where price went on 5 steps or more, bail 2 had fired before on most lines and
  bail 3 on the smaller part; and where price went on 0 to 4 steps, bail 2 had fired before on most lines as well.
  THE SAME FIVE COUNTS FOR THE TWO OTHER KINDS OF CANDIDATE (the 20-second line came over; the dipole came over) are in THE FULL COUNT TABLES, section E, whole. They
  lean the same way on every trade day and way; for a line coming over the low is the hump's lowest print, so its break is not always one step from the entry.
  A FIRST LOOK, BY SCRATCH SCRIPTS OF THE MAIN SESSION ON THE TABLES, NOT COUNTED A SECOND WAY AND NOT READ BY A REVIEWER (the scripts and their whole output are kept:
  `the-bigger-swings-step-5-first-look-s43/`; N-21 (g) holds for them). Candidates at a new price, in the order 2023-10-02 up, down, 2023-10-03 up, down, 2023-10-17 up, down; the two other kinds in section E.
  (6) WHERE EACH OPTION CLOSES, in steps against the entry, print to print, as 1 | 2 | 3 to 4 | 5 to 9 | 10 or more. Bail 1: 4,933 | 44 | 6 | 0 | 0, 4,602 | 85 | 7 | 0 | 0, 4,987 | 53 | 1 | 0 | 0, 5,266 | 27 | 0 | 0 | 0, 4,800 | 84 | 19 | 0 | 0, 4,743 | 54 | 2 | 0 | 0. Bail 2:
  4,381 | 357 | 192 | 44 | 1, 4,075 | 333 | 192 | 48 | 1, 4,497 | 263 | 206 | 43 | 0, 4,466 | 372 | 320 | 117 | 0, 3,860 | 505 | 333 | 182 | 15, 4,217 | 289 | 182 | 70 | 2. Bail 3: 0 | 3,037 | 1,540 | 349 | 18, 0 | 2,701 | 1,433 | 322 | 8, 0 | 3,026 | 1,427 | 231 | 0, 0 | 3,355 | 1,527 | 334 | 0, 0 | 2,606 | 1,667 | 508 | 44, 0 | 2,661 | 1,621 | 351 | 5. His rule: 4,243 | 558 | 159 | 15 | 0, 3,946 | 491 | 182 | 29 | 1, 4,267 | 565 | 179 | 3 | 0, 4,322 | 690 | 240 | 23 | 0, 3,636 | 845 | 354 | 59 | 1, 4,125 | 471 | 147 | 25 | 0.
  (7) AFTER EACH OPTION'S OWN CLOSE, the lines on which price went 5 steps or more past the entry before a print below the close, of the lines it fired on. Bail 1:
  701 of 4,983, 740 of 4,694, 819 of 5,041, 741 of 5,293, 717 of 4,903, 732 of 4,799. Bail 2: 649 of 4,975, 682 of 4,649, 773 of 5,009, 607 of 5,275, 563 of 4,895, 724 of 4,760. Bail 3: 544 of 4,944, 574 of 4,464, 644 of 4,684, 607 of 5,216, 588 of 4,825, 587 of 4,638.
  His rule: 648 of 4,975, 712 of 4,649, 730 of 5,014, 606 of 5,275, 642 of 4,895, 725 of 4,768. And the lines on which price did not come back to the entry before a print below the
  close. Bail 1: 1,880, 1,769, 1,780, 1,873, 2,158, 2,012. Bail 2: 2,137, 1,887, 2,044, 2,216, 2,567, 2,282. Bail 3:
  3,311, 2,935, 3,024, 3,457, 3,321, 3,162. His rule: 2,108, 1,910, 2,086, 2,212, 2,473, 2,265.
  (8) WAITING FROM BAIL 1 TO A LATER BAIL 2 (the lines where the sellers were not back at the break's own print), as bail 2 closed at the same price as bail 1 | lower |
  higher: 1,290 | 550 | 1, 1,053 | 519 | 21, 1,270 | 470 | 8, 1,341 | 790 | 3, 1,261 | 952 | 17, 914 | 494 | 5.
  (9) WHAT STOOD AT THE BREAK, AND THE LINES ON WHICH PRICE THEN WENT ON 5 STEPS OR MORE (of the lines in that state):
  the sellers back at the break's own print (bail 2 there): 851 of 3,134, 1,028 of 3,056, 1,185 of 3,261, 779 of 3,141, 945 of 2,665, 1,242 of 3,347.
  the 20-second line against the trade and the dipole with it: 163 of 652, 204 of 563, 231 of 577, 258 of 795, 285 of 820, 183 of 528.
  the 20-second line with the trade and the dipole against it: 78 of 280, 64 of 197, 56 of 247, 116 of 333, 49 of 205, 106 of 287.
  both lines with the trade: 258 of 779, 284 of 718, 273 of 841, 280 of 885, 317 of 1,010, 153 of 513.
  In every state, on every trade day and way, between about a quarter and four tenths of the lines went on, and no state stands apart the same way on all six: THE
  SIDE OF THE TWO LINES AT THE BREAK DOES NOT SORT WHAT CAME.
  (10) THE DIP ITSELF. Lines that then went on 5 steps or more: n and the deepest print below the low as 1 | 2 | 3 to 4 | 5 to 9 | 10 or more steps:
  1,394: 698 | 233 | 185 | 82 | 196, 1,623: 724 | 253 | 188 | 239 | 219, 1,792: 812 | 293 | 263 | 242 | 182, 1,487: 735 | 203 | 188 | 191 | 170, 1,660: 692 | 222 | 228 | 218 | 300, 1,732: 725 | 241 | 256 | 226 | 284. Lines that went on 0 to 4 steps: 3,468: 2,385 | 508 | 306 | 198 | 71, 3,069: 2,149 | 460 | 305 | 103 | 52, 3,232: 2,413 | 398 | 286 | 107 | 28, 3,670: 2,669 | 453 | 291 | 152 | 105, 3,141: 2,005 | 532 | 340 | 193 | 71, 3,034: 2,039 | 454 | 280 | 186 | 75. A break of ONE STEP
  is the commonest in both groups; the deep stays (5 steps or more) are a larger part of the group that went on. How long the stay lasted and whether either line was
  ever with the trade inside it are in section E: a stay under one second is the commonest in both groups.
  CAUTIONS THAT GO WITH EVERY READING OF IT. (a) Lines share lows (above). (b) Every steps figure is print to print; the quote is beside it, not in it; reviewer 1040
  counted that at bail 1 the print stands beyond the closing side's quote in 1,791 | 1,797 | 1,542 lines and inside it in 424 | 264 | 451. (c) Bail 3's bounce is of ANY
  size: it was one step in 5,732 | 6,387 | 5,578 lines and reached the low in 13,086 of 15,994 | 13,532 of 16,463 | 12,078 of 15,532 (reviewer 1040, on `9dc8a24`). (d) A
  bail in a later stay comes after price had been back at or above the low: `bail<n>_in_the_first_stay` tells which. (e) "Went on" is counted to the first print below the
  stay's deepest print, not to the trade day's end: of the 1,243 | 1,266 | 1,104 lines "not back to the entry" by that count, 921 | 918 | 835 did print at or beyond the
  entry later in the trade day (reviewer 1040). (f) The three `bail<n>_received_ns` columns hold empty cells: plain pandas rounds them; read them with pyarrow.
  WHAT EACH BAIL IS, AS A PIECE (all valid, each an option with this record, tested in paper trades; none registered yet: that is step 6, on his word). Bail 1 closes
  soonest and nearest (one step at a new price) and closes the lines that then went on as readily as the others. Bail 2 waits for the two lines; where it waited it mostly
  closed at bail 1's price or lower. Bail 3 closes 2 steps or more against, and on the lines that went on it had mostly not fired. WHAT IS LEFT UNEXPLAINED is entry N-22.
- BS-06 (START, EXIT; THE BIGGER SWINGS) STEP 6, PART 1: EVERY LOW ON ITS OWN LINE, READ FROM PRINT TO PRINT AND AT THE SETTLED QUOTE, WITH FOUR STARTS AND TWO BAILS, EACH
  AN OPTION, AND THE FAMILIES THE LINES STAND IN. THE PRINT AND THE SETTLED QUOTE GIVE TWO DIFFERENT RECORDS OF THE SAME START. AT THE LOW, FROM PRINT TO PRINT, MORE STARTS
  WENT ONE AND TWO STEPS THAN A PRICE WITH NO LEAN GIVES; AT THE SETTLED QUOTE FEWER DID, AT EVERY DISTANCE, ON ALL SIX CELLS. WHETHER THE LEVEL STILL STOOD WHEN THE LOW'S
  OWN EXCHANGE EVENT ENDED GOES WITH HOW FAR THE PRINTS THEN WENT. THE STARTS THAT WAIT ARE GIVEN BY FEWER LOWS AND STAND FURTHER FROM THE LOW; AT THE SETTLED QUOTE MORE OF
  THEM WENT ONE AND TWO STEPS THAN A PRICE WITH NO LEAN GIVES, AND AT TWENTY STEPS THE CELLS DIFFER. ONE PRINT IS THE START OF MANY LOWS FOR THE STARTS `higher` AND `back`,
  SO EACH RECORD IS LAID TWICE: BY LOWS, AND WITH EVERY DISTINCT START COUNTED ONCE (2026-12-26, forty-fourth session; his word: "You have my go", to one checked table, one
  line a low, read at the settled quote). IT IS NOT A PIECE: nothing is registered from it, no order is in it, no run was made; it is the table the design of step 6 is put
  to him on. READ HIS WAY: what stood and what came, no right or wrong, no line drawn; EVERY START AND EVERY BAIL IS AN OPTION, each with its record, never a gate; a trade
  that goes further is better. His word on the start, the same session: "We don't need to leave room for the bail. We want to get in as low or high as possible." So the
  start AT THE LOW stays an option and the starts that wait are laid BESIDE it, none over another. PROVISIONAL AND GROSS (no fee, fill, slippage or other cost in any
  figure; NO FILL IS ASSUMED); each trade day and way its own. IT STANDS ON BS-03 (the candidates), BS-05 (the bails: almost every low breaks, and at a new price the break
  is one step against), N-21 (g) and N-22 (what step 5 leaves), and D-01 (the larger size at the best quote).
  WHERE THE OPTIONS CAME FROM. Greg gave the architect `PAGE_FOR_THE_ARCHITECT_20261226.md` and brought back his answer ("OPTIONS, never answers"); it is kept as given in
  `architect-options-20261226/` beside this file (his page, two figures, his tables and programs; READ-FIRST.md says how it is used). This table lays his options A1
  (whether the level still stood when the low's own event ended), A2 (what stood at the low's price before and after), B2, B3, B4 (the starts that wait) and D1 (the
  families) by our own checked program. NO FIGURE OF HIS IS ENTERED HERE. THE CAUTION THAT GOES WITH EVERY OPTION OF HIS: HE LOOKED AT ALL THREE RESEARCH TRADE DAYS BEFORE
  ANYTHING WAS REGISTERED, so a claim registered from one of them says that its record on these three trade days was seen before the claim was written. Laid beside his
  tables by a script of the main session (read by no reviewer): 126 of 126 figures of his `standing.csv` and all 210 counts of his `starts.csv` are equal to this program's
  print-to-print counts on all three trade days and both ways (of his 150 sums for a price with no lean 142 are equal and 8 differ by one in the last whole number: ours is
  rounded to a tenth). AT THE SETTLED QUOTE THE TWO DIFFER BY DEFINITION: ours reads the last row of the start print's OWN exchange event, his table reads the end of the
  NEXT event; they are not laid beside each other.
  THE TABLE (Markets `root/swing_lows.py`, `561f761`; built `d02cb62`, mended after the first read `6896dcc`, two wordings after the second read `561f761`). ONE LINE FOR
  EVERY LOW: every 'a new price' candidate of step 3's table, line for line (a first print at a price below the print before it; a HIGH is the same trade turned over):
  9,845 | 10,572 | 9,873 lines on 2023-10-02 | 2023-10-03 | 2023-10-17, 155 columns. Every `steps` column is in whole price steps FROM THE LOW, the trade's way counted up,
  so a reading from one moment to another is one subtraction. TWO READINGS OF PRICE, side by side on every line: FROM PRINT TO PRINT (the trade prints: a low prints at the
  bid and a rise prints at the ask, so a print can cross the quote without the quote moving) and AT THE SETTLED QUOTE (the best bid and ask on THE LAST ROW OF AN EXCHANGE
  EVENT, the book after the whole event; THE ROW OF A TRADE SHOWS THE BOOK BEFORE ITS EVENT'S TRADES TOOK FROM IT: a later trade of the same event still shows the book
  before the event, so no reading at the quote is made inside an event). THE OWN-SIDE QUOTE is the side a trade the low's way would be closed at by taking (the bid for a
  buy at a low, the ask for a sell at a high), THE OTHER-SIDE QUOTE the side it would be opened at by taking; which side a trade is opened or closed at is NOT said, both
  are on every line. THE LEVEL AT THE END OF THE LOW'S OWN EVENT: 'broke inside the event' (a print below the low in the same event), 'still standing' (the own-side quote
  at or above the low), 'level gone' (the low printed at or beyond the own-side quote, and the own-side quote stands below the low), 'no own-side level at the print' (the
  low printed inside the gap or at the other-side quote, so its price was not an own-side level, and the own-side quote stands below it), 'no own-side quote'; beside it
  what stood at the low's price on the own side before the print, what the event printed there, at the event's end, and at the last event's end before the next print (NET:
  the size pulled and the size added between two of these moments are not told apart; AND what an event printed at the low's price is not always what was taken from the
  own-side line there, so these figures do not give the size pulled or added). FOUR STARTS, each an option: AT THE LOW (the low's own print); ABOVE (the first print above
  the low, before the low broke); HIGHER (a higher low: a print above the low, a dip below the highest print so far whose lowest print stayed above the low, then a print
  above that highest print: the start is that print; two bail levels, under the first low and under the higher low); BACK (the low broke, and price printed back at or above
  the low; the bail level is the deepest print of the stay below). TWO BAILS for each start and bail level, each an option: THE PRINT BAIL (the first print after the start
  below the level) and THE QUOTE BAIL (the first event's end, from the start's settled moment on, where the own-side quote stands below the level; an event's end with no
  own-side quote is no reading). No fixed count of ticks, trades or seconds is in any start or bail. A SECOND TABLE, one line for every candidate of step 3's table line for
  line (16,850 | 17,730 | 16,286 lines, 17 columns), names the low, the level, the first break and the exchange event each candidate stands on. WHEN A COLUMN IS KNOWN is on
  every column of the receipt; that a low NEVER gave a start and that a bail did NOT come are known only afterwards (for `back`, only when the trade day has ended), and the
  columns of the next print are known at that print's own tick. The tables lie in `afterwards/swing-lows/` of each research trade day's daily files (`root-rows-20231002`
  `14bfad7`, `root-rows-20231003` `99b1220`, `root-rows-20231017` `20a323d`, each with READ-FIRST.txt and its receipt) and are never handed to a decider as they are.
  THE CHECK (7 tests on the real tape, a second method): the rows come through the rows gate as plain lists and an event's end is found by the event's number changing; the
  two tables are held line for line against the placed tables of steps 3 and 5 (the first break is step 5's bail 1; how far by the print is step 3's `steps_still_to_go`);
  the families by plain walks back along the tape; the level at the event's end and what stood there from the gate's rows; every start by a plain walk print by print; every
  bail and every highest print or quote by the check's own blocks of plain lists; every column says when it is known and every count of the receipt is counted again; the
  table made again on the tape cut at an event's end. Run by the main session at `561f761`: 7 passed on each of 2023-10-02, 2023-10-03 and 2023-10-17 (18 to 21 s, 1,189 MB
  at most). Shown red on eighteen deliberate mistakes, none kept: sixteen by an assertion of the check, two by the program falling over (it now names the line). NOT HELD BY
  THE CHECK: the words that say when a column is known are taken from the program (their truth was read by the two reviewers, not counted), and the cut-tape test is one cut
  at an event's end. READ TWICE. Reviewer run 1045 (to `d02cb62`): no wrong figure in the tables (its own recount of 20 lows on 2023-10-03: 2,300 figures, 0 differed; a
  trade's row shows the book before its event's trades on 41,409 of 41,409 trade rows); one must-mend (a known-at word false on six columns) and its other points, mended in
  `6896dcc`. Reviewer run 1046 (the mend, to `6896dcc`): every point done and true; nothing must be mended before the tables are placed; the tables of 2023-10-03 made again
  from `d02cb62` and compared cell by cell: only the two columns the mend meant to change differ; ten lows against the stored rows: 445 figures, 0 differ; lows that share a
  start print and bail level are alike in everything counted from the start (0 not alike on all three trade days); two wordings left behind, mended in `561f761` (words
  only: the tables and the counts made from `561f761` are equal to those of `6896dcc`; read by no later reviewer). Both hand-backs are kept word for word:
  `paper-trading-20261123/reviews-20261124/REVIEW_RUN_1045_*.md` and `REVIEW_RUN_1046_*.md`.
  "A PRICE WITH NO LEAN" IS A THING TO READ BESIDE, NEVER A GATE AND NEVER A TEST: for each start its own room (the steps from the start down to the first price that
  bails), the sum of room in (room + k) over the starts: how many of the same starts a price that moves ONE STEP AT A TIME, up and down alike, would take k steps up before
  the bail. PRINTS AND QUOTES DO NOT MOVE ONE STEP AT A TIME (a first break can print two or more steps below the low, and a quote bail can land deeper still); A LOW PRINTS
  MOSTLY AT THE BID AND A RISE AT THE ASK, so a one-step rise of the prints can be the quote's gap being crossed with the quote unmoved; a start still open at the trade
  day's end is counted with what it had reached by then. It says nothing of any single low. THE DISTANCES 1, 2, 5, 10, 20 ARE GROUPED ONLY TO BE READ: every amount is in
  the table and no distance is a start, a hold or an exit. AT THE QUOTE the figure is THE OWN-SIDE QUOTE'S RISE from the start's settled moment: a trade opened by taking at
  the other-side quote stands lower by the gap at the start, which is on every line.
  LINES ARE NOT SEPARATE MOMENTS: THE FAMILIES, in the order 2023-10-02 up, down, 2023-10-03 up, down, 2023-10-17 up, down. LOWS 5,000, 4,845, 5,229, 5,343, 4,977, 4,896;
  they stand on 2,032, 1,935, 1,928, 2,000, 2,258, 2,210 LEVELS (the lows of one way at one price with no print below it between them; the most lows on one level 29, 34,
  18, 27, 34, 18), on 2,013, 1,850, 1,843, 1,973, 2,212, 2,150 distinct FIRST BREAKS (one print can be the first break of several levels where price fell through them at
  once) and in 4,813, 4,739, 5,126, 5,167, 4,814, 4,709 exchange events (327, 188, 190, 323, 288, 344 lows share their event with another low of their way: one event
  printed through several prices); the low never broke before the trade day's end on 17, 151, 188, 50, 74, 97. OF STEP 3'S CANDIDATES (8,618, 8,232, 8,819, 8,911, 8,202,
  8,084), 'a line came over' 3,618, 3,387, 3,590, 3,568, 3,225, 3,188: on a low of this table 2,447, 2,260, 2,346, 2,475, 2,191, 2,117, on none 1,171, 1,127, 1,244, 1,093,
  1,034, 1,071 (price came up into the low the line came out of, so no lower print made it). All candidates stand on 2,422, 2,317, 2,343, 2,403, 2,578, 2,529 levels (the
  most on one 39, 40, 30, 44, 66, 27) and on 2,380, 2,199, 2,229, 2,352, 2,511, 2,449 first breaks (the most on one 40, 40, 30, 44, 66, 27; a trade day's two ways together
  are BS-05's distinct first breaks). WHERE THE LOW'S PRINT STOOD against the quote on its own row (the book before its event's trades took from it): at the own-side quote
  4,374, 4,346, 4,734, 4,736, 4,384, 4,230; beyond it 348, 252, 262, 333, 318, 359; inside the gap 25, 27, 23, 20, 50, 57; at the other-side quote 253, 220, 210, 254, 225,
  250; beyond the other-side quote and a side of the book empty: none. THE LOWS ARE NOT SEPARATE STARTS EITHER: one print can be the start of several lows (the lows of one
  level; lows at different prices whose `higher` or `back` start is the same print), and such lows share everything that came after it. Distinct start prints and bail
  levels: `higher` under the first low 567, 600, 648, 556, 614, 622 (the most lows on one 22, 15, 12, 20, 21, 9); `back` 1,897, 1,833, 1,815, 1,882, 2,142, 2,101 (the most
  on one 29, 34, 18, 27, 34, 18); `at_the_low` and `above` are one start a low.
  WHAT THE RECEIPT HOLDS (counted by the program and counted again by the check; the whole counts are section G of the full count tables), in the order 2023-10-02 up, down,
  2023-10-03 up, down, 2023-10-17 up, down. (1) THE LEVEL AT THE END OF THE LOW'S OWN EVENT. BROKE INSIDE THE EVENT 187, 106, 103, 176, 162, 187 lows (none of them printed
  above the low before it broke; no reading at the settled quote exists for them: the level was gone before the event ended). STILL STANDING 3,429, 3,488, 3,849, 3,666,
  3,147, 2,925 lows; of them never printed above the low before it broke 1,014, 962, 1,020, 987, 1,045, 950. LEVEL GONE 1,115, 1,013, 1,052, 1,235, 1,405, 1,489 lows; never
  printed above the low 616, 610, 555, 615, 811, 770. NO OWN-SIDE LEVEL AT THE PRINT 269, 238, 225, 266, 263, 295 lows (the low printed inside the gap or at the other-side
  quote; nothing stood at its price on the own side before or after); never printed above the low 124, 108, 98, 112, 129, 160. No own-side quote: none. STILL STANDING, FROM
  PRINT TO PRINT WITH THE PRINT BAIL (starts 3,429, 3,488, 3,849, 3,666, 3,147, 2,925), went at least k steps beside a price with no lean: 1: 2,415 beside 1,714.5 | 2,526
  beside 1,744.0 | 2,829 beside 1,924.5 | 2,679 beside 1,833.0 | 2,102 beside 1,573.5 | 1,975 beside 1,462.5; 2: 1,550 beside 1,143.0 | 1,671 beside 1,162.7 | 1,855 beside
  1,283.0 | 1,680 beside 1,222.0 | 1,431 beside 1,049.0 | 1,312 beside 975.0; 5: 669 beside 571.5 | 740 beside 581.3 | 814 beside 641.5 | 761 beside 611.0 | 676 beside
  524.5 | 640 beside 487.5; 10: 346 beside 311.7 | 391 beside 317.1 | 440 beside 349.9 | 349 beside 333.3 | 361 beside 286.1 | 369 beside 265.9; 20: 128 beside 163.3 | 214
  beside 166.1 | 228 beside 183.3 | 99 beside 174.6 | 220 beside 149.9 | 191 beside 139.3. STILL STANDING, AT THE SETTLED QUOTE WITH THE QUOTE BAIL (starts 3,429, 3,488,
  3,849, 3,666, 3,147, 2,925), went at least k steps beside a price with no lean: 1: 1,236 beside 1,714.7 | 1,362 beside 1,744.5 | 1,626 beside 1,924.7 | 1,250 beside
  1,833.0 | 1,067 beside 1,573.8 | 989 beside 1,462.7; 2: 748 beside 1,143.2 | 835 beside 1,163.2 | 939 beside 1,283.2 | 750 beside 1,222.0 | 652 beside 1,049.3 | 612
  beside 975.2; 5: 334 beside 571.6 | 366 beside 581.7 | 431 beside 641.6 | 351 beside 611.0 | 271 beside 524.7 | 311 beside 487.6; 10: 170 beside 311.8 | 202 beside 317.4
  | 205 beside 350.0 | 170 beside 333.3 | 140 beside 286.2 | 182 beside 266.0; 20: 61 beside 163.3 | 111 beside 166.3 | 109 beside 183.3 | 39 beside 174.6 | 74 beside 149.9
  | 86 beside 139.3. STILL STANDING, AT THE SETTLED QUOTE WITH THE PRINT BAIL (starts 3,429, 3,488, 3,849, 3,666, 3,147, 2,925): 1: 1,852, 1,992, 2,281, 1,999, 1,735,
  1,601; 2: 1,235, 1,354, 1,466, 1,325, 1,205, 1,095; 5: 596, 651, 755, 651, 608, 591; 10: 313, 380, 400, 332, 341, 340; 20: 124, 212, 218, 83, 213, 186. LEVEL GONE, FROM
  PRINT TO PRINT WITH THE PRINT BAIL, went at least k steps beside a price with no lean: 1: 499 beside 557.5 | 403 beside 506.5 | 497 beside 526.0 | 620 beside 617.5 | 594
  beside 702.5 | 719 beside 744.5; 2: 277 beside 371.7 | 250 beside 337.7 | 277 beside 350.7 | 323 beside 411.7 | 368 beside 468.3 | 416 beside 496.3; 5: 119 beside 185.8 |
  113 beside 168.8 | 138 beside 175.3 | 133 beside 205.8 | 178 beside 234.2 | 190 beside 248.2; 10: 59 beside 101.4 | 56 beside 92.1 | 89 beside 95.6 | 52 beside 112.3 | 89
  beside 127.7 | 108 beside 135.4; 20: 32 beside 53.1 | 30 beside 48.2 | 56 beside 50.1 | 14 beside 58.8 | 49 beside 66.9 | 59 beside 70.9. NO OWN-SIDE LEVEL AT THE PRINT,
  the same: 1: 145 beside 134.5 | 130 beside 119.0 | 127 beside 112.5 | 154 beside 133.0 | 134 beside 131.5 | 135 beside 147.5; 2: 76 beside 89.7 | 76 beside 79.3 | 78
  beside 75.0 | 79 beside 88.7 | 95 beside 87.7 | 88 beside 98.3; 5: 32 beside 44.8 | 35 beside 39.7 | 35 beside 37.5 | 28 beside 44.3 | 41 beside 43.8 | 37 beside 49.2;
  10: 10 beside 24.5 | 19 beside 21.6 | 18 beside 20.5 | 12 beside 24.2 | 20 beside 23.9 | 22 beside 26.8; 20: 9 beside 12.8 | 12 beside 11.3 | 6 beside 10.7 | 5 beside
  12.7 | 10 beside 12.5 | 17 beside 14.0 (for the lows of these two words the own-side quote already stood below the low at the settled moment, so the quote bail is that
  moment itself and no rise at the settled quote is counted from it). SO, WHAT STOOD, against a price with no lean, from print to print. STILL STANDING: 1: more on all six;
  2: more on all six; 5: more on all six; 10: more on all six; 20: more on four, fewer on two (fewer: 2023-10-02 up, 2023-10-03 down). LEVEL GONE: 1: more on one, fewer on
  five (more: 2023-10-03 down); 2: fewer on all six; 5: fewer on all six; 10: fewer on all six; 20: more on one, fewer on five (more: 2023-10-03 up). NO OWN-SIDE LEVEL AT
  THE PRINT: 1: more on five, fewer on one (fewer: 2023-10-17 down); 2: more on two, fewer on four (more: 2023-10-03 up, 2023-10-17 up); 5: fewer on all six; 10: fewer on
  all six; 20: more on two, fewer on four (more: 2023-10-02 down, 2023-10-17 down). STILL STANDING AT THE SETTLED QUOTE WITH THE QUOTE BAIL: 1: fewer on all six; 2: fewer
  on all six; 5: fewer on all six; 10: fewer on all six; 20: fewer on all six.
  (2) THE START AT THE LOW. AT THE LOW, FROM PRINT TO PRINT WITH THE PRINT BAIL (starts 5,000, 4,845, 5,229, 5,343, 4,977, 4,896), went at least k steps beside a price with
  no lean: 1: 3,059 beside 2,500.0 | 3,059 beside 2,422.5 | 3,453 beside 2,614.5 | 3,453 beside 2,671.5 | 2,830 beside 2,488.5 | 2,829 beside 2,448.0; 2: 1,903 beside
  1,666.7 | 1,997 beside 1,615.0 | 2,210 beside 1,743.0 | 2,082 beside 1,781.0 | 1,894 beside 1,659.0 | 1,816 beside 1,632.0; 5: 820 beside 833.3 | 888 beside 807.5 | 987
  beside 871.5 | 922 beside 890.5 | 895 beside 829.5 | 867 beside 816.0; 10: 415 beside 454.5 | 466 beside 440.5 | 547 beside 475.4 | 413 beside 485.7 | 470 beside 452.5 |
  499 beside 445.1; 20: 169 beside 238.1 | 256 beside 230.7 | 290 beside 249.0 | 118 beside 254.4 | 279 beside 237.0 | 267 beside 233.1. AT THE LOW, AT THE SETTLED QUOTE
  WITH THE QUOTE BAIL (starts 3,429, 3,488, 3,849, 3,666, 3,147, 2,925), went at least k steps beside a price with no lean: 1: 1,236 beside 1,714.7 | 1,362 beside 1,744.5 |
  1,626 beside 1,924.7 | 1,250 beside 1,833.0 | 1,067 beside 1,573.8 | 989 beside 1,462.7; 2: 748 beside 1,143.2 | 835 beside 1,163.2 | 939 beside 1,283.2 | 750 beside
  1,222.0 | 652 beside 1,049.3 | 612 beside 975.2; 5: 334 beside 571.6 | 366 beside 581.7 | 431 beside 641.6 | 351 beside 611.0 | 271 beside 524.7 | 311 beside 487.6; 10:
  170 beside 311.8 | 202 beside 317.4 | 205 beside 350.0 | 170 beside 333.3 | 140 beside 286.2 | 182 beside 266.0; 20: 61 beside 163.3 | 111 beside 166.3 | 109 beside 183.3
  | 39 beside 174.6 | 74 beside 149.9 | 86 beside 139.3. AT THE LOW, AT THE SETTLED QUOTE WITH THE PRINT BAIL (starts 4,813, 4,739, 5,126, 5,167, 4,815, 4,709): 1: 2,722,
  2,725, 3,082, 2,994, 2,748, 2,690; 2: 1,666, 1,733, 1,887, 1,827, 1,762, 1,673; 5: 766, 812, 948, 825, 854, 836; 10: 388, 460, 509, 400, 457, 470; 20: 167, 258, 283, 102,
  273, 262. At the settled moment the own-side quote already stood below the low on 1,571, 1,357, 1,380, 1,677, 1,830, 1,971 lows (the level gone, no own-side level at the
  print, and the breaks inside the event together). THE TWO SETTLED-QUOTE RECORDS DO NOT HOLD THE SAME STARTS: of the print-bail record's starts the quote already stood
  below the bail level on 1,384, 1,251, 1,277, 1,501, 1,668, 1,784; on the quote-bail record's own starts (3,429, 3,488, 3,849, 3,666, 3,147, 2,925) with the print bail: 1:
  1,852, 1,992, 2,281, 1,999, 1,735, 1,601; 2: 1,235, 1,354, 1,466, 1,325, 1,205, 1,095; 5: 596, 651, 755, 651, 608, 591; 10: 313, 380, 400, 332, 341, 340; 20: 124, 212,
  218, 83, 213, 186. SO, WHAT STOOD, against a price with no lean. FROM PRINT TO PRINT: 1: more on all six; 2: more on all six; 5: more on five, fewer on one (fewer:
  2023-10-02 up); 10: more on four, fewer on two (fewer: 2023-10-02 up, 2023-10-03 down); 20: more on four, fewer on two (fewer: 2023-10-02 up, 2023-10-03 down). AT THE
  SETTLED QUOTE WITH THE QUOTE BAIL: 1: fewer on all six; 2: fewer on all six; 5: fewer on all six; 10: fewer on all six; 20: fewer on all six: where the bid still stands
  at a low when its event ends, it is gone before it has risen a step more often than not. The print's record and the quote's record of the same start are two different
  things, and which one a paper result is read by is his open question (1).
  (3) THE STARTS THAT WAIT (each counted FROM ITS OWN START, not from the low). ABOVE was given by 3,059, 3,059, 3,453, 3,453, 2,830, 2,829 lows and never by 1,941, 1,786,
  1,776, 1,890, 2,147, 2,067; the own-side quote already stood below the low at its settled moment on 600, 519, 580, 762, 543, 673. ABOVE, FROM PRINT TO PRINT WITH THE
  PRINT BAIL (starts 3,059, 3,059, 3,453, 3,453, 2,830, 2,829), went at least k steps beside a price with no lean: 1: 1,824 beside 2,057.6 | 1,936 beside 2,056.2 | 2,153
  beside 2,317.3 | 2,017 beside 2,317.4 | 1,836 beside 1,904.3 | 1,749 beside 1,901.2; 2: 1,309 beside 1,551.6 | 1,418 beside 1,549.9 | 1,526 beside 1,744.9 | 1,439 beside
  1,745.1 | 1,321 beside 1,436.3 | 1,273 beside 1,432.8; 5: 680 beside 894.1 | 732 beside 892.5 | 835 beside 1,003.1 | 709 beside 1,003.3 | 746 beside 827.7 | 720 beside
  824.8; 10: 345 beside 524.5 | 440 beside 523.3 | 508 beside 587.4 | 387 beside 587.6 | 427 beside 485.5 | 447 beside 483.4; 20: 153 beside 287.3 | 253 beside 286.5 | 279
  beside 321.2 | 101 beside 321.4 | 261 beside 265.8 | 259 beside 264.6. ABOVE, AT THE SETTLED QUOTE WITH THE QUOTE BAIL (starts 2,459, 2,540, 2,873, 2,691, 2,287, 2,156),
  went at least k steps beside a price with no lean: 1: 1,683 beside 1,259.5 | 1,807 beside 1,308.9 | 2,043 beside 1,483.2 | 1,738 beside 1,387.3 | 1,607 beside 1,189.4 |
  1,545 beside 1,112.1; 2: 1,043 beside 849.9 | 1,126 beside 885.9 | 1,209 beside 1,004.7 | 1,045 beside 939.3 | 1,010 beside 808.7 | 977 beside 753.0; 5: 465 beside 431.7
  | 515 beside 451.8 | 572 beside 512.8 | 478 beside 479.2 | 434 beside 414.8 | 490 beside 384.1; 10: 236 beside 237.6 | 286 beside 249.2 | 288 beside 283.0 | 222 beside
  264.4 | 229 beside 229.6 | 278 beside 211.8; 20: 90 beside 125.2 | 153 beside 131.5 | 152 beside 149.4 | 53 beside 139.6 | 130 beside 121.4 | 143 beside 111.8. ABOVE, AT
  THE SETTLED QUOTE WITH THE PRINT BAIL (starts 3,058, 3,058, 3,452, 3,452, 2,830, 2,829): 1: 2,440, 2,468, 2,776, 2,711, 2,337, 2,320; 2: 1,574, 1,657, 1,810, 1,731,
  1,636, 1,566; 5: 750, 797, 925, 796, 808, 805; 10: 387, 457, 504, 390, 449, 464; 20: 160, 255, 282, 101, 269, 259. (of the print-bail record's starts the quote already
  stood below the bail level on 599, 518, 579, 761, 543, 673; on the quote-bail record's own starts (2,459, 2,540, 2,873, 2,691, 2,287, 2,156) with the print bail: 1:
  1,895, 2,004, 2,267, 2,025, 1,840, 1,742; 2: 1,282, 1,371, 1,490, 1,359, 1,293, 1,214; 5: 628, 681, 780, 666, 652, 648; 10: 333, 399, 429, 334, 371, 388; 20: 136, 224,
  233, 84, 233, 212.) HIGHER was given by 1,032, 1,043, 1,224, 1,058, 1,018, 959 lows and never by 3,968, 3,802, 4,005, 4,285, 3,959, 3,937. HIGHER, THE BAIL UNDER THE
  FIRST LOW, FROM PRINT TO PRINT WITH THE PRINT BAIL (starts 1,032, 1,043, 1,224, 1,058, 1,018, 959), went at least k steps beside a price with no lean: 1: 787 beside 857.1
  | 879 beside 866.4 | 994 beside 1,014.7 | 866 beside 876.2 | 844 beside 851.3 | 795 beside 801.2; 2: 637 beside 734.1 | 736 beside 742.3 | 847 beside 867.9 | 740 beside
  748.8 | 705 beside 732.8 | 693 beside 689.4; 5: 440 beside 515.0 | 494 beside 521.4 | 576 beside 607.6 | 446 beside 523.3 | 494 beside 519.0 | 499 beside 488.1; 10: 265
  beside 345.2 | 365 beside 350.1 | 373 beside 406.7 | 241 beside 349.6 | 330 beside 350.5 | 350 beside 329.9; 20: 126 beside 208.6 | 216 beside 212.0 | 234 beside 245.5 |
  69 beside 210.6 | 212 beside 213.1 | 214 beside 200.9. HIGHER, THE BAIL UNDER THE FIRST LOW, AT THE SETTLED QUOTE WITH THE QUOTE BAIL (starts 1,032, 1,043, 1,224, 1,058,
  1,018, 959), went at least k steps beside a price with no lean: 1: 950 beside 796.8 | 989 beside 807.9 | 1,123 beside 933.2 | 972 beside 816.2 | 934 beside 799.4 | 904
  beside 749.1; 2: 721 beside 652.9 | 826 beside 664.3 | 955 beside 761.1 | 791 beside 668.6 | 759 beside 662.8 | 761 beside 619.5; 5: 431 beside 427.6 | 492 beside 438.4 |
  592 beside 496.1 | 447 beside 437.6 | 468 beside 443.1 | 498 beside 412.9; 10: 239 beside 273.4 | 347 beside 282.4 | 353 beside 316.8 | 239 beside 279.6 | 283 beside
  287.7 | 322 beside 267.9; 20: 110 beside 159.6 | 201 beside 165.9 | 216 beside 184.7 | 57 beside 163.0 | 174 beside 169.9 | 203 beside 158.4. HIGHER, THE BAIL UNDER THE
  FIRST LOW, AT THE SETTLED QUOTE WITH THE PRINT BAIL (starts 1,032, 1,043, 1,224, 1,058, 1,018, 959): 1: 956, 997, 1,138, 985, 952, 913; 2: 747, 841, 984, 824, 805, 784;
  5: 474, 526, 644, 497, 531, 531; 10: 277, 375, 399, 271, 341, 357; 20: 129, 219, 249, 66, 219, 221. HIGHER, THE BAIL UNDER THE FIRST LOW, COUNTED ONCE FOR EACH DISTINCT
  START PRINT AND BAIL LEVEL: 567, 600, 648, 556, 614, 622 of them (the most lows on one 22, 15, 12, 20, 21, 9). From print to print with the print bail, beside a price
  with no lean: 1: 439 beside 470.6 | 500 beside 497.9 | 526 beside 536.6 | 449 beside 459.1 | 499 beside 511.8 | 511 beside 518.7; 2: 354 beside 402.9 | 419 beside 426.4 |
  454 beside 458.7 | 378 beside 391.5 | 414 beside 439.6 | 441 beside 445.8; 5: 250 beside 282.7 | 292 beside 299.3 | 309 beside 320.8 | 234 beside 272.6 | 282 beside 310.0
  | 316 beside 315.0; 10: 158 beside 189.6 | 211 beside 200.9 | 211 beside 214.5 | 129 beside 181.6 | 185 beside 208.7 | 226 beside 212.6; 20: 80 beside 114.6 | 121 beside
  121.6 | 131 beside 129.4 | 37 beside 109.2 | 117 beside 126.5 | 139 beside 129.3. At the settled quote with the quote bail (starts 567, 600, 648, 556, 614, 622): 1: 525
  beside 436.2 | 568 beside 462.6 | 602 beside 492.5 | 509 beside 425.9 | 563 beside 479.3 | 584 beside 484.5; 2: 398 beside 356.9 | 469 beside 379.4 | 504 beside 401.1 |
  406 beside 347.6 | 451 beside 395.9 | 491 beside 400.0; 5: 246 beside 233.4 | 289 beside 249.5 | 317 beside 261.1 | 228 beside 226.3 | 269 beside 262.9 | 315 beside
  265.9; 10: 152 beside 149.2 | 197 beside 160.4 | 197 beside 166.6 | 126 beside 144.1 | 159 beside 169.9 | 210 beside 172.3; 20: 76 beside 87.1 | 111 beside 94.1 | 120
  beside 97.1 | 31 beside 83.8 | 100 beside 99.9 | 128 beside 101.7. HIGHER, THE BAIL UNDER THE HIGHER LOW, FROM PRINT TO PRINT WITH THE PRINT BAIL (starts 1,032, 1,043,
  1,224, 1,058, 1,018, 959), went at least k steps beside a price with no lean: 1: 708 beside 789.3 | 807 beside 798.1 | 917 beside 933.1 | 780 beside 808.5 | 748 beside
  781.9 | 732 beside 738.2; 2: 531 beside 640.0 | 631 beside 647.3 | 696 beside 754.8 | 623 beside 655.1 | 585 beside 635.8 | 615 beside 601.2; 5: 346 beside 409.4 | 360
  beside 414.4 | 444 beside 480.9 | 343 beside 418.6 | 370 beside 408.7 | 382 beside 387.7; 10: 194 beside 256.4 | 245 beside 259.7 | 258 beside 300.2 | 195 beside 261.9 |
  221 beside 256.8 | 249 beside 244.3; 20: 85 beside 146.9 | 145 beside 148.9 | 153 beside 171.6 | 51 beside 150.0 | 129 beside 147.6 | 161 beside 140.8. HIGHER, THE BAIL
  UNDER THE HIGHER LOW, AT THE SETTLED QUOTE WITH THE QUOTE BAIL (starts 1,014, 1,016, 1,184, 1,039, 1,000, 941), went at least k steps beside a price with no lean: 1: 902
  beside 647.1 | 925 beside 660.8 | 1,044 beside 743.1 | 906 beside 671.6 | 879 beside 657.9 | 846 beside 616.0; 2: 603 beside 482.5 | 731 beside 497.0 | 814 beside 550.5 |
  650 beside 503.4 | 652 beside 498.1 | 633 beside 465.9; 5: 316 beside 277.4 | 348 beside 289.2 | 395 beside 314.1 | 330 beside 291.1 | 345 beside 292.3 | 366 beside
  273.6; 10: 172 beside 163.5 | 204 beside 171.9 | 226 beside 184.3 | 181 beside 172.1 | 191 beside 174.5 | 210 beside 163.6; 20: 74 beside 90.1 | 119 beside 95.3 | 127
  beside 101.2 | 41 beside 94.9 | 106 beside 97.0 | 129 beside 91.1. HIGHER, THE BAIL UNDER THE HIGHER LOW, AT THE SETTLED QUOTE WITH THE PRINT BAIL (starts 1,032, 1,043,
  1,224, 1,058, 1,018, 959): 1: 932, 970, 1,100, 948, 923, 879; 2: 655, 791, 896, 726, 711, 713; 5: 371, 395, 491, 379, 404, 423; 10: 206, 254, 284, 214, 234, 256; 20: 88,
  148, 161, 51, 135, 163. (the quote already stood below the higher low on 18, 27, 40, 19, 18, 18; of the print-bail record's starts the quote already stood below the bail
  level on 18, 27, 40, 19, 18, 18; on the quote-bail record's own starts (1,014, 1,016, 1,184, 1,039, 1,000, 941) with the print bail: 1: 916, 943, 1,060, 929, 905, 861; 2:
  644, 768, 860, 719, 696, 697; 5: 363, 389, 475, 376, 399, 413; 10: 202, 250, 281, 211, 233, 249; 20: 87, 146, 158, 51, 135, 157.) HIGHER, THE BAIL UNDER THE HIGHER LOW,
  COUNTED ONCE FOR EACH DISTINCT START PRINT AND BAIL LEVEL: 526, 563, 596, 526, 583, 586 of them (the most lows on one 22, 16, 14, 20, 21, 9). From print to print with the
  print bail, beside a price with no lean: 1: 364 beside 403.1 | 427 beside 431.1 | 443 beside 454.5 | 386 beside 401.7 | 424 beside 446.4 | 435 beside 450.8; 2: 277 beside
  327.3 | 341 beside 349.8 | 349 beside 367.8 | 299 beside 325.4 | 332 beside 362.2 | 356 beside 367.0; 5: 183 beside 210.0 | 204 beside 224.1 | 225 beside 234.5 | 170
  beside 207.8 | 206 beside 232.0 | 221 beside 236.5; 10: 115 beside 131.9 | 134 beside 140.5 | 144 beside 146.4 | 96 beside 130.0 | 121 beside 145.4 | 148 beside 149.0;
  20: 55 beside 75.7 | 76 beside 80.6 | 85 beside 83.7 | 25 beside 74.4 | 72 beside 83.4 | 94 beside 85.8. At the settled quote with the quote bail (starts 515, 547, 572,
  516, 571, 574): 1: 457 beside 329.4 | 493 beside 353.4 | 504 beside 362.2 | 452 beside 331.4 | 501 beside 372.9 | 514 beside 376.6; 2: 306 beside 246.1 | 381 beside 265.3
  | 384 beside 269.2 | 316 beside 247.8 | 368 beside 281.0 | 381 beside 284.9; 5: 161 beside 142.0 | 194 beside 154.1 | 206 beside 154.2 | 159 beside 143.1 | 187 beside
  163.8 | 211 beside 167.2; 10: 100 beside 83.9 | 111 beside 91.5 | 123 beside 90.7 | 84 beside 84.6 | 99 beside 97.4 | 128 beside 99.9; 20: 47 beside 46.4 | 61 beside 50.7
  | 70 beside 49.9 | 20 beside 46.7 | 59 beside 53.9 | 74 beside 55.6. BACK was given by 4,862, 4,692, 5,024, 5,157, 4,801, 4,766 lows and never by 138, 153, 205, 186, 176,
  130; the quote already stood below its bail level on 598, 488, 503, 637, 619, 589. BACK, FROM PRINT TO PRINT WITH THE PRINT BAIL (starts 4,862, 4,692, 5,024, 5,157,
  4,801, 4,766), went at least k steps beside a price with no lean: 1: 3,194 beside 3,531.9 | 3,242 beside 3,421.5 | 3,547 beside 3,635.0 | 3,350 beside 3,730.2 | 3,450
  beside 3,555.2 | 3,335 beside 3,518.6; 2: 2,465 beside 2,810.1 | 2,546 beside 2,730.2 | 2,764 beside 2,882.7 | 2,575 beside 2,960.6 | 2,685 beside 2,868.5 | 2,699 beside
  2,833.5; 5: 1,388 beside 1,789.1 | 1,621 beside 1,748.2 | 1,788 beside 1,820.5 | 1,473 beside 1,876.6 | 1,647 beside 1,877.2 | 1,719 beside 1,847.4; 10: 758 beside
  1,145.8 | 1,149 beside 1,125.5 | 1,151 beside 1,153.3 | 847 beside 1,195.3 | 1,053 beside 1,234.5 | 1,226 beside 1,209.5; 20: 372 beside 683.8 | 713 beside 675.4 | 800
  beside 677.7 | 245 beside 707.0 | 633 beside 758.5 | 776 beside 738.2. BACK, AT THE SETTLED QUOTE WITH THE QUOTE BAIL (starts 4,264, 4,204, 4,521, 4,520, 4,182, 4,177),
  went at least k steps beside a price with no lean: 1: 3,255 beside 2,569.8 | 3,335 beside 2,572.8 | 3,540 beside 2,730.8 | 3,406 beside 2,721.4 | 3,391 beside 2,653.6 |
  3,355 beside 2,631.7; 2: 2,271 beside 1,915.6 | 2,377 beside 1,933.5 | 2,556 beside 2,031.5 | 2,306 beside 2,028.4 | 2,431 beside 2,036.6 | 2,558 beside 2,012.9; 5: 1,176
  beside 1,151.3 | 1,411 beside 1,175.8 | 1,499 beside 1,207.8 | 1,211 beside 1,217.4 | 1,373 beside 1,283.3 | 1,536 beside 1,260.7; 10: 638 beside 727.0 | 890 beside 748.3
  | 927 beside 749.3 | 618 beside 764.5 | 837 beside 842.1 | 1,014 beside 821.5; 20: 319 beside 435.6 | 556 beside 451.2 | 649 beside 437.5 | 153 beside 452.3 | 496 beside
  524.3 | 623 beside 506.3. BACK, AT THE SETTLED QUOTE WITH THE PRINT BAIL (starts 4,862, 4,690, 5,020, 5,156, 4,801, 4,766): 1: 4,112, 3,965, 4,260, 4,307, 4,218, 4,075;
  2: 2,955, 2,903, 3,168, 3,015, 3,213, 3,157; 5: 1,532, 1,759, 1,921, 1,609, 1,802, 1,881; 10: 816, 1,171, 1,169, 861, 1,117, 1,279; 20: 415, 720, 815, 242, 648, 771. (of
  the print-bail record's starts the quote already stood below the bail level on 598, 486, 499, 636, 619, 589; on the quote-bail record's own starts (4,264, 4,204, 4,521,
  4,520, 4,182, 4,177) with the print bail: 1: 3,549, 3,540, 3,811, 3,730, 3,648, 3,568; 2: 2,612, 2,634, 2,867, 2,716, 2,805, 2,846; 5: 1,398, 1,641, 1,758, 1,509, 1,629,
  1,750; 10: 756, 1,091, 1,098, 830, 1,027, 1,209; 20: 381, 671, 771, 225, 621, 718.) BACK, COUNTED ONCE FOR EACH DISTINCT START PRINT AND BAIL LEVEL: 1,897, 1,833, 1,815,
  1,882, 2,142, 2,101 of them (the most lows on one 29, 34, 18, 27, 34, 18). From print to print with the print bail, beside a price with no lean: 1: 1,293 beside 1,390.5 |
  1,306 beside 1,342.7 | 1,292 beside 1,315.5 | 1,270 beside 1,363.4 | 1,544 beside 1,591.7 | 1,484 beside 1,550.4; 2: 992 beside 1,113.9 | 1,039 beside 1,074.9 | 1,005
  beside 1,044.9 | 956 beside 1,082.7 | 1,215 beside 1,287.4 | 1,185 beside 1,248.0; 5: 564 beside 719.0 | 672 beside 692.4 | 659 beside 662.0 | 519 beside 686.2 | 751
  beside 846.0 | 776 beside 813.1; 10: 315 beside 466.6 | 468 beside 447.8 | 443 beside 420.7 | 284 beside 436.6 | 475 beside 558.0 | 550 beside 532.0; 20: 160 beside 282.4
  | 288 beside 269.6 | 315 beside 248.0 | 83 beside 257.8 | 284 beside 343.5 | 349 beside 324.6. At the settled quote with the quote bail (starts 1,663, 1,632, 1,618,
  1,652, 1,898, 1,819): 1: 1,319 beside 1,024.3 | 1,330 beside 1,012.0 | 1,298 beside 984.5 | 1,271 beside 1,001.7 | 1,529 beside 1,211.0 | 1,468 beside 1,152.1; 2: 932
  beside 773.7 | 963 beside 766.0 | 927 beside 735.7 | 885 beside 748.2 | 1,103 beside 932.2 | 1,112 beside 882.9; 5: 471 beside 475.6 | 566 beside 470.6 | 557 beside 440.6
  | 441 beside 449.1 | 616 beside 589.7 | 686 beside 554.0; 10: 260 beside 305.8 | 376 beside 301.3 | 343 beside 274.9 | 214 beside 281.3 | 379 beside 387.6 | 454 beside
  361.3; 20: 136 beside 186.5 | 234 beside 182.2 | 245 beside 161.3 | 55 beside 166.0 | 227 beside 241.2 | 283 beside 222.8.
  SO, WHAT STOOD FOR THE STARTS THAT WAIT, against a price with no lean (each said from the counts, cell by cell; BY LOWS and COUNTED ONCE are two records of one start and
  neither is over the other: one says what the lows met, the other what the distinct moments gave). ABOVE, from print to print: 1: fewer on all six; 2: fewer on all six; 5:
  fewer on all six; 10: fewer on all six; 20: fewer on all six; at the settled quote with the quote bail: 1: more on all six; 2: more on all six; 5: more on five, fewer on
  one (fewer: 2023-10-03 down); 10: more on three, fewer on three (fewer: 2023-10-02 up, 2023-10-03 down, 2023-10-17 up); 20: more on four, fewer on two (fewer: 2023-10-02
  up, 2023-10-03 down). HIGHER UNDER THE FIRST LOW, from print to print, by lows: 1: more on one, fewer on five (more: 2023-10-02 down); 2: more on one, fewer on five
  (more: 2023-10-17 down); 5: more on one, fewer on five (more: 2023-10-17 down); 10: more on two, fewer on four (more: 2023-10-02 down, 2023-10-17 down); 20: more on two,
  fewer on four (more: 2023-10-02 down, 2023-10-17 down); counted once: 1: more on one, fewer on five (more: 2023-10-02 down); 2: fewer on all six; 5: more on one, fewer on
  five (more: 2023-10-17 down); 10: more on two, fewer on four (more: 2023-10-02 down, 2023-10-17 down); 20: more on two, fewer on four (more: 2023-10-03 up, 2023-10-17
  down); at the settled quote, by lows: 1: more on all six; 2: more on all six; 5: more on all six; 10: more on three, fewer on three (fewer: 2023-10-02 up, 2023-10-03
  down, 2023-10-17 up); 20: more on four, fewer on two (fewer: 2023-10-02 up, 2023-10-03 down); counted once: 1: more on all six; 2: more on all six; 5: more on all six;
  10: more on four, fewer on two (fewer: 2023-10-03 down, 2023-10-17 up); 20: more on four, fewer on two (fewer: 2023-10-02 up, 2023-10-03 down). HIGHER UNDER THE HIGHER
  LOW, from print to print, by lows: 1: more on one, fewer on five (more: 2023-10-02 down); 2: more on one, fewer on five (more: 2023-10-17 down); 5: fewer on all six; 10:
  more on one, fewer on five (more: 2023-10-17 down); 20: more on one, fewer on five (more: 2023-10-17 down); counted once: 1: fewer on all six; 2: fewer on all six; 5:
  fewer on all six; 10: fewer on all six; 20: more on two, fewer on four (more: 2023-10-03 up, 2023-10-17 down); at the settled quote, by lows: 1: more on all six; 2: more
  on all six; 5: more on all six; 10: more on all six; 20: more on four, fewer on two (fewer: 2023-10-02 up, 2023-10-03 down); counted once: 1: more on all six; 2: more on
  all six; 5: more on all six; 10: more on five, fewer on one (fewer: 2023-10-03 down); 20: more on five, fewer on one (fewer: 2023-10-03 down). BACK, from print to print,
  by lows: 1: fewer on all six; 2: fewer on all six; 5: fewer on all six; 10: more on two, fewer on four (more: 2023-10-02 down, 2023-10-17 down); 20: more on three, fewer
  on three (fewer: 2023-10-02 up, 2023-10-03 down, 2023-10-17 up); counted once: 1: fewer on all six; 2: fewer on all six; 5: fewer on all six; 10: more on three, fewer on
  three (fewer: 2023-10-02 up, 2023-10-03 down, 2023-10-17 up); 20: more on three, fewer on three (fewer: 2023-10-02 up, 2023-10-03 down, 2023-10-17 up); at the settled
  quote, by lows: 1: more on all six; 2: more on all six; 5: more on five, fewer on one (fewer: 2023-10-03 down); 10: more on three, fewer on three (fewer: 2023-10-02 up,
  2023-10-03 down, 2023-10-17 up); 20: more on three, fewer on three (fewer: 2023-10-02 up, 2023-10-03 down, 2023-10-17 up); counted once: 1: more on all six; 2: more on
  all six; 5: more on four, fewer on two (fewer: 2023-10-02 up, 2023-10-03 down); 10: more on three, fewer on three (fewer: 2023-10-02 up, 2023-10-03 down, 2023-10-17 up);
  20: more on three, fewer on three (fewer: 2023-10-02 up, 2023-10-03 down, 2023-10-17 up). READ TOGETHER: from print to print a waiting start went one and two steps on
  fewer starts than a price with no lean gives on nearly every cell (the start is itself a print at the ask, and the next print is as often at the bid); at the settled
  quote each went one and two steps on more starts than it gives on all six cells, by lows and counted once alike; at 10 and 20 steps the cells differ. AT 20 STEPS, of the
  sixteen records of the waiting starts (four starts and bail levels, each from print to print and at the settled quote, each by lows and counted once), a cell stands under
  a price with no lean in: 2023-10-02 up in 15 of 16; 2023-10-02 down in 5 of 16; 2023-10-03 up in 4 of 16; 2023-10-03 down in 16 of 16; 2023-10-17 up in 10 of 16;
  2023-10-17 down in 2 of 16 (2023-10-02's prints ran from 2.958 to 2.841 and 2023-10-03's from 2.842 to 2.943: 2023-10-02 up and 2023-10-03 down are the trades against the
  trade day's own net way). A WAITING START IS NOT GIVEN BY EVERY LOW: `above` by about three in five, `higher` by about one in five, `back` by nearly all (it is a start
  AFTER the low broke). The lows that never gave a start are on their own lines with that said. NOTHING HERE RANKS THE STARTS: each stands further from the low than the
  start at the low by its own `<start>_steps_from_the_low`, and how far a trade went FROM THE LOW is one subtraction on its line.
  (4) THE PIECES OF BS-03'S FIRST LOOK, COUNTED AGAIN BY THIS CHECKED PROGRAM ON THE LOWS (N-21 (g) asked for it before a piece is registered from them). THE SIZE AT THE
  BEST QUOTE UNDER THE LOW (named as the first look named it: the best own-side size on the print's own row, which is above the low where the print stood beyond the
  own-side quote and below it where the print stood inside the gap or at the other-side quote), three equal groups by place: went no further by the print, in 100: the least
  third 49, 48, 42, 44, 49, 46; the middle third 39, 36, 34, 35, 44, 43; the most third 29, 27, 25, 27, 36, 38. THE SECONDS OF THE WAY IN: the least third 31, 29, 27, 29,
  36, 36; the middle 42, 40, 35, 38, 45, 45; the most 43, 42, 40, 39, 48, 46. STACKED: both lines on the low's side and the larger size under it 676, 749, 928, 677, 741,
  548 lows, went no further 31, 25, 25, 31, 32, 32 in 100, went 5 steps or more 21, 23, 21, 22, 24, 22 in 100; both lines against the low and the larger size ahead of it
  1,195, 1,048, 971, 1,301, 986, 1,192 lows, went no further 46, 45, 44, 38, 47, 50 in 100, went 5 steps or more 14, 16, 16, 13, 16, 16 in 100. EVERY ONE OF THESE FIGURES
  IS EQUAL TO THE FIRST LOOK'S IN BS-03 (1), (2), (3) AND THE STACKED LINE OF (4): those figures of the first look now rest on a checked program. NOT MADE AGAIN HERE: the
  steps of the way in (BS-03 (2), its last sentence), and the first looks of BS-04 (the ride) and BS-05 (6) to (10) (the bails): they stay owed under N-21 (g). NEW BESIDE
  THEM, at the settled quote with the quote bail (starts whose own-side quote still stood at the low, then went at least 1 step beside a price with no lean): the least
  third of the size 198 beside 365.2 | 216 beside 380.3 | 245 beside 427.0 | 208 beside 428.0 | 191 beside 338.3 | 147 beside 291.5; the most third 647 beside 716.5 | 687
  beside 726.0 | 838 beside 792.0 | 624 beside 731.5 | 519 beside 669.0 | 513 beside 652.2; stacked with the low 228 beside 265.5 | 312 beside 309.2 | 376 beside 389.0 |
  200 beside 260.5 | 240 beside 282.2 | 162 beside 199.0; stacked against it 198 beside 350.5 | 196 beside 322.5 | 198 beside 291.5 | 233 beside 398.0 | 175 beside 269.5 |
  159 beside 278.5. The pieces sort the settled quote's record the same way as the print's: with the most size under the low, and with both lines and the larger size on the
  low's side, the own-side quote rose a step on about eight to ten in ten of what a price with no lean gives (over it on one cell each); with the least size, and with both
  against, on about five to seven in ten.
  WHAT THIS SETS ASIDE, HIS WAY, AND WHAT IS TAKEN UP. Nothing here is right or wrong. The start at the low, the three starts that wait, the two bails and the two readings
  are all kept as options, each with its record. WHAT IS STILL TO BE EXPLAINED is entry N-23. NOT LAID IN THIS PART: the exits when right (X-04 and BS-04's ride exit) are
  not joined to these starts and bails yet (the way out when right and the bail as one way out is part 2 of step 6, on his word); step 5's bail 2 and bail 3 are not laid
  again here (the same line numbers in `afterwards/swing-bails/`); the size pulled and the size added at the low's price are not told apart (net only).
- N-21 (START, DIRECTION, HOLD, EXIT; THE BIGGER SWINGS) WHAT STEPS 3 AND 4 LEAVE TO BE EXPLAINED, AND WHAT IS OWED FROM THEIR READS (2026-12-26, forty-second session;
  from BS-03 and BS-04; nothing here is started). (a) OWED BY A BUILDER BEFORE ANY RUN: the known-at table (`tools/kgraph/known_at.py`) places
  `calc-research_columns.humps_begun_between_ticks` at the tick, and its writer fills it only when the next row arrives (reviewer 1038, A): give it its own afterwards
  entry, with a look at whether it reaches a decider's packet by a whole-layer path (`signal_packet.py`, `feed_rows.py`, `row_deciders.py`). (b) HOW FAR a candidate goes
  once it comes away (BS-03 (4)): nothing laid yet speaks to it. (c) WHICH NEW HIGH IS THE PEAK where both lines are already with the ride (BS-04 (1)). (d) THE DEEP WAYS
  BACK with both lines against that made a new high all the same, and the shallow ways back that were the end (BS-04 (2)). (e) LAID ON NEXT, each named in the step 3
  receipt as not laid: the lines of the facts layers, the deeper levels of the book, the outside figures for why a trade day differs. (f) THE GAMEPLAN'S STEP 5 (the way
  out when wrong) and STEP 6 (a start piece and an exit piece for paper trades, their claims registered before any result is seen): on his word. (g) A LOOK'S COUNTS
  ARE NOT A SECOND-METHOD COUNT: the figures under "a first look" in BS-03 and BS-04 are made again by a checked program before a piece is registered from them.
  [2026-12-26, forty-third session: (f)'s STEP 5 IS ANSWERED BY ENTRY BS-05; what it leaves is N-22. Step 6 stays on his word.]
- N-22 (START, HOLD, EXIT; THE BIGGER SWINGS) WHAT STEP 5 LEAVES TO BE EXPLAINED (2026-12-26, forty-third session; from BS-05; nothing here is started). (a) WHICH BREAK
  OF THE LOW GOES ON: the side of the two lines at the break (BS-05 (9)) and the depth and length of the stay (BS-05 (10)) do not sort it. TO BE LAID ON THE BREAKS NEXT,
  each known at the break's tick: the book at the low (the size resting there and deeper, and whether it was pulled or taken), the MBO messages of the break (the size of
  the breaking print, how many orders it took, what was added behind it), the tape's speed, the larger size at the best quote (D-01), and the columns step 3 already
  carries on the candidate's line. (b) THE LOW AND THE ENTRY AT ONE PRICE: at a new price the bail is one step from the entry, so every one-step dip closes the trade. A
  start that leaves room (an entry that waits for a line to come over, or for a higher low) is a question of step 6's design. (c) THE BAIL AND THE EXIT WHEN RIGHT AS ONE
  WAY OUT: almost every low is broken later in the trade day, so a bail is read only beside where the trade would have been taken off (BS-04). (d) BAIL 3'S BOUNCE OF ANY
  SIZE: a one-step bounce is the commonest; what a bounce must be before the second low says something is not laid. (e) THE FIRST LOOK'S COUNTS (BS-05 (6) to (10)) are
  made again by a checked program before a piece is registered from them (N-21 (g)). (f) THE SAME READING AT THE QUOTE: the table carries the bid's and the ask's change
  beside every bail; no count has been made on them yet.
    [2026-12-26, forty-fourth session: of (g), BS-03's first look (1), (2) (the seconds; not the steps of the way in) and (3), and the stacked line of (4), are made again
  by the checked program of BS-06 and are equal on all six cells. Still owed: the first looks of BS-04 and BS-05, and the steps of the way in. N-22 (b) (a start that leaves
  room) and (f) (the same reading at the quote) are laid by BS-06 as options, each with its record; (c) (the bail and the exit when right as one way out) is part 2 of step
  6; (a), (d) and (e) stay as they are. What BS-06 leaves is N-23.]
- N-23 (START, EXIT, HOLD; THE BIGGER SWINGS) WHAT STEP 6, PART 1 LEAVES TO BE EXPLAINED, AND WHAT IS OWED FROM ITS READS (2026-12-26, forty-fourth session; from BS-06;
  nothing here is started; each is an option or a question, none a verdict). (a) WHICH OF THE LOWS WHOSE LEVEL STILL STANDS GO ON. At the settled quote, with the bid still
  at the low when the low's event ends, the bid is gone before it has risen a step more often than not, on all six cells. What stood on the ones that rose is to be laid
  from what is known at that event's end: the size at the low before and after (BS-06's own columns), the size pulled against the size added (not told apart yet: the
  refills layer and the MBO messages hold each order), how many lows the level already carries, the larger size at the best quote (D-01), the two lines, and the columns of
  step 3's line. (b) THE LOWS WITH NO OWN-SIDE LEVEL AT THE PRINT (a low printed inside the gap or at the other-side quote: 225 to 295 a cell): from print to print more of
  them went one step than a price with no lean gives on five of six cells, unlike the lows whose level was gone; what kind of print they are (whose order, what the book did
  around it) is not laid. (c) THE TWO CELLS AGAINST THE TRADE DAY'S OWN NET WAY (2023-10-02 up, 2023-10-03 down) stand under a price with no lean at 20 steps in 15 and 16
  of the sixteen records of the waiting starts, the other four cells in 2 to 10: what a decider can know AT THE TICK of which way the trade day is going (the swing it
  stands in, steps 1 and 2; the outside columns) is to be laid on these starts. (d) THE EXITS WHEN RIGHT ARE NOT JOINED: every figure of BS-06 is how far price went before
  a bail, not what a trade made; X-04's exit state and BS-04's ride exit beside each start and bail, as one way out, is part 2 of step 6, on his word; which figure a paper
  result is read by (the print, the settled quote, a fill) is his open question (1). (e) A RECORD BY LOWS AND A RECORD COUNTED ONCE DIFFER for `higher` and `back` (one
  print is the start of up to 34 lows): a piece registered from them says which it counts, and a paper run that sends an order for every low sends several at one print. (f)
  STILL OWED FROM N-21 (g): the first looks of BS-04 (the ride) and BS-05 (6) to (10) (the bails) and the STEPS of the way in of BS-03 (2) are not made again by a checked
  program. (g) THE HOLD READING OF THE OLDER NATURAL GAS WORK (the 20-second line after a flip, persistent or a fast collapse, read for how much of the move is left; the
  gameplan's result 1) has not been made on our three trade days at the tick: owed as a hold piece, an option beside the starts. (h) THE ARCHITECT'S OPTIONS NOT LAID in
  BS-06 stay options in `architect-options-20261226/`; his R1 to R9 (the whole trade day in a paper run) and M1 (what 'unseen' covers) are Greg's to take up. (i) FROM THE
  READS, NOT MENDED BECAUSE THEY ARE NOT FAULTS OF A FIGURE: the words that say when a column is known are held by a reviewer's read, not by a count; the cut-tape check is
  one cut; only the best line of each side is read, so what stood at a low's price deeper than the best line is not shown.
- N-24 (START, DIRECTION; THE BIGGER SWINGS) THE NATURAL GAS LOOK-AHEAD TIME: NOT FOUND IN GIT, SO IT IS COUNTED FRESH, FROM NOTHING (2026-12-26, forty-fourth session;
  nothing is built yet; its design is put to him first). HIS WORDS, in order: "Why haven't we incorporated the nat gas look ahead time that we have with dipole?"; "I
  thought we had calculated a .4 second look ahead at some point. It was almost .8 seconds with bitcoin. I know that doesn't apply here but I just want to make sure that we
  aren't overlooking the nat gas part. Maybe I'm just not understanding how that .4 is being applied"; "That. 8 is for crypto though and we have to calc it for nat gas. We
  would use the same steps though, just not with crypto. Search in old handoffs for the look ahead discussion. Look for the crypto reference if you don't find the nat gas
  discussion."; "Look for the nat gas reference first though"; "And I am probably mistaken, it's more likely .04 than .4. I think chatgpt did the calcs if that helps. We
  redid the calcs you referred to and realized that those calcs were incorrect and that the same look ahead applied but smaller"; "And if you don't find it then we recalc
  it but disregard the earlier findings you referenced and start fresh. Do not let your original findings influence a new calc if needed"; "In regards to the look ahead
  time, nothing else". WHAT WAS SEARCHED (2026-12-26, one file at a time through the GitHub API, no branch fetched; nothing of trade day 2023-10-18): the Markets trunk; the
  87 documents at the root of branch `archive/crypto`; the 60 handoffs and kickoffs of sessions 38 to 71 (Markets commit `75b15fa`); the handoffs and kickoffs of sessions
  94 to 104 (ChatGPT's branch `chatgpt/live-intelligence`, commit `2e596e99`); the 77 research documents of `chatgpt/ng-exhaustion-entry-timing-revival-20260818`; this
  folder's research records. The handoffs of sessions 72 to 77 were not found in git. WHAT WAS FOUND, AS WHERE THINGS LIE ONLY (BY HIS WORD NO FIGURE OF THEM IS CARRIED
  INTO THE NEW COUNT OR USED TO JUDGE IT): the natural gas discussion is handoff S90 (2026-07-13, "NEXT-SESSION RESEARCH IDEA (Greg S90)": a trial on one natural gas day
  read once a second, and his ruling there that one second is far too coarse and the real test is at the native tick); the crypto reference is handoff S42 (2026-06-23,
  `_liquidity_dive.py`, the book read every 100 milliseconds) and S40 (the dipole's rate against the price's rate); ChatGPT's redo is branch
  `chatgpt/s40-independent-recalc-20260816` (`research/s40_independent_recalc.py` and `research/ng_s90_exhaustion_recalc.py`, both of 2026-08-16). THE REDO'S RESULT IS NOT
  IN GIT: both programs wrote a results file to a workflow artifact that GitHub no longer lists, and the branch's handoff does not give it; no 0.4-second or 0.04-second
  figure was found in any file searched. If he pastes the result from that chat it is entered here with its source, as a thing said, beside the fresh count and not in it.
  NOT APPLIED ANYWHERE TODAY: nothing in the build uses a natural gas look-ahead time, and none has been counted on the three rebuilt research trade days. D-01 (the larger
  size at the best quote against the quote's next change) is a reading of the same kind with no time on it. THE NEW COUNT, AS FAR AS HIS WORDS FIX IT: on natural gas only;
  the same steps as the crypto work (a reading that leans, set against price's next move, with the lag slid both ways to see where it stands), made at the tick, each read
  at its own nanosecond, no grid (the standing rule); each event its own beside any count; each trade day and way its own; started from nothing. WHAT IS HIS TO SAY BEFORE
  IT IS BUILT (put to him with the design): which readings are set against price (the book's lean at the best quote and deeper; the 20-second and the 60-second lines; each
  its own), what 'price's next move' is read by (the settled quote, the print), and whether it is made before part 2 of step 6 or beside it.
  ANSWERED (2026-12-26, forty-fifth session): he took the recommendations ("Take recommendations and you have my go": the readings named above each its own with the flow
  over 300 seconds beside the 60-second line, price's next move read by the settled bid, the settled ask and the print each its own, made before part 2 of step 6), and
  THE COUNT IS MADE AND ENTERED AS D-08 (section 2; the whole counts in section H; the tables in the daily files, `afterwards/look-ahead/`). No earlier figure was carried
  into it or laid beside it. What it leaves open is N-25.
- N-25 (START, DIRECTION; THE BIGGER SWINGS; a stack) THE LOOK-AHEAD LAID AS A LAYER ON THE STARTS (2026-12-26, forty-fifth session; not built). HIS WORDS: "it doesn't
  have to be a lone signal. Stacking this with other things is huge. And that goes for everything that we discover. These aren't this or that, they are this and that ...
  They are just additional layers that we use". WHAT IS TO BE LAID, each on what is already found and none in another's place: (a) on every start of the join table of
  step 6, part 2 (BS-06's starts and bails, the ways out; its tables when they are placed): where each reading of D-08 stood at the start's own tick and since when (the
  size at the best quote and the best 2 and 3 levels, the last turn and the side of the three lines), beside what the start then gave at the settled quote; (b) the same
  on the lows that gave no start and on the starts that bailed at once, to see what the layer says of them; (c) beside D-01 and the humps of the 20-second line (S, D and
  H entries), where two layers agree and where they differ, both kept. It is a join of stored tables, read at the tick; no fixed count of ticks, trades or seconds is made
  a start, a hold or an exit by it; nothing is ranked. THE MEND OF D-08'S PROGRAM IS READ BY A REVIEWER before a table built on it is placed.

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

### E. The whole counts of step 5 of the bigger swings (entry BS-05; three research trade days)

Part 1: the receipt's counts (checked) and the first look's counts (scratch scripts; not counted a second way), for all three kinds of candidate, in the order 2023-10-02 up, down, 2023-10-03 up, down, 2023-10-17 up, down.

```
RECEIPT (checked)
lines whose low broke on distinct first breaks: 16,467 on 4,579 | 17,229 on 4,581 | 15,942 on 4,960

[a new price]
candidates: 5,000, 4,845, 5,229, 5,343, 4,977, 4,896
the low never broke: 17, 151, 188, 50, 74, 97
the low broke (on distinct first breaks): 4,983 (2,013), 4,694 (1,850), 5,041 (1,843), 5,293 (1,973), 4,903 (2,212), 4,799 (2,150)
bail 2 at bail 1's own print: 3,134, 3,056, 3,261, 3,141, 2,665, 3,347
bail 2 fired in the first stay (bail 1's own print among them): 3,836, 3,601, 3,780, 3,994, 3,468, 3,946
bail 2 fired in a later stay: 1,139, 1,048, 1,229, 1,281, 1,427, 814
bail 2 never fired: 8, 45, 32, 18, 8, 39
bail 3 fired in the first stay: 836, 769, 747, 957, 992, 1,010
bail 3 fired in a later stay: 4,108, 3,695, 3,937, 4,259, 3,833, 3,628
bail 3 never fired: 39, 230, 357, 77, 78, 161
closed by bail 2: 4,526, 4,212, 4,502, 4,653, 4,105, 4,342
closed by bail 3: 416, 393, 483, 596, 723, 395
closed by bail 2 and bail 3 at the same print: 33, 44, 29, 26, 67, 31
closed by neither by the trade day's end: 8, 45, 27, 18, 8, 31
then went on not back to the entry: lines (bail 2 before; bail 3 before; neither by that print): 121 (121; 121; 0), 2 (2; 2; 0), 17 (17; 17; 0), 136 (136; 133; 0), 102 (102; 102; 0), 33 (32; 32; 1)
then went on 0: lines (bail 2 before; bail 3 before; neither by that print): 1,556 (1,210; 139; 346), 1,381 (1,035; 91; 343), 1,415 (1,043; 53; 371), 1,693 (1,270; 76; 423), 1,283 (851; 95; 426), 1,340 (1,052; 126; 285)
then went on 1: lines (bail 2 before; bail 3 before; neither by that print): 801 (591; 85; 209), 734 (575; 63; 159), 809 (571; 70; 238), 841 (654; 117; 180), 793 (560; 57; 225), 689 (535; 95; 153)
then went on 2 to 4: lines (bail 2 before; bail 3 before; neither by that print): 1,111 (902; 144; 209), 954 (797; 97; 154), 1,008 (779; 123; 224), 1,136 (921; 185; 208), 1,065 (763; 180; 300), 1,005 (811; 133; 192)
then went on 5 to 9: lines (bail 2 before; bail 3 before; neither by that print): 631 (547; 89; 77), 471 (392; 120; 79), 635 (543; 86; 92), 638 (536; 189; 102), 605 (457; 121; 134), 506 (463; 146; 43)
then went on 10 to 19: lines (bail 2 before; bail 3 before; neither by that print): 390 (354; 112; 36), 439 (391; 142; 48), 357 (269; 56; 84), 602 (462; 180; 134), 422 (337; 156; 83), 450 (432; 113; 18)
then went on 20 or more: lines (bail 2 before; bail 3 before; neither by that print): 373 (317; 146; 56), 713 (608; 254; 99), 800 (739; 342; 60), 247 (212; 77; 35), 633 (541; 281; 86), 776 (703; 365; 64)
had gone no print between before the low broke: 508, 450, 418, 457, 629, 608
had gone never above the entry before the low broke: 0, 0, 0, 0, 0, 0
had gone 0 before the low broke: 1,432, 1,336, 1,358, 1,432, 1,518, 1,458
had gone 1 before the low broke: 1,156, 1,061, 1,243, 1,371, 936, 1,013
had gone 2 to 4 before the low broke: 1,078, 1,109, 1,221, 1,157, 994, 947
had gone 5 to 9 before the low broke: 404, 410, 432, 504, 425, 362
had gone 10 to 19 before the low broke: 243, 193, 257, 276, 181, 218
had gone 20 or more before the low broke: 162, 135, 112, 96, 220, 193

[the 20-second line came over]
candidates: 2,307, 2,152, 2,321, 2,258, 2,057, 2,046
the low never broke: 11, 113, 123, 40, 42, 70
the low broke (on distinct first breaks): 2,296 (1,237), 2,039 (1,097), 2,198 (1,153), 2,218 (1,167), 2,015 (1,119), 1,976 (1,125)
bail 2 at bail 1's own print: 1,284, 1,243, 1,399, 1,232, 1,058, 1,350
bail 2 fired in the first stay (bail 1's own print among them): 1,823, 1,635, 1,765, 1,701, 1,542, 1,718
bail 2 fired in a later stay: 471, 381, 421, 507, 469, 255
bail 2 never fired: 2, 23, 12, 10, 4, 3
bail 3 fired in the first stay: 425, 378, 354, 430, 465, 447
bail 3 fired in a later stay: 1,847, 1,556, 1,662, 1,743, 1,507, 1,463
bail 3 never fired: 24, 105, 182, 45, 43, 66
closed by bail 2: 2,155, 1,903, 2,072, 2,036, 1,800, 1,903
closed by bail 3: 126, 95, 100, 157, 178, 52
closed by bail 2 and bail 3 at the same print: 13, 18, 14, 15, 33, 18
closed by neither by the trade day's end: 2, 23, 12, 10, 4, 3
then went on not back to the entry: lines (bail 2 before; bail 3 before; neither by that print): 373 (336; 88; 37), 291 (252; 32; 38), 305 (261; 29; 44), 382 (340; 78; 41), 292 (240; 67; 51), 282 (258; 52; 24)
then went on 0: lines (bail 2 before; bail 3 before; neither by that print): 509 (386; 46; 123), 447 (339; 28; 108), 492 (376; 36; 116), 528 (377; 36; 151), 457 (323; 30; 133), 393 (327; 52; 66)
then went on 1: lines (bail 2 before; bail 3 before; neither by that print): 299 (226; 47; 73), 245 (187; 30; 57), 292 (233; 19; 59), 251 (188; 31; 59), 253 (185; 35; 68), 232 (189; 30; 43)
then went on 2 to 4: lines (bail 2 before; bail 3 before; neither by that print): 443 (372; 51; 71), 349 (312; 58; 37), 404 (340; 43; 63), 453 (365; 83; 85), 370 (295; 71; 75), 322 (267; 43; 55)
then went on 5 to 9: lines (bail 2 before; bail 3 before; neither by that print): 282 (245; 40; 37), 191 (175; 43; 16), 191 (168; 28; 23), 243 (222; 82; 21), 219 (181; 45; 38), 213 (194; 68; 19)
then went on 10 to 19: lines (bail 2 before; bail 3 before; neither by that print): 166 (149; 62; 17), 219 (195; 74; 20), 152 (125; 43; 27), 241 (192; 71; 49), 151 (138; 71; 13), 191 (184; 53; 7)
then went on 20 or more: lines (bail 2 before; bail 3 before; neither by that print): 224 (200; 91; 24), 297 (265; 113; 32), 362 (344; 156; 18), 120 (109; 49; 11), 273 (259; 146; 14), 343 (324; 149; 19)
had gone no print between before the low broke: 326, 286, 286, 334, 299, 270
had gone never above the entry before the low broke: 63, 71, 60, 56, 89, 67
had gone 0 before the low broke: 580, 543, 596, 631, 465, 497
had gone 1 before the low broke: 410, 401, 437, 403, 344, 317
had gone 2 to 4 before the low broke: 463, 375, 439, 421, 389, 389
had gone 5 to 9 before the low broke: 236, 164, 186, 183, 213, 189
had gone 10 to 19 before the low broke: 109, 133, 135, 132, 110, 120
had gone 20 or more before the low broke: 109, 66, 59, 58, 106, 127

[the dipole came over]
candidates: 1,311, 1,235, 1,269, 1,310, 1,168, 1,142
the low never broke: 9, 82, 76, 24, 18, 43
the low broke (on distinct first breaks): 1,302 (754), 1,153 (699), 1,193 (702), 1,286 (720), 1,150 (710), 1,099 (676)
bail 2 at bail 1's own print: 787, 768, 817, 798, 686, 787
bail 2 fired in the first stay (bail 1's own print among them): 1,072, 951, 987, 1,045, 951, 962
bail 2 fired in a later stay: 229, 188, 200, 235, 197, 135
bail 2 never fired: 1, 14, 6, 6, 2, 2
bail 3 fired in the first stay: 261, 239, 190, 253, 284, 256
bail 3 fired in a later stay: 1,031, 849, 919, 1,012, 842, 805
bail 3 never fired: 10, 65, 84, 21, 24, 38
closed by bail 2: 1,231, 1,083, 1,142, 1,199, 1,066, 1,065
closed by bail 3: 64, 48, 36, 76, 72, 26
closed by bail 2 and bail 3 at the same print: 6, 8, 9, 5, 10, 6
closed by neither by the trade day's end: 1, 14, 6, 6, 2, 2
then went on not back to the entry: lines (bail 2 before; bail 3 before; neither by that print): 251 (228; 57; 23), 205 (175; 23; 29), 204 (180; 19; 24), 222 (209; 45; 13), 190 (165; 42; 24), 205 (185; 29; 20)
then went on 0: lines (bail 2 before; bail 3 before; neither by that print): 283 (215; 28; 68), 218 (168; 19; 50), 252 (204; 16; 48), 287 (230; 20; 57), 217 (167; 22; 50), 211 (177; 21; 34)
then went on 1: lines (bail 2 before; bail 3 before; neither by that print): 167 (142; 33; 25), 116 (93; 8; 23), 152 (114; 10; 38), 172 (133; 25; 33), 148 (120; 14; 28), 118 (103; 24; 15)
then went on 2 to 4: lines (bail 2 before; bail 3 before; neither by that print): 261 (229; 39; 32), 204 (181; 35; 23), 206 (178; 15; 28), 262 (218; 43; 43), 198 (168; 36; 30), 173 (140; 30; 33)
then went on 5 to 9: lines (bail 2 before; bail 3 before; neither by that print): 152 (141; 21; 11), 95 (90; 22; 5), 96 (87; 17; 9), 136 (128; 44; 8), 124 (104; 27; 20), 96 (85; 26; 11)
then went on 10 to 19: lines (bail 2 before; bail 3 before; neither by that print): 77 (72; 29; 5), 133 (120; 44; 9), 98 (84; 23; 14), 136 (106; 47; 28), 101 (97; 49; 4), 102 (94; 32; 8)
then went on 20 or more: lines (bail 2 before; bail 3 before; neither by that print): 111 (97; 54; 14), 182 (161; 88; 21), 185 (180; 90; 5), 71 (65; 29; 6), 172 (167; 94; 5), 194 (190; 94; 4)
had gone no print between before the low broke: 187, 153, 150, 179, 173, 118
had gone never above the entry before the low broke: 35, 29, 35, 33, 36, 33
had gone 0 before the low broke: 323, 303, 293, 344, 261, 264
had gone 1 before the low broke: 233, 228, 269, 231, 170, 180
had gone 2 to 4 before the low broke: 258, 202, 238, 275, 263, 233
had gone 5 to 9 before the low broke: 131, 106, 104, 115, 113, 110
had gone 10 to 19 before the low broke: 63, 86, 68, 76, 62, 74
had gone 20 or more before the low broke: 72, 46, 36, 33, 72, 87


A FIRST LOOK (scratch scripts on the tables)

[a new price]
bail 1 closes 1 | 2 | 3 to 4 | 5 to 9 | 10 or more steps against the entry (print to print): 4,933 | 44 | 6 | 0 | 0, 4,602 | 85 | 7 | 0 | 0, 4,987 | 53 | 1 | 0 | 0, 5,266 | 27 | 0 | 0 | 0, 4,800 | 84 | 19 | 0 | 0, 4,743 | 54 | 2 | 0 | 0
bail 1: after its close price went 5 steps or more past the entry before a print below the close / of fired: 701 of 4,983, 740 of 4,694, 819 of 5,041, 741 of 5,293, 717 of 4,903, 732 of 4,799
bail 1: after its close price did not come back to the entry before a print below the close: 1,880, 1,769, 1,780, 1,873, 2,158, 2,012
bail 2 closes 1 | 2 | 3 to 4 | 5 to 9 | 10 or more steps against the entry (print to print): 4,381 | 357 | 192 | 44 | 1, 4,075 | 333 | 192 | 48 | 1, 4,497 | 263 | 206 | 43 | 0, 4,466 | 372 | 320 | 117 | 0, 3,860 | 505 | 333 | 182 | 15, 4,217 | 289 | 182 | 70 | 2
bail 2: after its close price went 5 steps or more past the entry before a print below the close / of fired: 649 of 4,975, 682 of 4,649, 773 of 5,009, 607 of 5,275, 563 of 4,895, 724 of 4,760
bail 2: after its close price did not come back to the entry before a print below the close: 2,137, 1,887, 2,044, 2,216, 2,567, 2,282
bail 3 closes 1 | 2 | 3 to 4 | 5 to 9 | 10 or more steps against the entry (print to print): 0 | 3,037 | 1,540 | 349 | 18, 0 | 2,701 | 1,433 | 322 | 8, 0 | 3,026 | 1,427 | 231 | 0, 0 | 3,355 | 1,527 | 334 | 0, 0 | 2,606 | 1,667 | 508 | 44, 0 | 2,661 | 1,621 | 351 | 5
bail 3: after its close price went 5 steps or more past the entry before a print below the close / of fired: 544 of 4,944, 574 of 4,464, 644 of 4,684, 607 of 5,216, 588 of 4,825, 587 of 4,638
bail 3: after its close price did not come back to the entry before a print below the close: 3,311, 2,935, 3,024, 3,457, 3,321, 3,162
his rule (2, backstop 3) closes 1 | 2 | 3 to 4 | 5 to 9 | 10 or more steps against the entry (print to print): 4,243 | 558 | 159 | 15 | 0, 3,946 | 491 | 182 | 29 | 1, 4,267 | 565 | 179 | 3 | 0, 4,322 | 690 | 240 | 23 | 0, 3,636 | 845 | 354 | 59 | 1, 4,125 | 471 | 147 | 25 | 0
his rule (2, backstop 3): after its close price went 5 steps or more past the entry before a print below the close / of fired: 648 of 4,975, 712 of 4,649, 730 of 5,014, 606 of 5,275, 642 of 4,895, 725 of 4,768
his rule (2, backstop 3): after its close price did not come back to the entry before a print below the close: 2,108, 1,910, 2,086, 2,212, 2,473, 2,265
THE DIP, lines that went on 5 steps or more past the entry: n; deepest below the low 1 | 2 | 3 to 4 | 5 to 9 | 10 or more: 1,394: 698 | 233 | 185 | 82 | 196, 1,623: 724 | 253 | 188 | 239 | 219, 1,792: 812 | 293 | 263 | 242 | 182, 1,487: 735 | 203 | 188 | 191 | 170, 1,660: 692 | 222 | 228 | 218 | 300, 1,732: 725 | 241 | 256 | 226 | 284
   the stay lasted under 1 s | 1 to 10 s | 10 to 60 s | 1 to 10 min | over 10 min | not back by the end: 407 | 283 | 322 | 214 | 168 | 0, 431 | 313 | 326 | 323 | 230 | 0, 565 | 374 | 365 | 353 | 135 | 0, 458 | 323 | 258 | 294 | 154 | 0, 421 | 321 | 329 | 350 | 239 | 0, 367 | 398 | 401 | 356 | 210 | 0
   in the stay the 20-second line was ever with the trade; the dipole; neither: 775; 770; 499, 975; 968; 508, 958; 900; 696, 893; 874; 416, 1,055; 1,052; 451, 956; 855; 683
THE DIP, lines that went on 0 to 4 steps past the entry: n; deepest below the low 1 | 2 | 3 to 4 | 5 to 9 | 10 or more: 3,468: 2,385 | 508 | 306 | 198 | 71, 3,069: 2,149 | 460 | 305 | 103 | 52, 3,232: 2,413 | 398 | 286 | 107 | 28, 3,670: 2,669 | 453 | 291 | 152 | 105, 3,141: 2,005 | 532 | 340 | 193 | 71, 3,034: 2,039 | 454 | 280 | 186 | 75
   the stay lasted under 1 s | 1 to 10 s | 10 to 60 s | 1 to 10 min | over 10 min | not back by the end: 1,647 | 855 | 515 | 391 | 60 | 0, 1,353 | 783 | 630 | 260 | 43 | 0, 1,525 | 877 | 530 | 274 | 26 | 0, 1,769 | 884 | 569 | 340 | 108 | 0, 1,342 | 850 | 568 | 334 | 47 | 0, 1,289 | 860 | 570 | 253 | 62 | 0
   in the stay the 20-second line was ever with the trade; the dipole; neither: 1,357; 1,436; 1,709, 1,115; 1,106; 1,612, 1,235; 1,240; 1,662, 1,390; 1,465; 1,872, 1,438; 1,592; 1,305, 1,127; 1,045; 1,633
THE DIP, lines that did not come back to the entry: n; deepest below the low 1 | 2 | 3 to 4 | 5 to 9 | 10 or more: 121: 0 | 0 | 1 | 1 | 119, 2: 0 | 0 | 0 | 0 | 2, 17: 0 | 0 | 0 | 0 | 17, 136: 2 | 1 | 0 | 1 | 132, 102: 0 | 0 | 0 | 16 | 86, 33: 1 | 0 | 0 | 0 | 32
   the stay lasted under 1 s | 1 to 10 s | 10 to 60 s | 1 to 10 min | over 10 min | not back by the end: 0 | 0 | 0 | 0 | 0 | 121, 0 | 0 | 0 | 0 | 0 | 2, 0 | 0 | 0 | 0 | 0 | 17, 0 | 0 | 0 | 0 | 0 | 136, 0 | 0 | 0 | 0 | 0 | 102, 0 | 0 | 0 | 0 | 0 | 33
   in the stay the 20-second line was ever with the trade; the dipole; neither: 121; 121; 0, 2; 2; 0, 17; 17; 0, 133; 134; 2, 102; 102; 0, 32; 33; 0

[the 20-second line came over]
bail 1 closes 1 | 2 | 3 to 4 | 5 to 9 | 10 or more steps against the entry (print to print): 1,423 | 611 | 234 | 26 | 2, 1,171 | 592 | 255 | 21 | 0, 1,285 | 662 | 234 | 17 | 0, 1,318 | 658 | 221 | 21 | 0, 1,177 | 568 | 246 | 24 | 0, 1,123 | 565 | 254 | 33 | 1
bail 1: after its close price went 5 steps or more past the entry before a print below the close / of fired: 319 of 2,296, 321 of 2,039, 309 of 2,198, 280 of 2,218, 242 of 2,015, 312 of 1,976
bail 1: after its close price did not come back to the entry before a print below the close: 1,184, 1,038, 1,046, 1,105, 1,126, 1,042
bail 2 closes 1 | 2 | 3 to 4 | 5 to 9 | 10 or more steps against the entry (print to print): 1,230 | 689 | 330 | 43 | 2, 1,025 | 644 | 317 | 30 | 0, 1,145 | 710 | 294 | 37 | 0, 1,103 | 719 | 319 | 67 | 0, 927 | 622 | 363 | 94 | 5, 1,022 | 599 | 307 | 44 | 1
bail 2: after its close price went 5 steps or more past the entry before a print below the close / of fired: 279 of 2,294, 299 of 2,016, 278 of 2,186, 246 of 2,208, 211 of 2,011, 303 of 1,973
bail 2: after its close price did not come back to the entry before a print below the close: 1,281, 1,101, 1,136, 1,227, 1,237, 1,132
bail 3 closes 1 | 2 | 3 to 4 | 5 to 9 | 10 or more steps against the entry (print to print): 0 | 783 | 1,091 | 392 | 6, 0 | 645 | 945 | 334 | 10, 0 | 749 | 977 | 288 | 2, 0 | 780 | 1,063 | 324 | 6, 0 | 579 | 986 | 389 | 18, 0 | 587 | 958 | 359 | 6
bail 3: after its close price went 5 steps or more past the entry before a print below the close / of fired: 215 of 2,272, 227 of 1,934, 224 of 2,016, 206 of 2,173, 202 of 1,972, 261 of 1,910
bail 3: after its close price did not come back to the entry before a print below the close: 1,632, 1,395, 1,440, 1,568, 1,443, 1,378
his rule (2, backstop 3) closes 1 | 2 | 3 to 4 | 5 to 9 | 10 or more steps against the entry (print to print): 1,203 | 718 | 336 | 35 | 2, 1,008 | 654 | 320 | 34 | 0, 1,123 | 729 | 304 | 30 | 0, 1,072 | 774 | 321 | 41 | 0, 907 | 664 | 366 | 74 | 0, 1,014 | 612 | 309 | 37 | 1
his rule (2, backstop 3): after its close price went 5 steps or more past the entry before a print below the close / of fired: 284 of 2,294, 311 of 2,016, 271 of 2,186, 239 of 2,208, 216 of 2,011, 306 of 1,973
his rule (2, backstop 3): after its close price did not come back to the entry before a print below the close: 1,256, 1,100, 1,151, 1,225, 1,216, 1,132
THE DIP, lines that went on 5 steps or more past the entry: n; deepest below the low 1 | 2 | 3 to 4 | 5 to 9 | 10 or more: 672: 310 | 115 | 88 | 54 | 105, 707: 309 | 117 | 74 | 116 | 91, 705: 305 | 107 | 88 | 112 | 93, 604: 275 | 81 | 77 | 92 | 79, 643: 224 | 81 | 96 | 105 | 137, 747: 302 | 122 | 88 | 115 | 120
   the stay lasted under 1 s | 1 to 10 s | 10 to 60 s | 1 to 10 min | over 10 min | not back by the end: 142 | 131 | 169 | 128 | 102 | 0, 145 | 129 | 153 | 164 | 116 | 0, 168 | 137 | 116 | 190 | 94 | 0, 118 | 118 | 109 | 172 | 87 | 0, 102 | 101 | 121 | 189 | 130 | 0, 125 | 140 | 177 | 191 | 114 | 0
   in the stay the 20-second line was ever with the trade; the dipole; neither: 398; 410; 205, 461; 424; 198, 412; 388; 248, 404; 382; 133, 454; 441; 142, 428; 423; 259
THE DIP, lines that went on 0 to 4 steps past the entry: n; deepest below the low 1 | 2 | 3 to 4 | 5 to 9 | 10 or more: 1,251: 785 | 203 | 157 | 88 | 18, 1,041: 666 | 169 | 121 | 57 | 28, 1,188: 815 | 195 | 126 | 44 | 8, 1,232: 817 | 189 | 109 | 62 | 55, 1,080: 629 | 225 | 132 | 64 | 30, 947: 612 | 145 | 85 | 65 | 40
   the stay lasted under 1 s | 1 to 10 s | 10 to 60 s | 1 to 10 min | over 10 min | not back by the end: 421 | 288 | 254 | 255 | 33 | 0, 325 | 257 | 273 | 159 | 27 | 0, 410 | 293 | 292 | 172 | 21 | 0, 414 | 295 | 282 | 181 | 60 | 0, 341 | 276 | 254 | 163 | 46 | 0, 266 | 269 | 248 | 125 | 39 | 0
   in the stay the 20-second line was ever with the trade; the dipole; neither: 650; 689; 453, 489; 468; 426, 532; 528; 508, 588; 623; 466, 582; 629; 345, 423; 390; 428
THE DIP, lines that did not come back to the entry: n; deepest below the low 1 | 2 | 3 to 4 | 5 to 9 | 10 or more: 373: 227 | 39 | 23 | 18 | 66, 291: 201 | 40 | 35 | 7 | 8, 305: 222 | 40 | 16 | 13 | 14, 382: 242 | 43 | 25 | 8 | 64, 292: 173 | 31 | 28 | 28 | 32, 282: 184 | 39 | 21 | 21 | 17
   the stay lasted under 1 s | 1 to 10 s | 10 to 60 s | 1 to 10 min | over 10 min | not back by the end: 143 | 83 | 35 | 49 | 4 | 59, 128 | 74 | 62 | 18 | 6 | 3, 133 | 86 | 42 | 24 | 6 | 14, 161 | 76 | 49 | 33 | 4 | 59, 122 | 57 | 39 | 29 | 2 | 43, 121 | 74 | 40 | 27 | 5 | 15
   in the stay the 20-second line was ever with the trade; the dipole; neither: 160; 174; 183, 84; 61; 194, 87; 78; 201, 148; 144; 205, 128; 144; 130, 86; 75; 181

[the dipole came over]
bail 1 closes 1 | 2 | 3 to 4 | 5 to 9 | 10 or more steps against the entry (print to print): 743 | 334 | 183 | 40 | 2, 618 | 313 | 185 | 36 | 1, 665 | 310 | 174 | 42 | 2, 737 | 364 | 147 | 37 | 1, 642 | 309 | 159 | 38 | 2, 577 | 258 | 206 | 55 | 3
bail 1: after its close price went 5 steps or more past the entry before a print below the close / of fired: 158 of 1,302, 158 of 1,153, 143 of 1,193, 157 of 1,286, 141 of 1,150, 156 of 1,099
bail 1: after its close price did not come back to the entry before a print below the close: 702, 666, 598, 640, 697, 627
bail 2 closes 1 | 2 | 3 to 4 | 5 to 9 | 10 or more steps against the entry (print to print): 649 | 364 | 238 | 48 | 2, 551 | 338 | 207 | 42 | 1, 619 | 322 | 193 | 50 | 3, 651 | 383 | 191 | 53 | 2, 509 | 337 | 238 | 59 | 5, 528 | 275 | 232 | 58 | 4
bail 2: after its close price went 5 steps or more past the entry before a print below the close / of fired: 143 of 1,301, 155 of 1,139, 126 of 1,187, 142 of 1,280, 127 of 1,148, 149 of 1,097
bail 2: after its close price did not come back to the entry before a print below the close: 765, 678, 658, 696, 723, 663
bail 3 closes 1 | 2 | 3 to 4 | 5 to 9 | 10 or more steps against the entry (print to print): 0 | 413 | 593 | 277 | 9, 0 | 303 | 550 | 230 | 5, 0 | 386 | 518 | 200 | 5, 0 | 440 | 614 | 199 | 12, 0 | 281 | 556 | 271 | 18, 0 | 283 | 514 | 255 | 9
bail 3: after its close price went 5 steps or more past the entry before a print below the close / of fired: 136 of 1,292, 140 of 1,088, 136 of 1,109, 141 of 1,265, 119 of 1,126, 155 of 1,061
bail 3: after its close price did not come back to the entry before a print below the close: 938, 761, 767, 870, 853, 764
his rule (2, backstop 3) closes 1 | 2 | 3 to 4 | 5 to 9 | 10 or more steps against the entry (print to print): 637 | 376 | 242 | 44 | 2, 541 | 343 | 205 | 49 | 1, 611 | 330 | 196 | 48 | 2, 633 | 404 | 197 | 44 | 2, 505 | 345 | 241 | 55 | 2, 526 | 281 | 230 | 56 | 4
his rule (2, backstop 3): after its close price went 5 steps or more past the entry before a print below the close / of fired: 148 of 1,301, 164 of 1,139, 124 of 1,187, 138 of 1,280, 131 of 1,148, 152 of 1,097
his rule (2, backstop 3): after its close price did not come back to the entry before a print below the close: 759, 674, 660, 697, 718, 663
THE DIP, lines that went on 5 steps or more past the entry: n; deepest below the low 1 | 2 | 3 to 4 | 5 to 9 | 10 or more: 340: 156 | 56 | 40 | 33 | 55, 410: 149 | 78 | 54 | 64 | 65, 379: 141 | 69 | 63 | 51 | 55, 343: 153 | 44 | 48 | 52 | 46, 397: 127 | 54 | 58 | 62 | 96, 392: 152 | 66 | 57 | 48 | 69
   the stay lasted under 1 s | 1 to 10 s | 10 to 60 s | 1 to 10 min | over 10 min | not back by the end: 58 | 67 | 101 | 58 | 56 | 0, 65 | 70 | 97 | 94 | 84 | 0, 86 | 72 | 69 | 101 | 51 | 0, 73 | 64 | 61 | 93 | 52 | 0, 56 | 56 | 81 | 112 | 92 | 0, 64 | 69 | 102 | 86 | 71 | 0
   in the stay the 20-second line was ever with the trade; the dipole; neither: 191; 208; 116, 282; 250; 106, 225; 200; 135, 223; 219; 86, 289; 268; 85, 230; 234; 134
THE DIP, lines that went on 0 to 4 steps past the entry: n; deepest below the low 1 | 2 | 3 to 4 | 5 to 9 | 10 or more: 711: 436 | 116 | 83 | 65 | 11, 538: 324 | 114 | 62 | 27 | 11, 610: 442 | 88 | 54 | 23 | 3, 721: 477 | 112 | 71 | 35 | 26, 563: 306 | 138 | 73 | 37 | 9, 502: 311 | 87 | 45 | 36 | 23
   the stay lasted under 1 s | 1 to 10 s | 10 to 60 s | 1 to 10 min | over 10 min | not back by the end: 218 | 150 | 158 | 161 | 24 | 0, 157 | 131 | 153 | 84 | 13 | 0, 229 | 149 | 119 | 102 | 11 | 0, 243 | 145 | 182 | 119 | 32 | 0, 148 | 152 | 144 | 99 | 20 | 0, 156 | 126 | 121 | 70 | 29 | 0
   in the stay the 20-second line was ever with the trade; the dipole; neither: 372; 402; 250, 246; 228; 231, 255; 275; 284, 333; 328; 307, 284; 309; 211, 213; 212; 233
THE DIP, lines that did not come back to the entry: n; deepest below the low 1 | 2 | 3 to 4 | 5 to 9 | 10 or more: 251: 154 | 26 | 18 | 11 | 42, 205: 132 | 37 | 27 | 3 | 6, 204: 152 | 22 | 16 | 6 | 8, 222: 136 | 29 | 15 | 6 | 36, 190: 106 | 24 | 23 | 20 | 17, 205: 145 | 27 | 14 | 11 | 8
   the stay lasted under 1 s | 1 to 10 s | 10 to 60 s | 1 to 10 min | over 10 min | not back by the end: 103 | 52 | 20 | 36 | 5 | 35, 91 | 47 | 43 | 18 | 5 | 1, 84 | 61 | 31 | 17 | 3 | 8, 95 | 39 | 24 | 28 | 2 | 34, 73 | 38 | 32 | 23 | 0 | 24, 93 | 55 | 32 | 15 | 4 | 6
   in the stay the 20-second line was ever with the trade; the dipole; neither: 104; 110; 132, 61; 49; 131, 60; 54; 134, 78; 72; 132, 88; 93; 86, 60; 50; 131
PEAK seconds=0 mb=14 rc=0
```

Part 2: a first look (scratch script): what stood at the break and how far price then went on, every state of the two lines, each trade day, kind and way its own; the lines where price had gone 2 steps or more before the break apart from those where the break came first; under each state where bail 2 came later, what waiting for it gave or cost in steps.

```

== 20231002 | a new price | down | price had gone 2 steps or more before the break
                                                                                      n not back          0         1    2 to 4    5 to 9  10 to 19 20 or mor
   A sellers back at the break (bail 2 at bail 1's own print)                      1411         0       452       213       284       129       130       203
   B at the break: 20s line against the trade, dipole with the trade                176         0        39        30        39        20         7        41
      bail 2 fired later 176, never 0; where later, waiting past bail 1: gave 0, same 127, cost 49 (from -2 to 0 steps)
   B at the break: 20s line at zero or empty, dipole against the trade               22         0        12         4         1         1         2         2
      bail 2 fired later 22, never 0; where later, waiting past bail 1: gave 0, same 20, cost 2 (from -1 to 0 steps)
   B at the break: 20s line at zero or empty, dipole at zero or empty                 9         0         7         0         0         0         0         2
      bail 2 fired later 9, never 0; where later, waiting past bail 1: gave 0, same 8, cost 1 (from -1 to 0 steps)
   B at the break: 20s line at zero or empty, dipole with the trade                  29         0        17         8         0         0         4         0
      bail 2 fired later 20, never 9; where later, waiting past bail 1: gave 1, same 13, cost 6 (from -2 to 1 steps)
   B at the break: 20s line with the trade, dipole against the trade                 41         0        11         2        14         2         2        10
      bail 2 fired later 37, never 4; where later, waiting past bail 1: gave 0, same 35, cost 2 (from -2 to 0 steps)
   B at the break: 20s line with the trade, dipole at zero or empty                   7         0         7         0         0         0         0         0
      bail 2 fired later 7, never 0; where later, waiting past bail 1: gave 0, same 7, cost 0 (from 0 to 0 steps)
   B at the break: 20s line with the trade, dipole with the trade                   152         0        31        26        22        14        26        33
      bail 2 fired later 148, never 4; where later, waiting past bail 1: gave 5, same 86, cost 57 (from -4 to 1 steps)

== 20231002 | a new price | down | the break came first (no print above the entry by 2 steps before it)
                                                                                      n not back          0         1    2 to 4    5 to 9  10 to 19 20 or mor
   A sellers back at the break (bail 2 at bail 1's own print)                      1645         2       473       271       333       185       154       227
   B at the break: 20s line against the trade, dipole with the trade                387         0        80        68       103        39        31        66
      bail 2 fired later 382, never 5; where later, waiting past bail 1: gave 2, same 250, cost 130 (from -4 to 1 steps)
   B at the break: 20s line at zero or empty, dipole against the trade               34         0         8         2        12         6         5         1
      bail 2 fired later 34, never 0; where later, waiting past bail 1: gave 0, same 29, cost 5 (from -1 to 0 steps)
   B at the break: 20s line at zero or empty, dipole at zero or empty                18         0         6         1         3         1         1         6
      bail 2 fired later 18, never 0; where later, waiting past bail 1: gave 2, same 14, cost 2 (from -1 to 1 steps)
   B at the break: 20s line at zero or empty, dipole with the trade                  31         0         7        13         2         1         6         2
      bail 2 fired later 30, never 1; where later, waiting past bail 1: gave 1, same 10, cost 19 (from -2 to 1 steps)
   B at the break: 20s line with the trade, dipole against the trade                156         0        48        25        33        11        15        24
      bail 2 fired later 152, never 4; where later, waiting past bail 1: gave 0, same 134, cost 18 (from -2 to 0 steps)
   B at the break: 20s line with the trade, dipole at zero or empty                  10         0         4         3         0         0         2         1
      bail 2 fired later 10, never 0; where later, waiting past bail 1: gave 0, same 7, cost 3 (from -2 to 0 steps)
   B at the break: 20s line with the trade, dipole with the trade                   566         0       179        68       108        62        54        95
      bail 2 fired later 548, never 18; where later, waiting past bail 1: gave 10, same 313, cost 225 (from -9 to 2 steps)

== 20231002 | a new price | up | price had gone 2 steps or more before the break
                                                                                      n not back          0         1    2 to 4    5 to 9  10 to 19 20 or mor
   A sellers back at the break (bail 2 at bail 1's own print)                      1329        40       441       193       286       164       112        93
   B at the break: 20s line against the trade, dipole with the trade                244        11        81        31        76        15         6        24
      bail 2 fired later 244, never 0; where later, waiting past bail 1: gave 0, same 177, cost 67 (from -8 to 0 steps)
   B at the break: 20s line at zero or empty, dipole against the trade               14         0         7         2         2         3         0         0
      bail 2 fired later 14, never 0; where later, waiting past bail 1: gave 0, same 12, cost 2 (from -2 to 0 steps)
   B at the break: 20s line at zero or empty, dipole at zero or empty                 4         0         0         1         0         2         0         1
      bail 2 fired later 4, never 0; where later, waiting past bail 1: gave 0, same 3, cost 1 (from -1 to 0 steps)
   B at the break: 20s line at zero or empty, dipole with the trade                  14         0         0         4         4         3         0         3
      bail 2 fired later 14, never 0; where later, waiting past bail 1: gave 0, same 10, cost 4 (from -1 to 0 steps)
   B at the break: 20s line with the trade, dipole against the trade                 80         0        27         7        22        17         5         2
      bail 2 fired later 80, never 0; where later, waiting past bail 1: gave 0, same 70, cost 10 (from -4 to 0 steps)
   B at the break: 20s line with the trade, dipole at zero or empty                  11         0         5         0         4         0         0         2
      bail 2 fired later 11, never 0; where later, waiting past bail 1: gave 0, same 7, cost 4 (from -2 to 0 steps)
   B at the break: 20s line with the trade, dipole with the trade                   191         0        59        53        29        28         3        19
      bail 2 fired later 184, never 7; where later, waiting past bail 1: gave 0, same 129, cost 55 (from -4 to 0 steps)

== 20231002 | a new price | up | the break came first (no print above the entry by 2 steps before it)
                                                                                      n not back          0         1    2 to 4    5 to 9  10 to 19 20 or mor
   A sellers back at the break (bail 2 at bail 1's own print)                      1805        51       565       291       416       210       153       119
   B at the break: 20s line against the trade, dipole with the trade                408        14       116        67        93        54        30        34
      bail 2 fired later 408, never 0; where later, waiting past bail 1: gave 1, same 293, cost 114 (from -8 to 1 steps)
   B at the break: 20s line at zero or empty, dipole against the trade               36         1        15         4         4         5         3         4
      bail 2 fired later 36, never 0; where later, waiting past bail 1: gave 0, same 34, cost 2 (from -2 to 0 steps)
   B at the break: 20s line at zero or empty, dipole at zero or empty                10         0         5         1         0         3         0         1
      bail 2 fired later 10, never 0; where later, waiting past bail 1: gave 0, same 8, cost 2 (from -1 to 0 steps)
   B at the break: 20s line at zero or empty, dipole with the trade                  37         0        10         7         8         4         4         4
      bail 2 fired later 37, never 0; where later, waiting past bail 1: gave 0, same 28, cost 9 (from -6 to 0 steps)
   B at the break: 20s line with the trade, dipole against the trade                200         0        61        31        54        24        19        11
      bail 2 fired later 200, never 0; where later, waiting past bail 1: gave 0, same 142, cost 58 (from -4 to 0 steps)
   B at the break: 20s line with the trade, dipole at zero or empty                  12         0         2         2         6         0         1         1
      bail 2 fired later 12, never 0; where later, waiting past bail 1: gave 0, same 8, cost 4 (from -5 to 0 steps)
   B at the break: 20s line with the trade, dipole with the trade                   588         4       162       107       107        99        54        55
      bail 2 fired later 587, never 1; where later, waiting past bail 1: gave 0, same 369, cost 218 (from -9 to 0 steps)

== 20231002 | line20 | down | price had gone 2 steps or more before the break
                                                                                      n not back          0         1    2 to 4    5 to 9  10 to 19 20 or mor
   A sellers back at the break (bail 2 at bail 1's own print)                       585       125       114        55       103        51        68        69
   B at the break: 20s line against the trade, dipole with the trade                 38         3         9         7        10         2         1         6
      bail 2 fired later 38, never 0; where later, waiting past bail 1: gave 1, same 26, cost 11 (from -2 to 1 steps)
   B at the break: 20s line at zero or empty, dipole against the trade                8         3         1         0         0         2         2         0
      bail 2 fired later 8, never 0; where later, waiting past bail 1: gave 0, same 5, cost 3 (from -1 to 0 steps)
   B at the break: 20s line at zero or empty, dipole at zero or empty                 8         3         3         0         0         0         0         2
      bail 2 fired later 8, never 0; where later, waiting past bail 1: gave 0, same 6, cost 2 (from -1 to 0 steps)
   B at the break: 20s line at zero or empty, dipole with the trade                  11         1         4         3         0         0         3         0
      bail 2 fired later 9, never 2; where later, waiting past bail 1: gave 2, same 4, cost 3 (from -2 to 1 steps)
   B at the break: 20s line with the trade, dipole against the trade                 26         2         6         1         4         1         2        10
      bail 2 fired later 23, never 3; where later, waiting past bail 1: gave 0, same 22, cost 1 (from -2 to 0 steps)
   B at the break: 20s line with the trade, dipole at zero or empty                   3         3         0         0         0         0         0         0
      bail 2 fired later 3, never 0; where later, waiting past bail 1: gave 0, same 3, cost 0 (from 0 to 0 steps)
   B at the break: 20s line with the trade, dipole with the trade                    59        10        10        13         4         4        12         6
      bail 2 fired later 59, never 0; where later, waiting past bail 1: gave 2, same 34, cost 23 (from -4 to 1 steps)

== 20231002 | line20 | down | the break came first (no print above the entry by 2 steps before it)
                                                                                      n not back          0         1    2 to 4    5 to 9  10 to 19 20 or mor
   A sellers back at the break (bail 2 at bail 1's own print)                       658       105       120        79       121        70        50       113
   B at the break: 20s line against the trade, dipole with the trade                178         5        43        22        39        16        20        33
      bail 2 fired later 171, never 7; where later, waiting past bail 1: gave 1, same 121, cost 49 (from -3 to 1 steps)
   B at the break: 20s line at zero or empty, dipole against the trade               55         8        15         8        14         6         3         1
      bail 2 fired later 55, never 0; where later, waiting past bail 1: gave 0, same 48, cost 7 (from -1 to 0 steps)
   B at the break: 20s line at zero or empty, dipole at zero or empty                19         3         5         1         2         2         2         4
      bail 2 fired later 19, never 0; where later, waiting past bail 1: gave 1, same 17, cost 1 (from -1 to 1 steps)
   B at the break: 20s line at zero or empty, dipole with the trade                  57         5        18         9         6         6         8         5
      bail 2 fired later 54, never 3; where later, waiting past bail 1: gave 2, same 30, cost 22 (from -2 to 1 steps)
   B at the break: 20s line with the trade, dipole against the trade                118         6        42        14        19         7         9        21
      bail 2 fired later 114, never 4; where later, waiting past bail 1: gave 0, same 106, cost 8 (from -2 to 0 steps)
   B at the break: 20s line with the trade, dipole at zero or empty                   7         0         2         3         0         1         1         0
      bail 2 fired later 7, never 0; where later, waiting past bail 1: gave 0, same 5, cost 2 (from -1 to 0 steps)
   B at the break: 20s line with the trade, dipole with the trade                   209         9        55        30        27        23        38        27
      bail 2 fired later 205, never 4; where later, waiting past bail 1: gave 7, same 148, cost 50 (from -5 to 1 steps)

== 20231002 | line20 | up | price had gone 2 steps or more before the break
                                                                                      n not back          0         1    2 to 4    5 to 9  10 to 19 20 or mor
   A sellers back at the break (bail 2 at bail 1's own print)                       644       169       140        65       116        66        37        51
   B at the break: 20s line against the trade, dipole with the trade                119        15        31        11        36        10         4        12
      bail 2 fired later 119, never 0; where later, waiting past bail 1: gave 0, same 92, cost 27 (from -6 to 0 steps)
   B at the break: 20s line at zero or empty, dipole against the trade               13         2         2         2         5         1         0         1
      bail 2 fired later 13, never 0; where later, waiting past bail 1: gave 0, same 8, cost 5 (from -2 to 0 steps)
   B at the break: 20s line at zero or empty, dipole at zero or empty                 3         0         1         0         0         2         0         0
      bail 2 fired later 3, never 0; where later, waiting past bail 1: gave 0, same 2, cost 1 (from -1 to 0 steps)
   B at the break: 20s line at zero or empty, dipole with the trade                  22         0         0         5        12         3         0         2
      bail 2 fired later 22, never 0; where later, waiting past bail 1: gave 0, same 17, cost 5 (from -1 to 0 steps)
   B at the break: 20s line with the trade, dipole against the trade                 33         5         8         3         6         8         0         3
      bail 2 fired later 33, never 0; where later, waiting past bail 1: gave 0, same 30, cost 3 (from -1 to 0 steps)
   B at the break: 20s line with the trade, dipole at zero or empty                   1         0         1         0         0         0         0         0
      bail 2 fired later 1, never 0; where later, waiting past bail 1: gave 0, same 1, cost 0 (from 0 to 0 steps)
   B at the break: 20s line with the trade, dipole with the trade                    82         6        20        16        11        17         4         8
      bail 2 fired later 80, never 2; where later, waiting past bail 1: gave 0, same 57, cost 23 (from -2 to 0 steps)

== 20231002 | line20 | up | the break came first (no print above the entry by 2 steps before it)
                                                                                      n not back          0         1    2 to 4    5 to 9  10 to 19 20 or mor
   A sellers back at the break (bail 2 at bail 1's own print)                       640       113       118        73       139        77        52        68
   B at the break: 20s line against the trade, dipole with the trade                225        27        44        38        33        30        29        24
      bail 2 fired later 225, never 0; where later, waiting past bail 1: gave 0, same 163, cost 62 (from -8 to 0 steps)
   B at the break: 20s line at zero or empty, dipole against the trade               45         4        11         6         6         6         2        10
      bail 2 fired later 45, never 0; where later, waiting past bail 1: gave 0, same 43, cost 2 (from -1 to 0 steps)
   B at the break: 20s line at zero or empty, dipole at zero or empty                22         0         8         5         2         4         0         3
      bail 2 fired later 22, never 0; where later, waiting past bail 1: gave 0, same 18, cost 4 (from -1 to 0 steps)
   B at the break: 20s line at zero or empty, dipole with the trade                  54         2        15         8        14         5         5         5
      bail 2 fired later 54, never 0; where later, waiting past bail 1: gave 1, same 40, cost 13 (from -5 to 1 steps)
   B at the break: 20s line with the trade, dipole against the trade                106         3        27        18        20        16        15         7
      bail 2 fired later 106, never 0; where later, waiting past bail 1: gave 0, same 89, cost 17 (from -2 to 0 steps)
   B at the break: 20s line with the trade, dipole at zero or empty                  12         1         7         2         2         0         0         0
      bail 2 fired later 12, never 0; where later, waiting past bail 1: gave 0, same 11, cost 1 (from -1 to 0 steps)
   B at the break: 20s line with the trade, dipole with the trade                   275        26        76        47        41        37        18        30
      bail 2 fired later 275, never 0; where later, waiting past bail 1: gave 5, same 175, cost 95 (from -5 to 1 steps)

== 20231002 | line60 | down | price had gone 2 steps or more before the break
                                                                                      n not back          0         1    2 to 4    5 to 9  10 to 19 20 or mor
   A sellers back at the break (bail 2 at bail 1's own print)                       350        92        58        30        53        33        36        48
   B at the break: 20s line against the trade, dipole with the trade                 25         1         6         6         5         1         1         5
      bail 2 fired later 25, never 0; where later, waiting past bail 1: gave 0, same 20, cost 5 (from -1 to 0 steps)
   B at the break: 20s line at zero or empty, dipole against the trade                6         2         1         0         0         1         2         0
      bail 2 fired later 6, never 0; where later, waiting past bail 1: gave 0, same 4, cost 2 (from -1 to 0 steps)
   B at the break: 20s line at zero or empty, dipole at zero or empty                 7         2         4         0         0         0         0         1
      bail 2 fired later 7, never 0; where later, waiting past bail 1: gave 0, same 5, cost 2 (from -1 to 0 steps)
   B at the break: 20s line at zero or empty, dipole with the trade                   5         1         1         3         0         0         0         0
      bail 2 fired later 5, never 0; where later, waiting past bail 1: gave 1, same 1, cost 3 (from -2 to 1 steps)
   B at the break: 20s line with the trade, dipole against the trade                 21         1         4         1         2         0         2        11
      bail 2 fired later 16, never 5; where later, waiting past bail 1: gave 0, same 16, cost 0 (from 0 to 0 steps)
   B at the break: 20s line with the trade, dipole at zero or empty                   1         1         0         0         0         0         0         0
      bail 2 fired later 1, never 0; where later, waiting past bail 1: gave 0, same 1, cost 0 (from 0 to 0 steps)
   B at the break: 20s line with the trade, dipole with the trade                    25         4         4         2         1         3         6         5
      bail 2 fired later 25, never 0; where later, waiting past bail 1: gave 0, same 17, cost 8 (from -3 to 0 steps)

== 20231002 | line60 | down | the break came first (no print above the entry by 2 steps before it)
                                                                                      n not back          0         1    2 to 4    5 to 9  10 to 19 20 or mor
   A sellers back at the break (bail 2 at bail 1's own print)                       418        71        70        43        88        39        41        66
   B at the break: 20s line against the trade, dipole with the trade                 72         8        17         7        20         5         3        12
      bail 2 fired later 71, never 1; where later, waiting past bail 1: gave 2, same 50, cost 19 (from -2 to 1 steps)
   B at the break: 20s line at zero or empty, dipole against the trade               10         4         1         1         1         2         1         0
      bail 2 fired later 10, never 0; where later, waiting past bail 1: gave 0, same 7, cost 3 (from -1 to 0 steps)
   B at the break: 20s line at zero or empty, dipole at zero or empty                15         3         6         0         2         0         2         2
      bail 2 fired later 15, never 0; where later, waiting past bail 1: gave 1, same 13, cost 1 (from -1 to 1 steps)
   B at the break: 20s line at zero or empty, dipole with the trade                  21         4         5         2         3         1         3         3
      bail 2 fired later 18, never 3; where later, waiting past bail 1: gave 1, same 14, cost 3 (from -1 to 1 steps)
   B at the break: 20s line with the trade, dipole against the trade                 41         3        12         2         8         2         7         7
      bail 2 fired later 40, never 1; where later, waiting past bail 1: gave 0, same 34, cost 6 (from -2 to 0 steps)
   B at the break: 20s line with the trade, dipole at zero or empty                  13         0         3         2         1         0         3         4
      bail 2 fired later 13, never 0; where later, waiting past bail 1: gave 0, same 8, cost 5 (from -1 to 0 steps)
   B at the break: 20s line with the trade, dipole with the trade                   123         8        26        17        20         8        26        18
      bail 2 fired later 119, never 4; where later, waiting past bail 1: gave 4, same 77, cost 38 (from -3 to 1 steps)

== 20231002 | line60 | up | price had gone 2 steps or more before the break
                                                                                      n not back          0         1    2 to 4    5 to 9  10 to 19 20 or mor
   A sellers back at the break (bail 2 at bail 1's own print)                       382       122        77        37        63        43        20        20
   B at the break: 20s line against the trade, dipole with the trade                 59        11        10        10        19         4         2         3
      bail 2 fired later 59, never 0; where later, waiting past bail 1: gave 0, same 48, cost 11 (from -5 to 0 steps)
   B at the break: 20s line at zero or empty, dipole against the trade                6         0         1         2         1         1         0         1
      bail 2 fired later 6, never 0; where later, waiting past bail 1: gave 0, same 5, cost 1 (from -2 to 0 steps)
   B at the break: 20s line at zero or empty, dipole at zero or empty                 3         0         1         0         0         2         0         0
      bail 2 fired later 3, never 0; where later, waiting past bail 1: gave 0, same 2, cost 1 (from -1 to 0 steps)
   B at the break: 20s line at zero or empty, dipole with the trade                  11         0         0         0         7         2         0         2
      bail 2 fired later 11, never 0; where later, waiting past bail 1: gave 0, same 5, cost 6 (from -2 to 0 steps)
   B at the break: 20s line with the trade, dipole against the trade                 18         3         4         1         5         3         1         1
      bail 2 fired later 18, never 0; where later, waiting past bail 1: gave 0, same 15, cost 3 (from -2 to 0 steps)
   B at the break: 20s line with the trade, dipole with the trade                    45         6         8        14         3         9         2         3
      bail 2 fired later 44, never 1; where later, waiting past bail 1: gave 0, same 29, cost 15 (from -2 to 0 steps)

== 20231002 | line60 | up | the break came first (no print above the entry by 2 steps before it)
                                                                                      n not back          0         1    2 to 4    5 to 9  10 to 19 20 or mor
   A sellers back at the break (bail 2 at bail 1's own print)                       405        67        89        43        93        43        29        41
   B at the break: 20s line against the trade, dipole with the trade                119        16        21        12        25        21         8        16
      bail 2 fired later 119, never 0; where later, waiting past bail 1: gave 0, same 102, cost 17 (from -2 to 0 steps)
   B at the break: 20s line at zero or empty, dipole against the trade                7         1         2         2         2         0         0         0
      bail 2 fired later 7, never 0; where later, waiting past bail 1: gave 0, same 6, cost 1 (from -1 to 0 steps)
   B at the break: 20s line at zero or empty, dipole at zero or empty                14         0         5         3         2         2         0         2
      bail 2 fired later 14, never 0; where later, waiting past bail 1: gave 0, same 9, cost 5 (from -1 to 0 steps)
   B at the break: 20s line at zero or empty, dipole with the trade                  22         2         9         2         7         0         0         2
      bail 2 fired later 22, never 0; where later, waiting past bail 1: gave 0, same 19, cost 3 (from -1 to 0 steps)
   B at the break: 20s line with the trade, dipole against the trade                 37         3         2        11         9         2         7         3
      bail 2 fired later 37, never 0; where later, waiting past bail 1: gave 0, same 25, cost 12 (from -2 to 0 steps)
   B at the break: 20s line with the trade, dipole at zero or empty                  13         1         5         2         4         0         0         1
      bail 2 fired later 13, never 0; where later, waiting past bail 1: gave 0, same 11, cost 2 (from -1 to 0 steps)
   B at the break: 20s line with the trade, dipole with the trade                   161        19        49        28        21        20         8        16
      bail 2 fired later 161, never 0; where later, waiting past bail 1: gave 0, same 106, cost 55 (from -3 to 0 steps)

== 20231003 | a new price | down | price had gone 2 steps or more before the break
                                                                                      n not back          0         1    2 to 4    5 to 9  10 to 19 20 or mor
   A sellers back at the break (bail 2 at bail 1's own print)                      1366        25       526       226       260       141       132        56
   B at the break: 20s line against the trade, dipole with the trade                299        33        75        28        74        35        34        20
      bail 2 fired later 292, never 7; where later, waiting past bail 1: gave 0, same 177, cost 115 (from -4 to 0 steps)
   B at the break: 20s line at zero or empty, dipole against the trade               13         0         0         2         5         6         0         0
      bail 2 fired later 13, never 0; where later, waiting past bail 1: gave 0, same 13, cost 0 (from 0 to 0 steps)
   B at the break: 20s line at zero or empty, dipole at zero or empty                 3         0         0         2         1         0         0         0
      bail 2 fired later 3, never 0; where later, waiting past bail 1: gave 0, same 3, cost 0 (from 0 to 0 steps)
   B at the break: 20s line at zero or empty, dipole with the trade                  15         0         0         0         4         8         3         0
      bail 2 fired later 15, never 0; where later, waiting past bail 1: gave 0, same 11, cost 4 (from -3 to 0 steps)
   B at the break: 20s line with the trade, dipole against the trade                116         0        57        11        15        16        10         7
      bail 2 fired later 116, never 0; where later, waiting past bail 1: gave 0, same 103, cost 13 (from -4 to 0 steps)
   B at the break: 20s line with the trade, dipole at zero or empty                  15         0         0         0         7         0         8         0
      bail 2 fired later 15, never 0; where later, waiting past bail 1: gave 0, same 13, cost 2 (from -5 to 0 steps)
   B at the break: 20s line with the trade, dipole with the trade                   206         8        56        23        52        28        29        10
      bail 2 fired later 206, never 0; where later, waiting past bail 1: gave 0, same 111, cost 95 (from -6 to 0 steps)

== 20231003 | a new price | down | the break came first (no print above the entry by 2 steps before it)
                                                                                      n not back          0         1    2 to 4    5 to 9  10 to 19 20 or mor
   A sellers back at the break (bail 2 at bail 1's own print)                      1775        36       574       326       389       206       165        79
   B at the break: 20s line against the trade, dipole with the trade                496        11       121        84       111        78        62        29
      bail 2 fired later 489, never 7; where later, waiting past bail 1: gave 0, same 315, cost 174 (from -7 to 0 steps)
   B at the break: 20s line at zero or empty, dipole against the trade               37         0        13         2        11        11         0         0
      bail 2 fired later 37, never 0; where later, waiting past bail 1: gave 0, same 35, cost 2 (from -1 to 0 steps)
   B at the break: 20s line at zero or empty, dipole at zero or empty                10         0         2         3         3         2         0         0
      bail 2 fired later 10, never 0; where later, waiting past bail 1: gave 0, same 10, cost 0 (from 0 to 0 steps)
   B at the break: 20s line at zero or empty, dipole with the trade                  34         4         7         2        10         6         5         0
      bail 2 fired later 34, never 0; where later, waiting past bail 1: gave 0, same 30, cost 4 (from -3 to 0 steps)
   B at the break: 20s line with the trade, dipole against the trade                217         1        63        37        33        15        52        16
      bail 2 fired later 217, never 0; where later, waiting past bail 1: gave 1, same 169, cost 47 (from -7 to 1 steps)
   B at the break: 20s line with the trade, dipole at zero or empty                  12         0         0         3         4         0         5         0
      bail 2 fired later 12, never 0; where later, waiting past bail 1: gave 0, same 8, cost 4 (from -5 to 0 steps)
   B at the break: 20s line with the trade, dipole with the trade                   679        18       199        92       157        86        97        30
      bail 2 fired later 675, never 4; where later, waiting past bail 1: gave 2, same 343, cost 330 (from -8 to 1 steps)

== 20231003 | a new price | up | price had gone 2 steps or more before the break
                                                                                      n not back          0         1    2 to 4    5 to 9  10 to 19 20 or mor
   A sellers back at the break (bail 2 at bail 1's own print)                      1520         9       470       203       304       189        96       249
   B at the break: 20s line against the trade, dipole with the trade                232         0        50        33        47        47        23        32
      bail 2 fired later 229, never 3; where later, waiting past bail 1: gave 2, same 177, cost 50 (from -2 to 1 steps)
   B at the break: 20s line at zero or empty, dipole against the trade                9         0         4         2         2         0         1         0
      bail 2 fired later 9, never 0; where later, waiting past bail 1: gave 0, same 8, cost 1 (from -1 to 0 steps)
   B at the break: 20s line at zero or empty, dipole at zero or empty                12         0         1         1         0         8         0         2
      bail 2 fired later 12, never 0; where later, waiting past bail 1: gave 0, same 12, cost 0 (from 0 to 0 steps)
   B at the break: 20s line at zero or empty, dipole with the trade                   8         0         2         0         4         0         2         0
      bail 2 fired later 8, never 0; where later, waiting past bail 1: gave 0, same 7, cost 1 (from -1 to 0 steps)
   B at the break: 20s line with the trade, dipole against the trade                 59         0        22         7        19         1         4         6
      bail 2 fired later 59, never 0; where later, waiting past bail 1: gave 0, same 58, cost 1 (from -1 to 0 steps)
   B at the break: 20s line with the trade, dipole at zero or empty                   4         0         0         0         3         1         0         0
      bail 2 fired later 4, never 0; where later, waiting past bail 1: gave 0, same 2, cost 2 (from -1 to 0 steps)
   B at the break: 20s line with the trade, dipole with the trade                   178         0        43        30        32        29        16        28
      bail 2 fired later 177, never 1; where later, waiting past bail 1: gave 1, same 107, cost 69 (from -6 to 1 steps)

== 20231003 | a new price | up | the break came first (no print above the entry by 2 steps before it)
                                                                                      n not back          0         1    2 to 4    5 to 9  10 to 19 20 or mor
   A sellers back at the break (bail 2 at bail 1's own print)                      1741         8       484       274       324       205       125       321
   B at the break: 20s line against the trade, dipole with the trade                345         0        79        62        75        42        28        59
      bail 2 fired later 339, never 6; where later, waiting past bail 1: gave 3, same 255, cost 81 (from -5 to 1 steps)
   B at the break: 20s line at zero or empty, dipole against the trade               41         0        12         7         3         1         8        10
      bail 2 fired later 41, never 0; where later, waiting past bail 1: gave 0, same 39, cost 2 (from -1 to 0 steps)
   B at the break: 20s line at zero or empty, dipole at zero or empty                 7         0         4         1         0         1         0         1
      bail 2 fired later 7, never 0; where later, waiting past bail 1: gave 0, same 7, cost 0 (from 0 to 0 steps)
   B at the break: 20s line at zero or empty, dipole with the trade                  26         0        13         3         3         4         3         0
      bail 2 fired later 24, never 2; where later, waiting past bail 1: gave 0, same 17, cost 7 (from -2 to 0 steps)
   B at the break: 20s line with the trade, dipole against the trade                188         0        73        30        40        12         7        26
      bail 2 fired later 186, never 2; where later, waiting past bail 1: gave 0, same 149, cost 37 (from -3 to 0 steps)
   B at the break: 20s line with the trade, dipole at zero or empty                   8         0         0         1         2         5         0         0
      bail 2 fired later 8, never 0; where later, waiting past bail 1: gave 1, same 7, cost 0 (from 0 to 1 steps)
   B at the break: 20s line with the trade, dipole with the trade                   663         0       158       155       150        90        44        66
      bail 2 fired later 645, never 18; where later, waiting past bail 1: gave 1, same 425, cost 219 (from -6 to 1 steps)

== 20231003 | line20 | down | price had gone 2 steps or more before the break
                                                                                      n not back          0         1    2 to 4    5 to 9  10 to 19 20 or mor
   A sellers back at the break (bail 2 at bail 1's own print)                       568       156       142        57        81        45        61        26
   B at the break: 20s line against the trade, dipole with the trade                117        27        20        11        33         3        13        10
      bail 2 fired later 114, never 3; where later, waiting past bail 1: gave 0, same 70, cost 44 (from -2 to 0 steps)
   B at the break: 20s line at zero or empty, dipole against the trade                9         0         1         2         3         3         0         0
      bail 2 fired later 9, never 0; where later, waiting past bail 1: gave 0, same 9, cost 0 (from 0 to 0 steps)
   B at the break: 20s line at zero or empty, dipole with the trade                   8         0         0         0         1         4         3         0
      bail 2 fired later 8, never 0; where later, waiting past bail 1: gave 0, same 8, cost 0 (from 0 to 0 steps)
   B at the break: 20s line with the trade, dipole against the trade                 23         9         2         3         2         1         3         3
      bail 2 fired later 23, never 0; where later, waiting past bail 1: gave 1, same 19, cost 3 (from -1 to 1 steps)
   B at the break: 20s line with the trade, dipole at zero or empty                   6         0         0         0         4         0         2         0
      bail 2 fired later 6, never 0; where later, waiting past bail 1: gave 0, same 5, cost 1 (from -5 to 0 steps)
   B at the break: 20s line with the trade, dipole with the trade                    63        12         8        10        18         3        10         2
      bail 2 fired later 63, never 0; where later, waiting past bail 1: gave 0, same 38, cost 25 (from -6 to 0 steps)

== 20231003 | line20 | down | the break came first (no print above the entry by 2 steps before it)
                                                                                      n not back          0         1    2 to 4    5 to 9  10 to 19 20 or mor
   A sellers back at the break (bail 2 at bail 1's own print)                       664       122       148        76       136        96        49        37
   B at the break: 20s line against the trade, dipole with the trade                244        29        56        28        61        23        31        16
      bail 2 fired later 239, never 5; where later, waiting past bail 1: gave 0, same 141, cost 98 (from -5 to 0 steps)
   B at the break: 20s line at zero or empty, dipole against the trade               30         0         6         3        15         5         0         1
      bail 2 fired later 30, never 0; where later, waiting past bail 1: gave 0, same 29, cost 1 (from -1 to 0 steps)
   B at the break: 20s line at zero or empty, dipole at zero or empty                34         1        15         7         4         7         0         0
      bail 2 fired later 34, never 0; where later, waiting past bail 1: gave 0, same 33, cost 1 (from -1 to 0 steps)
   B at the break: 20s line at zero or empty, dipole with the trade                  61         2        14        10        11        14         8         2
      bail 2 fired later 61, never 0; where later, waiting past bail 1: gave 1, same 49, cost 11 (from -3 to 1 steps)
   B at the break: 20s line with the trade, dipole against the trade                144         9        44        12        25        14        28        12
      bail 2 fired later 144, never 0; where later, waiting past bail 1: gave 0, same 116, cost 28 (from -7 to 0 steps)
   B at the break: 20s line with the trade, dipole at zero or empty                   7         0         2         1         2         0         1         1
      bail 2 fired later 7, never 0; where later, waiting past bail 1: gave 0, same 6, cost 1 (from -5 to 0 steps)
   B at the break: 20s line with the trade, dipole with the trade                   240        15        70        31        57        25        32        10
      bail 2 fired later 238, never 2; where later, waiting past bail 1: gave 1, same 157, cost 80 (from -7 to 1 steps)

== 20231003 | line20 | up | price had gone 2 steps or more before the break
                                                                                      n not back          0         1    2 to 4    5 to 9  10 to 19 20 or mor
   A sellers back at the break (bail 2 at bail 1's own print)                       672       132       128        77       127        61        38       109
   B at the break: 20s line against the trade, dipole with the trade                 65         7         8         6        13        14         3        14
      bail 2 fired later 64, never 1; where later, waiting past bail 1: gave 1, same 43, cost 20 (from -3 to 1 steps)
   B at the break: 20s line at zero or empty, dipole against the trade                3         1         0         0         2         0         0         0
      bail 2 fired later 3, never 0; where later, waiting past bail 1: gave 0, same 3, cost 0 (from 0 to 0 steps)
   B at the break: 20s line at zero or empty, dipole at zero or empty                 2         0         1         0         0         1         0         0
      bail 2 fired later 2, never 0; where later, waiting past bail 1: gave 0, same 2, cost 0 (from 0 to 0 steps)
   B at the break: 20s line at zero or empty, dipole with the trade                   3         1         2         0         0         0         0         0
      bail 2 fired later 3, never 0; where later, waiting past bail 1: gave 0, same 0, cost 3 (from -1 to -1 steps)
   B at the break: 20s line with the trade, dipole against the trade                 21         7         6         1         3         0         0         4
      bail 2 fired later 21, never 0; where later, waiting past bail 1: gave 0, same 21, cost 0 (from 0 to 0 steps)
   B at the break: 20s line with the trade, dipole at zero or empty                   1         0         0         0         1         0         0         0
      bail 2 fired later 1, never 0; where later, waiting past bail 1: gave 0, same 0, cost 1 (from -1 to -1 steps)
   B at the break: 20s line with the trade, dipole with the trade                    52        10         4         3        14         8         2        11
      bail 2 fired later 52, never 0; where later, waiting past bail 1: gave 0, same 26, cost 26 (from -3 to 0 steps)

== 20231003 | line20 | up | the break came first (no print above the entry by 2 steps before it)
                                                                                      n not back          0         1    2 to 4    5 to 9  10 to 19 20 or mor
   A sellers back at the break (bail 2 at bail 1's own print)                       727       109       157        98       113        54        54       142
   B at the break: 20s line against the trade, dipole with the trade                166        12        33        30        30        14        19        28
      bail 2 fired later 164, never 2; where later, waiting past bail 1: gave 1, same 132, cost 31 (from -5 to 1 steps)
   B at the break: 20s line at zero or empty, dipole against the trade               46         2        17         7         3         0        13         4
      bail 2 fired later 46, never 0; where later, waiting past bail 1: gave 0, same 44, cost 2 (from -1 to 0 steps)
   B at the break: 20s line at zero or empty, dipole at zero or empty                29         1        16         2         6         3         0         1
      bail 2 fired later 29, never 0; where later, waiting past bail 1: gave 0, same 28, cost 1 (from -1 to 0 steps)
   B at the break: 20s line at zero or empty, dipole with the trade                  46         1        21         9        11         2         2         0
      bail 2 fired later 44, never 2; where later, waiting past bail 1: gave 2, same 31, cost 11 (from -2 to 1 steps)
   B at the break: 20s line with the trade, dipole against the trade                118        10        40        17        28         2         4        17
      bail 2 fired later 118, never 0; where later, waiting past bail 1: gave 1, same 96, cost 21 (from -3 to 1 steps)
   B at the break: 20s line with the trade, dipole at zero or empty                   5         0         0         0         4         1         0         0
      bail 2 fired later 5, never 0; where later, waiting past bail 1: gave 0, same 5, cost 0 (from 0 to 0 steps)
   B at the break: 20s line with the trade, dipole with the trade                   242        12        59        42        49        31        17        32
      bail 2 fired later 235, never 7; where later, waiting past bail 1: gave 6, same 162, cost 67 (from -6 to 1 steps)

== 20231003 | line60 | down | price had gone 2 steps or more before the break
                                                                                      n not back          0         1    2 to 4    5 to 9  10 to 19 20 or mor
   A sellers back at the break (bail 2 at bail 1's own print)                       372       107        81        44        54        29        42        15
   B at the break: 20s line against the trade, dipole with the trade                 66        14         4        13        12         5         7        11
      bail 2 fired later 64, never 2; where later, waiting past bail 1: gave 0, same 30, cost 34 (from -2 to 0 steps)
   B at the break: 20s line at zero or empty, dipole against the trade                4         0         1         0         2         1         0         0
      bail 2 fired later 4, never 0; where later, waiting past bail 1: gave 0, same 4, cost 0 (from 0 to 0 steps)
   B at the break: 20s line at zero or empty, dipole with the trade                   5         0         0         0         2         3         0         0
      bail 2 fired later 5, never 0; where later, waiting past bail 1: gave 0, same 3, cost 2 (from -3 to 0 steps)
   B at the break: 20s line with the trade, dipole against the trade                 17         8         6         1         0         0         1         1
      bail 2 fired later 17, never 0; where later, waiting past bail 1: gave 1, same 16, cost 0 (from 0 to 1 steps)
   B at the break: 20s line with the trade, dipole at zero or empty                   4         0         0         0         2         0         2         0
      bail 2 fired later 4, never 0; where later, waiting past bail 1: gave 0, same 3, cost 1 (from -5 to 0 steps)
   B at the break: 20s line with the trade, dipole with the trade                    31         2         2         5        11         1         9         1
      bail 2 fired later 31, never 0; where later, waiting past bail 1: gave 0, same 17, cost 14 (from -5 to 0 steps)

== 20231003 | line60 | down | the break came first (no print above the entry by 2 steps before it)
                                                                                      n not back          0         1    2 to 4    5 to 9  10 to 19 20 or mor
   A sellers back at the break (bail 2 at bail 1's own print)                       426        69       103        53        78        62        36        25
   B at the break: 20s line against the trade, dipole with the trade                 90         9        16        15        22         7        13         8
      bail 2 fired later 88, never 2; where later, waiting past bail 1: gave 0, same 62, cost 26 (from -2 to 0 steps)
   B at the break: 20s line at zero or empty, dipole against the trade               16         0         1         3        11         1         0         0
      bail 2 fired later 16, never 0; where later, waiting past bail 1: gave 0, same 16, cost 0 (from 0 to 0 steps)
   B at the break: 20s line at zero or empty, dipole at zero or empty                29         0        11         6         5         5         1         1
      bail 2 fired later 29, never 0; where later, waiting past bail 1: gave 1, same 28, cost 0 (from 0 to 1 steps)
   B at the break: 20s line at zero or empty, dipole with the trade                  11         0         3         0         5         1         2         0
      bail 2 fired later 11, never 0; where later, waiting past bail 1: gave 0, same 11, cost 0 (from 0 to 0 steps)
   B at the break: 20s line with the trade, dipole against the trade                 57         5        19         7        12         5         6         3
      bail 2 fired later 57, never 0; where later, waiting past bail 1: gave 0, same 44, cost 13 (from -3 to 0 steps)
   B at the break: 20s line with the trade, dipole at zero or empty                  10         0         5         0         4         0         1         0
      bail 2 fired later 10, never 0; where later, waiting past bail 1: gave 0, same 8, cost 2 (from -5 to 0 steps)
   B at the break: 20s line with the trade, dipole with the trade                   148         8        35        25        42        16        16         6
      bail 2 fired later 146, never 2; where later, waiting past bail 1: gave 0, same 114, cost 32 (from -6 to 0 steps)

== 20231003 | line60 | up | price had gone 2 steps or more before the break
                                                                                      n not back          0         1    2 to 4    5 to 9  10 to 19 20 or mor
   A sellers back at the break (bail 2 at bail 1's own print)                       367        85        59        42        67        28        23        63
   B at the break: 20s line against the trade, dipole with the trade                 38         6         5         5         6         6         2         8
      bail 2 fired later 36, never 2; where later, waiting past bail 1: gave 0, same 29, cost 7 (from -2 to 0 steps)
   B at the break: 20s line at zero or empty, dipole against the trade                3         1         0         1         0         0         1         0
      bail 2 fired later 3, never 0; where later, waiting past bail 1: gave 0, same 2, cost 1 (from -1 to 0 steps)
   B at the break: 20s line at zero or empty, dipole at zero or empty                 2         0         0         0         0         2         0         0
      bail 2 fired later 2, never 0; where later, waiting past bail 1: gave 0, same 2, cost 0 (from 0 to 0 steps)
   B at the break: 20s line at zero or empty, dipole with the trade                   1         1         0         0         0         0         0         0
      bail 2 fired later 1, never 0; where later, waiting past bail 1: gave 0, same 0, cost 1 (from -1 to -1 steps)
   B at the break: 20s line with the trade, dipole against the trade                  8         3         0         4         0         0         0         1
      bail 2 fired later 8, never 0; where later, waiting past bail 1: gave 0, same 8, cost 0 (from 0 to 0 steps)
   B at the break: 20s line with the trade, dipole at zero or empty                   1         0         0         0         1         0         0         0
      bail 2 fired later 1, never 0; where later, waiting past bail 1: gave 0, same 0, cost 1 (from -1 to -1 steps)
   B at the break: 20s line with the trade, dipole with the trade                    26         4         2         5        10         4         1         0
      bail 2 fired later 26, never 0; where later, waiting past bail 1: gave 0, same 14, cost 12 (from -3 to 0 steps)

== 20231003 | line60 | up | the break came first (no print above the entry by 2 steps before it)
                                                                                      n not back          0         1    2 to 4    5 to 9  10 to 19 20 or mor
   A sellers back at the break (bail 2 at bail 1's own print)                       450        80        95        49        64        34        42        86
   B at the break: 20s line against the trade, dipole with the trade                 84         6        24        17        15         5         9         8
      bail 2 fired later 84, never 0; where later, waiting past bail 1: gave 1, same 72, cost 11 (from -2 to 1 steps)
   B at the break: 20s line at zero or empty, dipole against the trade               13         1         7         0         1         0         4         0
      bail 2 fired later 13, never 0; where later, waiting past bail 1: gave 0, same 12, cost 1 (from -1 to 0 steps)
   B at the break: 20s line at zero or empty, dipole at zero or empty                16         0         6         3         3         1         0         3
      bail 2 fired later 16, never 0; where later, waiting past bail 1: gave 0, same 16, cost 0 (from 0 to 0 steps)
   B at the break: 20s line at zero or empty, dipole with the trade                   8         0         4         0         4         0         0         0
      bail 2 fired later 8, never 0; where later, waiting past bail 1: gave 0, same 5, cost 3 (from -1 to 0 steps)
   B at the break: 20s line with the trade, dipole against the trade                 42         6        17         1         7         2         4         5
      bail 2 fired later 41, never 1; where later, waiting past bail 1: gave 0, same 37, cost 4 (from -1 to 0 steps)
   B at the break: 20s line with the trade, dipole at zero or empty                   8         0         1         1         4         1         1         0
      bail 2 fired later 8, never 0; where later, waiting past bail 1: gave 0, same 8, cost 0 (from 0 to 0 steps)
   B at the break: 20s line with the trade, dipole with the trade                   126        11        32        24        24        13        11        11
      bail 2 fired later 123, never 3; where later, waiting past bail 1: gave 1, same 92, cost 30 (from -5 to 1 steps)

== 20231017 | a new price | down | price had gone 2 steps or more before the break
                                                                                      n not back          0         1    2 to 4    5 to 9  10 to 19 20 or mor
   A sellers back at the break (bail 2 at bail 1's own print)                      1363         5       396       187       290       151       123       211
   B at the break: 20s line against the trade, dipole with the trade                158         5        42        10        39        17        18        27
      bail 2 fired later 157, never 1; where later, waiting past bail 1: gave 0, same 87, cost 70 (from -8 to 0 steps)
   B at the break: 20s line at zero or empty, dipole against the trade               28         0         9         0         3         1        10         5
      bail 2 fired later 28, never 0; where later, waiting past bail 1: gave 0, same 28, cost 0 (from 0 to 0 steps)
   B at the break: 20s line at zero or empty, dipole at zero or empty                 3         0         0         0         1         0         2         0
      bail 2 fired later 3, never 0; where later, waiting past bail 1: gave 0, same 3, cost 0 (from 0 to 0 steps)
   B at the break: 20s line at zero or empty, dipole with the trade                   3         0         1         0         0         0         0         2
      bail 2 fired later 3, never 0; where later, waiting past bail 1: gave 0, same 1, cost 2 (from -1 to 0 steps)
   B at the break: 20s line with the trade, dipole against the trade                 88         0        22        17        15         3        12        19
      bail 2 fired later 84, never 4; where later, waiting past bail 1: gave 0, same 71, cost 13 (from -2 to 0 steps)
   B at the break: 20s line with the trade, dipole with the trade                    77         0        21        19        24         4         0         9
      bail 2 fired later 74, never 3; where later, waiting past bail 1: gave 0, same 35, cost 39 (from -5 to 0 steps)

== 20231017 | a new price | down | the break came first (no print above the entry by 2 steps before it)
                                                                                      n not back          0         1    2 to 4    5 to 9  10 to 19 20 or mor
   A sellers back at the break (bail 2 at bail 1's own print)                      1984        11       527       281       408       240       202       315
   B at the break: 20s line against the trade, dipole with the trade                370         7       103        58        81        34        27        60
      bail 2 fired later 360, never 10; where later, waiting past bail 1: gave 0, same 228, cost 132 (from -9 to 0 steps)
   B at the break: 20s line at zero or empty, dipole against the trade               46         0        11         6        14         8         5         2
      bail 2 fired later 46, never 0; where later, waiting past bail 1: gave 0, same 40, cost 6 (from -3 to 0 steps)
   B at the break: 20s line at zero or empty, dipole at zero or empty                 8         0         1         0         3         0         4         0
      bail 2 fired later 8, never 0; where later, waiting past bail 1: gave 0, same 8, cost 0 (from 0 to 0 steps)
   B at the break: 20s line at zero or empty, dipole with the trade                  24         1         6         4         4         2         1         6
      bail 2 fired later 23, never 1; where later, waiting past bail 1: gave 0, same 19, cost 4 (from -4 to 0 steps)
   B at the break: 20s line with the trade, dipole against the trade                199         0        56        36        35        17        14        41
      bail 2 fired later 197, never 2; where later, waiting past bail 1: gave 0, same 148, cost 49 (from -3 to 0 steps)
   B at the break: 20s line with the trade, dipole at zero or empty                  12         0         5         4         3         0         0         0
      bail 2 fired later 12, never 0; where later, waiting past bail 1: gave 0, same 11, cost 1 (from -2 to 0 steps)
   B at the break: 20s line with the trade, dipole with the trade                   436         4       140        67        85        29        32        79
      bail 2 fired later 418, never 18; where later, waiting past bail 1: gave 5, same 235, cost 178 (from -7 to 1 steps)

== 20231017 | a new price | up | price had gone 2 steps or more before the break
                                                                                      n not back          0         1    2 to 4    5 to 9  10 to 19 20 or mor
   A sellers back at the break (bail 2 at bail 1's own print)                      1155        30       305       193       240       150        97       140
   B at the break: 20s line against the trade, dipole with the trade                296        12        63        38        78        33        27        45
      bail 2 fired later 295, never 1; where later, waiting past bail 1: gave 2, same 156, cost 137 (from -7 to 1 steps)
   B at the break: 20s line at zero or empty, dipole against the trade               37         0         6         7        13         4         1         6
      bail 2 fired later 37, never 0; where later, waiting past bail 1: gave 0, same 36, cost 1 (from -1 to 0 steps)
   B at the break: 20s line at zero or empty, dipole at zero or empty                12         0        11         0         1         0         0         0
      bail 2 fired later 12, never 0; where later, waiting past bail 1: gave 0, same 2, cost 10 (from -1 to 0 steps)
   B at the break: 20s line at zero or empty, dipole with the trade                  17         0         9         2         5         1         0         0
      bail 2 fired later 17, never 0; where later, waiting past bail 1: gave 0, same 12, cost 5 (from -3 to 0 steps)
   B at the break: 20s line with the trade, dipole against the trade                 54         1        15        12        10         1         3        12
      bail 2 fired later 54, never 0; where later, waiting past bail 1: gave 1, same 27, cost 26 (from -11 to 1 steps)
   B at the break: 20s line with the trade, dipole at zero or empty                   4         0         1         0         0         0         0         3
      bail 2 fired later 4, never 0; where later, waiting past bail 1: gave 0, same 3, cost 1 (from -2 to 0 steps)
   B at the break: 20s line with the trade, dipole with the trade                   245         3        76        41        59        27        14        25
      bail 2 fired later 245, never 0; where later, waiting past bail 1: gave 3, same 120, cost 122 (from -9 to 1 steps)

== 20231017 | a new price | up | the break came first (no print above the entry by 2 steps before it)
                                                                                      n not back          0         1    2 to 4    5 to 9  10 to 19 20 or mor
   A sellers back at the break (bail 2 at bail 1's own print)                      1510        23       393       248       288       196       125       237
   B at the break: 20s line against the trade, dipole with the trade                524        15       116        89       124        71        56        53
      bail 2 fired later 521, never 3; where later, waiting past bail 1: gave 4, same 304, cost 213 (from -7 to 1 steps)
   B at the break: 20s line at zero or empty, dipole against the trade               55         0        13         5        16        13         2         6
      bail 2 fired later 55, never 0; where later, waiting past bail 1: gave 0, same 44, cost 11 (from -9 to 0 steps)
   B at the break: 20s line at zero or empty, dipole at zero or empty                14         0         5         1         3         1         3         1
      bail 2 fired later 14, never 0; where later, waiting past bail 1: gave 0, same 11, cost 3 (from -2 to 0 steps)
   B at the break: 20s line at zero or empty, dipole with the trade                  54         0        15        10        13         4         5         7
      bail 2 fired later 54, never 0; where later, waiting past bail 1: gave 1, same 34, cost 19 (from -3 to 1 steps)
   B at the break: 20s line with the trade, dipole against the trade                151         4        41        29        44        14         6        13
      bail 2 fired later 151, never 0; where later, waiting past bail 1: gave 1, same 105, cost 45 (from -11 to 1 steps)
   B at the break: 20s line with the trade, dipole at zero or empty                  10         0         2         0         1         0         0         7
      bail 2 fired later 10, never 0; where later, waiting past bail 1: gave 0, same 7, cost 3 (from -2 to 0 steps)
   B at the break: 20s line with the trade, dipole with the trade                   765        14       212       118       170        90        83        78
      bail 2 fired later 761, never 4; where later, waiting past bail 1: gave 5, same 400, cost 356 (from -10 to 1 steps)

== 20231017 | line20 | down | price had gone 2 steps or more before the break
                                                                                      n not back          0         1    2 to 4    5 to 9  10 to 19 20 or mor
   A sellers back at the break (bail 2 at bail 1's own print)                       722       144       134       101       114        68        39       122
   B at the break: 20s line against the trade, dipole with the trade                 48         5         4         7        18         7         0         7
      bail 2 fired later 47, never 1; where later, waiting past bail 1: gave 0, same 33, cost 14 (from -8 to 0 steps)
   B at the break: 20s line at zero or empty, dipole against the trade               20         5         4         2         0         4         2         3
      bail 2 fired later 20, never 0; where later, waiting past bail 1: gave 0, same 17, cost 3 (from -1 to 0 steps)
   B at the break: 20s line at zero or empty, dipole at zero or empty                 1         0         1         0         0         0         0         0
      bail 2 fired later 1, never 0; where later, waiting past bail 1: gave 0, same 1, cost 0 (from 0 to 0 steps)
   B at the break: 20s line at zero or empty, dipole with the trade                   2         0         0         1         0         0         1         0
      bail 2 fired later 2, never 0; where later, waiting past bail 1: gave 0, same 2, cost 0 (from 0 to 0 steps)
   B at the break: 20s line with the trade, dipole against the trade                 20         5         2         1         1         1         8         2
      bail 2 fired later 20, never 0; where later, waiting past bail 1: gave 0, same 18, cost 2 (from -2 to 0 steps)
   B at the break: 20s line with the trade, dipole with the trade                    12         4         0         2         2         2         1         1
      bail 2 fired later 12, never 0; where later, waiting past bail 1: gave 0, same 8, cost 4 (from -4 to 0 steps)

== 20231017 | line20 | down | the break came first (no print above the entry by 2 steps before it)
                                                                                      n not back          0         1    2 to 4    5 to 9  10 to 19 20 or mor
   A sellers back at the break (bail 2 at bail 1's own print)                       628        86       115        60        85        77        91       114
   B at the break: 20s line against the trade, dipole with the trade                164        13        31        14        30        25        22        29
      bail 2 fired later 163, never 1; where later, waiting past bail 1: gave 2, same 117, cost 44 (from -4 to 1 steps)
   B at the break: 20s line at zero or empty, dipole against the trade               37         3         9         5        12         2         2         4
      bail 2 fired later 37, never 0; where later, waiting past bail 1: gave 0, same 34, cost 3 (from -1 to 0 steps)
   B at the break: 20s line at zero or empty, dipole at zero or empty                18         0         2         1         9         1         4         1
      bail 2 fired later 18, never 0; where later, waiting past bail 1: gave 1, same 16, cost 1 (from -1 to 1 steps)
   B at the break: 20s line at zero or empty, dipole with the trade                  42         1        16         2        13         3         1         6
      bail 2 fired later 42, never 0; where later, waiting past bail 1: gave 0, same 35, cost 7 (from -4 to 0 steps)
   B at the break: 20s line with the trade, dipole against the trade                105         6        29        19        10        10        10        21
      bail 2 fired later 105, never 0; where later, waiting past bail 1: gave 0, same 79, cost 26 (from -3 to 0 steps)
   B at the break: 20s line with the trade, dipole at zero or empty                   7         2         3         0         1         1         0         0
      bail 2 fired later 6, never 1; where later, waiting past bail 1: gave 0, same 6, cost 0 (from 0 to 0 steps)
   B at the break: 20s line with the trade, dipole with the trade                   150         8        43        17        27        12        10        33
      bail 2 fired later 150, never 0; where later, waiting past bail 1: gave 0, same 112, cost 38 (from -6 to 0 steps)

== 20231017 | line20 | up | price had gone 2 steps or more before the break
                                                                                      n not back          0         1    2 to 4    5 to 9  10 to 19 20 or mor
   A sellers back at the break (bail 2 at bail 1's own print)                       568       110       108        71        96        62        44        77
   B at the break: 20s line against the trade, dipole with the trade                110        15        23        15        19        15        11        12
      bail 2 fired later 109, never 1; where later, waiting past bail 1: gave 4, same 49, cost 56 (from -5 to 1 steps)
   B at the break: 20s line at zero or empty, dipole against the trade               17         2         1         3         6         1         0         4
      bail 2 fired later 17, never 0; where later, waiting past bail 1: gave 0, same 16, cost 1 (from -1 to 0 steps)
   B at the break: 20s line at zero or empty, dipole at zero or empty                10         5         5         0         0         0         0         0
      bail 2 fired later 10, never 0; where later, waiting past bail 1: gave 0, same 5, cost 5 (from -1 to 0 steps)
   B at the break: 20s line at zero or empty, dipole with the trade                  13         1         5         0         7         0         0         0
      bail 2 fired later 13, never 0; where later, waiting past bail 1: gave 0, same 13, cost 0 (from 0 to 0 steps)
   B at the break: 20s line with the trade, dipole against the trade                 32         6         9         3         3         1         1         9
      bail 2 fired later 32, never 0; where later, waiting past bail 1: gave 0, same 16, cost 16 (from -11 to 0 steps)
   B at the break: 20s line with the trade, dipole at zero or empty                   2         0         0         0         0         0         0         2
      bail 2 fired later 2, never 0; where later, waiting past bail 1: gave 0, same 1, cost 1 (from -2 to 0 steps)
   B at the break: 20s line with the trade, dipole with the trade                    66        12        15         7        19         6         4         3
      bail 2 fired later 66, never 0; where later, waiting past bail 1: gave 0, same 30, cost 36 (from -8 to 0 steps)

== 20231017 | line20 | up | the break came first (no print above the entry by 2 steps before it)
                                                                                      n not back          0         1    2 to 4    5 to 9  10 to 19 20 or mor
   A sellers back at the break (bail 2 at bail 1's own print)                       490        81       105        52        78        60        37        77
   B at the break: 20s line against the trade, dipole with the trade                210        27        44        30        41        19        23        26
      bail 2 fired later 210, never 0; where later, waiting past bail 1: gave 1, same 112, cost 97 (from -6 to 1 steps)
   B at the break: 20s line at zero or empty, dipole against the trade               51         6        10         8        15        10         0         2
      bail 2 fired later 51, never 0; where later, waiting past bail 1: gave 0, same 44, cost 7 (from -2 to 0 steps)
   B at the break: 20s line at zero or empty, dipole at zero or empty                30         3         7         1         6         5         4         4
      bail 2 fired later 30, never 0; where later, waiting past bail 1: gave 2, same 21, cost 7 (from -2 to 1 steps)
   B at the break: 20s line at zero or empty, dipole with the trade                  74         4        21        14        14         7         0        14
      bail 2 fired later 73, never 1; where later, waiting past bail 1: gave 0, same 51, cost 22 (from -6 to 0 steps)
   B at the break: 20s line with the trade, dipole against the trade                 78         2        36        12         9         5         4        10
      bail 2 fired later 78, never 0; where later, waiting past bail 1: gave 1, same 60, cost 17 (from -4 to 1 steps)
   B at the break: 20s line with the trade, dipole at zero or empty                   9         1         1         1         2         0         0         4
      bail 2 fired later 9, never 0; where later, waiting past bail 1: gave 0, same 6, cost 3 (from -2 to 0 steps)
   B at the break: 20s line with the trade, dipole with the trade                   255        17        67        36        55        28        23        29
      bail 2 fired later 253, never 2; where later, waiting past bail 1: gave 3, same 139, cost 111 (from -10 to 1 steps)

== 20231017 | line60 | down | price had gone 2 steps or more before the break
                                                                                      n not back          0         1    2 to 4    5 to 9  10 to 19 20 or mor
   A sellers back at the break (bail 2 at bail 1's own print)                       430       117        72        48        55        34        34        70
   B at the break: 20s line against the trade, dipole with the trade                 36         3         7         6         7         7         0         6
      bail 2 fired later 36, never 0; where later, waiting past bail 1: gave 0, same 21, cost 15 (from -2 to 0 steps)
   B at the break: 20s line at zero or empty, dipole against the trade               16         6         2         2         1         3         0         2
      bail 2 fired later 16, never 0; where later, waiting past bail 1: gave 0, same 13, cost 3 (from -1 to 0 steps)
   B at the break: 20s line at zero or empty, dipole with the trade                   2         0         0         1         0         0         1         0
      bail 2 fired later 2, never 0; where later, waiting past bail 1: gave 0, same 2, cost 0 (from 0 to 0 steps)
   B at the break: 20s line with the trade, dipole against the trade                 10         3         2         0         2         1         1         1
      bail 2 fired later 10, never 0; where later, waiting past bail 1: gave 0, same 10, cost 0 (from 0 to 0 steps)
   B at the break: 20s line with the trade, dipole at zero or empty                   2         0         2         0         0         0         0         0
      bail 2 fired later 2, never 0; where later, waiting past bail 1: gave 0, same 2, cost 0 (from 0 to 0 steps)
   B at the break: 20s line with the trade, dipole with the trade                     8         2         0         1         2         3         0         0
      bail 2 fired later 8, never 0; where later, waiting past bail 1: gave 0, same 5, cost 3 (from -2 to 0 steps)

== 20231017 | line60 | down | the break came first (no print above the entry by 2 steps before it)
                                                                                      n not back          0         1    2 to 4    5 to 9  10 to 19 20 or mor
   A sellers back at the break (bail 2 at bail 1's own print)                       357        53        77        39        41        29        45        73
   B at the break: 20s line against the trade, dipole with the trade                 86        11        17         7        23        12         7         9
      bail 2 fired later 86, never 0; where later, waiting past bail 1: gave 0, same 68, cost 18 (from -4 to 0 steps)
   B at the break: 20s line at zero or empty, dipole against the trade                9         0         3         0         3         0         1         2
      bail 2 fired later 9, never 0; where later, waiting past bail 1: gave 0, same 7, cost 2 (from -1 to 0 steps)
   B at the break: 20s line at zero or empty, dipole at zero or empty                19         0         2         1        10         0         5         1
      bail 2 fired later 19, never 0; where later, waiting past bail 1: gave 1, same 17, cost 1 (from -1 to 1 steps)
   B at the break: 20s line at zero or empty, dipole with the trade                  18         1         4         0         6         0         1         6
      bail 2 fired later 17, never 1; where later, waiting past bail 1: gave 0, same 14, cost 3 (from -1 to 0 steps)
   B at the break: 20s line with the trade, dipole against the trade                 23         2         3         1         8         1         2         6
      bail 2 fired later 23, never 0; where later, waiting past bail 1: gave 0, same 18, cost 5 (from -2 to 0 steps)
   B at the break: 20s line with the trade, dipole at zero or empty                  11         2         2         2         3         1         0         1
      bail 2 fired later 10, never 1; where later, waiting past bail 1: gave 0, same 9, cost 1 (from -1 to 0 steps)
   B at the break: 20s line with the trade, dipole with the trade                    72         5        18        10        12         5         5        17
      bail 2 fired later 72, never 0; where later, waiting past bail 1: gave 0, same 53, cost 19 (from -4 to 0 steps)

== 20231017 | line60 | up | price had gone 2 steps or more before the break
                                                                                      n not back          0         1    2 to 4    5 to 9  10 to 19 20 or mor
   A sellers back at the break (bail 2 at bail 1's own print)                       355        84        64        43        52        35        18        59
   B at the break: 20s line against the trade, dipole with the trade                 79        15        12         8        14        14        12         4
      bail 2 fired later 79, never 0; where later, waiting past bail 1: gave 0, same 35, cost 44 (from -7 to 0 steps)
   B at the break: 20s line at zero or empty, dipole against the trade                6         1         2         0         1         1         0         1
      bail 2 fired later 6, never 0; where later, waiting past bail 1: gave 0, same 5, cost 1 (from -1 to 0 steps)
   B at the break: 20s line at zero or empty, dipole at zero or empty                10         4         5         1         0         0         0         0
      bail 2 fired later 10, never 0; where later, waiting past bail 1: gave 0, same 3, cost 7 (from -1 to 0 steps)
   B at the break: 20s line at zero or empty, dipole with the trade                   7         1         3         0         3         0         0         0
      bail 2 fired later 7, never 0; where later, waiting past bail 1: gave 0, same 5, cost 2 (from -3 to 0 steps)
   B at the break: 20s line with the trade, dipole against the trade                 20         3         5         1         0         1         3         7
      bail 2 fired later 20, never 0; where later, waiting past bail 1: gave 0, same 8, cost 12 (from -10 to 0 steps)
   B at the break: 20s line with the trade, dipole with the trade                    33         8         5         3         9         3         1         4
      bail 2 fired later 33, never 0; where later, waiting past bail 1: gave 1, same 18, cost 14 (from -7 to 1 steps)

== 20231017 | line60 | up | the break came first (no print above the entry by 2 steps before it)
                                                                                      n not back          0         1    2 to 4    5 to 9  10 to 19 20 or mor
   A sellers back at the break (bail 2 at bail 1's own print)                       331        50        41        49        69        36        33        53
   B at the break: 20s line against the trade, dipole with the trade                 85         9        24        14        12         8         9         9
      bail 2 fired later 84, never 1; where later, waiting past bail 1: gave 0, same 46, cost 38 (from -4 to 0 steps)
   B at the break: 20s line at zero or empty, dipole against the trade                8         1         0         1         4         1         0         1
      bail 2 fired later 8, never 0; where later, waiting past bail 1: gave 0, same 8, cost 0 (from 0 to 0 steps)
   B at the break: 20s line at zero or empty, dipole at zero or empty                29         2         5         2         7         5         5         3
      bail 2 fired later 29, never 0; where later, waiting past bail 1: gave 2, same 21, cost 6 (from -2 to 1 steps)
   B at the break: 20s line at zero or empty, dipole with the trade                  11         1         5         1         1         1         1         1
      bail 2 fired later 11, never 0; where later, waiting past bail 1: gave 0, same 7, cost 4 (from -2 to 0 steps)
   B at the break: 20s line with the trade, dipole against the trade                 25         0         7         3         5         5         4         1
      bail 2 fired later 25, never 0; where later, waiting past bail 1: gave 0, same 13, cost 12 (from -2 to 0 steps)
   B at the break: 20s line with the trade, dipole at zero or empty                  18         1         2         4         1         0         0        10
      bail 2 fired later 18, never 0; where later, waiting past bail 1: gave 0, same 14, cost 4 (from -2 to 0 steps)
   B at the break: 20s line with the trade, dipole with the trade                   133        10        37        18        20        14        15        19
      bail 2 fired later 132, never 1; where later, waiting past bail 1: gave 1, same 71, cost 60 (from -9 to 1 steps)
PEAK seconds=1 mb=292 rc=0
```

### F. The exits from the kept journal: every piece name's counts as the receipt holds them (entry PT-02; the half hour 18:30 to 19:00 Eastern of trade day 2023-10-02)

From `EXITS-AT-THE-QUOTE.json`. A change is in whole price steps from the trade's first hold call to the piece's first close, WITH THE TRADE AS PLUS, written steps:trades.

```
rule_close: said close on 179 trades; distinct moments buy 78, sell 53; the earliest alone 0, with others 53; went on saying close 174, fell silent again 0, its first close was the trade's last hold call 5
    buys: by the bid's change [-3:1 -2:6 -1:16 0:68 1:12 2:2 3:3]; by the ask's change [-2:5 -1:34 0:37 1:20 2:9 3:2 5:1]
    sells: by the bid's change [-1:17 0:44 1:4 2:5 3:1]; by the ask's change [-3:1 -2:3 -1:19 0:32 1:9 2:3 4:1 5:3]
    every call no reading, by the words of the first reason: no reading: the rule has no written close: 217
give_back: said close on 224 trades; distinct moments buy 5, sell 8; the earliest alone 0, with others 6; went on saying close 1, fell silent again 223, its first close was the trade's last hold call 0
    buys: by the bid's change [0:7 1:17 2:31 3:55 4:24 5:23 6:10 7:6 8:3]; by the ask's change [1:5 2:56 3:26 4:58 5:28 6:3]
    sells: by the bid's change [0:2 1:1 2:13 3:15 4:5 5:12]; by the ask's change [-1:2 0:3 1:14 2:8 3:5 4:13 5:3]
    every call no reading, by the words of the first reason: none
give_back_also_before_profit: said close on 739 trades; distinct moments buy 23, sell 43; the earliest alone 0, with others 340; went on saying close 89, fell silent again 650, its first close was the trade's last hold call 0
    buys: by the bid's change [-2:8 -1:203 0:122 1:43 2:31 3:28 4:7]; by the ask's change [-3:7 -2:8 -1:34 0:160 1:101 2:76 3:24 4:28 5:4]
    sells: by the bid's change [-1:65 0:178 1:10 2:37 3:7]; by the ask's change [-3:4 -2:8 -1:137 0:82 1:38 2:17 3:8 4:3]
    every call no reading, by the words of the first reason: none
second_decider_ground_1_suspended_additions: said close on 0 trades; distinct moments buy 0, sell 0; the earliest alone 0, with others 0; went on saying close 0, fell silent again 0, its first close was the trade's last hold call 0
    buys: by the bid's change [none]; by the ask's change [none]
    sells: by the bid's change [none]; by the ask's change [none]
    every call no reading, by the words of the first reason: the trade has no opening signal line of its own to ask with (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 651
second_decider_ground_2_same_run: said close on 1 trades; distinct moments buy 0, sell 1; the earliest alone 1, with others 0; went on saying close 1, fell silent again 0, its first close was the trade's last hold call 0
    buys: by the bid's change [none]; by the ask's change [none]
    sells: by the bid's change [0:1]; by the ask's change [0:1]
    every call no reading, by the words of the first reason: the trade has no opening signal line of its own to ask with (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 651
second_decider_ground_3_crossed_quote: said close on 74 trades; distinct moments buy 2, sell 2; the earliest alone 0, with others 0; went on saying close 0, fell silent again 74, its first close was the trade's last hold call 0
    buys: by the bid's change [-2:2 -1:2 0:10 1:14 2:21 3:4 4:4 5:5 6:1]; by the ask's change [-4:2 -3:5 -2:9 -1:26 0:9 1:7 2:5]
    sells: by the bid's change [-2:2 -1:6 0:3]; by the ask's change [0:4 1:5 2:2]
    every call no reading, by the words of the first reason: the trade has no opening signal line of its own to ask with (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 651
o3a_line20_against_the_trade: said close on 111 trades; distinct moments buy 20, sell 28; the earliest alone 5, with others 29; went on saying close 0, fell silent again 83, its first close was the trade's last hold call 28
    buys: by the bid's change [-8:2 -7:1 -5:1 -2:2 0:35 1:20 2:4]; by the ask's change [-5:3 -3:1 -2:5 -1:13 0:32 1:5 2:5 3:1]
    sells: by the bid's change [-3:1 -2:5 -1:1 0:37 2:2]; by the ask's change [-3:2 -2:1 -1:1 0:26 1:13 2:2 3:1]
    every call no reading, by the words of the first reason: the trade has no opening signal line of its own to ask with (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 651; the second decider reads this ground only for its listed rules, not CL11 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 17; the second decider reads this ground only for its listed rules, not CL05 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 8; the second decider reads this ground only for its listed rules, not CL07 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 10; the second decider reads this ground only for its listed rules, not CL14 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 7; the second decider reads this ground only for its listed rules, not CL09 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 17; the second decider reads this ground only for its listed rules, not CL02 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 8; the second decider reads this ground only for its listed rules, not CX03 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 3; the second decider reads this ground only for its listed rules, not CL08 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 5; the second decider reads this ground only for its listed rules, not CL04 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 2; the second decider reads this ground only for its listed rules, not CX07 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 1; the second decider reads this ground only for its listed rules, not CX04 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 2; the second decider reads this ground only for its listed rules, not CX10 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 1
o3b_leader_weakening: said close on 85 trades; distinct moments buy 7, sell 6; the earliest alone 4, with others 1; went on saying close 0, fell silent again 85, its first close was the trade's last hold call 0
    buys: by the bid's change [-2:2 0:14 1:9 2:15 3:5 4:5 5:3 6:1]; by the ask's change [-2:3 -1:7 0:14 1:16 2:6 3:7 4:1]
    sells: by the bid's change [-5:1 -4:3 -3:1 -1:4 0:9 1:4 2:1 4:2 5:2 7:3 8:1]; by the ask's change [-5:1 -4:2 -2:2 -1:1 0:3 1:3 2:1 3:4 4:5 5:4 7:1 8:2 9:2]
    every call no reading, by the words of the first reason: the trade has no opening signal line of its own to ask with (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 651; the second decider reads this ground only for its listed rules, not CL11 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 17; the second decider reads this ground only for its listed rules, not CL05 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 8; the second decider reads this ground only for its listed rules, not CL07 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 10; the second decider reads this ground only for its listed rules, not CL14 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 7; the second decider reads this ground only for its listed rules, not CL09 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 17; the second decider reads this ground only for its listed rules, not CL02 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 8; the second decider reads this ground only for its listed rules, not CX03 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 3; the second decider reads this ground only for its listed rules, not CL08 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 5; the second decider reads this ground only for its listed rules, not CL04 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 2; the second decider reads this ground only for its listed rules, not CX07 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 1; the second decider reads this ground only for its listed rules, not CX04 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 2; the second decider reads this ground only for its listed rules, not CX10 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 1
o3c_dipole_against_the_trade: said close on 69 trades; distinct moments buy 13, sell 16; the earliest alone 5, with others 26; went on saying close 0, fell silent again 69, its first close was the trade's last hold call 0
    buys: by the bid's change [-1:3 0:20 1:9 2:12 3:3]; by the ask's change [-2:2 -1:11 0:18 1:9 2:2 3:4 4:1]
    sells: by the bid's change [-1:1 0:21]; by the ask's change [0:19 1:3]
    every call no reading, by the words of the first reason: the trade has no opening signal line of its own to ask with (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 651; the second decider reads this ground only for its listed rules, not CL10 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 17; the second decider reads this ground only for its listed rules, not CL11 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 17; the second decider reads this ground only for its listed rules, not CL05 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 8; the second decider reads this ground only for its listed rules, not CL07 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 10; the second decider reads this ground only for its listed rules, not CL14 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 7; the second decider reads this ground only for its listed rules, not CL09 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 17; the second decider reads this ground only for its listed rules, not CL02 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 8; the second decider reads this ground only for its listed rules, not CX03 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 3; the second decider reads this ground only for its listed rules, not CL08 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 5; the second decider reads this ground only for its listed rules, not CL04 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 2; the second decider reads this ground only for its listed rules, not CX07 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 1; the second decider reads this ground only for its listed rules, not CX04 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 2; the second decider reads this ground only for its listed rules, not CX10 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 1
o3d_first_level_against_the_trade: said close on 106 trades; distinct moments buy 37, sell 32; the earliest alone 47, with others 26; went on saying close 5, fell silent again 100, its first close was the trade's last hold call 1
    buys: by the bid's change [-3:2 -2:2 -1:5 0:43 1:8 2:1]; by the ask's change [-2:5 -1:3 0:42 1:8 2:3]
    sells: by the bid's change [0:36 1:4 2:4 3:1]; by the ask's change [-2:2 -1:1 0:29 1:8 2:2 4:3]
    every call no reading, by the words of the first reason: the trade has no opening signal line of its own to ask with (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 651; the second decider reads this ground only for its listed rules, not CL11 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 17; the second decider reads this ground only for its listed rules, not CL05 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 8; the second decider reads this ground only for its listed rules, not CL07 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 10; the second decider reads this ground only for its listed rules, not CL14 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 7; the second decider reads this ground only for its listed rules, not CL09 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 17; the second decider reads this ground only for its listed rules, not CL02 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 8; the second decider reads this ground only for its listed rules, not CX03 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 3; the second decider reads this ground only for its listed rules, not CL08 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 5; the second decider reads this ground only for its listed rules, not CL04 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 2; the second decider reads this ground only for its listed rules, not CX07 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 1; the second decider reads this ground only for its listed rules, not CX04 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 2; the second decider reads this ground only for its listed rules, not CX10 (asked of the second decider's program on the trade's own OPENING SIGNAL LINE carried to this tick (its time and, where it reads the quote, its quote are this tick's): not a line of the tape): 1
o4_step_against: said close on 743 trades; distinct moments buy 24, sell 45; the earliest alone 30, with others 343; went on saying close 0, fell silent again 743, its first close was the trade's last hold call 0
    buys: by the bid's change [-2:8 -1:199 0:129 1:43 2:28 3:28 4:7]; by the ask's change [-2:11 -1:26 0:175 1:98 2:76 3:24 4:28 5:4]
    sells: by the bid's change [-1:61 0:193 1:10 2:33 3:4]; by the ask's change [-3:4 -2:8 -1:133 0:93 1:38 2:17 3:8]
    every call no reading, by the words of the first reason: none
o5_step_against_with_the_dipole: said close on 547 trades; distinct moments buy 9, sell 29; the earliest alone 0, with others 125; went on saying close 0, fell silent again 547, its first close was the trade's last hold call 0
    buys: by the bid's change [-2:4 -1:58 0:94 1:58 2:32 3:68 4:19 5:4]; by the ask's change [-2:11 -1:18 0:119 1:73 2:60 3:24 4:28 5:4]
    sells: by the bid's change [-2:22 -1:32 0:127 1:3 2:22 3:4]; by the ask's change [-2:19 -1:83 0:63 1:23 2:14 3:8]
    every call no reading, by the words of the first reason: none
stop_end_of_the_stretch: said close on 0 trades; distinct moments buy 0, sell 0; the earliest alone 0, with others 0; went on saying close 0, fell silent again 0, its first close was the trade's last hold call 0
    buys: by the bid's change [none]; by the ask's change [none]
    sells: by the bid's change [none]; by the ask's change [none]
    every call no reading, by the words of the first reason: none
step_with_the_20s_line_on_its_side (exit): said close on 546 trades; distinct moments buy 14, sell 28; the earliest alone 33, with others 103; went on saying close 0, fell silent again 544, its first close was the trade's last hold call 2
    buys: by the bid's change [-1:60 0:92 1:24 2:28 3:68 4:19 5:23 6:7 7:8 8:4 9:4]; by the ask's change [-2:8 -1:50 0:87 1:46 2:56 3:12 4:58 5:8 7:12]
    sells: by the bid's change [-2:11 -1:60 0:113 1:7 2:14 3:4]; by the ask's change [-2:8 -1:77 0:71 1:39 2:14]
    every call no reading, by the words of the first reason: none
line_against_the_trade_once_the_dipole_is_with (exit): said close on 496 trades; distinct moments buy 2, sell 11; the earliest alone 18, with others 27; went on saying close 0, fell silent again 0, its first close was the trade's last hold call 496
    buys: by the bid's change [-8:12 -7:26 -5:24 -4:4 -2:12 0:41 1:15]; by the ask's change [-5:26 -4:19 -3:9 -2:8 -1:12 0:36 1:20 2:4]
    sells: by the bid's change [-4:11 -3:16 -2:47 -1:58 0:136 1:45 2:8 3:8 4:8 6:18 7:7]; by the ask's change [-3:16 -2:22 -1:53 0:126 1:56 2:56 3:8 4:14 5:8 6:3]
    every call no reading, by the words of the first reason: none
hump_of_the_line_has_ended (exit): said close on 676 trades; distinct moments buy 32, sell 24; the earliest alone 206, with others 61; went on saying close 626, fell silent again 0, its first close was the trade's last hold call 50
    buys: by the bid's change [-2:8 -1:22 0:272 1:95 2:23 3:7]; by the ask's change [-2:49 -1:77 0:222 1:51 2:28]
    sells: by the bid's change [-2:4 -1:68 0:138 1:31 2:8]; by the ask's change [-3:4 -2:8 -1:20 0:127 1:40 2:35 3:3 4:12]
    every call no reading, by the words of the first reason: no reading: no hump under way at the origin: 149; no reading: the start's own exchange event has not ended: 3
hold_state_has_ended (exit): said close on 426 trades; distinct moments buy 9, sell 3; the earliest alone 22, with others 28; went on saying close 66, fell silent again 360, its first close was the trade's last hold call 0
    buys: by the bid's change [-2:8 -1:50 0:106 1:51 2:100 3:30 4:4]; by the ask's change [-2:27 -1:99 0:105 1:74 2:12 3:28 4:4]
    sells: by the bid's change [-1:8 0:28 4:8 5:8 7:18 8:7]; by the ask's change [-2:8 -1:8 0:9 1:19 2:4 4:4 5:14 6:8 7:3]
    every call no reading, by the words of the first reason: none
rule_CL01_close (exit): said close on 5 trades; distinct moments buy 4, sell 1; the earliest alone 0, with others 1; went on saying close 0, fell silent again 5, its first close was the trade's last hold call 0
    buys: by the bid's change [-1:1 0:2 1:1]; by the ask's change [-1:2 1:2]
    sells: by the bid's change [-1:1]; by the ask's change [5:1]
    every call no reading, by the words of the first reason: the open trade is a trade of CX05, not of CL01: 123; the open trade is a trade of CX11, not of CL01: 123; the open trade is a trade of CX13, not of CL01: 123; the open trade is a trade of CL10, not of CL01: 17; the open trade is a trade of CL11, not of CL01: 17; the open trade is a trade of CX06, not of CL01: 94; the open trade is a trade of CX12, not of CL01: 94; the open trade is a trade of CX14, not of CL01: 94; the open trade is a trade of CL05, not of CL01: 8; the open trade is a trade of CL07, not of CL01: 10; the open trade is a trade of CL14, not of CL01: 7; the open trade is a trade of CL03, not of CL01: 33; the open trade is a trade of CL06, not of CL01: 34; the open trade is a trade of CL15, not of CL01: 22; the open trade is a trade of CL09, not of CL01: 17; the open trade is a trade of CL02, not of CL01: 8; the open trade is a trade of CX03, not of CL01: 3; the open trade is a trade of CL13, not of CL01: 2; the open trade is a trade of CL08, not of CL01: 5; the open trade is a trade of CL04, not of CL01: 2; the open trade is a trade of CX07, not of CL01: 1; the open trade is a trade of CX04, not of CL01: 2; the open trade is a trade of CX10, not of CL01: 1
rule_CL02_close (exit): said close on 8 trades; distinct moments buy 4, sell 4; the earliest alone 0, with others 6; went on saying close 0, fell silent again 7, its first close was the trade's last hold call 1
    buys: by the bid's change [-1:1 0:3]; by the ask's change [0:4]
    sells: by the bid's change [-1:1 0:3]; by the ask's change [-1:1 0:3]
    every call no reading, by the words of the first reason: the open trade is a trade of CX05, not of CL02: 123; the open trade is a trade of CX11, not of CL02: 123; the open trade is a trade of CX13, not of CL02: 123; the open trade is a trade of CL10, not of CL02: 17; the open trade is a trade of CL11, not of CL02: 17; the open trade is a trade of CX06, not of CL02: 94; the open trade is a trade of CX12, not of CL02: 94; the open trade is a trade of CX14, not of CL02: 94; the open trade is a trade of CL05, not of CL02: 8; the open trade is a trade of CL07, not of CL02: 10; the open trade is a trade of CL14, not of CL02: 7; the open trade is a trade of CL03, not of CL02: 33; the open trade is a trade of CL06, not of CL02: 34; the open trade is a trade of CL15, not of CL02: 22; the open trade is a trade of CL09, not of CL02: 17; the open trade is a trade of CX03, not of CL02: 3; the open trade is a trade of CL01, not of CL02: 5; the open trade is a trade of CL13, not of CL02: 2; the open trade is a trade of CL08, not of CL02: 5; the open trade is a trade of CL04, not of CL02: 2; the open trade is a trade of CX07, not of CL02: 1; the open trade is a trade of CX04, not of CL02: 2; the open trade is a trade of CX10, not of CL02: 1
rule_CL03_close (exit): said close on 27 trades; distinct moments buy 21, sell 6; the earliest alone 0, with others 5; went on saying close 0, fell silent again 27, its first close was the trade's last hold call 0
    buys: by the bid's change [-2:1 -1:4 0:14 1:1 3:1]; by the ask's change [-2:2 -1:13 0:3 1:2 2:1]
    sells: by the bid's change [-1:4 0:2]; by the ask's change [0:2 1:3 5:1]
    every call no reading, by the words of the first reason: the open trade is a trade of CX05, not of CL03: 123; the open trade is a trade of CX11, not of CL03: 123; the open trade is a trade of CX13, not of CL03: 123; the open trade is a trade of CL10, not of CL03: 17; the open trade is a trade of CL11, not of CL03: 17; the open trade is a trade of CX06, not of CL03: 94; the open trade is a trade of CX12, not of CL03: 94; the open trade is a trade of CX14, not of CL03: 94; the open trade is a trade of CL05, not of CL03: 8; the open trade is a trade of CL07, not of CL03: 10; the open trade is a trade of CL14, not of CL03: 7; the open trade is a trade of CL06, not of CL03: 34; the open trade is a trade of CL15, not of CL03: 22; the open trade is a trade of CL09, not of CL03: 17; the open trade is a trade of CL02, not of CL03: 8; the open trade is a trade of CX03, not of CL03: 3; the open trade is a trade of CL01, not of CL03: 5; the open trade is a trade of CL13, not of CL03: 2; the open trade is a trade of CL08, not of CL03: 5; the open trade is a trade of CL04, not of CL03: 2; the open trade is a trade of CX07, not of CL03: 1; the open trade is a trade of CX04, not of CL03: 2; the open trade is a trade of CX10, not of CL03: 1
rule_CL04_close (exit): said close on 2 trades; distinct moments buy 2, sell 0; the earliest alone 0, with others 2; went on saying close 0, fell silent again 2, its first close was the trade's last hold call 0
    buys: by the bid's change [0:2]; by the ask's change [0:1 2:1]
    sells: by the bid's change [none]; by the ask's change [none]
    every call no reading, by the words of the first reason: the open trade is a trade of CX05, not of CL04: 123; the open trade is a trade of CX11, not of CL04: 123; the open trade is a trade of CX13, not of CL04: 123; the open trade is a trade of CL10, not of CL04: 17; the open trade is a trade of CL11, not of CL04: 17; the open trade is a trade of CX06, not of CL04: 94; the open trade is a trade of CX12, not of CL04: 94; the open trade is a trade of CX14, not of CL04: 94; the open trade is a trade of CL05, not of CL04: 8; the open trade is a trade of CL07, not of CL04: 10; the open trade is a trade of CL14, not of CL04: 7; the open trade is a trade of CL03, not of CL04: 33; the open trade is a trade of CL06, not of CL04: 34; the open trade is a trade of CL15, not of CL04: 22; the open trade is a trade of CL09, not of CL04: 17; the open trade is a trade of CL02, not of CL04: 8; the open trade is a trade of CX03, not of CL04: 3; the open trade is a trade of CL01, not of CL04: 5; the open trade is a trade of CL13, not of CL04: 2; the open trade is a trade of CL08, not of CL04: 5; the open trade is a trade of CX07, not of CL04: 1; the open trade is a trade of CX04, not of CL04: 2; the open trade is a trade of CX10, not of CL04: 1
rule_CL05_close (exit): said close on 7 trades; distinct moments buy 5, sell 2; the earliest alone 0, with others 0; went on saying close 0, fell silent again 7, its first close was the trade's last hold call 0
    buys: by the bid's change [-2:1 0:3 2:1]; by the ask's change [-2:1 -1:2 0:1 2:1]
    sells: by the bid's change [-1:1 0:1]; by the ask's change [-1:1 0:1]
    every call no reading, by the words of the first reason: the open trade is a trade of CX05, not of CL05: 123; the open trade is a trade of CX11, not of CL05: 123; the open trade is a trade of CX13, not of CL05: 123; the open trade is a trade of CL10, not of CL05: 17; the open trade is a trade of CL11, not of CL05: 17; the open trade is a trade of CX06, not of CL05: 94; the open trade is a trade of CX12, not of CL05: 94; the open trade is a trade of CX14, not of CL05: 94; the open trade is a trade of CL07, not of CL05: 10; the open trade is a trade of CL14, not of CL05: 7; the open trade is a trade of CL03, not of CL05: 33; the open trade is a trade of CL06, not of CL05: 34; the open trade is a trade of CL15, not of CL05: 22; the open trade is a trade of CL09, not of CL05: 17; the open trade is a trade of CL02, not of CL05: 8; the open trade is a trade of CX03, not of CL05: 3; the open trade is a trade of CL01, not of CL05: 5; the open trade is a trade of CL13, not of CL05: 2; the open trade is a trade of CL08, not of CL05: 5; the open trade is a trade of CL04, not of CL05: 2; the open trade is a trade of CX07, not of CL05: 1; the open trade is a trade of CX04, not of CL05: 2; the open trade is a trade of CX10, not of CL05: 1
rule_CL06_close (exit): said close on 30 trades; distinct moments buy 17, sell 13; the earliest alone 0, with others 1; went on saying close 0, fell silent again 30, its first close was the trade's last hold call 0
    buys: by the bid's change [-2:1 -1:1 0:12 1:2 2:1]; by the ask's change [-1:2 0:8 1:4 2:3]
    sells: by the bid's change [-1:2 0:10 2:1]; by the ask's change [-3:1 -2:1 -1:4 0:5 1:2]
    every call no reading, by the words of the first reason: the open trade is a trade of CX05, not of CL06: 123; the open trade is a trade of CX11, not of CL06: 123; the open trade is a trade of CX13, not of CL06: 123; the open trade is a trade of CL10, not of CL06: 17; the open trade is a trade of CL11, not of CL06: 17; the open trade is a trade of CX06, not of CL06: 94; the open trade is a trade of CX12, not of CL06: 94; the open trade is a trade of CX14, not of CL06: 94; the open trade is a trade of CL05, not of CL06: 8; the open trade is a trade of CL07, not of CL06: 10; the open trade is a trade of CL14, not of CL06: 7; the open trade is a trade of CL03, not of CL06: 33; the open trade is a trade of CL15, not of CL06: 22; the open trade is a trade of CL09, not of CL06: 17; the open trade is a trade of CL02, not of CL06: 8; the open trade is a trade of CX03, not of CL06: 3; the open trade is a trade of CL01, not of CL06: 5; the open trade is a trade of CL13, not of CL06: 2; the open trade is a trade of CL08, not of CL06: 5; the open trade is a trade of CL04, not of CL06: 2; the open trade is a trade of CX07, not of CL06: 1; the open trade is a trade of CX04, not of CL06: 2; the open trade is a trade of CX10, not of CL06: 1
rule_CL07_close (exit): said close on 10 trades; distinct moments buy 10, sell 0; the earliest alone 0, with others 5; went on saying close 0, fell silent again 9, its first close was the trade's last hold call 1
    buys: by the bid's change [0:5 1:5]; by the ask's change [-1:2 0:6 1:1 2:1]
    sells: by the bid's change [none]; by the ask's change [none]
    every call no reading, by the words of the first reason: the open trade is a trade of CX05, not of CL07: 123; the open trade is a trade of CX11, not of CL07: 123; the open trade is a trade of CX13, not of CL07: 123; the open trade is a trade of CL10, not of CL07: 17; the open trade is a trade of CL11, not of CL07: 17; the open trade is a trade of CX06, not of CL07: 94; the open trade is a trade of CX12, not of CL07: 94; the open trade is a trade of CX14, not of CL07: 94; the open trade is a trade of CL05, not of CL07: 8; the open trade is a trade of CL14, not of CL07: 7; the open trade is a trade of CL03, not of CL07: 33; the open trade is a trade of CL06, not of CL07: 34; the open trade is a trade of CL15, not of CL07: 22; the open trade is a trade of CL09, not of CL07: 17; the open trade is a trade of CL02, not of CL07: 8; the open trade is a trade of CX03, not of CL07: 3; the open trade is a trade of CL01, not of CL07: 5; the open trade is a trade of CL13, not of CL07: 2; the open trade is a trade of CL08, not of CL07: 5; the open trade is a trade of CL04, not of CL07: 2; the open trade is a trade of CX07, not of CL07: 1; the open trade is a trade of CX04, not of CL07: 2; the open trade is a trade of CX10, not of CL07: 1
rule_CL08_close (exit): said close on 5 trades; distinct moments buy 3, sell 2; the earliest alone 0, with others 3; went on saying close 0, fell silent again 5, its first close was the trade's last hold call 0
    buys: by the bid's change [0:2 3:1]; by the ask's change [-1:1 0:1 2:1]
    sells: by the bid's change [0:1 1:1]; by the ask's change [0:1 2:1]
    every call no reading, by the words of the first reason: the open trade is a trade of CX05, not of CL08: 123; the open trade is a trade of CX11, not of CL08: 123; the open trade is a trade of CX13, not of CL08: 123; the open trade is a trade of CL10, not of CL08: 17; the open trade is a trade of CL11, not of CL08: 17; the open trade is a trade of CX06, not of CL08: 94; the open trade is a trade of CX12, not of CL08: 94; the open trade is a trade of CX14, not of CL08: 94; the open trade is a trade of CL05, not of CL08: 8; the open trade is a trade of CL07, not of CL08: 10; the open trade is a trade of CL14, not of CL08: 7; the open trade is a trade of CL03, not of CL08: 33; the open trade is a trade of CL06, not of CL08: 34; the open trade is a trade of CL15, not of CL08: 22; the open trade is a trade of CL09, not of CL08: 17; the open trade is a trade of CL02, not of CL08: 8; the open trade is a trade of CX03, not of CL08: 3; the open trade is a trade of CL01, not of CL08: 5; the open trade is a trade of CL13, not of CL08: 2; the open trade is a trade of CL04, not of CL08: 2; the open trade is a trade of CX07, not of CL08: 1; the open trade is a trade of CX04, not of CL08: 2; the open trade is a trade of CX10, not of CL08: 1
rule_CL09_close (exit): said close on 17 trades; distinct moments buy 3, sell 8; the earliest alone 0, with others 16; went on saying close 0, fell silent again 14, its first close was the trade's last hold call 3
    buys: by the bid's change [0:4]; by the ask's change [0:4]
    sells: by the bid's change [0:13]; by the ask's change [-1:1 0:12]
    every call no reading, by the words of the first reason: the open trade is a trade of CX05, not of CL09: 123; the open trade is a trade of CX11, not of CL09: 123; the open trade is a trade of CX13, not of CL09: 123; the open trade is a trade of CL10, not of CL09: 17; the open trade is a trade of CL11, not of CL09: 17; the open trade is a trade of CX06, not of CL09: 94; the open trade is a trade of CX12, not of CL09: 94; the open trade is a trade of CX14, not of CL09: 94; the open trade is a trade of CL05, not of CL09: 8; the open trade is a trade of CL07, not of CL09: 10; the open trade is a trade of CL14, not of CL09: 7; the open trade is a trade of CL03, not of CL09: 33; the open trade is a trade of CL06, not of CL09: 34; the open trade is a trade of CL15, not of CL09: 22; the open trade is a trade of CL02, not of CL09: 8; the open trade is a trade of CX03, not of CL09: 3; the open trade is a trade of CL01, not of CL09: 5; the open trade is a trade of CL13, not of CL09: 2; the open trade is a trade of CL08, not of CL09: 5; the open trade is a trade of CL04, not of CL09: 2; the open trade is a trade of CX07, not of CL09: 1; the open trade is a trade of CX04, not of CL09: 2; the open trade is a trade of CX10, not of CL09: 1
rule_CL10_close (exit): said close on 17 trades; distinct moments buy 8, sell 9; the earliest alone 0, with others 0; went on saying close 0, fell silent again 17, its first close was the trade's last hold call 0
    buys: by the bid's change [-2:2 -1:2 0:2 1:2]; by the ask's change [-2:1 -1:3 0:3 3:1]
    sells: by the bid's change [-1:1 0:5 2:2 3:1]; by the ask's change [-1:5 0:2 2:1 4:1]
    every call no reading, by the words of the first reason: the open trade is a trade of CX05, not of CL10: 123; the open trade is a trade of CX11, not of CL10: 123; the open trade is a trade of CX13, not of CL10: 123; the open trade is a trade of CL11, not of CL10: 17; the open trade is a trade of CX06, not of CL10: 94; the open trade is a trade of CX12, not of CL10: 94; the open trade is a trade of CX14, not of CL10: 94; the open trade is a trade of CL05, not of CL10: 8; the open trade is a trade of CL07, not of CL10: 10; the open trade is a trade of CL14, not of CL10: 7; the open trade is a trade of CL03, not of CL10: 33; the open trade is a trade of CL06, not of CL10: 34; the open trade is a trade of CL15, not of CL10: 22; the open trade is a trade of CL09, not of CL10: 17; the open trade is a trade of CL02, not of CL10: 8; the open trade is a trade of CX03, not of CL10: 3; the open trade is a trade of CL01, not of CL10: 5; the open trade is a trade of CL13, not of CL10: 2; the open trade is a trade of CL08, not of CL10: 5; the open trade is a trade of CL04, not of CL10: 2; the open trade is a trade of CX07, not of CL10: 1; the open trade is a trade of CX04, not of CL10: 2; the open trade is a trade of CX10, not of CL10: 1
rule_CL11_close (exit): said close on 17 trades; distinct moments buy 9, sell 8; the earliest alone 0, with others 7; went on saying close 0, fell silent again 17, its first close was the trade's last hold call 0
    buys: by the bid's change [-3:1 -2:1 0:7]; by the ask's change [-1:3 0:1 1:5]
    sells: by the bid's change [-1:1 0:3 1:2 2:2]; by the ask's change [-2:1 0:4 1:2 2:1]
    every call no reading, by the words of the first reason: the open trade is a trade of CX05, not of CL11: 123; the open trade is a trade of CX11, not of CL11: 123; the open trade is a trade of CX13, not of CL11: 123; the open trade is a trade of CL10, not of CL11: 17; the open trade is a trade of CX06, not of CL11: 94; the open trade is a trade of CX12, not of CL11: 94; the open trade is a trade of CX14, not of CL11: 94; the open trade is a trade of CL05, not of CL11: 8; the open trade is a trade of CL07, not of CL11: 10; the open trade is a trade of CL14, not of CL11: 7; the open trade is a trade of CL03, not of CL11: 33; the open trade is a trade of CL06, not of CL11: 34; the open trade is a trade of CL15, not of CL11: 22; the open trade is a trade of CL09, not of CL11: 17; the open trade is a trade of CL02, not of CL11: 8; the open trade is a trade of CX03, not of CL11: 3; the open trade is a trade of CL01, not of CL11: 5; the open trade is a trade of CL13, not of CL11: 2; the open trade is a trade of CL08, not of CL11: 5; the open trade is a trade of CL04, not of CL11: 2; the open trade is a trade of CX07, not of CL11: 1; the open trade is a trade of CX04, not of CL11: 2; the open trade is a trade of CX10, not of CL11: 1
rule_CL12_close (exit): said close on 0 trades; distinct moments buy 0, sell 0; the earliest alone 0, with others 0; went on saying close 0, fell silent again 0, its first close was the trade's last hold call 0
    buys: by the bid's change [none]; by the ask's change [none]
    sells: by the bid's change [none]; by the ask's change [none]
    every call no reading, by the words of the first reason: the open trade is a trade of CX05, not of CL12: 123; the open trade is a trade of CX11, not of CL12: 123; the open trade is a trade of CX13, not of CL12: 123; the open trade is a trade of CL10, not of CL12: 17; the open trade is a trade of CL11, not of CL12: 17; the open trade is a trade of CX06, not of CL12: 94; the open trade is a trade of CX12, not of CL12: 94; the open trade is a trade of CX14, not of CL12: 94; the open trade is a trade of CL05, not of CL12: 8; the open trade is a trade of CL07, not of CL12: 10; the open trade is a trade of CL14, not of CL12: 7; the open trade is a trade of CL03, not of CL12: 33; the open trade is a trade of CL06, not of CL12: 34; the open trade is a trade of CL15, not of CL12: 22; the open trade is a trade of CL09, not of CL12: 17; the open trade is a trade of CL02, not of CL12: 8; the open trade is a trade of CX03, not of CL12: 3; the open trade is a trade of CL01, not of CL12: 5; the open trade is a trade of CL13, not of CL12: 2; the open trade is a trade of CL08, not of CL12: 5; the open trade is a trade of CL04, not of CL12: 2; the open trade is a trade of CX07, not of CL12: 1; the open trade is a trade of CX04, not of CL12: 2; the open trade is a trade of CX10, not of CL12: 1
rule_CL13_close (exit): said close on 2 trades; distinct moments buy 1, sell 1; the earliest alone 0, with others 0; went on saying close 0, fell silent again 2, its first close was the trade's last hold call 0
    buys: by the bid's change [-1:1]; by the ask's change [-1:1]
    sells: by the bid's change [-1:1]; by the ask's change [5:1]
    every call no reading, by the words of the first reason: the open trade is a trade of CX05, not of CL13: 123; the open trade is a trade of CX11, not of CL13: 123; the open trade is a trade of CX13, not of CL13: 123; the open trade is a trade of CL10, not of CL13: 17; the open trade is a trade of CL11, not of CL13: 17; the open trade is a trade of CX06, not of CL13: 94; the open trade is a trade of CX12, not of CL13: 94; the open trade is a trade of CX14, not of CL13: 94; the open trade is a trade of CL05, not of CL13: 8; the open trade is a trade of CL07, not of CL13: 10; the open trade is a trade of CL14, not of CL13: 7; the open trade is a trade of CL03, not of CL13: 33; the open trade is a trade of CL06, not of CL13: 34; the open trade is a trade of CL15, not of CL13: 22; the open trade is a trade of CL09, not of CL13: 17; the open trade is a trade of CL02, not of CL13: 8; the open trade is a trade of CX03, not of CL13: 3; the open trade is a trade of CL01, not of CL13: 5; the open trade is a trade of CL08, not of CL13: 5; the open trade is a trade of CL04, not of CL13: 2; the open trade is a trade of CX07, not of CL13: 1; the open trade is a trade of CX04, not of CL13: 2; the open trade is a trade of CX10, not of CL13: 1
rule_CL14_close (exit): said close on 7 trades; distinct moments buy 5, sell 2; the earliest alone 0, with others 4; went on saying close 0, fell silent again 7, its first close was the trade's last hold call 0
    buys: by the bid's change [-1:1 0:4]; by the ask's change [-1:1 1:4]
    sells: by the bid's change [-1:1 1:1]; by the ask's change [0:2]
    every call no reading, by the words of the first reason: the open trade is a trade of CX05, not of CL14: 123; the open trade is a trade of CX11, not of CL14: 123; the open trade is a trade of CX13, not of CL14: 123; the open trade is a trade of CL10, not of CL14: 17; the open trade is a trade of CL11, not of CL14: 17; the open trade is a trade of CX06, not of CL14: 94; the open trade is a trade of CX12, not of CL14: 94; the open trade is a trade of CX14, not of CL14: 94; the open trade is a trade of CL05, not of CL14: 8; the open trade is a trade of CL07, not of CL14: 10; the open trade is a trade of CL03, not of CL14: 33; the open trade is a trade of CL06, not of CL14: 34; the open trade is a trade of CL15, not of CL14: 22; the open trade is a trade of CL09, not of CL14: 17; the open trade is a trade of CL02, not of CL14: 8; the open trade is a trade of CX03, not of CL14: 3; the open trade is a trade of CL01, not of CL14: 5; the open trade is a trade of CL13, not of CL14: 2; the open trade is a trade of CL08, not of CL14: 5; the open trade is a trade of CL04, not of CL14: 2; the open trade is a trade of CX07, not of CL14: 1; the open trade is a trade of CX04, not of CL14: 2; the open trade is a trade of CX10, not of CL14: 1
rule_CL15_close (exit): said close on 19 trades; distinct moments buy 11, sell 8; the earliest alone 0, with others 2; went on saying close 0, fell silent again 19, its first close was the trade's last hold call 0
    buys: by the bid's change [-1:4 0:6 3:1]; by the ask's change [-2:1 -1:4 0:3 1:1 3:1 5:1]
    sells: by the bid's change [-1:4 0:4]; by the ask's change [-2:1 -1:5 1:2]
    every call no reading, by the words of the first reason: the open trade is a trade of CX05, not of CL15: 123; the open trade is a trade of CX11, not of CL15: 123; the open trade is a trade of CX13, not of CL15: 123; the open trade is a trade of CL10, not of CL15: 17; the open trade is a trade of CL11, not of CL15: 17; the open trade is a trade of CX06, not of CL15: 94; the open trade is a trade of CX12, not of CL15: 94; the open trade is a trade of CX14, not of CL15: 94; the open trade is a trade of CL05, not of CL15: 8; the open trade is a trade of CL07, not of CL15: 10; the open trade is a trade of CL14, not of CL15: 7; the open trade is a trade of CL03, not of CL15: 33; the open trade is a trade of CL06, not of CL15: 34; the open trade is a trade of CL09, not of CL15: 17; the open trade is a trade of CL02, not of CL15: 8; the open trade is a trade of CX03, not of CL15: 3; the open trade is a trade of CL01, not of CL15: 5; the open trade is a trade of CL13, not of CL15: 2; the open trade is a trade of CL08, not of CL15: 5; the open trade is a trade of CL04, not of CL15: 2; the open trade is a trade of CX07, not of CL15: 1; the open trade is a trade of CX04, not of CL15: 2; the open trade is a trade of CX10, not of CL15: 1
rule_CL16_close (exit): said close on 0 trades; distinct moments buy 0, sell 0; the earliest alone 0, with others 0; went on saying close 0, fell silent again 0, its first close was the trade's last hold call 0
    buys: by the bid's change [none]; by the ask's change [none]
    sells: by the bid's change [none]; by the ask's change [none]
    every call no reading, by the words of the first reason: the open trade is a trade of CX05, not of CL16: 123; the open trade is a trade of CX11, not of CL16: 123; the open trade is a trade of CX13, not of CL16: 123; the open trade is a trade of CL10, not of CL16: 17; the open trade is a trade of CL11, not of CL16: 17; the open trade is a trade of CX06, not of CL16: 94; the open trade is a trade of CX12, not of CL16: 94; the open trade is a trade of CX14, not of CL16: 94; the open trade is a trade of CL05, not of CL16: 8; the open trade is a trade of CL07, not of CL16: 10; the open trade is a trade of CL14, not of CL16: 7; the open trade is a trade of CL03, not of CL16: 33; the open trade is a trade of CL06, not of CL16: 34; the open trade is a trade of CL15, not of CL16: 22; the open trade is a trade of CL09, not of CL16: 17; the open trade is a trade of CL02, not of CL16: 8; the open trade is a trade of CX03, not of CL16: 3; the open trade is a trade of CL01, not of CL16: 5; the open trade is a trade of CL13, not of CL16: 2; the open trade is a trade of CL08, not of CL16: 5; the open trade is a trade of CL04, not of CL16: 2; the open trade is a trade of CX07, not of CL16: 1; the open trade is a trade of CX04, not of CL16: 2; the open trade is a trade of CX10, not of CL16: 1
rule_CL17_close (exit): said close on 0 trades; distinct moments buy 0, sell 0; the earliest alone 0, with others 0; went on saying close 0, fell silent again 0, its first close was the trade's last hold call 0
    buys: by the bid's change [none]; by the ask's change [none]
    sells: by the bid's change [none]; by the ask's change [none]
    every call no reading, by the words of the first reason: the open trade is a trade of CX05, not of CL17: 123; the open trade is a trade of CX11, not of CL17: 123; the open trade is a trade of CX13, not of CL17: 123; the open trade is a trade of CL10, not of CL17: 17; the open trade is a trade of CL11, not of CL17: 17; the open trade is a trade of CX06, not of CL17: 94; the open trade is a trade of CX12, not of CL17: 94; the open trade is a trade of CX14, not of CL17: 94; the open trade is a trade of CL05, not of CL17: 8; the open trade is a trade of CL07, not of CL17: 10; the open trade is a trade of CL14, not of CL17: 7; the open trade is a trade of CL03, not of CL17: 33; the open trade is a trade of CL06, not of CL17: 34; the open trade is a trade of CL15, not of CL17: 22; the open trade is a trade of CL09, not of CL17: 17; the open trade is a trade of CL02, not of CL17: 8; the open trade is a trade of CX03, not of CL17: 3; the open trade is a trade of CL01, not of CL17: 5; the open trade is a trade of CL13, not of CL17: 2; the open trade is a trade of CL08, not of CL17: 5; the open trade is a trade of CL04, not of CL17: 2; the open trade is a trade of CX07, not of CL17: 1; the open trade is a trade of CX04, not of CL17: 2; the open trade is a trade of CX10, not of CL17: 1
rule_CX01_close (exit): said close on 0 trades; distinct moments buy 0, sell 0; the earliest alone 0, with others 0; went on saying close 0, fell silent again 0, its first close was the trade's last hold call 0
    buys: by the bid's change [none]; by the ask's change [none]
    sells: by the bid's change [none]; by the ask's change [none]
    every call no reading, by the words of the first reason: the open trade is a trade of CX05, not of CX01: 123; the open trade is a trade of CX11, not of CX01: 123; the open trade is a trade of CX13, not of CX01: 123; the open trade is a trade of CL10, not of CX01: 17; the open trade is a trade of CL11, not of CX01: 17; the open trade is a trade of CX06, not of CX01: 94; the open trade is a trade of CX12, not of CX01: 94; the open trade is a trade of CX14, not of CX01: 94; the open trade is a trade of CL05, not of CX01: 8; the open trade is a trade of CL07, not of CX01: 10; the open trade is a trade of CL14, not of CX01: 7; the open trade is a trade of CL03, not of CX01: 33; the open trade is a trade of CL06, not of CX01: 34; the open trade is a trade of CL15, not of CX01: 22; the open trade is a trade of CL09, not of CX01: 17; the open trade is a trade of CL02, not of CX01: 8; the open trade is a trade of CX03, not of CX01: 3; the open trade is a trade of CL01, not of CX01: 5; the open trade is a trade of CL13, not of CX01: 2; the open trade is a trade of CL08, not of CX01: 5; the open trade is a trade of CL04, not of CX01: 2; the open trade is a trade of CX07, not of CX01: 1; the open trade is a trade of CX04, not of CX01: 2; the open trade is a trade of CX10, not of CX01: 1
rule_CX02_close (exit): said close on 0 trades; distinct moments buy 0, sell 0; the earliest alone 0, with others 0; went on saying close 0, fell silent again 0, its first close was the trade's last hold call 0
    buys: by the bid's change [none]; by the ask's change [none]
    sells: by the bid's change [none]; by the ask's change [none]
    every call no reading, by the words of the first reason: the open trade is a trade of CX05, not of CX02: 123; the open trade is a trade of CX11, not of CX02: 123; the open trade is a trade of CX13, not of CX02: 123; the open trade is a trade of CL10, not of CX02: 17; the open trade is a trade of CL11, not of CX02: 17; the open trade is a trade of CX06, not of CX02: 94; the open trade is a trade of CX12, not of CX02: 94; the open trade is a trade of CX14, not of CX02: 94; the open trade is a trade of CL05, not of CX02: 8; the open trade is a trade of CL07, not of CX02: 10; the open trade is a trade of CL14, not of CX02: 7; the open trade is a trade of CL03, not of CX02: 33; the open trade is a trade of CL06, not of CX02: 34; the open trade is a trade of CL15, not of CX02: 22; the open trade is a trade of CL09, not of CX02: 17; the open trade is a trade of CL02, not of CX02: 8; the open trade is a trade of CX03, not of CX02: 3; the open trade is a trade of CL01, not of CX02: 5; the open trade is a trade of CL13, not of CX02: 2; the open trade is a trade of CL08, not of CX02: 5; the open trade is a trade of CL04, not of CX02: 2; the open trade is a trade of CX07, not of CX02: 1; the open trade is a trade of CX04, not of CX02: 2; the open trade is a trade of CX10, not of CX02: 1
rule_CX03_close (exit): said close on 2 trades; distinct moments buy 2, sell 0; the earliest alone 0, with others 0; went on saying close 0, fell silent again 2, its first close was the trade's last hold call 0
    buys: by the bid's change [0:1 1:1]; by the ask's change [0:1 1:1]
    sells: by the bid's change [none]; by the ask's change [none]
    every call no reading, by the words of the first reason: the open trade is a trade of CX05, not of CX03: 123; the open trade is a trade of CX11, not of CX03: 123; the open trade is a trade of CX13, not of CX03: 123; the open trade is a trade of CL10, not of CX03: 17; the open trade is a trade of CL11, not of CX03: 17; the open trade is a trade of CX06, not of CX03: 94; the open trade is a trade of CX12, not of CX03: 94; the open trade is a trade of CX14, not of CX03: 94; the open trade is a trade of CL05, not of CX03: 8; the open trade is a trade of CL07, not of CX03: 10; the open trade is a trade of CL14, not of CX03: 7; the open trade is a trade of CL03, not of CX03: 33; the open trade is a trade of CL06, not of CX03: 34; the open trade is a trade of CL15, not of CX03: 22; the open trade is a trade of CL09, not of CX03: 17; the open trade is a trade of CL02, not of CX03: 8; the open trade is a trade of CL01, not of CX03: 5; the open trade is a trade of CL13, not of CX03: 2; the open trade is a trade of CL08, not of CX03: 5; the open trade is a trade of CL04, not of CX03: 2; the open trade is a trade of CX07, not of CX03: 1; the open trade is a trade of CX04, not of CX03: 2; the open trade is a trade of CX10, not of CX03: 1
rule_CX04_close (exit): said close on 2 trades; distinct moments buy 0, sell 2; the earliest alone 0, with others 0; went on saying close 0, fell silent again 2, its first close was the trade's last hold call 0
    buys: by the bid's change [none]; by the ask's change [none]
    sells: by the bid's change [0:2]; by the ask's change [-1:2]
    every call no reading, by the words of the first reason: the open trade is a trade of CX05, not of CX04: 123; the open trade is a trade of CX11, not of CX04: 123; the open trade is a trade of CX13, not of CX04: 123; the open trade is a trade of CL10, not of CX04: 17; the open trade is a trade of CL11, not of CX04: 17; the open trade is a trade of CX06, not of CX04: 94; the open trade is a trade of CX12, not of CX04: 94; the open trade is a trade of CX14, not of CX04: 94; the open trade is a trade of CL05, not of CX04: 8; the open trade is a trade of CL07, not of CX04: 10; the open trade is a trade of CL14, not of CX04: 7; the open trade is a trade of CL03, not of CX04: 33; the open trade is a trade of CL06, not of CX04: 34; the open trade is a trade of CL15, not of CX04: 22; the open trade is a trade of CL09, not of CX04: 17; the open trade is a trade of CL02, not of CX04: 8; the open trade is a trade of CX03, not of CX04: 3; the open trade is a trade of CL01, not of CX04: 5; the open trade is a trade of CL13, not of CX04: 2; the open trade is a trade of CL08, not of CX04: 5; the open trade is a trade of CL04, not of CX04: 2; the open trade is a trade of CX07, not of CX04: 1; the open trade is a trade of CX10, not of CX04: 1
rule_CX05_opening (exit): said close on 0 trades; distinct moments buy 0, sell 0; the earliest alone 0, with others 0; went on saying close 0, fell silent again 0, its first close was the trade's last hold call 0
    buys: by the bid's change [none]; by the ask's change [none]
    sells: by the bid's change [none]; by the ask's change [none]
    every call no reading, by the words of the first reason: none
rule_CX06_opening (exit): said close on 0 trades; distinct moments buy 0, sell 0; the earliest alone 0, with others 0; went on saying close 0, fell silent again 0, its first close was the trade's last hold call 0
    buys: by the bid's change [none]; by the ask's change [none]
    sells: by the bid's change [none]; by the ask's change [none]
    every call no reading, by the words of the first reason: none
rule_CX07_close (exit): said close on 1 trades; distinct moments buy 1, sell 0; the earliest alone 0, with others 0; went on saying close 0, fell silent again 1, its first close was the trade's last hold call 0
    buys: by the bid's change [-1:1]; by the ask's change [2:1]
    sells: by the bid's change [none]; by the ask's change [none]
    every call no reading, by the words of the first reason: the open trade is a trade of CX05, not of CX07: 123; the open trade is a trade of CX11, not of CX07: 123; the open trade is a trade of CX13, not of CX07: 123; the open trade is a trade of CL10, not of CX07: 17; the open trade is a trade of CL11, not of CX07: 17; the open trade is a trade of CX06, not of CX07: 94; the open trade is a trade of CX12, not of CX07: 94; the open trade is a trade of CX14, not of CX07: 94; the open trade is a trade of CL05, not of CX07: 8; the open trade is a trade of CL07, not of CX07: 10; the open trade is a trade of CL14, not of CX07: 7; the open trade is a trade of CL03, not of CX07: 33; the open trade is a trade of CL06, not of CX07: 34; the open trade is a trade of CL15, not of CX07: 22; the open trade is a trade of CL09, not of CX07: 17; the open trade is a trade of CL02, not of CX07: 8; the open trade is a trade of CX03, not of CX07: 3; the open trade is a trade of CL01, not of CX07: 5; the open trade is a trade of CL13, not of CX07: 2; the open trade is a trade of CL08, not of CX07: 5; the open trade is a trade of CL04, not of CX07: 2; the open trade is a trade of CX04, not of CX07: 2; the open trade is a trade of CX10, not of CX07: 1
rule_CX08_close (exit): said close on 0 trades; distinct moments buy 0, sell 0; the earliest alone 0, with others 0; went on saying close 0, fell silent again 0, its first close was the trade's last hold call 0
    buys: by the bid's change [none]; by the ask's change [none]
    sells: by the bid's change [none]; by the ask's change [none]
    every call no reading, by the words of the first reason: the open trade is a trade of CX05, not of CX08: 123; the open trade is a trade of CX11, not of CX08: 123; the open trade is a trade of CX13, not of CX08: 123; the open trade is a trade of CL10, not of CX08: 17; the open trade is a trade of CL11, not of CX08: 17; the open trade is a trade of CX06, not of CX08: 94; the open trade is a trade of CX12, not of CX08: 94; the open trade is a trade of CX14, not of CX08: 94; the open trade is a trade of CL05, not of CX08: 8; the open trade is a trade of CL07, not of CX08: 10; the open trade is a trade of CL14, not of CX08: 7; the open trade is a trade of CL03, not of CX08: 33; the open trade is a trade of CL06, not of CX08: 34; the open trade is a trade of CL15, not of CX08: 22; the open trade is a trade of CL09, not of CX08: 17; the open trade is a trade of CL02, not of CX08: 8; the open trade is a trade of CX03, not of CX08: 3; the open trade is a trade of CL01, not of CX08: 5; the open trade is a trade of CL13, not of CX08: 2; the open trade is a trade of CL08, not of CX08: 5; the open trade is a trade of CL04, not of CX08: 2; the open trade is a trade of CX07, not of CX08: 1; the open trade is a trade of CX04, not of CX08: 2; the open trade is a trade of CX10, not of CX08: 1
rule_CX09_close (exit): said close on 0 trades; distinct moments buy 0, sell 0; the earliest alone 0, with others 0; went on saying close 0, fell silent again 0, its first close was the trade's last hold call 0
    buys: by the bid's change [none]; by the ask's change [none]
    sells: by the bid's change [none]; by the ask's change [none]
    every call no reading, by the words of the first reason: the open trade is a trade of CX05, not of CX09: 123; the open trade is a trade of CX11, not of CX09: 123; the open trade is a trade of CX13, not of CX09: 123; the open trade is a trade of CL10, not of CX09: 17; the open trade is a trade of CL11, not of CX09: 17; the open trade is a trade of CX06, not of CX09: 94; the open trade is a trade of CX12, not of CX09: 94; the open trade is a trade of CX14, not of CX09: 94; the open trade is a trade of CL05, not of CX09: 8; the open trade is a trade of CL07, not of CX09: 10; the open trade is a trade of CL14, not of CX09: 7; the open trade is a trade of CL03, not of CX09: 33; the open trade is a trade of CL06, not of CX09: 34; the open trade is a trade of CL15, not of CX09: 22; the open trade is a trade of CL09, not of CX09: 17; the open trade is a trade of CL02, not of CX09: 8; the open trade is a trade of CX03, not of CX09: 3; the open trade is a trade of CL01, not of CX09: 5; the open trade is a trade of CL13, not of CX09: 2; the open trade is a trade of CL08, not of CX09: 5; the open trade is a trade of CL04, not of CX09: 2; the open trade is a trade of CX07, not of CX09: 1; the open trade is a trade of CX04, not of CX09: 2; the open trade is a trade of CX10, not of CX09: 1
rule_CX10_close (exit): said close on 1 trades; distinct moments buy 1, sell 0; the earliest alone 0, with others 1; went on saying close 0, fell silent again 1, its first close was the trade's last hold call 0
    buys: by the bid's change [0:1]; by the ask's change [0:1]
    sells: by the bid's change [none]; by the ask's change [none]
    every call no reading, by the words of the first reason: the open trade is a trade of CX05, not of CX10: 123; the open trade is a trade of CX11, not of CX10: 123; the open trade is a trade of CX13, not of CX10: 123; the open trade is a trade of CL10, not of CX10: 17; the open trade is a trade of CL11, not of CX10: 17; the open trade is a trade of CX06, not of CX10: 94; the open trade is a trade of CX12, not of CX10: 94; the open trade is a trade of CX14, not of CX10: 94; the open trade is a trade of CL05, not of CX10: 8; the open trade is a trade of CL07, not of CX10: 10; the open trade is a trade of CL14, not of CX10: 7; the open trade is a trade of CL03, not of CX10: 33; the open trade is a trade of CL06, not of CX10: 34; the open trade is a trade of CL15, not of CX10: 22; the open trade is a trade of CL09, not of CX10: 17; the open trade is a trade of CL02, not of CX10: 8; the open trade is a trade of CX03, not of CX10: 3; the open trade is a trade of CL01, not of CX10: 5; the open trade is a trade of CL13, not of CX10: 2; the open trade is a trade of CL08, not of CX10: 5; the open trade is a trade of CL04, not of CX10: 2; the open trade is a trade of CX07, not of CX10: 1; the open trade is a trade of CX04, not of CX10: 2
rule_CX11_close (exit): said close on 0 trades; distinct moments buy 0, sell 0; the earliest alone 0, with others 0; went on saying close 0, fell silent again 0, its first close was the trade's last hold call 0
    buys: by the bid's change [none]; by the ask's change [none]
    sells: by the bid's change [none]; by the ask's change [none]
    every call no reading, by the words of the first reason: the open trade is a trade of CX05, not of CX11: 123; the open trade is a trade of CX13, not of CX11: 123; the open trade is a trade of CL10, not of CX11: 17; the open trade is a trade of CL11, not of CX11: 17; the open trade is a trade of CX06, not of CX11: 94; the open trade is a trade of CX12, not of CX11: 94; the open trade is a trade of CX14, not of CX11: 94; the open trade is a trade of CL05, not of CX11: 8; the open trade is a trade of CL07, not of CX11: 10; the open trade is a trade of CL14, not of CX11: 7; the open trade is a trade of CL03, not of CX11: 33; the open trade is a trade of CL06, not of CX11: 34; the open trade is a trade of CL15, not of CX11: 22; the open trade is a trade of CL09, not of CX11: 17; the open trade is a trade of CL02, not of CX11: 8; the open trade is a trade of CX03, not of CX11: 3; the open trade is a trade of CL01, not of CX11: 5; the open trade is a trade of CL13, not of CX11: 2; the open trade is a trade of CL08, not of CX11: 5; the open trade is a trade of CL04, not of CX11: 2; the open trade is a trade of CX07, not of CX11: 1; the open trade is a trade of CX04, not of CX11: 2; the open trade is a trade of CX10, not of CX11: 1
rule_CX12_close (exit): said close on 0 trades; distinct moments buy 0, sell 0; the earliest alone 0, with others 0; went on saying close 0, fell silent again 0, its first close was the trade's last hold call 0
    buys: by the bid's change [none]; by the ask's change [none]
    sells: by the bid's change [none]; by the ask's change [none]
    every call no reading, by the words of the first reason: the open trade is a trade of CX05, not of CX12: 123; the open trade is a trade of CX11, not of CX12: 123; the open trade is a trade of CX13, not of CX12: 123; the open trade is a trade of CL10, not of CX12: 17; the open trade is a trade of CL11, not of CX12: 17; the open trade is a trade of CX06, not of CX12: 94; the open trade is a trade of CX14, not of CX12: 94; the open trade is a trade of CL05, not of CX12: 8; the open trade is a trade of CL07, not of CX12: 10; the open trade is a trade of CL14, not of CX12: 7; the open trade is a trade of CL03, not of CX12: 33; the open trade is a trade of CL06, not of CX12: 34; the open trade is a trade of CL15, not of CX12: 22; the open trade is a trade of CL09, not of CX12: 17; the open trade is a trade of CL02, not of CX12: 8; the open trade is a trade of CX03, not of CX12: 3; the open trade is a trade of CL01, not of CX12: 5; the open trade is a trade of CL13, not of CX12: 2; the open trade is a trade of CL08, not of CX12: 5; the open trade is a trade of CL04, not of CX12: 2; the open trade is a trade of CX07, not of CX12: 1; the open trade is a trade of CX04, not of CX12: 2; the open trade is a trade of CX10, not of CX12: 1
rule_CX13_close (exit): said close on 0 trades; distinct moments buy 0, sell 0; the earliest alone 0, with others 0; went on saying close 0, fell silent again 0, its first close was the trade's last hold call 0
    buys: by the bid's change [none]; by the ask's change [none]
    sells: by the bid's change [none]; by the ask's change [none]
    every call no reading, by the words of the first reason: the open trade is a trade of CX05, not of CX13: 123; the open trade is a trade of CX11, not of CX13: 123; the open trade is a trade of CL10, not of CX13: 17; the open trade is a trade of CL11, not of CX13: 17; the open trade is a trade of CX06, not of CX13: 94; the open trade is a trade of CX12, not of CX13: 94; the open trade is a trade of CX14, not of CX13: 94; the open trade is a trade of CL05, not of CX13: 8; the open trade is a trade of CL07, not of CX13: 10; the open trade is a trade of CL14, not of CX13: 7; the open trade is a trade of CL03, not of CX13: 33; the open trade is a trade of CL06, not of CX13: 34; the open trade is a trade of CL15, not of CX13: 22; the open trade is a trade of CL09, not of CX13: 17; the open trade is a trade of CL02, not of CX13: 8; the open trade is a trade of CX03, not of CX13: 3; the open trade is a trade of CL01, not of CX13: 5; the open trade is a trade of CL13, not of CX13: 2; the open trade is a trade of CL08, not of CX13: 5; the open trade is a trade of CL04, not of CX13: 2; the open trade is a trade of CX07, not of CX13: 1; the open trade is a trade of CX04, not of CX13: 2; the open trade is a trade of CX10, not of CX13: 1
rule_CX14_close (exit): said close on 0 trades; distinct moments buy 0, sell 0; the earliest alone 0, with others 0; went on saying close 0, fell silent again 0, its first close was the trade's last hold call 0
    buys: by the bid's change [none]; by the ask's change [none]
    sells: by the bid's change [none]; by the ask's change [none]
    every call no reading, by the words of the first reason: the open trade is a trade of CX05, not of CX14: 123; the open trade is a trade of CX11, not of CX14: 123; the open trade is a trade of CX13, not of CX14: 123; the open trade is a trade of CL10, not of CX14: 17; the open trade is a trade of CL11, not of CX14: 17; the open trade is a trade of CX06, not of CX14: 94; the open trade is a trade of CX12, not of CX14: 94; the open trade is a trade of CL05, not of CX14: 8; the open trade is a trade of CL07, not of CX14: 10; the open trade is a trade of CL14, not of CX14: 7; the open trade is a trade of CL03, not of CX14: 33; the open trade is a trade of CL06, not of CX14: 34; the open trade is a trade of CL15, not of CX14: 22; the open trade is a trade of CL09, not of CX14: 17; the open trade is a trade of CL02, not of CX14: 8; the open trade is a trade of CX03, not of CX14: 3; the open trade is a trade of CL01, not of CX14: 5; the open trade is a trade of CL13, not of CX14: 2; the open trade is a trade of CL08, not of CX14: 5; the open trade is a trade of CL04, not of CX14: 2; the open trade is a trade of CX07, not of CX14: 1; the open trade is a trade of CX04, not of CX14: 2; the open trade is a trade of CX10, not of CX14: 1
rule_CX15_close (exit): said close on 0 trades; distinct moments buy 0, sell 0; the earliest alone 0, with others 0; went on saying close 0, fell silent again 0, its first close was the trade's last hold call 0
    buys: by the bid's change [none]; by the ask's change [none]
    sells: by the bid's change [none]; by the ask's change [none]
    every call no reading, by the words of the first reason: the open trade is a trade of CX05, not of CX15: 123; the open trade is a trade of CX11, not of CX15: 123; the open trade is a trade of CX13, not of CX15: 123; the open trade is a trade of CL10, not of CX15: 17; the open trade is a trade of CL11, not of CX15: 17; the open trade is a trade of CX06, not of CX15: 94; the open trade is a trade of CX12, not of CX15: 94; the open trade is a trade of CX14, not of CX15: 94; the open trade is a trade of CL05, not of CX15: 8; the open trade is a trade of CL07, not of CX15: 10; the open trade is a trade of CL14, not of CX15: 7; the open trade is a trade of CL03, not of CX15: 33; the open trade is a trade of CL06, not of CX15: 34; the open trade is a trade of CL15, not of CX15: 22; the open trade is a trade of CL09, not of CX15: 17; the open trade is a trade of CL02, not of CX15: 8; the open trade is a trade of CX03, not of CX15: 3; the open trade is a trade of CL01, not of CX15: 5; the open trade is a trade of CL13, not of CX15: 2; the open trade is a trade of CL08, not of CX15: 5; the open trade is a trade of CL04, not of CX15: 2; the open trade is a trade of CX07, not of CX15: 1; the open trade is a trade of CX04, not of CX15: 2; the open trade is a trade of CX10, not of CX15: 1
line_with_the_trade_while_the_dipole_is_against (hold): said close on 0 trades; distinct moments buy 0, sell 0; the earliest alone 0, with others 0; went on saying close 0, fell silent again 0, its first close was the trade's last hold call 0
    buys: by the bid's change [none]; by the ask's change [none]
    sells: by the bid's change [none]; by the ask's change [none]
    every call no reading, by the words of the first reason: the line is not with the trade while the dipole is against it at this tick: 383; the 20-second line or the 60-second dipole is empty at this tick: 36
ticks_held_since_the_start (hold): said close on 0 trades; distinct moments buy 0, sell 0; the earliest alone 0, with others 0; went on saying close 0, fell silent again 0, its first close was the trade's last hold call 0
    buys: by the bid's change [none]; by the ask's change [none]
    sells: by the bid's change [none]; by the ask's change [none]
    every call no reading, by the words of the first reason: a measure, not a saying: the trade has been held 1 ticks since its opening tick; the record has no number of ticks after which a trade is safe, and no count is made a rule: 819; a measure, not a saying: the trade has been held 170 ticks since its opening tick; the record has no number of ticks after which a trade is safe, and no count is made a rule: 1; a measure, not a saying: the trade has been held 61 ticks since its opening tick; the record has no number of ticks after which a trade is safe, and no count is made a rule: 1; a measure, not a saying: the trade has been held 94 ticks since its opening tick; the record has no number of ticks after which a trade is safe, and no count is made a rule: 1; a measure, not a saying: the trade has been held 52 ticks since its opening tick; the record has no number of ticks after which a trade is safe, and no count is made a rule: 1; a measure, not a saying: the trade has been held 42 ticks since its opening tick; the record has no number of ticks after which a trade is safe, and no count is made a rule: 1; a measure, not a saying: the trade has been held 77 ticks since its opening tick; the record has no number of ticks after which a trade is safe, and no count is made a rule: 1; a measure, not a saying: the trade has been held 80 ticks since its opening tick; the record has no number of ticks after which a trade is safe, and no count is made a rule: 1; a measure, not a saying: the trade has been held 240 ticks since its opening tick; the record has no number of ticks after which a trade is safe, and no count is made a rule: 1; a measure, not a saying: the trade has been held 213 ticks since its opening tick; the record has no number of ticks after which a trade is safe, and no count is made a rule: 1; a measure, not a saying: the trade has been held 153 ticks since its opening tick; the record has no number of ticks after which a trade is safe, and no count is made a rule: 1; a measure, not a saying: the trade has been held 379 ticks since its opening tick; the record has no number of ticks after which a trade is safe, and no count is made a rule: 1; a measure, not a saying: the trade has been held 180 ticks since its opening tick; the record has no number of ticks after which a trade is safe, and no count is made a rule: 1; a measure, not a saying: the trade has been held 37 ticks since its opening tick; the record has no number of ticks after which a trade is safe, and no count is made a rule: 1; a measure, not a saying: the trade has been held 148 ticks since its opening tick; the record has no number of ticks after which a trade is safe, and no count is made a rule: 1; a measure, not a saying: the trade has been held 235 ticks since its opening tick; the record has no number of ticks after which a trade is safe, and no count is made a rule: 1; a measure, not a saying: the trade has been held 22 ticks since its opening tick; the record has no number of ticks after which a trade is safe, and no count is made a rule: 1; a measure, not a saying: the trade has been held 48 ticks since its opening tick; the record has no number of ticks after which a trade is safe, and no count is made a rule: 2; a measure, not a saying: the trade has been held 274 ticks since its opening tick; the record has no number of ticks after which a trade is safe, and no count is made a rule: 1; a measure, not a saying: the trade has been held 255 ticks since its opening tick; the record has no number of ticks after which a trade is safe, and no count is made a rule: 1; a measure, not a saying: the trade has been held 69 ticks since its opening tick; the record has no number of ticks after which a trade is safe, and no count is made a rule: 1; a measure, not a saying: the trade has been held 20 ticks since its opening tick; the record has no number of ticks after which a trade is safe, and no count is made a rule: 1; a measure, not a saying: the trade has been held 40 ticks since its opening tick; the record has no number of ticks after which a trade is safe, and no count is made a rule: 1; a measure, not a saying: the trade has been held 115 ticks since its opening tick; the record has no number of ticks after which a trade is safe, and no count is made a rule: 1; a measure, not a saying: the trade has been held 31 ticks since its opening tick; the record has no number of ticks after which a trade is safe, and no count is made a rule: 1; a measure, not a saying: the trade has been held 100 ticks since its opening tick; the record has no number of ticks after which a trade is safe, and no count is made a rule: 1
line_on_the_other_side_at_the_start (hold): said close on 0 trades; distinct moments buy 0, sell 0; the earliest alone 0, with others 0; went on saying close 0, fell silent again 0, its first close was the trade's last hold call 0
    buys: by the bid's change [none]; by the ask's change [none]
    sells: by the bid's change [none]; by the ask's change [none]
    every call no reading, by the words of the first reason: the 20-second line at the trade's start was not on the other side from the trade: 655
line_and_dipole_both_against_at_the_start (hold): said close on 0 trades; distinct moments buy 0, sell 0; the earliest alone 0, with others 0; went on saying close 0, fell silent again 0, its first close was the trade's last hold call 0
    buys: by the bid's change [none]; by the ask's change [none]
    sells: by the bid's change [none]; by the ask's change [none]
    every call no reading, by the words of the first reason: the line and the dipole were not both against the trade at its start: 683
dipole_against_at_the_start (hold): said close on 0 trades; distinct moments buy 0, sell 0; the earliest alone 0, with others 0; went on saying close 0, fell silent again 0, its first close was the trade's last hold call 0
    buys: by the bid's change [none]; by the ask's change [none]
    sells: by the bid's change [none]; by the ask's change [none]
    every call no reading, by the words of the first reason: the dipole at the trade's start was not against the trade: 537
dipole_against_at_the_tick_before_the_start (hold): said close on 0 trades; distinct moments buy 0, sell 0; the earliest alone 0, with others 0; went on saying close 0, fell silent again 0, its first close was the trade's last hold call 0
    buys: by the bid's change [none]; by the ask's change [none]
    sells: by the bid's change [none]; by the ask's change [none]
    every call no reading, by the words of the first reason: the dipole at the tick before the start was not against the trade: 537
line_has_crossed_zero_since_the_start (hold): said close on 0 trades; distinct moments buy 0, sell 0; the earliest alone 0, with others 0; went on saying close 0, fell silent again 0, its first close was the trade's last hold call 0
    buys: by the bid's change [none]; by the ask's change [none]
    sells: by the bid's change [none]; by the ask's change [none]
    every call no reading, by the words of the first reason: the 20-second line has not been on the other side of zero since the trade's start: 177
rule_CX11_opening (hold): said close on 0 trades; distinct moments buy 0, sell 0; the earliest alone 0, with others 0; went on saying close 0, fell silent again 0, its first close was the trade's last hold call 0
    buys: by the bid's change [none]; by the ask's change [none]
    sells: by the bid's change [none]; by the ask's change [none]
    every call no reading, by the words of the first reason: CX11 does not speak on the trade's side in the signal rows this reading holds: 845
rule_CX12_opening (hold): said close on 0 trades; distinct moments buy 0, sell 0; the earliest alone 0, with others 0; went on saying close 0, fell silent again 0, its first close was the trade's last hold call 0
    buys: by the bid's change [none]; by the ask's change [none]
    sells: by the bid's change [none]; by the ask's change [none]
    every call no reading, by the words of the first reason: CX12 does not speak on the trade's side in the signal rows this reading holds: 845
```

### G. The whole counts of step 6, part 1, of the bigger swings (entry BS-06; three research trade days)

Every count of the three receipts (`afterwards/swing-lows/SWING-LOWS-<trade day>.json`, made by Markets `root/swing_lows.py` at `561f761` and counted again by its check), laid side by side. Nothing is counted here: each figure is a receipt's own. "A price with no lean" is a thing to read beside, never a gate and never a test (entry BS-06 says what it is). COUNTED ONCE is the same record with every distinct start print and bail level counted once.

```
cells: 10-02 up, 10-02 down, 10-03 up, 10-03 down, 10-17 up, 10-17 down

THE FAMILIES
lows                                                                                                 5000     4845     5229     5343     4977     4896
levels                                                                                               2032     1935     1928     2000     2258     2210
first_touches                                                                                        2032     1935     1928     2000     2258     2210
first_breaks                                                                                         2013     1850     1843     1973     2212     2150
the_most_lows_on_one_level                                                                             29       34       18       27       34       18
exchange_events                                                                                      4813     4739     5126     5167     4814     4709
lows_in_an_event_with_another_low_of_its_way                                                          327      188      190      323      288      344
lows_whose_low_never_broke                                                                             17      151      188       50       74       97
candidates_of_step_3                                                                                 8618     8232     8819     8911     8202     8084
lines_came_over                                                                                      3618     3387     3590     3568     3225     3188
lines_came_over_on_a_low_of_this_table                                                               2447     2260     2346     2475     2191     2117
lines_came_over_on_no_low_of_this_table                                                              1171     1127     1244     1093     1034     1071
levels_the_candidates_stand_on                                                                       2422     2317     2343     2403     2578     2529
the_most_candidates_on_one_level                                                                       39       40       30       44       66       27
candidates_whose_low_never_broke                                                                       37      346      387      114      134      210
first_breaks_the_candidates_stand_on                                                                 2380     2199     2229     2352     2511     2449
the_most_candidates_on_one_first_break                                                                 40       40       30       44       66       27

WHERE THE LOW'S PRINT STOOD
at the own-side quote                                                                                4374     4346     4734     4736     4384     4230
beyond the own-side quote                                                                             348      252      262      333      318      359
inside the gap                                                                                         25       27       23       20       50       57
at the other-side quote                                                                               253      220      210      254      225      250
beyond the other-side quote                                                                             0        0        0        0        0        0
a side of the book was empty                                                                            0        0        0        0        0        0

THE LEVEL AT THE END OF THE LOW'S OWN EVENT
broke inside the event: lows                                                                          187      106      103      176      162      187
broke inside the event: never printed above the low                                                   187      106      103      176      162      187
broke inside the event: by the print, the print bail | starts                                         187      106      103      176      162      187
   went at least 1                                                                                      0        0        0        0        0        0
   a price with no lean, 1                                                                           93.5     53.0     51.5     88.0     81.0     93.5
   went at least 2                                                                                      0        0        0        0        0        0
   a price with no lean, 2                                                                           62.3     35.3     34.3     58.7     54.0     62.3
   went at least 5                                                                                      0        0        0        0        0        0
   a price with no lean, 5                                                                           31.2     17.7     17.2     29.3     27.0     31.2
   went at least 10                                                                                     0        0        0        0        0        0
   a price with no lean, 10                                                                          17.0      9.6      9.4     16.0     14.7     17.0
   went at least 20                                                                                     0        0        0        0        0        0
   a price with no lean, 20                                                                           8.9      5.0      4.9      8.4      7.7      8.9
broke inside the event: at the settled quote, the quote bail | starts                                   0        0        0        0        0        0
   went at least 1                                                                                      0        0        0        0        0        0
   a price with no lean, 1                                                                              0        0        0        0        0        0
   went at least 2                                                                                      0        0        0        0        0        0
   a price with no lean, 2                                                                              0        0        0        0        0        0
   went at least 5                                                                                      0        0        0        0        0        0
   a price with no lean, 5                                                                              0        0        0        0        0        0
   went at least 10                                                                                     0        0        0        0        0        0
   a price with no lean, 10                                                                             0        0        0        0        0        0
   went at least 20                                                                                     0        0        0        0        0        0
   a price with no lean, 20                                                                             0        0        0        0        0        0
broke inside the event: at the settled quote, the print bail | starts                                   0        0        0        0        0        0
   went at least 1                                                                                      0        0        0        0        0        0
   went at least 2                                                                                      0        0        0        0        0        0
   went at least 5                                                                                      0        0        0        0        0        0
   went at least 10                                                                                     0        0        0        0        0        0
   went at least 20                                                                                     0        0        0        0        0        0
still standing: lows                                                                                 3429     3488     3849     3666     3147     2925
still standing: never printed above the low                                                          1014      962     1020      987     1045      950
still standing: by the print, the print bail | starts                                                3429     3488     3849     3666     3147     2925
   went at least 1                                                                                   2415     2526     2829     2679     2102     1975
   a price with no lean, 1                                                                         1714.5   1744.0   1924.5   1833.0   1573.5   1462.5
   went at least 2                                                                                   1550     1671     1855     1680     1431     1312
   a price with no lean, 2                                                                         1143.0   1162.7   1283.0   1222.0   1049.0    975.0
   went at least 5                                                                                    669      740      814      761      676      640
   a price with no lean, 5                                                                          571.5    581.3    641.5    611.0    524.5    487.5
   went at least 10                                                                                   346      391      440      349      361      369
   a price with no lean, 10                                                                         311.7    317.1    349.9    333.3    286.1    265.9
   went at least 20                                                                                   128      214      228       99      220      191
   a price with no lean, 20                                                                         163.3    166.1    183.3    174.6    149.9    139.3
still standing: at the settled quote, the quote bail | starts                                        3429     3488     3849     3666     3147     2925
   went at least 1                                                                                   1236     1362     1626     1250     1067      989
   a price with no lean, 1                                                                         1714.7   1744.5   1924.7   1833.0   1573.8   1462.7
   went at least 2                                                                                    748      835      939      750      652      612
   a price with no lean, 2                                                                         1143.2   1163.2   1283.2   1222.0   1049.3    975.2
   went at least 5                                                                                    334      366      431      351      271      311
   a price with no lean, 5                                                                          571.6    581.7    641.6    611.0    524.7    487.6
   went at least 10                                                                                   170      202      205      170      140      182
   a price with no lean, 10                                                                         311.8    317.4    350.0    333.3    286.2    266.0
   went at least 20                                                                                    61      111      109       39       74       86
   a price with no lean, 20                                                                         163.3    166.3    183.3    174.6    149.9    139.3
still standing: at the settled quote, the print bail | starts                                        3429     3488     3849     3666     3147     2925
   went at least 1                                                                                   1852     1992     2281     1999     1735     1601
   went at least 2                                                                                   1235     1354     1466     1325     1205     1095
   went at least 5                                                                                    596      651      755      651      608      591
   went at least 10                                                                                   313      380      400      332      341      340
   went at least 20                                                                                   124      212      218       83      213      186
level gone: lows                                                                                     1115     1013     1052     1235     1405     1489
level gone: never printed above the low                                                               616      610      555      615      811      770
level gone: by the print, the print bail | starts                                                    1115     1013     1052     1235     1405     1489
   went at least 1                                                                                    499      403      497      620      594      719
   a price with no lean, 1                                                                          557.5    506.5    526.0    617.5    702.5    744.5
   went at least 2                                                                                    277      250      277      323      368      416
   a price with no lean, 2                                                                          371.7    337.7    350.7    411.7    468.3    496.3
   went at least 5                                                                                    119      113      138      133      178      190
   a price with no lean, 5                                                                          185.8    168.8    175.3    205.8    234.2    248.2
   went at least 10                                                                                    59       56       89       52       89      108
   a price with no lean, 10                                                                         101.4     92.1     95.6    112.3    127.7    135.4
   went at least 20                                                                                    32       30       56       14       49       59
   a price with no lean, 20                                                                          53.1     48.2     50.1     58.8     66.9     70.9
level gone: at the settled quote, the quote bail | starts                                               0        0        0        0        0        0
   went at least 1                                                                                      0        0        0        0        0        0
   a price with no lean, 1                                                                              0        0        0        0        0        0
   went at least 2                                                                                      0        0        0        0        0        0
   a price with no lean, 2                                                                              0        0        0        0        0        0
   went at least 5                                                                                      0        0        0        0        0        0
   a price with no lean, 5                                                                              0        0        0        0        0        0
   went at least 10                                                                                     0        0        0        0        0        0
   a price with no lean, 10                                                                             0        0        0        0        0        0
   went at least 20                                                                                     0        0        0        0        0        0
   a price with no lean, 20                                                                             0        0        0        0        0        0
level gone: at the settled quote, the print bail | starts                                            1115     1013     1052     1235     1405     1489
   went at least 1                                                                                    659      559      627      791      827      899
   went at least 2                                                                                    345      284      330      399      448      480
   went at least 5                                                                                    134      120      153      141      198      206
   went at least 10                                                                                    64       60       91       56       95      108
   went at least 20                                                                                    34       34       57       14       49       59
no own-side level at the print: lows                                                                  269      238      225      266      263      295
no own-side level at the print: never printed above the low                                           124      108       98      112      129      160
no own-side level at the print: by the print, the print bail | starts                                 269      238      225      266      263      295
   went at least 1                                                                                    145      130      127      154      134      135
   a price with no lean, 1                                                                          134.5    119.0    112.5    133.0    131.5    147.5
   went at least 2                                                                                     76       76       78       79       95       88
   a price with no lean, 2                                                                           89.7     79.3     75.0     88.7     87.7     98.3
   went at least 5                                                                                     32       35       35       28       41       37
   a price with no lean, 5                                                                           44.8     39.7     37.5     44.3     43.8     49.2
   went at least 10                                                                                    10       19       18       12       20       22
   a price with no lean, 10                                                                          24.5     21.6     20.5     24.2     23.9     26.8
   went at least 20                                                                                     9       12        6        5       10       17
   a price with no lean, 20                                                                          12.8     11.3     10.7     12.7     12.5     14.0
no own-side level at the print: at the settled quote, the quote bail | starts                           0        0        0        0        0        0
   went at least 1                                                                                      0        0        0        0        0        0
   a price with no lean, 1                                                                              0        0        0        0        0        0
   went at least 2                                                                                      0        0        0        0        0        0
   a price with no lean, 2                                                                              0        0        0        0        0        0
   went at least 5                                                                                      0        0        0        0        0        0
   a price with no lean, 5                                                                              0        0        0        0        0        0
   went at least 10                                                                                     0        0        0        0        0        0
   a price with no lean, 10                                                                             0        0        0        0        0        0
   went at least 20                                                                                     0        0        0        0        0        0
   a price with no lean, 20                                                                             0        0        0        0        0        0
no own-side level at the print: at the settled quote, the print bail | starts                         269      238      225      266      263      295
   went at least 1                                                                                    211      174      174      204      186      190
   went at least 2                                                                                     86       95       91      103      109       98
   went at least 5                                                                                     36       41       40       33       48       39
   went at least 10                                                                                    11       20       18       12       21       22
   went at least 20                                                                                     9       12        8        5       11       17
no own-side quote: lows                                                                                 0        0        0        0        0        0
no own-side quote: never printed above the low                                                          0        0        0        0        0        0
no own-side quote: by the print, the print bail | starts                                                0        0        0        0        0        0
   went at least 1                                                                                      0        0        0        0        0        0
   a price with no lean, 1                                                                              0        0        0        0        0        0
   went at least 2                                                                                      0        0        0        0        0        0
   a price with no lean, 2                                                                              0        0        0        0        0        0
   went at least 5                                                                                      0        0        0        0        0        0
   a price with no lean, 5                                                                              0        0        0        0        0        0
   went at least 10                                                                                     0        0        0        0        0        0
   a price with no lean, 10                                                                             0        0        0        0        0        0
   went at least 20                                                                                     0        0        0        0        0        0
   a price with no lean, 20                                                                             0        0        0        0        0        0
no own-side quote: at the settled quote, the quote bail | starts                                        0        0        0        0        0        0
   went at least 1                                                                                      0        0        0        0        0        0
   a price with no lean, 1                                                                              0        0        0        0        0        0
   went at least 2                                                                                      0        0        0        0        0        0
   a price with no lean, 2                                                                              0        0        0        0        0        0
   went at least 5                                                                                      0        0        0        0        0        0
   a price with no lean, 5                                                                              0        0        0        0        0        0
   went at least 10                                                                                     0        0        0        0        0        0
   a price with no lean, 10                                                                             0        0        0        0        0        0
   went at least 20                                                                                     0        0        0        0        0        0
   a price with no lean, 20                                                                             0        0        0        0        0        0
no own-side quote: at the settled quote, the print bail | starts                                        0        0        0        0        0        0
   went at least 1                                                                                      0        0        0        0        0        0
   went at least 2                                                                                      0        0        0        0        0        0
   went at least 5                                                                                      0        0        0        0        0        0
   went at least 10                                                                                     0        0        0        0        0        0
   went at least 20                                                                                     0        0        0        0        0        0

THE STARTS
at_the_low: gave the start                                                                           5000     4845     5229     5343     4977     4896
at_the_low: never gave it                                                                               0        0        0        0        0        0
at_the_low: by the print, the print bail | starts                                                    5000     4845     5229     5343     4977     4896
   went at least 1                                                                                   3059     3059     3453     3453     2830     2829
   a price with no lean, 1                                                                         2500.0   2422.5   2614.5   2671.5   2488.5   2448.0
   went at least 2                                                                                   1903     1997     2210     2082     1894     1816
   a price with no lean, 2                                                                         1666.7   1615.0   1743.0   1781.0   1659.0   1632.0
   went at least 5                                                                                    820      888      987      922      895      867
   a price with no lean, 5                                                                          833.3    807.5    871.5    890.5    829.5    816.0
   went at least 10                                                                                   415      466      547      413      470      499
   a price with no lean, 10                                                                         454.5    440.5    475.4    485.7    452.5    445.1
   went at least 20                                                                                   169      256      290      118      279      267
   a price with no lean, 20                                                                         238.1    230.7    249.0    254.4    237.0    233.1
at_the_low: the quote already stood below the bail level                                             1571     1357     1380     1677     1830     1971
at_the_low: at the settled quote, the quote bail | starts                                            3429     3488     3849     3666     3147     2925
   went at least 1                                                                                   1236     1362     1626     1250     1067      989
   a price with no lean, 1                                                                         1714.7   1744.5   1924.7   1833.0   1573.8   1462.7
   went at least 2                                                                                    748      835      939      750      652      612
   a price with no lean, 2                                                                         1143.2   1163.2   1283.2   1222.0   1049.3    975.2
   went at least 5                                                                                    334      366      431      351      271      311
   a price with no lean, 5                                                                          571.6    581.7    641.6    611.0    524.7    487.6
   went at least 10                                                                                   170      202      205      170      140      182
   a price with no lean, 10                                                                         311.8    317.4    350.0    333.3    286.2    266.0
   went at least 20                                                                                    61      111      109       39       74       86
   a price with no lean, 20                                                                         163.3    166.3    183.3    174.6    149.9    139.3
at_the_low: at the settled quote, the print bail | starts                                            4813     4739     5126     5167     4815     4709
   went at least 1                                                                                   2722     2725     3082     2994     2748     2690
   went at least 2                                                                                   1666     1733     1887     1827     1762     1673
   went at least 5                                                                                    766      812      948      825      854      836
   went at least 10                                                                                   388      460      509      400      457      470
   went at least 20                                                                                   167      258      283      102      273      262
at_the_low: of them the quote already stood below the bail level                                     1384     1251     1277     1501     1668     1784
at_the_low: at the settled quote, the print bail, the quote-bail record's starts | starts            3429     3488     3849     3666     3147     2925
   went at least 1                                                                                   1852     1992     2281     1999     1735     1601
   went at least 2                                                                                   1235     1354     1466     1325     1205     1095
   went at least 5                                                                                    596      651      755      651      608      591
   went at least 10                                                                                   313      380      400      332      341      340
   went at least 20                                                                                   124      212      218       83      213      186
at_the_low: COUNTED ONCE: distinct start prints and bail levels                                      5000     4845     5229     5343     4977     4896
at_the_low: COUNTED ONCE: the most lows on one                                                          1        1        1        1        1        1
at_the_low: COUNTED ONCE: by the print, the print bail | starts                                      5000     4845     5229     5343     4977     4896
   went at least 1                                                                                   3059     3059     3453     3453     2830     2829
   a price with no lean, 1                                                                         2500.0   2422.5   2614.5   2671.5   2488.5   2448.0
   went at least 2                                                                                   1903     1997     2210     2082     1894     1816
   a price with no lean, 2                                                                         1666.7   1615.0   1743.0   1781.0   1659.0   1632.0
   went at least 5                                                                                    820      888      987      922      895      867
   a price with no lean, 5                                                                          833.3    807.5    871.5    890.5    829.5    816.0
   went at least 10                                                                                   415      466      547      413      470      499
   a price with no lean, 10                                                                         454.5    440.5    475.4    485.7    452.5    445.1
   went at least 20                                                                                   169      256      290      118      279      267
   a price with no lean, 20                                                                         238.1    230.7    249.0    254.4    237.0    233.1
at_the_low: COUNTED ONCE: the quote already stood below the bail level                               1571     1357     1380     1677     1830     1971
at_the_low: COUNTED ONCE: at the settled quote, the quote bail | starts                              3429     3488     3849     3666     3147     2925
   went at least 1                                                                                   1236     1362     1626     1250     1067      989
   a price with no lean, 1                                                                         1714.7   1744.5   1924.7   1833.0   1573.8   1462.7
   went at least 2                                                                                    748      835      939      750      652      612
   a price with no lean, 2                                                                         1143.2   1163.2   1283.2   1222.0   1049.3    975.2
   went at least 5                                                                                    334      366      431      351      271      311
   a price with no lean, 5                                                                          571.6    581.7    641.6    611.0    524.7    487.6
   went at least 10                                                                                   170      202      205      170      140      182
   a price with no lean, 10                                                                         311.8    317.4    350.0    333.3    286.2    266.0
   went at least 20                                                                                    61      111      109       39       74       86
   a price with no lean, 20                                                                         163.3    166.3    183.3    174.6    149.9    139.3
at_the_low: COUNTED ONCE: at the settled quote, the print bail | starts                              4813     4739     5126     5167     4815     4709
   went at least 1                                                                                   2722     2725     3082     2994     2748     2690
   went at least 2                                                                                   1666     1733     1887     1827     1762     1673
   went at least 5                                                                                    766      812      948      825      854      836
   went at least 10                                                                                   388      460      509      400      457      470
   went at least 20                                                                                   167      258      283      102      273      262
at_the_low: COUNTED ONCE: at the settled quote, the print bail, the quote-bail record's starts | starts     3429     3488     3849     3666     3147     2925
   went at least 1                                                                                   1852     1992     2281     1999     1735     1601
   went at least 2                                                                                   1235     1354     1466     1325     1205     1095
   went at least 5                                                                                    596      651      755      651      608      591
   went at least 10                                                                                   313      380      400      332      341      340
   went at least 20                                                                                   124      212      218       83      213      186
above: gave the start                                                                                3059     3059     3453     3453     2830     2829
above: never gave it                                                                                 1941     1786     1776     1890     2147     2067
above: by the print, the print bail | starts                                                         3059     3059     3453     3453     2830     2829
   went at least 1                                                                                   1824     1936     2153     2017     1836     1749
   a price with no lean, 1                                                                         2057.6   2056.2   2317.3   2317.4   1904.3   1901.2
   went at least 2                                                                                   1309     1418     1526     1439     1321     1273
   a price with no lean, 2                                                                         1551.6   1549.9   1744.9   1745.1   1436.3   1432.8
   went at least 5                                                                                    680      732      835      709      746      720
   a price with no lean, 5                                                                          894.1    892.5   1003.1   1003.3    827.7    824.8
   went at least 10                                                                                   345      440      508      387      427      447
   a price with no lean, 10                                                                         524.5    523.3    587.4    587.6    485.5    483.4
   went at least 20                                                                                   153      253      279      101      261      259
   a price with no lean, 20                                                                         287.3    286.5    321.2    321.4    265.8    264.6
above: the quote already stood below the bail level                                                   600      519      580      762      543      673
above: at the settled quote, the quote bail | starts                                                 2459     2540     2873     2691     2287     2156
   went at least 1                                                                                   1683     1807     2043     1738     1607     1545
   a price with no lean, 1                                                                         1259.5   1308.9   1483.2   1387.3   1189.4   1112.1
   went at least 2                                                                                   1043     1126     1209     1045     1010      977
   a price with no lean, 2                                                                          849.9    885.9   1004.7    939.3    808.7    753.0
   went at least 5                                                                                    465      515      572      478      434      490
   a price with no lean, 5                                                                          431.7    451.8    512.8    479.2    414.8    384.1
   went at least 10                                                                                   236      286      288      222      229      278
   a price with no lean, 10                                                                         237.6    249.2    283.0    264.4    229.6    211.8
   went at least 20                                                                                    90      153      152       53      130      143
   a price with no lean, 20                                                                         125.2    131.5    149.4    139.6    121.4    111.8
above: at the settled quote, the print bail | starts                                                 3058     3058     3452     3452     2830     2829
   went at least 1                                                                                   2440     2468     2776     2711     2337     2320
   went at least 2                                                                                   1574     1657     1810     1731     1636     1566
   went at least 5                                                                                    750      797      925      796      808      805
   went at least 10                                                                                   387      457      504      390      449      464
   went at least 20                                                                                   160      255      282      101      269      259
above: of them the quote already stood below the bail level                                           599      518      579      761      543      673
above: at the settled quote, the print bail, the quote-bail record's starts | starts                 2459     2540     2873     2691     2287     2156
   went at least 1                                                                                   1895     2004     2267     2025     1840     1742
   went at least 2                                                                                   1282     1371     1490     1359     1293     1214
   went at least 5                                                                                    628      681      780      666      652      648
   went at least 10                                                                                   333      399      429      334      371      388
   went at least 20                                                                                   136      224      233       84      233      212
above: COUNTED ONCE: distinct start prints and bail levels                                           3059     3059     3453     3453     2830     2829
above: COUNTED ONCE: the most lows on one                                                               1        1        1        1        1        1
above: COUNTED ONCE: by the print, the print bail | starts                                           3059     3059     3453     3453     2830     2829
   went at least 1                                                                                   1824     1936     2153     2017     1836     1749
   a price with no lean, 1                                                                         2057.6   2056.2   2317.3   2317.4   1904.3   1901.2
   went at least 2                                                                                   1309     1418     1526     1439     1321     1273
   a price with no lean, 2                                                                         1551.6   1549.9   1744.9   1745.1   1436.3   1432.8
   went at least 5                                                                                    680      732      835      709      746      720
   a price with no lean, 5                                                                          894.1    892.5   1003.1   1003.3    827.7    824.8
   went at least 10                                                                                   345      440      508      387      427      447
   a price with no lean, 10                                                                         524.5    523.3    587.4    587.6    485.5    483.4
   went at least 20                                                                                   153      253      279      101      261      259
   a price with no lean, 20                                                                         287.3    286.5    321.2    321.4    265.8    264.6
above: COUNTED ONCE: the quote already stood below the bail level                                     600      519      580      762      543      673
above: COUNTED ONCE: at the settled quote, the quote bail | starts                                   2459     2540     2873     2691     2287     2156
   went at least 1                                                                                   1683     1807     2043     1738     1607     1545
   a price with no lean, 1                                                                         1259.5   1308.9   1483.2   1387.3   1189.4   1112.1
   went at least 2                                                                                   1043     1126     1209     1045     1010      977
   a price with no lean, 2                                                                          849.9    885.9   1004.7    939.3    808.7    753.0
   went at least 5                                                                                    465      515      572      478      434      490
   a price with no lean, 5                                                                          431.7    451.8    512.8    479.2    414.8    384.1
   went at least 10                                                                                   236      286      288      222      229      278
   a price with no lean, 10                                                                         237.6    249.2    283.0    264.4    229.6    211.8
   went at least 20                                                                                    90      153      152       53      130      143
   a price with no lean, 20                                                                         125.2    131.5    149.4    139.6    121.4    111.8
above: COUNTED ONCE: at the settled quote, the print bail | starts                                   3058     3058     3452     3452     2830     2829
   went at least 1                                                                                   2440     2468     2776     2711     2337     2320
   went at least 2                                                                                   1574     1657     1810     1731     1636     1566
   went at least 5                                                                                    750      797      925      796      808      805
   went at least 10                                                                                   387      457      504      390      449      464
   went at least 20                                                                                   160      255      282      101      269      259
above: COUNTED ONCE: at the settled quote, the print bail, the quote-bail record's starts | starts     2459     2540     2873     2691     2287     2156
   went at least 1                                                                                   1895     2004     2267     2025     1840     1742
   went at least 2                                                                                   1282     1371     1490     1359     1293     1214
   went at least 5                                                                                    628      681      780      666      652      648
   went at least 10                                                                                   333      399      429      334      371      388
   went at least 20                                                                                   136      224      233       84      233      212
higher_under_the_low: gave the start                                                                 1032     1043     1224     1058     1018      959
higher_under_the_low: never gave it                                                                  3968     3802     4005     4285     3959     3937
higher_under_the_low: by the print, the print bail | starts                                          1032     1043     1224     1058     1018      959
   went at least 1                                                                                    787      879      994      866      844      795
   a price with no lean, 1                                                                          857.1    866.4   1014.7    876.2    851.3    801.2
   went at least 2                                                                                    637      736      847      740      705      693
   a price with no lean, 2                                                                          734.1    742.3    867.9    748.8    732.8    689.4
   went at least 5                                                                                    440      494      576      446      494      499
   a price with no lean, 5                                                                          515.0    521.4    607.6    523.3    519.0    488.1
   went at least 10                                                                                   265      365      373      241      330      350
   a price with no lean, 10                                                                         345.2    350.1    406.7    349.6    350.5    329.9
   went at least 20                                                                                   126      216      234       69      212      214
   a price with no lean, 20                                                                         208.6    212.0    245.5    210.6    213.1    200.9
higher_under_the_low: the quote already stood below the bail level                                      0        0        0        0        0        0
higher_under_the_low: at the settled quote, the quote bail | starts                                  1032     1043     1224     1058     1018      959
   went at least 1                                                                                    950      989     1123      972      934      904
   a price with no lean, 1                                                                          796.8    807.9    933.2    816.2    799.4    749.1
   went at least 2                                                                                    721      826      955      791      759      761
   a price with no lean, 2                                                                          652.9    664.3    761.1    668.6    662.8    619.5
   went at least 5                                                                                    431      492      592      447      468      498
   a price with no lean, 5                                                                          427.6    438.4    496.1    437.6    443.1    412.9
   went at least 10                                                                                   239      347      353      239      283      322
   a price with no lean, 10                                                                         273.4    282.4    316.8    279.6    287.7    267.9
   went at least 20                                                                                   110      201      216       57      174      203
   a price with no lean, 20                                                                         159.6    165.9    184.7    163.0    169.9    158.4
higher_under_the_low: at the settled quote, the print bail | starts                                  1032     1043     1224     1058     1018      959
   went at least 1                                                                                    956      997     1138      985      952      913
   went at least 2                                                                                    747      841      984      824      805      784
   went at least 5                                                                                    474      526      644      497      531      531
   went at least 10                                                                                   277      375      399      271      341      357
   went at least 20                                                                                   129      219      249       66      219      221
higher_under_the_low: of them the quote already stood below the bail level                              0        0        0        0        0        0
higher_under_the_low: at the settled quote, the print bail, the quote-bail record's starts | starts     1032     1043     1224     1058     1018      959
   went at least 1                                                                                    956      997     1138      985      952      913
   went at least 2                                                                                    747      841      984      824      805      784
   went at least 5                                                                                    474      526      644      497      531      531
   went at least 10                                                                                   277      375      399      271      341      357
   went at least 20                                                                                   129      219      249       66      219      221
higher_under_the_low: COUNTED ONCE: distinct start prints and bail levels                             567      600      648      556      614      622
higher_under_the_low: COUNTED ONCE: the most lows on one                                               22       15       12       20       21        9
higher_under_the_low: COUNTED ONCE: by the print, the print bail | starts                             567      600      648      556      614      622
   went at least 1                                                                                    439      500      526      449      499      511
   a price with no lean, 1                                                                          470.6    497.9    536.6    459.1    511.8    518.7
   went at least 2                                                                                    354      419      454      378      414      441
   a price with no lean, 2                                                                          402.9    426.4    458.7    391.5    439.6    445.8
   went at least 5                                                                                    250      292      309      234      282      316
   a price with no lean, 5                                                                          282.7    299.3    320.8    272.6    310.0    315.0
   went at least 10                                                                                   158      211      211      129      185      226
   a price with no lean, 10                                                                         189.6    200.9    214.5    181.6    208.7    212.6
   went at least 20                                                                                    80      121      131       37      117      139
   a price with no lean, 20                                                                         114.6    121.6    129.4    109.2    126.5    129.3
higher_under_the_low: COUNTED ONCE: the quote already stood below the bail level                        0        0        0        0        0        0
higher_under_the_low: COUNTED ONCE: at the settled quote, the quote bail | starts                     567      600      648      556      614      622
   went at least 1                                                                                    525      568      602      509      563      584
   a price with no lean, 1                                                                          436.2    462.6    492.5    425.9    479.3    484.5
   went at least 2                                                                                    398      469      504      406      451      491
   a price with no lean, 2                                                                          356.9    379.4    401.1    347.6    395.9    400.0
   went at least 5                                                                                    246      289      317      228      269      315
   a price with no lean, 5                                                                          233.4    249.5    261.1    226.3    262.9    265.9
   went at least 10                                                                                   152      197      197      126      159      210
   a price with no lean, 10                                                                         149.2    160.4    166.6    144.1    169.9    172.3
   went at least 20                                                                                    76      111      120       31      100      128
   a price with no lean, 20                                                                          87.1     94.1     97.1     83.8     99.9    101.7
higher_under_the_low: COUNTED ONCE: at the settled quote, the print bail | starts                     567      600      648      556      614      622
   went at least 1                                                                                    528      573      607      516      575      591
   went at least 2                                                                                    412      478      520      424      478      508
   went at least 5                                                                                    270      312      343      254      306      336
   went at least 10                                                                                   166      217      222      142      193      233
   went at least 20                                                                                    83      123      139       37      122      141
higher_under_the_low: COUNTED ONCE: at the settled quote, the print bail, the quote-bail record's starts | starts      567      600      648      556      614      622
   went at least 1                                                                                    528      573      607      516      575      591
   went at least 2                                                                                    412      478      520      424      478      508
   went at least 5                                                                                    270      312      343      254      306      336
   went at least 10                                                                                   166      217      222      142      193      233
   went at least 20                                                                                    83      123      139       37      122      141
higher_under_the_higher_low: gave the start                                                          1032     1043     1224     1058     1018      959
higher_under_the_higher_low: never gave it                                                           3968     3802     4005     4285     3959     3937
higher_under_the_higher_low: by the print, the print bail | starts                                   1032     1043     1224     1058     1018      959
   went at least 1                                                                                    708      807      917      780      748      732
   a price with no lean, 1                                                                          789.3    798.1    933.1    808.5    781.9    738.2
   went at least 2                                                                                    531      631      696      623      585      615
   a price with no lean, 2                                                                          640.0    647.3    754.8    655.1    635.8    601.2
   went at least 5                                                                                    346      360      444      343      370      382
   a price with no lean, 5                                                                          409.4    414.4    480.9    418.6    408.7    387.7
   went at least 10                                                                                   194      245      258      195      221      249
   a price with no lean, 10                                                                         256.4    259.7    300.2    261.9    256.8    244.3
   went at least 20                                                                                    85      145      153       51      129      161
   a price with no lean, 20                                                                         146.9    148.9    171.6    150.0    147.6    140.8
higher_under_the_higher_low: the quote already stood below the bail level                              18       27       40       19       18       18
higher_under_the_higher_low: at the settled quote, the quote bail | starts                           1014     1016     1184     1039     1000      941
   went at least 1                                                                                    902      925     1044      906      879      846
   a price with no lean, 1                                                                          647.1    660.8    743.1    671.6    657.9    616.0
   went at least 2                                                                                    603      731      814      650      652      633
   a price with no lean, 2                                                                          482.5    497.0    550.5    503.4    498.1    465.9
   went at least 5                                                                                    316      348      395      330      345      366
   a price with no lean, 5                                                                          277.4    289.2    314.1    291.1    292.3    273.6
   went at least 10                                                                                   172      204      226      181      191      210
   a price with no lean, 10                                                                         163.5    171.9    184.3    172.1    174.5    163.6
   went at least 20                                                                                    74      119      127       41      106      129
   a price with no lean, 20                                                                          90.1     95.3    101.2     94.9     97.0     91.1
higher_under_the_higher_low: at the settled quote, the print bail | starts                           1032     1043     1224     1058     1018      959
   went at least 1                                                                                    932      970     1100      948      923      879
   went at least 2                                                                                    655      791      896      726      711      713
   went at least 5                                                                                    371      395      491      379      404      423
   went at least 10                                                                                   206      254      284      214      234      256
   went at least 20                                                                                    88      148      161       51      135      163
higher_under_the_higher_low: of them the quote already stood below the bail level                      18       27       40       19       18       18
higher_under_the_higher_low: at the settled quote, the print bail, the quote-bail record's starts | starts     1014     1016     1184     1039     1000      941
   went at least 1                                                                                    916      943     1060      929      905      861
   went at least 2                                                                                    644      768      860      719      696      697
   went at least 5                                                                                    363      389      475      376      399      413
   went at least 10                                                                                   202      250      281      211      233      249
   went at least 20                                                                                    87      146      158       51      135      157
higher_under_the_higher_low: COUNTED ONCE: distinct start prints and bail levels                      526      563      596      526      583      586
higher_under_the_higher_low: COUNTED ONCE: the most lows on one                                        22       16       14       20       21        9
higher_under_the_higher_low: COUNTED ONCE: by the print, the print bail | starts                      526      563      596      526      583      586
   went at least 1                                                                                    364      427      443      386      424      435
   a price with no lean, 1                                                                          403.1    431.1    454.5    401.7    446.4    450.8
   went at least 2                                                                                    277      341      349      299      332      356
   a price with no lean, 2                                                                          327.3    349.8    367.8    325.4    362.2    367.0
   went at least 5                                                                                    183      204      225      170      206      221
   a price with no lean, 5                                                                          210.0    224.1    234.5    207.8    232.0    236.5
   went at least 10                                                                                   115      134      144       96      121      148
   a price with no lean, 10                                                                         131.9    140.5    146.4    130.0    145.4    149.0
   went at least 20                                                                                    55       76       85       25       72       94
   a price with no lean, 20                                                                          75.7     80.6     83.7     74.4     83.4     85.8
higher_under_the_higher_low: COUNTED ONCE: the quote already stood below the bail level                11       16       24       10       12       12
higher_under_the_higher_low: COUNTED ONCE: at the settled quote, the quote bail | starts              515      547      572      516      571      574
   went at least 1                                                                                    457      493      504      452      501      514
   a price with no lean, 1                                                                          329.4    353.4    362.2    331.4    372.9    376.6
   went at least 2                                                                                    306      381      384      316      368      381
   a price with no lean, 2                                                                          246.1    265.3    269.2    247.8    281.0    284.9
   went at least 5                                                                                    161      194      206      159      187      211
   a price with no lean, 5                                                                          142.0    154.1    154.2    143.1    163.8    167.2
   went at least 10                                                                                   100      111      123       84       99      128
   a price with no lean, 10                                                                          83.9     91.5     90.7     84.6     97.4     99.9
   went at least 20                                                                                    47       61       70       20       59       74
   a price with no lean, 20                                                                          46.4     50.7     49.9     46.7     53.9     55.6
higher_under_the_higher_low: COUNTED ONCE: at the settled quote, the print bail | starts              526      563      596      526      583      586
   went at least 1                                                                                    474      521      537      472      528      536
   went at least 2                                                                                    337      421      430      353      405      432
   went at least 5                                                                                    197      225      250      184      225      244
   went at least 10                                                                                   122      138      153      102      128      154
   went at least 20                                                                                    58       77       88       26       76       95
higher_under_the_higher_low: COUNTED ONCE: at the settled quote, the print bail, the quote-bail record's starts | starts      515      547      572      516      571      574
   went at least 1                                                                                    464      505      513      462      516      524
   went at least 2                                                                                    330      407      408      348      396      421
   went at least 5                                                                                    192      222      239      183      221      238
   went at least 10                                                                                   120      136      150      101      127      150
   went at least 20                                                                                    57       76       85       26       76       92
back: gave the start                                                                                 4862     4692     5024     5157     4801     4766
back: never gave it                                                                                   138      153      205      186      176      130
back: by the print, the print bail | starts                                                          4862     4692     5024     5157     4801     4766
   went at least 1                                                                                   3194     3242     3547     3350     3450     3335
   a price with no lean, 1                                                                         3531.9   3421.5   3635.0   3730.2   3555.2   3518.6
   went at least 2                                                                                   2465     2546     2764     2575     2685     2699
   a price with no lean, 2                                                                         2810.1   2730.2   2882.7   2960.6   2868.5   2833.5
   went at least 5                                                                                   1388     1621     1788     1473     1647     1719
   a price with no lean, 5                                                                         1789.1   1748.2   1820.5   1876.6   1877.2   1847.4
   went at least 10                                                                                   758     1149     1151      847     1053     1226
   a price with no lean, 10                                                                        1145.8   1125.5   1153.3   1195.3   1234.5   1209.5
   went at least 20                                                                                   372      713      800      245      633      776
   a price with no lean, 20                                                                         683.8    675.4    677.7    707.0    758.5    738.2
back: the quote already stood below the bail level                                                    598      488      503      637      619      589
back: at the settled quote, the quote bail | starts                                                  4264     4204     4521     4520     4182     4177
   went at least 1                                                                                   3255     3335     3540     3406     3391     3355
   a price with no lean, 1                                                                         2569.8   2572.8   2730.8   2721.4   2653.6   2631.7
   went at least 2                                                                                   2271     2377     2556     2306     2431     2558
   a price with no lean, 2                                                                         1915.6   1933.5   2031.5   2028.4   2036.6   2012.9
   went at least 5                                                                                   1176     1411     1499     1211     1373     1536
   a price with no lean, 5                                                                         1151.3   1175.8   1207.8   1217.4   1283.3   1260.7
   went at least 10                                                                                   638      890      927      618      837     1014
   a price with no lean, 10                                                                         727.0    748.3    749.3    764.5    842.1    821.5
   went at least 20                                                                                   319      556      649      153      496      623
   a price with no lean, 20                                                                         435.6    451.2    437.5    452.3    524.3    506.3
back: at the settled quote, the print bail | starts                                                  4862     4690     5020     5156     4801     4766
   went at least 1                                                                                   4112     3965     4260     4307     4218     4075
   went at least 2                                                                                   2955     2903     3168     3015     3213     3157
   went at least 5                                                                                   1532     1759     1921     1609     1802     1881
   went at least 10                                                                                   816     1171     1169      861     1117     1279
   went at least 20                                                                                   415      720      815      242      648      771
back: of them the quote already stood below the bail level                                            598      486      499      636      619      589
back: at the settled quote, the print bail, the quote-bail record's starts | starts                  4264     4204     4521     4520     4182     4177
   went at least 1                                                                                   3549     3540     3811     3730     3648     3568
   went at least 2                                                                                   2612     2634     2867     2716     2805     2846
   went at least 5                                                                                   1398     1641     1758     1509     1629     1750
   went at least 10                                                                                   756     1091     1098      830     1027     1209
   went at least 20                                                                                   381      671      771      225      621      718
back: COUNTED ONCE: distinct start prints and bail levels                                            1897     1833     1815     1882     2142     2101
back: COUNTED ONCE: the most lows on one                                                               29       34       18       27       34       18
back: COUNTED ONCE: by the print, the print bail | starts                                            1897     1833     1815     1882     2142     2101
   went at least 1                                                                                   1293     1306     1292     1270     1544     1484
   a price with no lean, 1                                                                         1390.5   1342.7   1315.5   1363.4   1591.7   1550.4
   went at least 2                                                                                    992     1039     1005      956     1215     1185
   a price with no lean, 2                                                                         1113.9   1074.9   1044.9   1082.7   1287.4   1248.0
   went at least 5                                                                                    564      672      659      519      751      776
   a price with no lean, 5                                                                          719.0    692.4    662.0    686.2    846.0    813.1
   went at least 10                                                                                   315      468      443      284      475      550
   a price with no lean, 10                                                                         466.6    447.8    420.7    436.6    558.0    532.0
   went at least 20                                                                                   160      288      315       83      284      349
   a price with no lean, 20                                                                         282.4    269.6    248.0    257.8    343.5    324.6
back: COUNTED ONCE: the quote already stood below the bail level                                      234      201      197      230      244      282
back: COUNTED ONCE: at the settled quote, the quote bail | starts                                    1663     1632     1618     1652     1898     1819
   went at least 1                                                                                   1319     1330     1298     1271     1529     1468
   a price with no lean, 1                                                                         1024.3   1012.0    984.5   1001.7   1211.0   1152.1
   went at least 2                                                                                    932      963      927      885     1103     1112
   a price with no lean, 2                                                                          773.7    766.0    735.7    748.2    932.2    882.9
   went at least 5                                                                                    471      566      557      441      616      686
   a price with no lean, 5                                                                          475.6    470.6    440.6    449.1    589.7    554.0
   went at least 10                                                                                   260      376      343      214      379      454
   a price with no lean, 10                                                                         305.8    301.3    274.9    281.3    387.6    361.3
   went at least 20                                                                                   136      234      245       55      227      283
   a price with no lean, 20                                                                         186.5    182.2    161.3    166.0    241.2    222.8
back: COUNTED ONCE: at the settled quote, the print bail | starts                                    1897     1832     1814     1881     2142     2101
   went at least 1                                                                                   1638     1580     1556     1597     1864     1805
   went at least 2                                                                                   1183     1184     1165     1141     1424     1384
   went at least 5                                                                                    621      718      712      578      817      841
   went at least 10                                                                                   332      479      443      288      506      567
   went at least 20                                                                                   174      291      316       82      296      349
back: COUNTED ONCE: at the settled quote, the print bail, the quote-bail record's starts | starts     1663     1632     1618     1652     1898     1819
   went at least 1                                                                                   1420     1401     1383     1392     1641     1561
   went at least 2                                                                                   1053     1063     1044     1027     1267     1234
   went at least 5                                                                                    564      663      654      535      741      777
   went at least 10                                                                                   308      449      416      274      465      533
   went at least 20                                                                                   160      274      297       75      280      326

THE PIECES OF STEP 3'S FIRST LOOK, COUNTED AGAIN
1_the_size_at_the_best_quote_under_the_low | the least third: lows                                   1666     1615     1743     1781     1659     1632
   went no further by the print                                                                       819      769      732      788      814      747
   went no further by the print, in 100                                                                49       48       42       44       49       46
   by the print, the print bail | starts                                                             1666     1615     1743     1781     1659     1632
   went at least 1                                                                                    847      846     1011      993      845      885
   a price with no lean, 1                                                                          833.0    807.5    871.5    890.5    829.5    816.0
   went at least 2                                                                                    532      560      627      572      568      544
   a price with no lean, 2                                                                          555.3    538.3    581.0    593.7    553.0    544.0
   went at least 5                                                                                    231      263      303      250      281      243
   a price with no lean, 5                                                                          277.7    269.2    290.5    296.8    276.5    272.0
   went at least 10                                                                                   107      148      181      115      142      119
   a price with no lean, 10                                                                         151.5    146.8    158.5    161.9    150.8    148.4
   went at least 20                                                                                    54       87      101       38       83       62
   a price with no lean, 20                                                                          79.3     76.9     83.0     84.8     79.0     77.7
   at the settled quote, the quote bail | starts                                                      730      760      854      856      676      583
   went at least 1                                                                                    198      216      245      208      191      147
   a price with no lean, 1                                                                          365.2    380.3    427.0    428.0    338.3    291.5
   went at least 2                                                                                    125      129      153      113      117       93
   a price with no lean, 2                                                                          243.5    253.7    284.7    285.3    225.7    194.3
   went at least 5                                                                                     50       70       70       44       50       41
   a price with no lean, 5                                                                          121.8    126.9    142.3    142.7    112.9     97.2
   went at least 10                                                                                    24       42       38       26       29       18
   a price with no lean, 10                                                                          66.4     69.3     77.6     77.8     61.6     53.0
   went at least 20                                                                                    12       27       23       10       15       10
   a price with no lean, 20                                                                          34.8     36.3     40.7     40.8     32.3     27.8
1_the_size_at_the_best_quote_under_the_low | the middle third: lows                                  1667     1615     1743     1781     1659     1632
   went no further by the print                                                                       642      578      601      627      728      703
   went no further by the print, in 100                                                                39       36       34       35       44       43
   by the print, the print bail | starts                                                             1667     1615     1743     1781     1659     1632
   went at least 1                                                                                   1025     1037     1142     1154      931      929
   a price with no lean, 1                                                                          833.5    807.5    871.5    890.5    829.5    816.0
   went at least 2                                                                                    616      683      762      694      654      608
   a price with no lean, 2                                                                          555.7    538.3    581.0    593.7    553.0    544.0
   went at least 5                                                                                    265      304      366      288      304      310
   a price with no lean, 5                                                                          277.8    269.2    290.5    296.8    276.5    272.0
   went at least 10                                                                                   124      168      205      127      154      200
   a price with no lean, 10                                                                         151.5    146.8    158.5    161.9    150.8    148.4
   went at least 20                                                                                    58       97      112       37       91      116
   a price with no lean, 20                                                                          79.4     76.9     83.0     84.8     79.0     77.7
   at the settled quote, the quote bail | starts                                                     1266     1276     1411     1347     1133     1038
   went at least 1                                                                                    391      459      543      418      357      329
   a price with no lean, 1                                                                          633.0    638.2    705.7    673.5    566.5    519.0
   went at least 2                                                                                    228      268      336      265      220      207
   a price with no lean, 2                                                                          422.0    425.5    470.5    449.0    377.7    346.0
   went at least 5                                                                                     94      126      176      121       93      113
   a price with no lean, 5                                                                          211.0    212.8    235.3    224.5    188.8    173.0
   went at least 10                                                                                    44       76       81       61       47       78
   a price with no lean, 10                                                                         115.1    116.1    128.3    122.5    103.0     94.4
   went at least 20                                                                                    22       44       49       15       28       40
   a price with no lean, 20                                                                          60.3     60.8     67.2     64.1     54.0     49.4
1_the_size_at_the_best_quote_under_the_low | the most third: lows                                    1667     1615     1743     1781     1659     1632
   went no further by the print                                                                       480      439      443      475      605      617
   went no further by the print, in 100                                                                29       27       25       27       36       38
   by the print, the print bail | starts                                                             1667     1615     1743     1781     1659     1632
   went at least 1                                                                                   1187     1176     1300     1306     1054     1015
   a price with no lean, 1                                                                          833.5    807.5    871.5    890.5    829.5    816.0
   went at least 2                                                                                    755      754      821      816      672      664
   a price with no lean, 2                                                                          555.7    538.3    581.0    593.7    553.0    544.0
   went at least 5                                                                                    324      321      318      384      310      314
   a price with no lean, 5                                                                          277.8    269.2    290.5    296.8    276.5    272.0
   went at least 10                                                                                   184      150      161      171      174      180
   a price with no lean, 10                                                                         151.5    146.8    158.5    161.9    150.8    148.4
   went at least 20                                                                                    57       72       77       43      105       89
   a price with no lean, 20                                                                          79.4     76.9     83.0     84.8     79.0     77.7
   at the settled quote, the quote bail | starts                                                     1433     1452     1584     1463     1338     1304
   went at least 1                                                                                    647      687      838      624      519      513
   a price with no lean, 1                                                                          716.5    726.0    792.0    731.5    669.0    652.2
   went at least 2                                                                                    395      438      450      372      315      312
   a price with no lean, 2                                                                          477.7    484.0    528.0    487.7    446.0    434.8
   went at least 5                                                                                    190      170      185      186      128      157
   a price with no lean, 5                                                                          238.8    242.0    264.0    243.8    223.0    217.5
   went at least 10                                                                                   102       84       86       83       64       86
   a price with no lean, 10                                                                         130.3    132.0    144.0    133.0    121.6    118.6
   went at least 20                                                                                    27       40       37       14       31       36
   a price with no lean, 20                                                                          68.2     69.1     75.4     69.7     63.7     62.1
2_the_seconds_of_the_way_in | the least third: lows                                                  1666     1615     1743     1781     1659     1632
   went no further by the print                                                                       524      470      467      524      594      595
   went no further by the print, in 100                                                                31       29       27       29       36       36
   by the print, the print bail | starts                                                             1666     1615     1743     1781     1659     1632
   went at least 1                                                                                   1142     1145     1276     1257     1065     1037
   a price with no lean, 1                                                                          833.0    807.5    871.5    890.5    829.5    816.0
   went at least 2                                                                                    703      722      797      731      706      657
   a price with no lean, 2                                                                          555.3    538.3    581.0    593.7    553.0    544.0
   went at least 5                                                                                    303      326      354      324      337      291
   a price with no lean, 5                                                                          277.7    269.2    290.5    296.8    276.5    272.0
   went at least 10                                                                                   164      170      196      130      173      150
   a price with no lean, 10                                                                         151.5    146.8    158.5    161.9    150.8    148.4
   went at least 20                                                                                    62      102      100       39      112       80
   a price with no lean, 20                                                                          79.3     76.9     83.0     84.8     79.0     77.7
   at the settled quote, the quote bail | starts                                                     1176     1217     1311     1186     1105      932
   went at least 1                                                                                    486      558      615      452      467      335
   a price with no lean, 1                                                                          588.0    608.5    655.7    593.0    552.7    466.2
   went at least 2                                                                                    293      347      350      271      282      195
   a price with no lean, 2                                                                          392.0    405.7    437.2    395.3    368.5    310.8
   went at least 5                                                                                    140      162      161      137      122       91
   a price with no lean, 5                                                                          196.0    202.8    218.6    197.7    184.3    155.5
   went at least 10                                                                                    83       90       66       55       68       46
   a price with no lean, 10                                                                         106.9    110.6    119.3    107.8    100.5     84.8
   went at least 20                                                                                    27       53       32       16       43       24
   a price with no lean, 20                                                                          56.0     58.0     62.5     56.5     52.7     44.4
2_the_seconds_of_the_way_in | the middle third: lows                                                 1667     1615     1743     1781     1659     1632
   went no further by the print                                                                       693      640      604      671      751      729
   went no further by the print, in 100                                                                42       40       35       38       45       45
   by the print, the print bail | starts                                                             1667     1615     1743     1781     1659     1632
   went at least 1                                                                                    974      975     1139     1110      908      903
   a price with no lean, 1                                                                          833.5    807.5    871.5    890.5    829.5    816.0
   went at least 2                                                                                    590      639      720      653      598      580
   a price with no lean, 2                                                                          555.7    538.3    581.0    593.7    553.0    544.0
   went at least 5                                                                                    251      258      302      285      283      297
   a price with no lean, 5                                                                          277.8    269.2    290.5    296.8    276.5    272.0
   went at least 10                                                                                   131      119      164      159      148      181
   a price with no lean, 10                                                                         151.5    146.8    158.5    161.9    150.8    148.4
   went at least 20                                                                                    47       66       84       43       83       98
   a price with no lean, 20                                                                          79.4     76.9     83.0     84.8     79.0     77.7
   at the settled quote, the quote bail | starts                                                     1159     1205     1296     1214     1025     1021
   went at least 1                                                                                    373      425      544      360      302      331
   a price with no lean, 1                                                                          579.5    602.8    648.0    607.0    512.5    510.5
   went at least 2                                                                                    226      258      309      213      186      200
   a price with no lean, 2                                                                          386.3    402.0    432.0    404.7    341.7    340.3
   went at least 5                                                                                     99      104      138       99       71      110
   a price with no lean, 5                                                                          193.2    201.1    216.0    202.3    170.8    170.2
   went at least 10                                                                                    43       56       64       60       31       71
   a price with no lean, 10                                                                         105.4    109.7    117.8    110.4     93.2     92.8
   went at least 20                                                                                    10       28       33       11       10       29
   a price with no lean, 20                                                                          55.2     57.5     61.7     57.8     48.8     48.6
2_the_seconds_of_the_way_in | the most third: lows                                                   1667     1615     1743     1781     1659     1632
   went no further by the print                                                                       724      676      705      695      802      743
   went no further by the print, in 100                                                                43       42       40       39       48       46
   by the print, the print bail | starts                                                             1667     1615     1743     1781     1659     1632
   went at least 1                                                                                    943      939     1038     1086      857      889
   a price with no lean, 1                                                                          833.5    807.5    871.5    890.5    829.5    816.0
   went at least 2                                                                                    610      636      693      698      590      579
   a price with no lean, 2                                                                          555.7    538.3    581.0    593.7    553.0    544.0
   went at least 5                                                                                    266      304      331      313      275      279
   a price with no lean, 5                                                                          277.8    269.2    290.5    296.8    276.5    272.0
   went at least 10                                                                                   120      177      187      124      149      168
   a price with no lean, 10                                                                         151.5    146.8    158.5    161.9    150.8    148.4
   went at least 20                                                                                    60       88      106       36       84       89
   a price with no lean, 20                                                                          79.4     76.9     83.0     84.8     79.0     77.7
   at the settled quote, the quote bail | starts                                                     1094     1066     1242     1266     1017      972
   went at least 1                                                                                    377      379      467      438      298      323
   a price with no lean, 1                                                                          547.2    533.2    621.0    633.0    508.7    486.0
   went at least 2                                                                                    229      230      280      266      184      217
   a price with no lean, 2                                                                          364.8    355.5    414.0    422.0    339.2    324.0
   went at least 5                                                                                     95      100      132      115       78      110
   a price with no lean, 5                                                                          182.5    177.8    207.0    211.0    169.6    162.0
   went at least 10                                                                                    44       56       75       55       41       65
   a price with no lean, 10                                                                          99.5     97.0    112.9    115.1     92.5     88.4
   went at least 20                                                                                    24       30       44       12       21       33
   a price with no lean, 20                                                                          52.1     50.8     59.1     60.3     48.5     46.3
3_stacked | both lines on the low's side and the larger size under it: lows                           676      749      928      677      741      548
   went no further by the print                                                                       208      188      230      209      240      173
   went no further by the print, in 100                                                                31       25       25       31       32       32
   by the print, the print bail | starts                                                              676      749      928      677      741      548
   went at least 1                                                                                    468      561      698      468      501      375
   a price with no lean, 1                                                                          338.0    374.5    464.0    338.5    370.5    274.0
   went at least 2                                                                                    306      372      470      295      351      256
   a price with no lean, 2                                                                          225.3    249.7    309.3    225.7    247.0    182.7
   went at least 5                                                                                    139      176      195      149      175      120
   a price with no lean, 5                                                                          112.7    124.8    154.7    112.8    123.5     91.3
   went at least 10                                                                                    82       86      103       74       88       68
   a price with no lean, 10                                                                          61.5     68.1     84.4     61.5     67.4     49.8
   went at least 20                                                                                    38       48       56       19       56       46
   a price with no lean, 20                                                                          32.2     35.7     44.2     32.2     35.3     26.1
   at the settled quote, the quote bail | starts                                                      531      618      778      521      564      398
   went at least 1                                                                                    228      312      376      200      240      162
   a price with no lean, 1                                                                          265.5    309.2    389.0    260.5    282.2    199.0
   went at least 2                                                                                    137      194      213      110      158       98
   a price with no lean, 2                                                                          177.0    206.2    259.3    173.7    188.2    132.7
   went at least 5                                                                                     65       94       93       61       69       52
   a price with no lean, 5                                                                           88.5    103.1    129.7     86.8     94.1     66.3
   went at least 10                                                                                    41       47       46       30       34       25
   a price with no lean, 10                                                                          48.3     56.3     70.7     47.4     51.3     36.2
   went at least 20                                                                                    17       25       19        5       18       16
   a price with no lean, 20                                                                          25.3     29.5     37.0     24.8     26.9     19.0
3_stacked | both lines against the low and the larger size ahead of it: lows                         1195     1048      971     1301      986     1192
   went no further by the print                                                                       545      475      423      499      462      592
   went no further by the print, in 100                                                                46       45       44       38       47       50
   by the print, the print bail | starts                                                             1195     1048      971     1301      986     1192
   went at least 1                                                                                    650      573      548      802      524      600
   a price with no lean, 1                                                                          597.5    524.0    485.5    650.5    493.0    596.0
   went at least 2                                                                                    376      380      331      446      338      362
   a price with no lean, 2                                                                          398.3    349.3    323.7    433.7    328.7    397.3
   went at least 5                                                                                    165      165      154      175      159      189
   a price with no lean, 5                                                                          199.2    174.7    161.8    216.8    164.3    198.7
   went at least 10                                                                                    69       91       90       74       69      102
   a price with no lean, 10                                                                         108.6     95.3     88.3    118.3     89.6    108.4
   went at least 20                                                                                    30       45       46       23       53       53
   a price with no lean, 20                                                                          56.9     49.9     46.2     62.0     47.0     56.8
   at the settled quote, the quote bail | starts                                                      701      645      583      796      539      557
   went at least 1                                                                                    198      196      198      233      175      159
   a price with no lean, 1                                                                          350.5    322.5    291.5    398.0    269.5    278.5
   went at least 2                                                                                    116      120      126      144      104       93
   a price with no lean, 2                                                                          233.7    215.0    194.3    265.3    179.7    185.7
   went at least 5                                                                                     51       54       50       66       38       46
   a price with no lean, 5                                                                          116.8    107.5     97.2    132.7     89.8     92.8
   went at least 10                                                                                    20       29       24       33       18       25
   a price with no lean, 10                                                                          63.7     58.6     53.0     72.4     49.0     50.6
   went at least 20                                                                                     9       14       13       11       14       13
   a price with no lean, 20                                                                          33.4     30.7     27.8     37.9     25.7     26.5
```

### H. The whole counts of the natural gas look-ahead (entry D-08; three research trade days)

From the receipts `LOOK-AHEAD-<trade day>.json` of `afterwards/look-ahead/` in the daily files (Markets `root/look_ahead.py` at `9a114ad`), each figure taken by a
script, none typed. Each trade day its own: 2023-10-02 | 2023-10-03 | 2023-10-17. For every kind of move and way, every reading: where it stood just before the move
(with / against / no reading); since when, of those with and of those against (seconds, a tenth / half / nine tenths of them under); and AT EVERY DISTANCE READ the
count WITH LESS AGAINST before the move and after it, each followed by the lowest and the highest of its 20 slid counts in brackets. The distances are grouped only
to be read; no distance is a start, a hold or an exit. A count outside its brackets is said by its side only: it is not a verdict and names no cause.

#### bid up (moves 8,658 | 9,418 | 9,844)

- size_at_the_best_quote: just before 4,862/3,221/575 | 5,419/3,444/555 | 5,335/3,775/734; since, with 0.00048/0.0134/5.16 | 0.000531/0.0202/5.61 | 0.000416/0.00925/3.76; since, against 0.000185/0.00586/4.7 | 0.000265/0.0141/7.56 | 0.000178/0.0072/4.62
  - 0.0001 s: before 1664 [-850..1096] | 1989 [-1848..1314] | 1573 [-1368..1369]; after -8190 [-849..1095] | -8952 [-1848..1311] | -9175 [-1366..1369]
  - 0.0002 s: before 1983 [-850..1097] | 2139 [-1848..1315] | 1906 [-1368..1369]; after -7977 [-849..1095] | -8694 [-1849..1311] | -8887 [-1366..1369]
  - 0.0005 s: before 2016 [-849..1097] | 2143 [-1846..1316] | 1777 [-1366..1369]; after -7387 [-849..1095] | -7881 [-1851..1312] | -8189 [-1364..1369]
  - 0.001 s: before 1976 [-848..1096] | 2007 [-1848..1317] | 1643 [-1366..1369]; after -6616 [-848..1096] | -7000 [-1853..1313] | -7294 [-1365..1369]
  - 0.002 s: before 1738 [-846..1094] | 1856 [-1850..1316] | 1285 [-1362..1369]; after -5599 [-847..1091] | -5978 [-1853..1318] | -6161 [-1366..1368]
  - 0.005 s: before 1444 [-837..1099] | 1530 [-1849..1324] | 836 [-1362..1367]; after -4217 [-848..1094] | -4712 [-1856..1323] | -4550 [-1366..1371]
  - 0.01 s: before 1026 [-824..1106] | 1272 [-1851..1312] | 387 [-1360..1369]; after -3099 [-841..1099] | -3649 [-1859..1320] | -3465 [-1367..1377]
  - 0.02 s: before 819 [-826..1104] | 1225 [-1867..1306] | 20 [-1361..1369]; after -2316 [-837..1080] | -2808 [-1852..1329] | -2682 [-1389..1374]
  - 0.05 s: before 598 [-841..1122] | 1154 [-1861..1309] | -181 [-1360..1376]; after -1987 [-828..1070] | -2335 [-1866..1324] | -2415 [-1397..1364]
  - 0.1 s: before 427 [-814..1102] | 1185 [-1870..1287] | -583 [-1380..1370]; after -1689 [-814..1064] | -2059 [-1852..1305] | -1939 [-1371..1369]
  - 0.2 s: before 338 [-811..1090] | 1134 [-1846..1303] | -773 [-1351..1375]; after -1493 [-809..1046] | -1839 [-1849..1281] | -1714 [-1287..1376]
  - 0.5 s: before 349 [-896..1076] | 880 [-1915..1260] | -775 [-1269..1358]; after -1201 [-778..1048] | -1423 [-1915..1226] | -1505 [-1192..1371]
  - 1 s: before 239 [-775..1027] | 767 [-1882..1305] | -948 [-1234..1386]; after -847 [-732..1039] | -882 [-1905..1281] | -1299 [-1154..1401]
  - 2 s: before 273 [-815..1028] | 806 [-1937..1229] | -1208 [-1262..1442]; after -569 [-635..1016] | -435 [-1935..1219] | -1204 [-1144..1408]
  - 5 s: before 37 [-658..1043] | 693 [-1892..1201] | -1151 [-1297..1369]; after 162 [-963..964] | 15 [-1717..1299] | -1137 [-1218..1515]
  - 10 s: before 163 [-772..963] | 706 [-1900..1331] | -1184 [-1269..1353]; after -155 [-720..1002] | 123 [-1647..1220] | -994 [-1242..1503]
  - 20 s: before 111 [-685..900] | 728 [-1871..1300] | -1183 [-1197..1490]; after 81 [-811..1106] | 448 [-1780..1573] | -687 [-1158..1328]
  - 30 s: before 129 [-910..1049] | 354 [-1905..1182] | -1376 [-1311..1473]; after 53 [-764..957] | 657 [-1813..1757] | -847 [-1330..1414]
  - 60 s: before 301 [-649..989] | 775 [-1772..1486] | -1095 [-1137..1611]; after 340 [-718..1109] | 434 [-2175..1461] | -862 [-1197..1388]
  - 120 s: before 17 [-549..973] | 599 [-2091..1687] | -1044 [-1243..1324]; after 496 [-637..1131] | 473 [-2036..1559] | -914 [-1177..1332]
  - 300 s: before 298 [-707..1193] | 829 [-2333..1932] | -1209 [-1104..1539]; after -64 [-815..1050] | 609 [-2383..1671] | -782 [-1522..1613]
  - 600 s: before -79 [-478..1275] | 609 [-1987..1766] | -767 [-1083..1228]; after 135 [-538..972] | 555 [-2379..1941] | -788 [-1125..1313]
  - 1800 s: before 80 [-730..1061] | 632 [-2424..1266] | -1078 [-1214..1507]; after -425 [-654..977] | 451 [-2429..1415] | -1170 [-1383..1334]
- size_of_the_best_2_levels: just before 5,068/3,219/371 | 5,179/3,870/369 | 5,785/3,677/382; since, with 0.000743/0.0512/10.2 | 0.00079/0.0749/12.1 | 0.000681/0.0339/8.56; since, against 0.000226/0.017/10.8 | 0.000358/0.0939/21.5 | 0.000295/0.0375/10.8
  - 0.0001 s: before 1853 [-570..938] | 1334 [-3796..1999] | 2093 [-633..2156]; after -6531 [-570..940] | -7070 [-3796..1997] | -6958 [-635..2156]
  - 0.0002 s: before 2142 [-570..938] | 1506 [-3796..1999] | 2305 [-633..2156]; after -6319 [-570..940] | -6820 [-3796..1997] | -6707 [-634..2156]
  - 0.0005 s: before 2224 [-570..938] | 1525 [-3794..1997] | 2195 [-633..2156]; after -5685 [-572..940] | -6121 [-3796..1995] | -5994 [-635..2156]
  - 0.001 s: before 2209 [-571..937] | 1548 [-3793..1997] | 2041 [-631..2156]; after -4982 [-570..939] | -5385 [-3796..1997] | -5211 [-639..2156]
  - 0.002 s: before 2015 [-571..939] | 1436 [-3793..1994] | 1825 [-636..2156]; after -4044 [-574..942] | -4527 [-3796..1995] | -4190 [-640..2156]
  - 0.005 s: before 1736 [-563..936] | 1222 [-3787..1998] | 1451 [-634..2154]; after -2641 [-569..954] | -3130 [-3797..1989] | -2680 [-638..2155]
  - 0.01 s: before 1359 [-570..936] | 1065 [-3783..2000] | 1095 [-651..2154]; after -1558 [-572..961] | -2113 [-3803..1990] | -1591 [-632..2158]
  - 0.02 s: before 1220 [-578..937] | 1024 [-3788..2004] | 794 [-663..2154]; after -821 [-582..949] | -1305 [-3808..1998] | -887 [-641..2152]
  - 0.05 s: before 1104 [-566..924] | 918 [-3792..2011] | 532 [-671..2146]; after -529 [-586..959] | -1097 [-3815..2000] | -532 [-652..2147]
  - 0.1 s: before 1114 [-558..922] | 877 [-3796..2016] | 264 [-667..2148]; after -444 [-561..953] | -933 [-3808..2007] | -242 [-640..2150]
  - 0.2 s: before 1117 [-582..907] | 843 [-3817..2003] | 118 [-697..2180]; after -262 [-563..941] | -796 [-3807..2012] | 8 [-596..2145]
  - 0.5 s: before 994 [-563..893] | 651 [-3793..1973] | -122 [-669..2202]; after 29 [-535..937] | -619 [-3849..2017] | 24 [-536..2123]
  - 1 s: before 1056 [-546..974] | 604 [-3859..1939] | -286 [-592..2254]; after 234 [-529..933] | -289 [-3826..1990] | 155 [-546..2136]
  - 2 s: before 816 [-561..1018] | 633 [-3863..1916] | -473 [-575..2241]; after 286 [-640..898] | -39 [-3792..1966] | 367 [-363..2134]
  - 5 s: before 654 [-508..951] | 339 [-3886..1836] | -190 [-511..2119]; after 415 [-680..1019] | 62 [-3747..2071] | -94 [-425..2253]
  - 10 s: before 517 [-499..963] | 764 [-3899..1874] | -331 [-561..2092]; after 115 [-616..970] | 262 [-3653..1859] | 29 [-366..2152]
  - 20 s: before 505 [-522..974] | 320 [-3791..1761] | -248 [-499..2194]; after 474 [-662..1155] | 47 [-3634..2046] | -106 [-581..2055]
  - 30 s: before 610 [-599..1150] | -11 [-3643..1882] | -416 [-566..2169]; after 551 [-616..1085] | 44 [-3624..2201] | -303 [-845..2039]
  - 60 s: before 744 [-423..1045] | 270 [-3551..1940] | -103 [-666..2270]; after 826 [-644..1221] | 201 [-3723..2147] | -190 [-566..2055]
  - 120 s: before 678 [-530..1244] | 208 [-3557..2162] | -212 [-664..2076]; after 612 [-673..1137] | 91 [-3683..2136] | -53 [-379..1933]
  - 300 s: before 555 [-516..1288] | 205 [-3339..2107] | -38 [-657..1956]; after 152 [-781..980] | 376 [-3703..2290] | 449 [-639..1969]
  - 600 s: before 362 [-421..1318] | 277 [-3563..2421] | 224 [-478..1790]; after 579 [-587..1087] | 131 [-3903..2352] | 34 [-432..1900]
  - 1800 s: before 686 [-575..1262] | 379 [-3694..2256] | -54 [-824..1939]; after -190 [-455..1217] | 204 [-3447..2054] | -378 [-671..1776]
- size_of_the_best_3_levels: just before 5,059/3,395/204 | 4,789/4,384/245 | 6,157/3,432/255; since, with 0.000839/0.173/17.7 | 0.000953/0.171/20 | 0.000976/0.122/15.2; since, against 0.000226/0.0272/13.9 | 0.000377/0.312/34.7 | 0.000315/0.0592/14.3
  - 0.0001 s: before 1698 [-296..1222] | 450 [-3060..2955] | 2728 [46..2551]; after -5547 [-296..1220] | -6166 [-3060..2955] | -5461 [47..2551]
  - 0.0002 s: before 1998 [-296..1224] | 688 [-3060..2955] | 2905 [48..2551]; after -5365 [-296..1218] | -5962 [-3060..2955] | -5197 [47..2551]
  - 0.0005 s: before 2082 [-297..1226] | 797 [-3058..2955] | 2855 [46..2551]; after -4822 [-296..1219] | -5332 [-3060..2956] | -4590 [52..2551]
  - 0.001 s: before 2111 [-297..1226] | 856 [-3058..2953] | 2767 [39..2551]; after -4272 [-296..1220] | -4737 [-3060..2957] | -3899 [49..2551]
  - 0.002 s: before 2040 [-295..1221] | 794 [-3061..2949] | 2598 [47..2551]; after -3492 [-295..1213] | -4058 [-3059..2957] | -2991 [52..2551]
  - 0.005 s: before 1829 [-294..1223] | 607 [-3064..2956] | 2381 [52..2552]; after -2076 [-291..1210] | -2867 [-3058..2955] | -1606 [56..2551]
  - 0.01 s: before 1555 [-292..1225] | 470 [-3063..2950] | 2155 [45..2552]; after -910 [-291..1214] | -1953 [-3057..2955] | -406 [63..2558]
  - 0.02 s: before 1473 [-288..1218] | 443 [-3062..2957] | 1853 [41..2552]; after -185 [-295..1201] | -1292 [-3057..2955] | 250 [60..2558]
  - 0.05 s: before 1440 [-286..1216] | 342 [-3063..2965] | 1667 [29..2545]; after 92 [-292..1214] | -1075 [-3062..2956] | 684 [47..2551]
  - 0.1 s: before 1525 [-295..1207] | 318 [-3056..2928] | 1581 [-6..2540]; after 393 [-273..1215] | -966 [-3054..2936] | 923 [44..2564]
  - 0.2 s: before 1517 [-293..1198] | 233 [-3052..2917] | 1589 [-12..2542]; after 443 [-270..1234] | -945 [-3062..2944] | 1114 [19..2546]
  - 0.5 s: before 1422 [-289..1239] | 133 [-3048..2927] | 1476 [-40..2517]; after 660 [-232..1214] | -769 [-3094..2891] | 1337 [-47..2513]
  - 1 s: before 1445 [-269..1324] | 44 [-3098..2925] | 1198 [-14..2570]; after 729 [-233..1262] | -500 [-3074..2884] | 1429 [26..2536]
  - 2 s: before 1297 [-266..1278] | 69 [-3128..3138] | 1161 [100..2601]; after 827 [-273..1370] | -403 [-3053..2943] | 1631 [26..2527]
  - 5 s: before 1151 [-185..1290] | -133 [-3090..2974] | 1318 [-33..2610]; after 1150 [-235..1552] | -151 [-2969..2873] | 1435 [166..2615]
  - 10 s: before 1292 [-202..1369] | 2 [-3218..2959] | 1144 [36..2635]; after 1103 [-232..1579] | -384 [-3000..2931] | 1552 [181..2729]
  - 20 s: before 1068 [-325..1298] | 5 [-3219..2935] | 1311 [115..2628]; after 1431 [-325..1524] | -303 [-3065..2779] | 1319 [41..2639]
  - 30 s: before 1226 [-335..1488] | -198 [-3313..3018] | 1238 [238..2747]; after 1250 [-326..1582] | -220 [-3012..2661] | 1271 [-198..2680]
  - 60 s: before 1298 [-204..1408] | -121 [-3252..2996] | 1313 [393..2549]; after 1311 [-189..1637] | -386 [-3080..2777] | 1523 [194..2536]
  - 120 s: before 1187 [-327..1430] | -222 [-3381..2929] | 1400 [75..2340]; after 948 [-392..1498] | -299 [-2977..2842] | 1664 [323..2418]
  - 300 s: before 1241 [-364..1596] | -123 [-2748..2964] | 1381 [1..2403]; after 843 [-302..1539] | -97 [-3275..3286] | 2195 [-90..2277]
  - 600 s: before 1204 [-407..1336] | 96 [-3142..2962] | 1703 [91..2685]; after 974 [-577..1372] | -128 [-3310..2633] | 1777 [468..2795]
  - 1800 s: before 1417 [-271..1560] | 222 [-3454..2897] | 1194 [-188..2338]; after 743 [-189..1284] | -7 [-3008..3062] | 1298 [208..2188]
- size_of_the_best_5_levels: just before 5,130/3,368/160 | 5,026/4,227/165 | 6,403/3,291/150; since, with 0.00142/1.07/44.1 | 0.00139/0.615/37.4 | 0.00152/0.776/41.3; since, against 0.000425/0.276/24 | 0.000714/0.991/56.7 | 0.0005/0.161/19.2
  - 0.0001 s: before 1785 [-379..1702] | 836 [-3361..3485] | 3118 [-857..4531]; after -3525 [-381..1704] | -4680 [-3361..3485] | -2915 [-853..4531]
  - 0.0002 s: before 1946 [-379..1702] | 937 [-3362..3485] | 3223 [-857..4531]; after -3398 [-381..1704] | -4541 [-3361..3485] | -2734 [-855..4531]
  - 0.0005 s: before 1960 [-379..1701] | 989 [-3363..3486] | 3149 [-857..4532]; after -2916 [-381..1704] | -4024 [-3361..3485] | -2276 [-857..4532]
  - 0.001 s: before 1954 [-381..1700] | 1014 [-3367..3486] | 3153 [-859..4532]; after -2427 [-377..1704] | -3455 [-3360..3485] | -1768 [-856..4528]
  - 0.002 s: before 1882 [-379..1698] | 927 [-3369..3482] | 3007 [-860..4529]; after -1693 [-379..1710] | -2744 [-3355..3485] | -962 [-858..4530]
  - 0.005 s: before 1688 [-376..1701] | 764 [-3365..3486] | 2750 [-863..4534]; after -379 [-379..1705] | -1513 [-3357..3486] | 465 [-855..4533]
  - 0.01 s: before 1498 [-374..1704] | 544 [-3358..3484] | 2598 [-854..4539]; after 676 [-379..1701] | -540 [-3356..3484] | 1572 [-844..4535]
  - 0.02 s: before 1384 [-381..1717] | 558 [-3353..3480] | 2393 [-837..4538]; after 1097 [-377..1697] | -166 [-3357..3488] | 2095 [-857..4533]
  - 0.05 s: before 1387 [-384..1704] | 548 [-3341..3484] | 2313 [-846..4538]; after 926 [-373..1693] | -257 [-3355..3500] | 2063 [-847..4544]
  - 0.1 s: before 1473 [-379..1695] | 570 [-3343..3452] | 2305 [-838..4525]; after 976 [-377..1666] | -146 [-3351..3500] | 2127 [-894..4559]
  - 0.2 s: before 1430 [-369..1718] | 579 [-3331..3428] | 2313 [-806..4528]; after 978 [-383..1687] | -91 [-3357..3475] | 2287 [-880..4545]
  - 0.5 s: before 1424 [-354..1735] | 501 [-3343..3390] | 2259 [-817..4531]; after 1091 [-377..1728] | 26 [-3395..3418] | 2433 [-894..4518]
  - 1 s: before 1478 [-330..1683] | 324 [-3333..3364] | 2095 [-865..4546]; after 1188 [-331..1740] | 187 [-3409..3371] | 2331 [-889..4539]
  - 2 s: before 1322 [-301..1769] | 385 [-3350..3373] | 2083 [-847..4544]; after 1272 [-335..1736] | 131 [-3438..3343] | 2447 [-826..4503]
  - 5 s: before 1067 [-373..1825] | 271 [-3377..3380] | 2167 [-741..4448]; after 1285 [-349..1631] | 245 [-3297..3269] | 2427 [-711..4521]
  - 10 s: before 1232 [-405..1593] | 233 [-3341..3432] | 2190 [-726..4461]; after 1291 [-305..1644] | 204 [-3339..3254] | 2357 [-897..4596]
  - 20 s: before 1044 [-355..1593] | 129 [-3365..3502] | 2482 [-780..4372]; after 1512 [-471..1739] | 259 [-3381..3179] | 2332 [-1293..4611]
  - 30 s: before 1112 [-394..1683] | 335 [-3348..3391] | 2417 [-785..4621]; after 1581 [-499..1680] | 299 [-3224..3385] | 2122 [-1121..4577]
  - 60 s: before 1132 [-272..1606] | 411 [-3261..3385] | 2410 [-738..4474]; after 1377 [-398..1676] | 121 [-3241..3200] | 2330 [-899..4662]
  - 120 s: before 1312 [-371..1687] | 399 [-3255..3210] | 2198 [-835..4615]; after 1239 [-522..1881] | 295 [-3193..3258] | 2473 [-715..4376]
  - 300 s: before 1357 [-294..1946] | 574 [-2964..3423] | 2456 [-679..4176]; after 734 [-754..1961] | 156 [-3238..3428] | 2995 [-706..4455]
  - 600 s: before 1086 [-736..1739] | 423 [-3240..3552] | 2769 [-705..4367]; after 1148 [-703..1882] | 8 [-3188..3337] | 2631 [-576..4074]
  - 1800 s: before 1581 [-401..1714] | 475 [-3383..3193] | 2345 [-984..4158]; after 840 [-542..2196] | 309 [-2836..3563] | 2260 [-989..3757]
- size_of_the_best_10_levels: just before 5,023/3,552/83 | 4,552/4,769/97 | 6,165/3,594/85; since, with 0.00486/6.31/175 | 0.00358/2.78/63.6 | 0.00465/5.62/257; since, against 0.00149/4.71/73.2 | 0.00259/5.39/124 | 0.00153/2.28/79
  - 0.0001 s: before 1487 [237..4456] | -203 [-2024..4099] | 2586 [-993..5046]; after -1268 [237..4456] | -3191 [-2024..4099] | -485 [-994..5046]
  - 0.0002 s: before 1598 [237..4455] | -91 [-2026..4099] | 2652 [-993..5046]; after -1196 [235..4456] | -3105 [-2024..4099] | -392 [-994..5045]
  - 0.0005 s: before 1657 [237..4455] | -82 [-2026..4099] | 2686 [-995..5046]; after -918 [235..4456] | -2815 [-2024..4097] | -109 [-994..5047]
  - 0.001 s: before 1627 [236..4455] | -37 [-2028..4099] | 2674 [-995..5045]; after -636 [231..4456] | -2489 [-2022..4095] | 197 [-995..5047]
  - 0.002 s: before 1537 [235..4455] | -53 [-2032..4099] | 2603 [-991..5047]; after -219 [233..4457] | -2001 [-2025..4095] | 673 [-996..5045]
  - 0.005 s: before 1381 [229..4453] | -190 [-2030..4097] | 2457 [-983..5044]; after 647 [233..4455] | -1182 [-2032..4090] | 1508 [-994..5046]
  - 0.01 s: before 1263 [238..4455] | -290 [-2027..4099] | 2356 [-978..5041]; after 1300 [239..4453] | -508 [-2030..4092] | 2217 [-999..5046]
  - 0.02 s: before 1169 [241..4452] | -357 [-2026..4098] | 2248 [-989..5051]; after 1589 [229..4460] | -318 [-2031..4091] | 2527 [-993..5034]
  - 0.05 s: before 1106 [246..4459] | -364 [-2026..4092] | 2115 [-963..5045]; after 1359 [218..4455] | -532 [-2040..4109] | 2400 [-1008..5028]
  - 0.1 s: before 1101 [281..4454] | -390 [-2039..4088] | 2042 [-965..5061]; after 1337 [228..4445] | -573 [-2042..4108] | 2177 [-1020..5003]
  - 0.2 s: before 1068 [288..4453] | -481 [-2026..4113] | 1984 [-972..5055]; after 1414 [242..4463] | -622 [-2040..4076] | 2229 [-1028..5003]
  - 0.5 s: before 1046 [268..4444] | -467 [-2057..4097] | 1981 [-951..5047]; after 1400 [284..4459] | -616 [-2058..4065] | 2322 [-1007..4987]
  - 1 s: before 1077 [324..4445] | -511 [-2040..4109] | 1907 [-963..5122]; after 1509 [229..4449] | -461 [-2065..4051] | 2190 [-956..4982]
  - 2 s: before 1109 [322..4434] | -497 [-1981..4108] | 1692 [-932..5019]; after 1530 [284..4502] | -461 [-2033..4069] | 2296 [-950..4990]
  - 5 s: before 971 [445..4371] | -708 [-1932..4056] | 1785 [-889..4997]; after 1409 [183..4424] | -372 [-1996..4012] | 2344 [-832..4968]
  - 10 s: before 1004 [325..4389] | -653 [-1943..4006] | 1941 [-820..4974]; after 1427 [170..4471] | -508 [-1985..3884] | 2264 [-837..4945]
  - 20 s: before 982 [303..4475] | -859 [-1945..3931] | 1944 [-785..5092]; after 1484 [242..4449] | -450 [-2112..3926] | 2300 [-914..5032]
  - 30 s: before 910 [304..4412] | -555 [-2011..3730] | 2280 [-821..5031]; after 1449 [418..4649] | -451 [-2178..3866] | 2484 [-879..4936]
  - 60 s: before 980 [605..4526] | -463 [-2080..3913] | 2177 [-824..4914]; after 1410 [451..4441] | -685 [-2148..3760] | 2130 [-912..4976]
  - 120 s: before 978 [506..4605] | -581 [-1884..3840] | 2633 [-924..4857]; after 1381 [12..4416] | -389 [-2013..3900] | 2359 [-809..5005]
  - 300 s: before 1381 [744..4716] | -428 [-2037..4241] | 2364 [-1276..4681]; after 982 [200..4455] | -686 [-2227..3771] | 2534 [-1243..4788]
  - 600 s: before 662 [139..4342] | -609 [-1885..3965] | 2364 [-959..4722]; after 1299 [304..4524] | -918 [-2066..3854] | 2085 [-957..4739]
  - 1800 s: before 1392 [180..4778] | -458 [-2126..3678] | 2190 [-769..4839]; after 1122 [40..4735] | -982 [-2141..4013] | 2348 [-896..4592]
- size_of_the_whole_book: just before 7,925/730/3 | 9,415/3/0 | 9,381/457/6; since, with 20.9/1.65e+03/2.76e+04 | 9.66e+03/2.1e+04/3.54e+04 | 39.6/2.38e+03/1.26e+04; since, against 0.0313/3.29/85.7 | 0.00146/0.022/0.0315 | 0.0225/4.63/75.4
  - 0.0001 s: before 7195 [8014..8614] | 9412 [9418..9418] | 8922 [9041..9824]; after 7210 [8014..8614] | 9412 [9418..9418] | 8938 [9041..9824]
  - 0.0002 s: before 7185 [8014..8614] | 9412 [9418..9418] | 8919 [9041..9824]; after 7221 [8014..8614] | 9412 [9417..9418] | 8950 [9041..9824]
  - 0.0005 s: before 7174 [8014..8614] | 9412 [9418..9418] | 8917 [9039..9824]; after 7223 [8014..8614] | 9412 [9417..9418] | 8943 [9041..9824]
  - 0.001 s: before 7161 [8014..8614] | 9412 [9418..9418] | 8906 [9039..9824]; after 7230 [8014..8614] | 9412 [9417..9418] | 8957 [9039..9824]
  - 0.002 s: before 7160 [8014..8614] | 9412 [9418..9418] | 8886 [9039..9824]; after 7264 [8014..8614] | 9412 [9416..9418] | 8951 [9039..9824]
  - 0.005 s: before 7137 [8014..8614] | 9414 [9418..9418] | 8883 [9040..9824]; after 7296 [8014..8614] | 9414 [9416..9418] | 8987 [9041..9824]
  - 0.01 s: before 7144 [8014..8616] | 9414 [9418..9418] | 8891 [9042..9824]; after 7325 [8013..8614] | 9414 [9418..9418] | 9021 [9041..9824]
  - 0.02 s: before 7157 [8014..8616] | 9412 [9416..9418] | 8866 [9043..9824]; after 7355 [8009..8614] | 9414 [9418..9418] | 9072 [9041..9824]
  - 0.05 s: before 7184 [8004..8618] | 9414 [9416..9418] | 8857 [9049..9824]; after 7376 [8009..8614] | 9414 [9418..9418] | 9047 [9041..9824]
  - 0.1 s: before 7221 [8012..8620] | 9414 [9417..9418] | 8853 [9051..9823]; after 7389 [8003..8620] | 9416 [9418..9418] | 9099 [9035..9820]
  - 0.2 s: before 7274 [8019..8616] | 9418 [9417..9418] | 8865 [9057..9824]; after 7413 [8000..8622] | 9418 [9417..9418] | 9109 [9035..9822]
  - 0.5 s: before 7384 [8021..8612] | 9416 [9417..9418] | 8924 [9063..9825]; after 7448 [7980..8622] | 9417 [9414..9418] | 9147 [9021..9822]
  - 1 s: before 7405 [8009..8610] | 9414 [9416..9418] | 8957 [9075..9827]; after 7446 [7984..8618] | 9416 [9414..9418] | 9147 [9011..9820]
  - 2 s: before 7411 [8008..8612] | 9416 [9416..9418] | 8983 [9055..9828]; after 7460 [7993..8614] | 9416 [9412..9418] | 9149 [9069..9821]
  - 5 s: before 7456 [8039..8614] | 9416 [9412..9418] | 9061 [9089..9824]; after 7526 [8009..8632] | 9415 [9412..9418] | 9180 [9086..9820]
  - 10 s: before 7424 [8001..8616] | 9416 [9402..9418] | 9060 [9091..9824]; after 7445 [7989..8628] | 9415 [9412..9418] | 9145 [9126..9820]
  - 20 s: before 7482 [8039..8618] | 9416 [9396..9418] | 9121 [9113..9826]; after 7518 [7929..8634] | 9415 [9405..9418] | 9170 [9072..9814]
  - 30 s: before 7525 [8077..8617] | 9416 [9395..9418] | 9126 [9062..9822]; after 7642 [7944..8626] | 9412 [9400..9418] | 9194 [8979..9812]
  - 60 s: before 7487 [8002..8611] | 9415 [9377..9418] | 9085 [9051..9830]; after 7610 [8002..8624] | 9414 [9375..9418] | 9185 [8974..9814]
  - 120 s: before 7582 [7977..8607] | 9413 [9340..9418] | 9158 [8898..9821]; after 7734 [7883..8611] | 9407 [9355..9418] | 9190 [9083..9823]
  - 300 s: before 7646 [7874..8602] | 9411 [9289..9417] | 9182 [9043..9820]; after 7708 [7994..8626] | 9393 [9270..9415] | 9297 [9045..9797]
  - 600 s: before 7649 [7976..8587] | 9407 [9217..9416] | 9210 [9088..9791]; after 7887 [7785..8627] | 9381 [9181..9414] | 9383 [9133..9785]
  - 1800 s: before 7990 [7808..8553] | 9390 [8748..9405] | 9086 [9056..9785]; after 7828 [7568..8566] | 9350 [8694..9409] | 9367 [8874..9740]
- line_20s_side: just before 4,517/3,738/403 | 4,828/4,179/411 | 5,567/3,765/512; since, with 0.00318/5.61/25.6 | 0.00579/5.49/26.4 | 0.00769/6.92/30.3; since, against 0.0629/7.17/31.7 | 0.0806/9.21/33.3 | 0.0687/7.26/28.8
  - 0.0001 s: before 776 [-92..744] | 650 [-926..426] | 1797 [-257..1233]; after 880 [-92..744] | 787 [-926..426] | 1941 [-257..1233]
  - 0.0002 s: before 767 [-90..744] | 649 [-925..426] | 1792 [-258..1233]; after 879 [-92..744] | 786 [-926..426] | 1939 [-257..1233]
  - 0.0005 s: before 575 [-90..744] | 486 [-926..426] | 1661 [-258..1233]; after 856 [-92..744] | 705 [-926..426] | 1891 [-257..1233]
  - 0.001 s: before 376 [-90..746] | 335 [-925..426] | 1478 [-259..1233]; after 830 [-92..744] | 670 [-924..426] | 1860 [-257..1233]
  - 0.002 s: before 196 [-90..749] | 176 [-928..428] | 1332 [-260..1231]; after 809 [-87..744] | 633 [-924..426] | 1831 [-257..1234]
  - 0.005 s: before 30 [-89..750] | 12 [-928..428] | 1145 [-260..1228]; after 783 [-86..747] | 607 [-920..426] | 1819 [-256..1233]
  - 0.01 s: before -66 [-89..750] | -98 [-928..426] | 981 [-259..1228]; after 753 [-79..747] | 553 [-917..425] | 1788 [-254..1242]
  - 0.02 s: before -121 [-90..750] | -182 [-941..423] | 881 [-262..1230]; after 712 [-74..732] | 520 [-915..425] | 1781 [-255..1250]
  - 0.05 s: before -209 [-98..747] | -271 [-920..419] | 797 [-270..1231]; after 730 [-80..741] | 490 [-891..425] | 1771 [-258..1243]
  - 0.1 s: before -150 [-105..746] | -362 [-923..423] | 783 [-259..1245]; after 707 [-91..755] | 446 [-892..421] | 1757 [-252..1218]
  - 0.2 s: before -85 [-99..736] | -436 [-887..422] | 739 [-263..1233]; after 697 [-65..734] | 447 [-882..420] | 1728 [-233..1169]
  - 0.5 s: before -9 [-78..709] | -473 [-921..454] | 673 [-260..1343]; after 671 [-64..662] | 395 [-884..460] | 1756 [-215..1177]
  - 1 s: before 21 [-34..694] | -465 [-902..459] | 628 [-265..1266]; after 723 [-10..638] | 430 [-903..457] | 1712 [-160..1157]
  - 2 s: before 88 [-23..668] | -462 [-848..516] | 591 [-272..1173]; after 615 [-13..617] | 344 [-914..474] | 1741 [-183..1126]
  - 5 s: before 60 [-87..613] | -238 [-821..490] | 831 [-235..1223]; after 730 [-61..600] | 461 [-819..473] | 1956 [-94..1167]
  - 10 s: before 232 [-183..599] | -166 [-627..384] | 701 [-222..1118]; after 643 [-39..566] | 324 [-757..381] | 1996 [-91..1332]
  - 20 s: before -102 [-93..634] | -326 [-338..377] | 667 [-127..1431]; after -146 [-248..798] | -829 [-439..251] | 470 [-205..1226]
  - 30 s: before -3 [31..507] | -487 [-358..285] | 755 [-80..1331]; after -82 [-213..643] | -129 [-624..300] | 732 [-115..1139]
  - 60 s: before 302 [-133..773] | -440 [-556..268] | 510 [-238..1072]; after 136 [-85..653] | -368 [-891..301] | 1106 [-262..1122]
  - 120 s: before -77 [-224..603] | -304 [-538..443] | 1136 [-229..927]; after -99 [-91..824] | -499 [-520..211] | 856 [-125..929]
  - 300 s: before 248 [-356..613] | -286 [-605..513] | 565 [-212..822]; after 206 [-82..723] | -580 [-778..204] | 760 [-158..981]
  - 600 s: before 157 [-106..626] | -219 [-834..333] | 836 [-253..864]; after 228 [94..685] | -503 [-787..344] | 872 [-109..882]
  - 1800 s: before -86 [87..737] | -270 [-585..462] | 701 [-50..963]; after 481 [-20..589] | -658 [-441..356] | 978 [-248..1054]
- line_20s_turn: just before 5,365/2,614/679 | 5,551/3,183/684 | 5,512/3,496/836; since, with 0.000643/0.0286/4.03 | 0.000717/0.0416/4.2 | 0.000711/0.0354/3.83; since, against 0.00163/0.0546/3.87 | 0.00167/0.0485/3.53 | 0.00179/0.093/4.64
  - 0.0001 s: before 2749 [-214..416] | 2367 [-277..297] | 2012 [-442..92]; after 3042 [-212..416] | 2778 [-275..295] | 2313 [-440..92]
  - 0.0002 s: before 2737 [-216..416] | 2351 [-277..297] | 1990 [-442..92]; after 2970 [-214..416] | 2706 [-275..295] | 2264 [-440..92]
  - 0.0005 s: before 2101 [-218..416] | 1807 [-277..297] | 1460 [-442..92]; after 2605 [-212..416] | 1980 [-279..295] | 1801 [-440..92]
  - 0.001 s: before 1572 [-217..418] | 1373 [-277..297] | 1050 [-442..91]; after 2216 [-206..416] | 1577 [-279..293] | 1549 [-442..90]
  - 0.002 s: before 1189 [-213..422] | 1009 [-281..303] | 656 [-442..89]; after 1683 [-210..418] | 1006 [-283..294] | 1150 [-442..92]
  - 0.005 s: before 688 [-203..408] | 621 [-287..291] | 197 [-444..87]; after 824 [-208..420] | 237 [-277..296] | 427 [-438..96]
  - 0.01 s: before 362 [-215..412] | 464 [-285..293] | 5 [-438..81]; after 182 [-222..413] | -562 [-272..300] | -142 [-438..98]
  - 0.02 s: before 155 [-214..421] | 370 [-324..282] | -85 [-448..84]; after -89 [-224..411] | -1233 [-270..302] | -405 [-446..94]
  - 0.05 s: before 38 [-236..409] | 63 [-305..312] | -255 [-449..77]; after -76 [-170..406] | -1344 [-236..267] | -561 [-440..103]
  - 0.1 s: before 45 [-201..401] | 41 [-315..260] | -227 [-449..85]; after -117 [-190..410] | -1420 [-199..256] | -718 [-429..76]
  - 0.2 s: before -19 [-193..403] | 81 [-305..265] | -285 [-435..94]; after -215 [-218..352] | -1196 [-189..286] | -778 [-451..75]
  - 0.5 s: before -12 [-150..427] | -26 [-329..234] | -315 [-495..119]; after -276 [-221..370] | -1224 [-242..271] | -812 [-467..51]
  - 1 s: before 61 [-126..444] | 116 [-335..247] | -225 [-478..200]; after -3 [-206..398] | -556 [-308..376] | -701 [-447..12]
  - 2 s: before 289 [-111..517] | 69 [-503..263] | -435 [-424..212]; after -126 [-206..416] | -359 [-265..414] | -1039 [-385..129]
  - 5 s: before 44 [-50..491] | 75 [-441..303] | -121 [-417..97]; after 147 [-194..349] | 202 [-382..272] | -686 [-376..113]
  - 10 s: before 447 [-100..371] | 219 [-230..292] | -337 [-453..48]; after 140 [-6..501] | -122 [-197..341] | -18 [-529..110]
  - 20 s: before 7 [-91..413] | 148 [-182..415] | -104 [-379..119]; after -3012 [59..584] | -3006 [-257..338] | -2788 [-365..65]
  - 30 s: before -81 [-172..585] | 67 [-289..546] | -124 [-394..167]; after -295 [-45..492] | 48 [-296..349] | -80 [-485..115]
  - 60 s: before 194 [3..441] | 323 [-387..253] | -499 [-351..48]; after 246 [-142..398] | -49 [-457..342] | 44 [-357..112]
  - 120 s: before 230 [-34..331] | 287 [-81..267] | -143 [-329..278]; after 173 [-142..495] | -28 [-179..306] | -106 [-596..109]
  - 300 s: before 234 [-33..405] | -148 [-179..260] | -191 [-561..182]; after 235 [27..478] | 110 [-286..244] | -169 [-458..111]
  - 600 s: before 251 [20..437] | -174 [-185..233] | -175 [-543..176]; after -116 [-132..370] | 111 [-308..239] | -61 [-423..217]
  - 1800 s: before 156 [46..384] | 20 [-303..206] | -357 [-436..104]; after 320 [-17..390] | 95 [-245..248] | -22 [-472..100]
- line_60s_side: just before 4,458/3,983/217 | 4,680/4,505/233 | 5,900/3,710/234; since, with 0.0207/22.2/91.6 | 0.0331/20.4/83.3 | 0.0551/24.2/103; since, against 0.373/26.1/96.1 | 1.09/30.2/98.8 | 0.445/21/75.9
  - 0.0001 s: before 475 [-344..1228] | 175 [-964..492] | 2189 [-73..2002]; after 546 [-344..1228] | 266 [-964..492] | 2264 [-73..2002]
  - 0.0002 s: before 467 [-344..1228] | 178 [-964..492] | 2188 [-73..2002]; after 547 [-344..1228] | 265 [-964..492] | 2266 [-73..2002]
  - 0.0005 s: before 351 [-344..1228] | 61 [-964..492] | 2105 [-73..2002]; after 540 [-344..1228] | 236 [-964..492] | 2241 [-73..2002]
  - 0.001 s: before 219 [-344..1228] | -39 [-964..492] | 2007 [-72..2002]; after 518 [-344..1228] | 222 [-964..492] | 2226 [-73..2002]
  - 0.002 s: before 123 [-344..1227] | -147 [-964..492] | 1866 [-72..2002]; after 504 [-344..1228] | 198 [-964..492] | 2211 [-73..2003]
  - 0.005 s: before 22 [-341..1228] | -258 [-964..490] | 1773 [-74..2002]; after 473 [-344..1228] | 174 [-967..492] | 2199 [-73..2004]
  - 0.01 s: before -25 [-341..1230] | -310 [-964..488] | 1683 [-73..2002]; after 460 [-344..1227] | 150 [-969..491] | 2205 [-74..2006]
  - 0.02 s: before -61 [-338..1233] | -384 [-963..488] | 1600 [-70..2000]; after 447 [-346..1229] | 103 [-972..493] | 2216 [-69..2005]
  - 0.05 s: before -45 [-342..1236] | -450 [-949..495] | 1543 [-77..1996]; after 473 [-361..1228] | 50 [-977..503] | 2230 [-65..2002]
  - 0.1 s: before 16 [-343..1224] | -514 [-951..495] | 1474 [-79..2006]; after 458 [-362..1225] | 68 [-978..511] | 2227 [-61..1994]
  - 0.2 s: before 47 [-345..1244] | -547 [-960..492] | 1382 [-71..1983]; after 437 [-353..1191] | 66 [-980..517] | 2215 [-63..2014]
  - 0.5 s: before 56 [-358..1240] | -604 [-968..529] | 1364 [-83..2016]; after 500 [-352..1180] | 35 [-962..512] | 2182 [-52..2021]
  - 1 s: before 101 [-296..1246] | -625 [-956..533] | 1363 [-117..2033]; after 461 [-376..1214] | 20 [-981..517] | 2140 [-77..2055]
  - 2 s: before 132 [-285..1170] | -609 [-1013..561] | 1275 [-63..2052]; after 439 [-383..1170] | -56 [-983..490] | 2145 [-129..2092]
  - 5 s: before 83 [-296..1159] | -680 [-1039..619] | 1389 [-61..1992]; after 535 [-352..1066] | -69 [-832..542] | 2170 [-52..2170]
  - 10 s: before 44 [-326..1143] | -702 [-933..512] | 1385 [-164..2186]; after 422 [-339..1078] | -152 [-948..551] | 2187 [-100..2258]
  - 20 s: before 98 [-226..1146] | -748 [-933..506] | 1324 [-103..2078]; after 386 [-299..1111] | -71 [-959..448] | 2181 [-110..2228]
  - 30 s: before 236 [-108..1256] | -781 [-989..450] | 1244 [-169..2020]; after 432 [-413..1158] | -246 [-1017..403] | 2208 [-157..2115]
  - 60 s: before 122 [-252..1296] | -518 [-1015..392] | 1548 [-94..1653]; after -11 [-360..1100] | -801 [-952..438] | 1478 [-8..1719]
  - 120 s: before -18 [-359..1204] | -629 [-1054..435] | 1660 [-264..1825]; after 52 [-123..1363] | -560 [-1108..399] | 1639 [75..1807]
  - 300 s: before 604 [-296..1099] | -174 [-1089..722] | 1345 [-18..1442]; after 38 [-397..1153] | -739 [-984..137] | 1879 [-391..1402]
  - 600 s: before 87 [-451..1288] | -709 [-1036..724] | 1174 [-105..1339]; after 606 [-195..1151] | -800 [-1183..578] | 1457 [42..1751]
  - 1800 s: before 62 [-404..1170] | -172 [-1041..358] | 1067 [-415..1817]; after 544 [-289..953] | -866 [-782..556] | 1363 [-607..1573]
- line_60s_turn: just before 5,692/2,728/238 | 5,905/3,331/182 | 5,876/3,675/293; since, with 0.000631/0.0336/5.11 | 0.000714/0.0628/5.57 | 0.000723/0.0449/4.6; since, against 0.00165/0.0632/5.19 | 0.00176/0.0605/4.5 | 0.00195/0.105/6.19
  - 0.0001 s: before 2960 [-380..516] | 2572 [-266..287] | 2197 [-619..356]; after 3259 [-380..514] | 2996 [-266..291] | 2546 [-619..356]
  - 0.0002 s: before 2942 [-380..516] | 2560 [-266..287] | 2179 [-619..356]; after 3187 [-380..514] | 2932 [-266..291] | 2497 [-619..356]
  - 0.0005 s: before 2246 [-382..516] | 1952 [-266..287] | 1655 [-619..352]; after 2807 [-376..514] | 2151 [-266..291] | 1994 [-619..356]
  - 0.001 s: before 1678 [-382..514] | 1490 [-266..281] | 1185 [-619..354]; after 2421 [-372..517] | 1725 [-266..291] | 1696 [-619..352]
  - 0.002 s: before 1267 [-382..514] | 1111 [-268..277] | 739 [-619..358]; after 1873 [-376..519] | 1137 [-266..287] | 1266 [-619..350]
  - 0.005 s: before 712 [-376..512] | 705 [-266..273] | 281 [-619..356]; after 1005 [-374..519] | 337 [-264..281] | 535 [-619..350]
  - 0.01 s: before 392 [-372..504] | 466 [-268..277] | 38 [-619..358]; after 335 [-392..526] | -483 [-267..289] | -41 [-616..350]
  - 0.02 s: before 244 [-376..494] | 367 [-275..293] | -90 [-621..358]; after 50 [-400..522] | -1165 [-267..277] | -284 [-619..345]
  - 0.05 s: before 108 [-396..488] | 205 [-279..273] | -174 [-615..333]; after 60 [-406..521] | -1331 [-275..267] | -512 [-625..353]
  - 0.1 s: before 129 [-410..492] | 204 [-287..267] | -94 [-625..326]; after -48 [-421..508] | -1313 [-281..269] | -655 [-625..351]
  - 0.2 s: before 76 [-346..466] | 139 [-278..315] | -50 [-642..329]; after -176 [-432..509] | -1119 [-261..250] | -786 [-610..331]
  - 0.5 s: before 13 [-283..473] | 136 [-290..282] | -91 [-607..356]; after -240 [-376..476] | -1323 [-267..263] | -837 [-575..290]
  - 1 s: before 157 [-294..501] | 128 [-316..311] | -168 [-577..365]; after 38 [-363..490] | -780 [-284..355] | -793 [-594..254]
  - 2 s: before 251 [-288..491] | 1 [-321..273] | -288 [-544..456]; after -31 [-377..482] | -279 [-275..409] | -637 [-492..319]
  - 5 s: before 47 [-402..511] | 124 [-352..263] | -107 [-477..349]; after 58 [-447..484] | 234 [-370..475] | -837 [-555..275]
  - 10 s: before 298 [-412..591] | 46 [-627..285] | -244 [-655..202]; after -137 [-437..580] | -248 [-300..401] | -388 [-553..391]
  - 20 s: before 78 [-145..681] | 439 [-265..285] | -140 [-770..484]; after -53 [-598..567] | 187 [-270..372] | -23 [-492..218]
  - 30 s: before -263 [-325..575] | 359 [-277..369] | -502 [-737..287]; after 148 [-324..549] | -98 [-325..326] | -108 [-647..224]
  - 60 s: before -30 [-470..661] | 72 [-321..354] | -615 [-678..93]; after -3221 [-354..709] | -3059 [-281..492] | -2876 [-524..187]
  - 120 s: before 159 [-258..624] | 117 [-288..278] | 101 [-496..83]; after -216 [-283..541] | -138 [-561..388] | -257 [-538..327]
  - 300 s: before 204 [-196..502] | 221 [-313..371] | -49 [-619..222]; after -267 [-106..506] | -65 [-520..265] | -234 [-876..243]
  - 600 s: before -153 [-89..710] | 5 [-310..162] | 113 [-715..81]; after 7 [-291..966] | 19 [-390..474] | -60 [-986..267]
  - 1800 s: before 49 [-299..655] | -278 [-149..273] | -168 [-620..253]; after 22 [-463..433] | 306 [-378..216] | 75 [-808..216]
- flow_300s_side: just before 4,407/4,144/107 | 4,466/4,884/68 | 6,586/3,195/63; since, with 3.05/131/569 | 5.18/124/537 | 5.62/171/554; since, against 4.45/132/459 | 7.82/170/574 | 4.44/102/487
  - 0.0001 s: before 261 [-409..2093] | -418 [-1744..715] | 3389 [-966..3349]; after 294 [-409..2093] | -388 [-1743..715] | 3419 [-966..3349]
  - 0.0002 s: before 260 [-409..2093] | -417 [-1744..715] | 3390 [-966..3349]; after 296 [-409..2093] | -390 [-1743..715] | 3420 [-966..3349]
  - 0.0005 s: before 218 [-409..2093] | -444 [-1744..715] | 3365 [-966..3349]; after 292 [-409..2093] | -399 [-1743..715] | 3418 [-966..3349]
  - 0.001 s: before 169 [-409..2093] | -487 [-1745..715] | 3338 [-966..3349]; after 284 [-409..2092] | -398 [-1743..715] | 3414 [-966..3349]
  - 0.002 s: before 114 [-409..2093] | -522 [-1746..714] | 3305 [-966..3349]; after 286 [-409..2092] | -400 [-1739..714] | 3409 [-968..3348]
  - 0.005 s: before 64 [-407..2093] | -568 [-1746..716] | 3237 [-966..3349]; after 281 [-409..2092] | -408 [-1739..714] | 3408 [-969..3348]
  - 0.01 s: before 67 [-410..2094] | -575 [-1749..716] | 3201 [-966..3349]; after 266 [-409..2092] | -416 [-1735..713] | 3422 [-969..3349]
  - 0.02 s: before 40 [-408..2094] | -605 [-1753..721] | 3159 [-966..3349]; after 252 [-409..2091] | -423 [-1732..712] | 3433 [-970..3350]
  - 0.05 s: before 15 [-415..2093] | -573 [-1754..721] | 3092 [-969..3347]; after 256 [-409..2093] | -444 [-1734..711] | 3428 [-963..3351]
  - 0.1 s: before 36 [-425..2095] | -552 [-1751..727] | 3054 [-974..3341]; after 246 [-403..2091] | -445 [-1726..707] | 3424 [-960..3354]
  - 0.2 s: before 71 [-427..2088] | -515 [-1743..735] | 2999 [-981..3343]; after 229 [-407..2099] | -428 [-1718..704] | 3398 [-954..3341]
  - 0.5 s: before 145 [-412..2096] | -565 [-1776..716] | 2976 [-1005..3355]; after 221 [-397..2096] | -411 [-1708..695] | 3409 [-949..3336]
  - 1 s: before 169 [-467..2096] | -500 [-1776..728] | 2968 [-1039..3365]; after 196 [-401..2137] | -421 [-1741..725] | 3375 [-935..3359]
  - 2 s: before 196 [-425..2114] | -497 [-1764..749] | 2977 [-1032..3398]; after 238 [-397..2128] | -426 [-1751..724] | 3439 [-923..3304]
  - 5 s: before 124 [-362..2112] | -510 [-1738..706] | 2975 [-976..3460]; after 274 [-395..2210] | -390 [-1797..744] | 3507 [-917..3295]
  - 10 s: before 85 [-421..2065] | -522 [-1674..724] | 2938 [-1082..3410]; after 230 [-442..2167] | -431 [-1788..779] | 3466 [-839..3303]
  - 20 s: before 127 [-505..2093] | -626 [-1733..844] | 2896 [-1064..3520]; after 268 [-517..2227] | -383 [-1854..757] | 3555 [-886..3391]
  - 30 s: before 86 [-547..2176] | -709 [-1689..985] | 2984 [-1046..3446]; after 312 [-532..2234] | -560 [-1799..741] | 3571 [-841..3483]
  - 60 s: before 54 [-497..1964] | -708 [-1751..883] | 3055 [-954..3331]; after 337 [-603..2312] | -624 [-1882..826] | 3484 [-954..3494]
  - 120 s: before 327 [-451..2009] | -782 [-1849..1081] | 3128 [-750..3201]; after 336 [-717..2320] | -334 [-2110..796] | 3505 [-856..3440]
  - 300 s: before 221 [-591..1852] | -504 [-1256..1278] | 2680 [-1096..3101]; after 102 [-738..2277] | -1431 [-1865..1029] | 3276 [-632..3327]
  - 600 s: before 164 [-575..2030] | -568 [-1523..1030] | 3171 [-944..3089]; after 841 [-767..2185] | -869 [-1426..630] | 3269 [-1104..3297]
  - 1800 s: before 827 [-847..2292] | -723 [-1259..1347] | 2825 [-743..3322]; after 1447 [-787..2299] | -1620 [-1419..1469] | 2905 [-947..3368]
- flow_300s_turn: just before 5,826/2,831/1 | 6,020/3,396/2 | 6,046/3,787/11; since, with 0.000651/0.0362/6.29 | 0.000737/0.0776/6.7 | 0.000761/0.0547/6.64; since, against 0.00172/0.0821/6.49 | 0.0017/0.0647/5.33 | 0.00198/0.148/7.11
  - 0.0001 s: before 2993 [-356..819] | 2624 [-329..649] | 2251 [-683..449]; after 3309 [-356..817] | 3054 [-327..649] | 2609 [-683..449]
  - 0.0002 s: before 2975 [-356..819] | 2618 [-327..649] | 2227 [-683..447]; after 3239 [-356..817] | 2984 [-327..649] | 2563 [-683..447]
  - 0.0005 s: before 2247 [-356..821] | 2016 [-327..649] | 1713 [-683..447]; after 2885 [-356..817] | 2190 [-327..649] | 2069 [-683..447]
  - 0.001 s: before 1687 [-356..821] | 1560 [-329..649] | 1247 [-683..451]; after 2485 [-358..819] | 1766 [-327..645] | 1789 [-683..449]
  - 0.002 s: before 1259 [-360..819] | 1148 [-327..655] | 847 [-683..457]; after 1925 [-354..819] | 1180 [-327..643] | 1353 [-683..449]
  - 0.005 s: before 655 [-360..827] | 799 [-327..661] | 339 [-683..445]; after 1051 [-362..819] | 390 [-323..635] | 604 [-683..461]
  - 0.01 s: before 367 [-356..823] | 637 [-327..651] | 105 [-683..443]; after 377 [-366..823] | -417 [-319..633] | 10 [-683..479]
  - 0.02 s: before 197 [-358..825] | 533 [-333..659] | 20 [-683..445]; after 75 [-362..823] | -1067 [-325..621] | -254 [-693..491]
  - 0.05 s: before -31 [-370..822] | 345 [-301..677] | -107 [-675..433]; after 76 [-366..827] | -1237 [-325..603] | -500 [-691..457]
  - 0.1 s: before 52 [-368..830] | 383 [-259..625] | -189 [-677..435]; after 60 [-364..815] | -1201 [-267..585] | -638 [-703..513]
  - 0.2 s: before -36 [-376..814] | 319 [-191..569] | -207 [-635..493]; after -72 [-318..811] | -989 [-201..625] | -776 [-725..447]
  - 0.5 s: before -72 [-374..816] | 163 [-197..563] | -339 [-617..541]; after -180 [-322..783] | -922 [-188..659] | -792 [-766..441]
  - 1 s: before -60 [-291..770] | 349 [-232..577] | -271 [-570..528]; after 32 [-296..875] | -445 [-195..689] | -570 [-658..519]
  - 2 s: before 177 [-365..830] | 359 [-325..540] | -697 [-541..390]; after 17 [-218..844] | -33 [-149..650] | -472 [-622..563]
  - 5 s: before 4 [-291..785] | 215 [-321..658] | 44 [-623..253]; after -127 [-465..776] | 404 [-204..490] | -521 [-441..391]
  - 10 s: before -165 [-411..733] | 513 [-181..442] | -406 [-705..311]; after 129 [-647..902] | -170 [-86..626] | -96 [-478..211]
  - 20 s: before -41 [-241..690] | 291 [-191..676] | -98 [-802..306]; after 11 [-503..739] | 312 [-353..528] | -44 [-624..160]
  - 30 s: before -256 [-407..756] | 56 [-223..852] | -108 [-765..165]; after -172 [-264..719] | 87 [-162..424] | -58 [-655..319]
  - 60 s: before -35 [-352..572] | 104 [-332..538] | -467 [-610..138]; after -60 [-233..745] | 227 [-294..790] | 272 [-1130..468]
  - 120 s: before 61 [-163..860] | 384 [-150..368] | 150 [-730..394]; after -103 [-120..827] | -2 [-384..787] | 190 [-590..324]
  - 300 s: before -202 [-635..491] | 69 [-458..370] | 1 [-868..414]; after -3337 [-144..605] | -3182 [-402..515] | -2775 [-877..315]
  - 600 s: before 30 [-251..790] | 81 [-644..785] | 375 [-868..386]; after -114 [-267..933] | 154 [-249..802] | -99 [-487..628]
  - 1800 s: before 59 [-230..744] | 473 [-199..377] | 148 [-718..472]; after 18 [-129..1047] | 192 [-410..506] | 78 [-774..262]

#### bid down (moves 8,721 | 9,337 | 9,907)

- size_at_the_best_quote: just before 7,939/413/369 | 8,547/464/326 | 8,905/475/527; since, with 0.000604/0.0124/4.29 | 0.00048/0.0108/4.19 | 0.000546/0.0114/3.95; since, against 0.000951/0.613/19.3 | 0.00168/1.09/13.8 | 0.00119/0.591/12
  - 0.0001 s: before 7305 [-1064..831] | 7776 [-1331..1822] | 8146 [-1501..1315]; after -2405 [-1057..834] | -2450 [-1327..1822] | -3138 [-1501..1312]
  - 0.0002 s: before 7126 [-1064..828] | 7583 [-1331..1822] | 7959 [-1501..1314]; after -2636 [-1059..834] | -2660 [-1327..1821] | -3226 [-1501..1310]
  - 0.0005 s: before 6457 [-1065..828] | 6641 [-1333..1822] | 7134 [-1499..1315]; after -2849 [-1056..834] | -2852 [-1327..1823] | -3360 [-1501..1310]
  - 0.001 s: before 5694 [-1073..828] | 5784 [-1333..1822] | 6307 [-1499..1316]; after -2831 [-1063..836] | -2765 [-1327..1824] | -3225 [-1501..1313]
  - 0.002 s: before 4648 [-1072..829] | 4681 [-1332..1818] | 5309 [-1500..1310]; after -2565 [-1066..830] | -2511 [-1326..1822] | -2794 [-1502..1314]
  - 0.005 s: before 3390 [-1062..821] | 3228 [-1342..1818] | 3872 [-1501..1316]; after -1852 [-1071..826] | -1863 [-1330..1827] | -2001 [-1502..1322]
  - 0.01 s: before 2551 [-1068..811] | 2308 [-1342..1822] | 2987 [-1500..1297]; after -1226 [-1069..825] | -1296 [-1321..1832] | -1145 [-1504..1338]
  - 0.02 s: before 1895 [-1071..826] | 1559 [-1342..1827] | 2557 [-1501..1312]; after -892 [-1054..812] | -936 [-1312..1825] | -677 [-1499..1352]
  - 0.05 s: before 1551 [-1082..836] | 886 [-1310..1823] | 2450 [-1512..1295]; after -660 [-1038..808] | -571 [-1321..1822] | -424 [-1489..1343]
  - 0.1 s: before 1471 [-1081..812] | 639 [-1327..1812] | 2491 [-1493..1277]; after -452 [-1025..785] | -471 [-1320..1795] | -464 [-1492..1307]
  - 0.2 s: before 1332 [-1070..828] | 558 [-1306..1784] | 2401 [-1492..1232]; after -486 [-1015..773] | -420 [-1303..1808] | -390 [-1494..1277]
  - 0.5 s: before 901 [-1011..849] | 398 [-1270..1852] | 2030 [-1471..1197]; after -427 [-1040..739] | -557 [-1263..1867] | -160 [-1518..1149]
  - 1 s: before 717 [-994..754] | 166 [-1321..1812] | 1916 [-1519..1161]; after -322 [-1026..770] | -595 [-1256..1850] | 177 [-1538..1114]
  - 2 s: before 251 [-1040..823] | -108 [-1242..1845] | 1805 [-1496..1258]; after -180 [-1044..701] | -480 [-1187..1826] | 475 [-1540..1117]
  - 5 s: before 100 [-1148..707] | -356 [-1207..1828] | 1355 [-1419..1333]; after -403 [-960..1059] | -257 [-1326..1621] | 798 [-1611..1248]
  - 10 s: before -33 [-1099..743] | -583 [-1425..1886] | 1328 [-1446..1299]; after 60 [-975..726] | -239 [-1213..1589] | 1124 [-1647..1224]
  - 20 s: before -78 [-933..712] | -712 [-1346..1716] | 1361 [-1521..1199]; after -5 [-1017..949] | -361 [-1583..1696] | 840 [-1487..1287]
  - 30 s: before -12 [-1118..870] | -401 [-1318..1867] | 1342 [-1561..1368]; after 175 [-960..797] | -599 [-1786..1782] | 781 [-1443..1247]
  - 60 s: before -222 [-1019..682] | -747 [-1588..1762] | 1097 [-1675..1125]; after -274 [-1022..749] | -453 [-1423..2111] | 993 [-1461..1231]
  - 120 s: before -3 [-967..649] | -550 [-1639..2076] | 915 [-1429..1204]; after -296 [-1131..685] | -458 [-1443..1982] | 978 [-1229..1434]
  - 300 s: before -312 [-1155..665] | -725 [-1646..2404] | 1163 [-1568..990]; after 200 [-892..842] | -560 [-1610..2459] | 766 [-1683..1516]
  - 600 s: before 86 [-1366..495] | -574 [-1848..1961] | 777 [-1234..1149]; after -262 [-981..557] | -690 [-1907..2374] | 1022 [-1331..1160]
  - 1800 s: before -117 [-1068..833] | -613 [-1190..2374] | 998 [-1538..1186]; after 283 [-945..570] | -442 [-1392..2371] | 1136 [-1340..1401]
- size_of_the_best_2_levels: just before 7,032/1,397/292 | 7,631/1,468/238 | 7,746/1,773/388; since, with 0.000594/0.0166/6.73 | 0.000541/0.0201/10.9 | 0.000536/0.0182/6.86; since, against 0.00242/1.09/27.4 | 0.00308/1.13/25.6 | 0.00274/0.801/22.2
  - 0.0001 s: before 5413 [-946..597] | 5915 [-1958..3689] | 5734 [-2246..624]; after -2731 [-946..597] | -1753 [-1958..3689] | -3302 [-2246..624]
  - 0.0002 s: before 5235 [-946..595] | 5724 [-1958..3689] | 5574 [-2246..623]; after -2856 [-946..597] | -1929 [-1958..3689] | -3400 [-2245..623]
  - 0.0005 s: before 4585 [-947..600] | 4960 [-1960..3688] | 4774 [-2244..624]; after -3024 [-947..597] | -2166 [-1957..3691] | -3492 [-2245..622]
  - 0.001 s: before 3957 [-952..595] | 4278 [-1959..3687] | 4100 [-2244..624]; after -3000 [-946..600] | -2172 [-1956..3693] | -3381 [-2245..620]
  - 0.002 s: before 3066 [-955..590] | 3454 [-1958..3687] | 3352 [-2244..620]; after -2819 [-948..605] | -2016 [-1955..3692] | -3019 [-2245..617]
  - 0.005 s: before 2060 [-956..587] | 2350 [-1957..3690] | 2184 [-2243..618]; after -2165 [-944..599] | -1409 [-1954..3693] | -2242 [-2243..620]
  - 0.01 s: before 1370 [-963..577] | 1573 [-1953..3684] | 1575 [-2244..628]; after -1599 [-957..597] | -879 [-1948..3699] | -1441 [-2242..630]
  - 0.02 s: before 900 [-946..589] | 943 [-1957..3686] | 1223 [-2245..645]; after -1148 [-954..589] | -502 [-1937..3700] | -1046 [-2237..627]
  - 0.05 s: before 593 [-957..596] | 575 [-1958..3687] | 1195 [-2245..660]; after -950 [-969..611] | -226 [-1938..3691] | -984 [-2225..629]
  - 0.1 s: before 360 [-949..593] | 432 [-1945..3693] | 1221 [-2229..666]; after -794 [-952..603] | -292 [-1934..3690] | -1134 [-2232..640]
  - 0.2 s: before 164 [-953..602] | 365 [-1967..3690] | 1159 [-2254..698]; after -866 [-972..599] | -247 [-1947..3685] | -1025 [-2225..581]
  - 0.5 s: before -20 [-998..562] | 259 [-1945..3670] | 1123 [-2285..659]; after -836 [-920..606] | -241 [-1936..3712] | -673 [-2231..508]
  - 1 s: before -321 [-958..580] | 46 [-1914..3704] | 947 [-2300..585]; after -828 [-929..661] | -295 [-1920..3708] | -478 [-2240..545]
  - 2 s: before -487 [-971..592] | -205 [-1867..3759] | 810 [-2298..580]; after -751 [-1017..658] | -337 [-1881..3665] | -514 [-2240..410]
  - 5 s: before -434 [-983..554] | -232 [-1799..3783] | 411 [-2157..452]; after -615 [-971..732] | -89 [-1905..3575] | -4 [-2313..425]
  - 10 s: before -440 [-1018..528] | -709 [-1808..3809] | 460 [-2219..521]; after -340 [-1020..607] | -247 [-1847..3543] | 77 [-2268..478]
  - 20 s: before -485 [-948..500] | -440 [-1650..3654] | 370 [-2207..567]; after -420 [-1238..796] | -69 [-2039..3555] | 31 [-2154..663]
  - 30 s: before -675 [-1282..667] | -58 [-1761..3572] | 442 [-2139..565]; after -388 [-1165..598] | -155 [-2174..3457] | 295 [-2197..824]
  - 60 s: before -826 [-1081..353] | -265 [-1954..3387] | 255 [-2285..547]; after -747 [-1242..655] | -265 [-2150..3653] | 288 [-2186..630]
  - 120 s: before -736 [-1166..521] | -213 [-2129..3530] | 126 [-2157..566]; after -316 [-1176..795] | -190 [-1944..3637] | 229 [-1834..360]
  - 300 s: before -594 [-1247..617] | -127 [-1996..3366] | 87 [-2169..622]; after -154 [-1079..821] | -411 [-2278..3628] | -346 [-2030..551]
  - 600 s: before -360 [-1317..490] | -163 [-2290..3513] | -50 [-1677..414]; after -519 [-1072..540] | -149 [-2236..3814] | 159 [-2043..369]
  - 1800 s: before -611 [-1224..655] | -202 [-2069..3614] | -87 [-1920..828]; after 70 [-1157..388] | -157 [-2059..3339] | 395 [-1689..613]
- size_of_the_best_3_levels: just before 6,374/2,090/257 | 7,107/2,016/214 | 6,775/2,850/282; since, with 0.000636/0.0228/9.82 | 0.000728/0.0447/17.7 | 0.000527/0.0235/8.45; since, against 0.0043/2.19/38.2 | 0.00446/1.94/53.4 | 0.00453/1.39/27.4
  - 0.0001 s: before 4082 [-1344..314] | 4883 [-2942..2919] | 3703 [-2633..-67]; after -3145 [-1346..314] | -1603 [-2942..2920] | -4398 [-2633..-66]
  - 0.0002 s: before 3945 [-1344..314] | 4763 [-2941..2919] | 3535 [-2633..-67]; after -3186 [-1348..314] | -1806 [-2942..2920] | -4345 [-2633..-68]
  - 0.0005 s: before 3354 [-1345..314] | 4129 [-2945..2919] | 2861 [-2631..-69]; after -3319 [-1347..315] | -2010 [-2942..2918] | -4358 [-2633..-72]
  - 0.001 s: before 2861 [-1345..315] | 3633 [-2944..2921] | 2259 [-2631..-60]; after -3223 [-1349..315] | -1993 [-2942..2917] | -4233 [-2633..-72]
  - 0.002 s: before 2183 [-1351..315] | 3024 [-2943..2921] | 1558 [-2631..-65]; after -3001 [-1349..315] | -1824 [-2942..2920] | -3852 [-2633..-66]
  - 0.005 s: before 1318 [-1351..313] | 2130 [-2945..2922] | 700 [-2631..-69]; after -2429 [-1338..313] | -1154 [-2942..2916] | -3108 [-2635..-64]
  - 0.01 s: before 743 [-1356..313] | 1577 [-2936..2924] | 103 [-2630..-72]; after -1746 [-1341..314] | -353 [-2940..2919] | -2348 [-2630..-72]
  - 0.02 s: before 320 [-1344..301] | 1076 [-2942..2932] | -178 [-2633..-47]; after -1299 [-1351..311] | 190 [-2938..2919] | -1846 [-2629..-81]
  - 0.05 s: before -17 [-1343..297] | 790 [-2944..2934] | -182 [-2636..-69]; after -1151 [-1365..315] | 401 [-2919..2927] | -1889 [-2627..-37]
  - 0.1 s: before -298 [-1343..312] | 778 [-2922..2922] | -315 [-2624..-19]; after -1149 [-1367..307] | 460 [-2905..2940] | -1933 [-2631..-21]
  - 0.2 s: before -477 [-1338..304] | 676 [-2917..2910] | -457 [-2631..-16]; after -1093 [-1383..292] | 532 [-2901..2935] | -1827 [-2616..-22]
  - 0.5 s: before -594 [-1387..325] | 569 [-2912..2951] | -678 [-2626..1]; after -1111 [-1378..264] | 411 [-2881..2919] | -1723 [-2621..6]
  - 1 s: before -875 [-1431..313] | 415 [-2861..2889] | -626 [-2647..-47]; after -986 [-1443..277] | 392 [-2867..2952] | -1579 [-2625..-40]
  - 2 s: before -981 [-1398..280] | 246 [-3032..2946] | -867 [-2607..-65]; after -948 [-1554..341] | 448 [-2888..3039] | -1618 [-2574..-50]
  - 5 s: before -1017 [-1471..230] | 285 [-2896..2942] | -1208 [-2662..-49]; after -1179 [-1612..282] | 319 [-2799..2954] | -1362 [-2596..-204]
  - 10 s: before -1233 [-1522..325] | 45 [-2884..3117] | -1195 [-2600..-40]; after -1088 [-1752..257] | 482 [-2841..2924] | -1418 [-2674..-142]
  - 20 s: before -1014 [-1440..385] | -115 [-2718..3042] | -1251 [-2682..-76]; after -1279 [-1640..369] | 336 [-2759..3000] | -1266 [-2552..64]
  - 30 s: before -1189 [-1632..335] | 189 [-2864..3202] | -1206 [-2712..-269]; after -1130 [-1705..373] | 239 [-2654..2992] | -1308 [-2648..220]
  - 60 s: before -1340 [-1523..307] | 126 [-2788..3106] | -1297 [-2664..-413]; after -1230 [-1695..185] | 281 [-2728..3006] | -1414 [-2609..-115]
  - 120 s: before -1134 [-1365..587] | 177 [-2868..3212] | -1432 [-2391..-144]; after -720 [-1574..446] | 187 [-2807..3004] | -1486 [-2459..-355]
  - 300 s: before -1295 [-1601..417] | 105 [-2874..2806] | -1433 [-2405..-37]; after -874 [-1540..400] | 75 [-3229..3195] | -2054 [-2321..169]
  - 600 s: before -1326 [-1411..520] | 2 [-2852..3012] | -1655 [-2779..-21]; after -947 [-1424..612] | 128 [-2575..3201] | -1639 [-2894..-460]
  - 1800 s: before -1395 [-1526..279] | -124 [-2683..3335] | -1356 [-2392..203]; after -711 [-1220..238] | 83 [-2987..2941] | -1300 [-2145..-275]
- size_of_the_best_5_levels: just before 5,534/3,040/147 | 6,401/2,792/144 | 5,663/4,028/216; since, with 0.000746/0.0868/17.5 | 0.000803/0.115/30.4 | 0.000599/0.0402/12.1; since, against 0.00535/3.92/65.2 | 0.00483/2.54/61.5 | 0.00569/3.01/62.7
  - 0.0001 s: before 2356 [-1675..295] | 3446 [-3437..3354] | 1469 [-4526..894]; after -2520 [-1674..294] | -1487 [-3437..3356] | -4025 [-4526..890]
  - 0.0002 s: before 2214 [-1677..295] | 3367 [-3438..3354] | 1345 [-4526..892]; after -2610 [-1673..294] | -1634 [-3437..3356] | -4012 [-4526..890]
  - 0.0005 s: before 1807 [-1678..295] | 2841 [-3442..3354] | 835 [-4526..890]; after -2741 [-1674..294] | -1777 [-3437..3354] | -4103 [-4524..888]
  - 0.001 s: before 1488 [-1674..292] | 2448 [-3442..3355] | 460 [-4528..895]; after -2716 [-1676..293] | -1721 [-3441..3355] | -4062 [-4524..890]
  - 0.002 s: before 1060 [-1672..292] | 1916 [-3448..3353] | 6 [-4523..896]; after -2526 [-1679..295] | -1493 [-3440..3356] | -3802 [-4528..888]
  - 0.005 s: before 489 [-1679..290] | 1236 [-3451..3352] | -625 [-4521..901]; after -1914 [-1686..292] | -651 [-3442..3354] | -3005 [-4530..889]
  - 0.01 s: before 114 [-1675..291] | 882 [-3448..3354] | -989 [-4523..877]; after -1178 [-1688..292] | 300 [-3440..3354] | -2203 [-4529..887]
  - 0.02 s: before -132 [-1680..294] | 494 [-3439..3352] | -1274 [-4517..881]; after -523 [-1687..294] | 952 [-3444..3349] | -1509 [-4536..897]
  - 0.05 s: before -325 [-1685..293] | 213 [-3438..3344] | -1295 [-4529..869]; after -821 [-1678..310] | 403 [-3437..3356] | -2052 [-4542..873]
  - 0.1 s: before -542 [-1689..291] | 159 [-3401..3350] | -1457 [-4517..887]; after -990 [-1663..307] | 133 [-3443..3343] | -2342 [-4545..879]
  - 0.2 s: before -644 [-1716..293] | 21 [-3371..3333] | -1542 [-4512..879]; after -1038 [-1690..312] | 96 [-3439..3352] | -2353 [-4524..913]
  - 0.5 s: before -728 [-1729..286] | 34 [-3338..3341] | -1637 [-4508..857]; after -989 [-1713..325] | 82 [-3414..3378] | -2334 [-4512..895]
  - 1 s: before -957 [-1649..267] | -6 [-3299..3310] | -1631 [-4543..869]; after -992 [-1717..336] | 103 [-3353..3411] | -2157 [-4548..918]
  - 2 s: before -1042 [-1733..241] | -140 [-3272..3317] | -1832 [-4510..749]; after -1011 [-1706..386] | 176 [-3286..3411] | -2209 [-4520..832]
  - 5 s: before -932 [-1743..302] | -187 [-3277..3347] | -2058 [-4429..695]; after -878 [-1698..285] | 150 [-3161..3284] | -2224 [-4543..800]
  - 10 s: before -1157 [-1686..370] | -165 [-3323..3338] | -2150 [-4446..797]; after -971 [-1743..318] | 72 [-3184..3367] | -2066 [-4587..970]
  - 20 s: before -1058 [-1620..354] | -131 [-3360..3299] | -2239 [-4375..851]; after -1188 [-1649..383] | -136 [-3118..3356] | -2141 [-4578..1246]
  - 30 s: before -1066 [-1765..372] | -361 [-3339..3246] | -2374 [-4648..867]; after -1298 [-1728..466] | -229 [-3284..3219] | -2012 [-4499..1142]
  - 60 s: before -1079 [-1657..209] | -361 [-3296..3131] | -2387 [-4512..760]; after -1221 [-1604..396] | -197 [-3099..3221] | -2164 [-4659..972]
  - 120 s: before -1312 [-1738..289] | -356 [-3098..3084] | -2252 [-4655..884]; after -1039 [-1956..491] | -300 [-3247..3140] | -2386 [-4370..803]
  - 300 s: before -1359 [-2068..343] | -519 [-3370..2939] | -2533 [-4328..776]; after -743 [-2006..706] | -259 [-3315..3115] | -3005 [-4380..776]
  - 600 s: before -1246 [-1626..806] | -366 [-3422..3189] | -2738 [-4372..754]; after -1058 [-1898..741] | -124 [-3230..3089] | -2668 [-4101..492]
  - 1800 s: before -1440 [-1755..352] | -445 [-2982..3244] | -2436 [-4105..924]; after -819 [-2118..605] | -259 [-3504..2835] | -2300 [-3767..1030]
- size_of_the_best_10_levels: just before 4,791/3,850/80 | 5,999/3,248/90 | 4,998/4,798/111; since, with 0.00158/1.85/58.5 | 0.00173/2.49/99.6 | 0.00137/0.87/55.8; since, against 0.0143/12.6/248 | 0.0127/5.71/94.6 | 0.0157/12.4/341
  - 0.0001 s: before 889 [-4400..-313] | 2665 [-3992..1957] | 117 [-5002..950]; after -1592 [-4400..-313] | -5 [-3991..1957] | -2859 [-5000..946]
  - 0.0002 s: before 832 [-4400..-315] | 2634 [-3992..1957] | 68 [-5002..950]; after -1660 [-4400..-313] | -155 [-3991..1957] | -2882 [-5000..946]
  - 0.0005 s: before 600 [-4400..-314] | 2298 [-3992..1959] | -176 [-5002..949]; after -1759 [-4400..-309] | -277 [-3995..1955] | -2940 [-5000..946]
  - 0.001 s: before 383 [-4400..-317] | 2092 [-3992..1962] | -391 [-5002..950]; after -1702 [-4402..-309] | -257 [-3990..1956] | -2915 [-4999..953]
  - 0.002 s: before 182 [-4400..-317] | 1815 [-3992..1962] | -652 [-5006..953]; after -1528 [-4400..-311] | -94 [-3988..1959] | -2666 [-5002..953]
  - 0.005 s: before -111 [-4401..-311] | 1415 [-3995..1961] | -1048 [-5007..953]; after -1160 [-4401..-310] | 468 [-3993..1960] | -2030 [-5001..949]
  - 0.01 s: before -290 [-4401..-317] | 1167 [-4002..1960] | -1264 [-5005..954]; after -572 [-4400..-307] | 1215 [-3991..1962] | -1368 [-5003..956]
  - 0.02 s: before -432 [-4399..-322] | 999 [-3995..1954] | -1426 [-5005..951]; after -154 [-4406..-298] | 1716 [-4001..1958] | -972 [-4997..966]
  - 0.05 s: before -554 [-4407..-319] | 884 [-3992..1959] | -1394 [-5017..932]; after -450 [-4403..-276] | 1307 [-4004..1963] | -1505 [-4993..959]
  - 0.1 s: before -603 [-4406..-359] | 903 [-3991..1964] | -1428 [-5021..930]; after -687 [-4405..-313] | 1104 [-4005..1948] | -1781 [-4991..977]
  - 0.2 s: before -603 [-4390..-358] | 938 [-4002..1952] | -1414 [-5027..929]; after -766 [-4419..-318] | 1124 [-3982..1949] | -1820 [-4971..994]
  - 0.5 s: before -683 [-4391..-337] | 838 [-3995..1971] | -1472 [-5034..924]; after -645 [-4410..-332] | 1148 [-3989..1960] | -1877 [-4962..945]
  - 1 s: before -853 [-4372..-379] | 782 [-4041..1955] | -1515 [-5058..948]; after -749 [-4439..-302] | 1082 [-3998..1948] | -1719 [-5000..924]
  - 2 s: before -940 [-4382..-402] | 680 [-4019..1839] | -1487 [-4978..920]; after -741 [-4454..-336] | 1139 [-4030..1926] | -1711 [-4963..903]
  - 5 s: before -941 [-4344..-475] | 803 [-3940..1838] | -1701 [-4960..931]; after -650 [-4381..-287] | 997 [-3977..1899] | -1809 [-4925..794]
  - 10 s: before -917 [-4357..-426] | 705 [-3897..1905] | -1896 [-4988..894]; after -735 [-4433..-277] | 1121 [-3865..1907] | -1686 [-4888..854]
  - 20 s: before -867 [-4416..-354] | 814 [-3838..1846] | -1881 [-5003..834]; after -898 [-4434..-368] | 826 [-3867..2013] | -1862 [-5005..833]
  - 30 s: before -826 [-4362..-262] | 512 [-3633..1924] | -2341 [-4992..788]; after -930 [-4615..-557] | 623 [-3778..2105] | -2023 [-4947..897]
  - 60 s: before -1007 [-4424..-636] | 555 [-3803..1926] | -2207 [-4921..794]; after -1083 [-4432..-533] | 721 [-3750..2093] | -1721 [-4957..868]
  - 120 s: before -1068 [-4561..-477] | 655 [-3763..1793] | -2651 [-4808..1005]; after -1085 [-4469..-131] | 387 [-3918..1980] | -2173 [-5006..891]
  - 300 s: before -1328 [-4764..-584] | 449 [-4150..1991] | -2444 [-4698..1347]; after -928 [-4454..-154] | 435 [-3735..2161] | -2485 [-4849..1232]
  - 600 s: before -799 [-4418..-83] | 533 [-3748..1747] | -2273 [-4856..943]; after -1206 [-4507..-404] | 760 [-3791..1969] | -2172 [-4700..1027]
  - 1800 s: before -1388 [-4701..-117] | 525 [-3572..2106] | -2188 [-4797..797]; after -1102 [-4658..-18] | 1007 [-3933..2119] | -2494 [-4597..736]
- size_of_the_whole_book: just before 752/7,964/5 | 4/9,333/0 | 528/9,369/10; since, with 0.0127/2.93/85.5 | 0.0012/0.00532/0.0369 | 0.0072/2.33/65.3; since, against 21.9/1.66e+03/2.78e+04 | 9.61e+03/2.1e+04/3.55e+04 | 46.2/2.44e+03/1.27e+04
  - 0.0001 s: before -7215 [-8678..-8081] | -9329 [-9337..-9336] | -8846 [-9879..-9139]; after -7167 [-8678..-8081] | -9329 [-9337..-9336] | -8819 [-9879..-9137]
  - 0.0002 s: before -7216 [-8678..-8081] | -9329 [-9337..-9337] | -8845 [-9879..-9139]; after -7165 [-8678..-8081] | -9329 [-9337..-9336] | -8817 [-9879..-9137]
  - 0.0005 s: before -7221 [-8678..-8081] | -9329 [-9337..-9337] | -8850 [-9879..-9140]; after -7155 [-8678..-8081] | -9329 [-9337..-9336] | -8814 [-9879..-9137]
  - 0.001 s: before -7233 [-8678..-8081] | -9329 [-9337..-9337] | -8874 [-9879..-9138]; after -7140 [-8678..-8081] | -9329 [-9337..-9336] | -8811 [-9879..-9137]
  - 0.002 s: before -7247 [-8678..-8080] | -9328 [-9337..-9337] | -8878 [-9879..-9138]; after -7127 [-8678..-8080] | -9331 [-9337..-9337] | -8802 [-9879..-9135]
  - 0.005 s: before -7245 [-8678..-8082] | -9330 [-9337..-9337] | -8884 [-9879..-9138]; after -7088 [-8678..-8082] | -9329 [-9337..-9335] | -8762 [-9879..-9135]
  - 0.01 s: before -7279 [-8678..-8080] | -9330 [-9337..-9337] | -8896 [-9879..-9140]; after -7061 [-8678..-8080] | -9327 [-9337..-9337] | -8759 [-9879..-9136]
  - 0.02 s: before -7277 [-8680..-8080] | -9332 [-9337..-9335] | -8928 [-9879..-9139]; after -7054 [-8678..-8076] | -9325 [-9337..-9337] | -8736 [-9879..-9136]
  - 0.05 s: before -7296 [-8680..-8076] | -9334 [-9337..-9335] | -8950 [-9879..-9141]; after -7144 [-8678..-8078] | -9327 [-9337..-9337] | -8794 [-9879..-9135]
  - 0.1 s: before -7329 [-8682..-8081] | -9334 [-9337..-9337] | -8940 [-9878..-9136]; after -7233 [-8679..-8069] | -9335 [-9337..-9337] | -8882 [-9879..-9131]
  - 0.2 s: before -7374 [-8678..-8085] | -9336 [-9337..-9336] | -8978 [-9881..-9136]; after -7273 [-8681..-8058] | -9337 [-9337..-9336] | -8928 [-9877..-9123]
  - 0.5 s: before -7500 [-8678..-8074] | -9334 [-9337..-9336] | -9033 [-9880..-9138]; after -7298 [-8678..-8035] | -9337 [-9337..-9333] | -8994 [-9879..-9113]
  - 1 s: before -7516 [-8679..-8088] | -9336 [-9337..-9334] | -9066 [-9885..-9092]; after -7304 [-8673..-8032] | -9335 [-9337..-9335] | -8990 [-9875..-9121]
  - 2 s: before -7519 [-8683..-8082] | -9335 [-9337..-9334] | -9068 [-9885..-9089]; after -7300 [-8673..-8049] | -9335 [-9337..-9334] | -9012 [-9877..-9109]
  - 5 s: before -7565 [-8683..-8094] | -9335 [-9337..-9332] | -9149 [-9883..-9123]; after -7409 [-8683..-8056] | -9335 [-9337..-9334] | -9073 [-9873..-9119]
  - 10 s: before -7541 [-8681..-8017] | -9335 [-9337..-9325] | -9176 [-9879..-9110]; after -7352 [-8688..-8051] | -9335 [-9337..-9333] | -9035 [-9873..-9146]
  - 20 s: before -7607 [-8681..-8055] | -9333 [-9337..-9320] | -9190 [-9879..-9123]; after -7449 [-8708..-8005] | -9335 [-9337..-9328] | -9093 [-9873..-9125]
  - 30 s: before -7616 [-8678..-8109] | -9333 [-9337..-9314] | -9227 [-9877..-9115]; after -7632 [-8683..-8005] | -9334 [-9337..-9317] | -9138 [-9859..-9060]
  - 60 s: before -7541 [-8667..-8070] | -9332 [-9337..-9298] | -9177 [-9893..-9114]; after -7639 [-8695..-8027] | -9333 [-9337..-9291] | -9166 [-9855..-9009]
  - 120 s: before -7717 [-8691..-8034] | -9331 [-9337..-9261] | -9231 [-9876..-8987]; after -7749 [-8662..-7996] | -9327 [-9337..-9267] | -9164 [-9866..-9125]
  - 300 s: before -7710 [-8668..-7899] | -9329 [-9337..-9213] | -9284 [-9876..-9126]; after -7720 [-8677..-8013] | -9311 [-9334..-9203] | -9274 [-9856..-9105]
  - 600 s: before -7729 [-8659..-8018] | -9326 [-9335..-9132] | -9202 [-9859..-9136]; after -7915 [-8676..-7868] | -9301 [-9334..-9119] | -9384 [-9847..-9161]
  - 1800 s: before -8027 [-8607..-7876] | -9310 [-9324..-8664] | -9166 [-9857..-9050]; after -7858 [-8612..-7601] | -9269 [-9329..-8633] | -9440 [-9801..-8911]
- line_20s_side: just before 4,346/3,901/474 | 4,664/4,249/424 | 4,456/4,907/544; since, with 0.0154/6.02/30.6 | 0.0162/8.3/31.8 | 0.0225/6.44/27.4; since, against 0.0322/7.7/27.6 | 0.0353/6.67/28 | 0.0602/8.26/31.2
  - 0.0001 s: before 440 [-743..-25] | 412 [-405..802] | -452 [-1301..117]; after 1322 [-743..-25] | 1335 [-405..802] | 428 [-1301..117]
  - 0.0002 s: before 412 [-743..-25] | 376 [-405..802] | -481 [-1301..117]; after 1323 [-743..-25] | 1334 [-405..802] | 429 [-1301..117]
  - 0.0005 s: before 325 [-744..-25] | 285 [-405..802] | -569 [-1301..117]; after 1321 [-743..-25] | 1338 [-405..800] | 431 [-1301..117]
  - 0.001 s: before 255 [-743..-25] | 190 [-405..802] | -655 [-1301..117]; after 1320 [-742..-25] | 1341 [-405..800] | 435 [-1303..117]
  - 0.002 s: before 169 [-743..-25] | 107 [-406..801] | -716 [-1301..117]; after 1315 [-742..-27] | 1331 [-405..800] | 430 [-1303..117]
  - 0.005 s: before 123 [-743..-22] | 44 [-405..808] | -750 [-1301..117]; after 1304 [-741..-28] | 1341 [-404..800] | 405 [-1305..117]
  - 0.01 s: before 127 [-745..-20] | 26 [-403..809] | -697 [-1299..119]; after 1292 [-735..-30] | 1324 [-405..798] | 371 [-1309..117]
  - 0.02 s: before 149 [-741..-24] | 100 [-399..812] | -682 [-1307..122]; after 1277 [-737..-26] | 1329 [-406..796] | 338 [-1310..119]
  - 0.05 s: before 199 [-737..-17] | 245 [-402..809] | -700 [-1308..125]; after 1250 [-734..-27] | 1263 [-401..809] | 325 [-1313..120]
  - 0.1 s: before 109 [-744..-22] | 313 [-405..812] | -680 [-1304..118]; after 1248 [-745..-19] | 1279 [-401..796] | 339 [-1280..131]
  - 0.2 s: before 65 [-715..-36] | 420 [-398..778] | -668 [-1316..112]; after 1218 [-712..-37] | 1280 [-403..809] | 330 [-1256..132]
  - 0.5 s: before -6 [-713..-8] | 433 [-436..802] | -618 [-1400..133]; after 1247 [-672..-35] | 1303 [-442..791] | 289 [-1266..137]
  - 1 s: before -51 [-688..-37] | 427 [-427..748] | -588 [-1305..129]; after 1147 [-654..-57] | 1286 [-454..811] | 357 [-1270..126]
  - 2 s: before -104 [-618..-79] | 396 [-469..758] | -541 [-1225..159]; after 1147 [-639..-60] | 1366 [-474..864] | 245 [-1214..89]
  - 5 s: before -118 [-582..35] | 295 [-438..738] | -680 [-1259..260]; after 1098 [-580..79] | 1359 [-488..718] | 2 [-1237..-10]
  - 10 s: before -277 [-575..45] | 145 [-360..589] | -698 [-1113..248]; after 1256 [-628..13] | 1373 [-380..730] | -71 [-1298..38]
  - 20 s: before 107 [-679..109] | 321 [-348..358] | -728 [-1435..189]; after -488 [-772..146] | 142 [-260..428] | -923 [-1004..121]
  - 30 s: before 108 [-615..81] | 377 [-334..423] | -825 [-1072..64]; after 26 [-648..247] | 92 [-258..565] | -939 [-1141..103]
  - 60 s: before -171 [-696..33] | 426 [-215..530] | -580 [-1045..183]; after -187 [-622..124] | 397 [-297..802] | -1056 [-1102..159]
  - 120 s: before 73 [-509..296] | 257 [-382..568] | -1282 [-953..136]; after 51 [-724..-105] | 422 [-155..533] | -679 [-966..105]
  - 300 s: before -314 [-648..256] | 254 [-504..619] | -694 [-720..197]; after -188 [-777..143] | 462 [-237..735] | -896 [-1049..112]
  - 600 s: before -118 [-694..56] | 236 [-353..841] | -868 [-828..217]; after -236 [-795..-167] | 565 [-355..682] | -843 [-923..164]
  - 1800 s: before 202 [-705..-52] | 292 [-381..487] | -626 [-1021..33]; after -486 [-550..145] | 641 [-340..560] | -1039 [-1056..253]
- line_20s_turn: just before 4,881/3,117/723 | 5,525/3,117/695 | 5,500/3,502/905; since, with 0.000776/0.0342/3.88 | 0.000774/0.0304/3.59 | 0.000922/0.0836/4.66; since, against 0.00318/0.122/4.88 | 0.00268/0.161/4.78 | 0.00392/0.19/4.55
  - 0.0001 s: before 1748 [-490..163] | 2388 [-281..383] | 1977 [-63..452]; after 5590 [-492..163] | 6471 [-283..383] | 6145 [-61..452]
  - 0.0002 s: before 1605 [-490..163] | 2179 [-281..383] | 1793 [-63..452]; after 5555 [-492..161] | 6429 [-283..383] | 6125 [-63..452]
  - 0.0005 s: before 1178 [-490..163] | 1727 [-283..379] | 1388 [-63..452]; after 5451 [-492..163] | 6313 [-279..391] | 6051 [-63..452]
  - 0.001 s: before 780 [-493..163] | 1315 [-283..379] | 1010 [-65..454]; after 5268 [-496..165] | 6112 [-281..387] | 5903 [-63..450]
  - 0.002 s: before 394 [-499..167] | 963 [-281..375] | 671 [-61..452]; after 4901 [-498..165] | 5719 [-279..389] | 5651 [-63..450]
  - 0.005 s: before 65 [-494..161] | 590 [-277..391] | 423 [-59..452]; after 4085 [-494..157] | 4749 [-287..379] | 4927 [-65..451]
  - 0.01 s: before -30 [-492..165] | 234 [-271..397] | 302 [-55..450]; after 3179 [-484..185] | 3872 [-277..393] | 4120 [-59..445]
  - 0.02 s: before 43 [-503..173] | 71 [-287..433] | 252 [-46..452]; after 2344 [-465..185] | 3282 [-268..389] | 3427 [-52..441]
  - 0.05 s: before 121 [-481..180] | 257 [-279..445] | 311 [-59..453]; after 1745 [-448..118] | 2651 [-278..382] | 2898 [-51..448]
  - 0.1 s: before 63 [-479..150] | 204 [-318..458] | 262 [-68..470]; after 1386 [-432..122] | 2370 [-251..342] | 2617 [-59..441]
  - 0.2 s: before 56 [-459..83] | 235 [-300..480] | 265 [-92..469]; after 1113 [-347..211] | 1984 [-269..273] | 2344 [-97..480]
  - 0.5 s: before 8 [-417..55] | 231 [-256..449] | 347 [-66..484]; after 908 [-356..177] | 1556 [-351..272] | 1834 [-93..482]
  - 1 s: before -17 [-442..122] | 14 [-321..381] | 339 [-159..460]; after 451 [-408..116] | 749 [-359..325] | 1467 [-142..475]
  - 2 s: before -53 [-488..255] | -43 [-255..450] | 391 [-243..447]; after 195 [-410..199] | 302 [-303..395] | 1331 [-155..436]
  - 5 s: before -99 [-478..36] | 21 [-265..451] | 164 [-39..448]; after 22 [-373..202] | -142 [-268..462] | 722 [-95..383]
  - 10 s: before -486 [-380..71] | -172 [-216..221] | 297 [-77..447]; after -86 [-414..-38] | 34 [-309..134] | 215 [-42..460]
  - 20 s: before -4 [-518..156] | -66 [-386..234] | 207 [3..395]; after -5708 [-515..-10] | -6305 [-511..242] | -5784 [-123..419]
  - 30 s: before 83 [-632..168] | -180 [-451..213] | 40 [-170..443]; after 207 [-501..109] | -27 [-378..284] | 100 [-81..453]
  - 60 s: before -243 [-476..1] | -221 [-310..311] | 547 [-83..326]; after -259 [-427..137] | -29 [-412..402] | -1 [-85..337]
  - 120 s: before -155 [-358..39] | -311 [-256..38] | 15 [-211..316]; after -20 [-565..77] | -12 [-354..220] | 188 [-91..643]
  - 300 s: before -98 [-359..41] | 209 [-204..152] | 218 [-177..486]; after -218 [-516..27] | -156 [-348..414] | 73 [-141..425]
  - 600 s: before -297 [-450..-58] | 146 [-171..292] | 232 [-271..499]; after -5 [-371..69] | 43 [-237..217] | 209 [-254..433]
  - 1800 s: before -142 [-439..-58] | -3 [-299..285] | 488 [-149..441]; after -280 [-384..-3] | -88 [-250..161] | 33 [-64..415]
- line_60s_side: just before 4,383/4,108/230 | 4,794/4,310/233 | 4,116/5,528/263; since, with 0.0749/23.7/92.4 | 0.221/27.6/96.5 | 0.147/19/73.6; since, against 0.234/24.9/94 | 0.277/23.7/84.3 | 0.527/28.2/107
  - 0.0001 s: before 272 [-1251..200] | 483 [-416..927] | -1414 [-1832..8]; after 865 [-1251..200] | 1007 [-416..927] | -898 [-1832..8]
  - 0.0002 s: before 246 [-1251..200] | 462 [-416..927] | -1433 [-1832..8]; after 865 [-1251..200] | 1006 [-416..927] | -897 [-1832..8]
  - 0.0005 s: before 208 [-1252..200] | 405 [-416..927] | -1483 [-1832..8]; after 867 [-1251..200] | 1010 [-416..927] | -891 [-1832..8]
  - 0.001 s: before 158 [-1255..200] | 361 [-416..927] | -1533 [-1832..8]; after 863 [-1251..200] | 1004 [-416..929] | -884 [-1833..8]
  - 0.002 s: before 118 [-1255..200] | 311 [-414..927] | -1555 [-1832..8]; after 849 [-1251..200] | 1001 [-416..929] | -889 [-1833..8]
  - 0.005 s: before 96 [-1258..200] | 273 [-413..925] | -1567 [-1834..8]; after 847 [-1251..204] | 992 [-416..928] | -884 [-1831..8]
  - 0.01 s: before 101 [-1258..200] | 278 [-414..924] | -1556 [-1832..9]; after 836 [-1250..204] | 998 [-416..928] | -901 [-1830..8]
  - 0.02 s: before 106 [-1258..196] | 321 [-410..929] | -1556 [-1830..6]; after 811 [-1250..207] | 1006 [-416..928] | -937 [-1823..8]
  - 0.05 s: before 107 [-1254..203] | 417 [-414..930] | -1572 [-1824..10]; after 799 [-1258..211] | 987 [-423..928] | -983 [-1820..2]
  - 0.1 s: before 42 [-1230..199] | 484 [-419..922] | -1527 [-1831..8]; after 809 [-1249..211] | 959 [-424..919] | -997 [-1820..0]
  - 0.2 s: before 13 [-1238..187] | 551 [-419..939] | -1391 [-1827..8]; after 821 [-1226..198] | 960 [-427..917] | -1021 [-1835..-19]
  - 0.5 s: before 16 [-1253..218] | 555 [-449..942] | -1427 [-1871..3]; after 730 [-1235..156] | 992 [-409..914] | -979 [-1861..-22]
  - 1 s: before -34 [-1270..204] | 572 [-448..931] | -1422 [-1879..16]; after 752 [-1256..178] | 1030 [-420..957] | -934 [-1889..-25]
  - 2 s: before -43 [-1178..180] | 578 [-471..985] | -1277 [-1916..-37]; after 781 [-1236..213] | 1088 [-376..962] | -956 [-1916..11]
  - 5 s: before -39 [-1156..260] | 627 [-493..1034] | -1380 [-1917..14]; after 706 [-1139..194] | 1128 [-480..839] | -1012 [-1927..11]
  - 10 s: before -50 [-1118..366] | 691 [-410..924] | -1347 [-2027..142]; after 733 [-1074..184] | 1161 [-460..910] | -935 [-2090..43]
  - 20 s: before 31 [-1202..251] | 696 [-400..869] | -1315 [-1986..15]; after 766 [-1107..197] | 1111 [-421..913] | -976 [-2139..110]
  - 30 s: before -100 [-1366..121] | 730 [-322..982] | -1302 [-1931..9]; after 730 [-1192..311] | 1215 [-365..981] | -1038 [-2072..77]
  - 60 s: before -89 [-1409..318] | 565 [-363..950] | -1632 [-1629..-45]; after -342 [-1109..364] | 460 [-354..910] | -1810 [-1697..-23]
  - 120 s: before 8 [-1172..374] | 502 [-389..1100] | -1725 [-1768..311]; after -110 [-1268..130] | 607 [-377..1065] | -1758 [-1752..-131]
  - 300 s: before -675 [-1094..304] | 82 [-708..1078] | -1364 [-1406..25]; after -62 [-1370..471] | 667 [-137..1060] | -1975 [-1383..309]
  - 600 s: before -83 [-1318..488] | 528 [-794..1077] | -1166 [-1442..-24]; after -469 [-1190..167] | 744 [-637..1123] | -1546 [-1732..38]
  - 1800 s: before -9 [-1197..426] | 159 [-346..1023] | -1068 [-1781..227]; after -517 [-1101..174] | 888 [-575..786] | -1459 [-1551..584]
- line_60s_turn: just before 5,159/3,306/256 | 5,825/3,321/191 | 5,758/3,826/323; since, with 0.000863/0.0446/5.45 | 0.00081/0.0347/4.25 | 0.000939/0.102/5.99; since, against 0.00341/0.16/6.51 | 0.00287/0.207/6.18 | 0.0041/0.285/5.65
  - 0.0001 s: before 1833 [-534..262] | 2485 [-259..304] | 1916 [-287..641]; after 5887 [-534..260] | 6745 [-259..304] | 6340 [-287..641]
  - 0.0002 s: before 1685 [-534..262] | 2281 [-259..304] | 1741 [-287..641]; after 5853 [-534..260] | 6701 [-259..304] | 6320 [-287..641]
  - 0.0005 s: before 1273 [-534..264] | 1809 [-259..302] | 1313 [-287..641]; after 5743 [-534..260] | 6591 [-259..304] | 6238 [-285..643]
  - 0.001 s: before 860 [-534..264] | 1377 [-259..302] | 912 [-285..641]; after 5554 [-534..264] | 6389 [-259..302] | 6088 [-285..643]
  - 0.002 s: before 486 [-538..278] | 1008 [-259..306] | 578 [-285..641]; after 5175 [-534..268] | 5997 [-259..302] | 5828 [-284..641]
  - 0.005 s: before 171 [-540..282] | 540 [-261..304] | 375 [-287..643]; after 4327 [-536..270] | 5008 [-257..302] | 5100 [-282..641]
  - 0.01 s: before 42 [-536..284] | 246 [-259..303] | 233 [-279..645]; after 3417 [-536..282] | 4126 [-255..302] | 4249 [-276..641]
  - 0.02 s: before 33 [-536..276] | 113 [-247..315] | 247 [-279..641]; after 2539 [-550..282] | 3501 [-254..308] | 3518 [-277..642]
  - 0.05 s: before 109 [-523..282] | 279 [-249..326] | 153 [-279..638]; after 1896 [-545..288] | 2834 [-250..307] | 2986 [-296..651]
  - 0.1 s: before 33 [-523..317] | 159 [-243..301] | 93 [-269..653]; after 1596 [-532..325] | 2458 [-248..318] | 2725 [-288..667]
  - 0.2 s: before 40 [-524..239] | 208 [-293..305] | 71 [-246..653]; after 1364 [-528..342] | 2065 [-237..298] | 2486 [-247..641]
  - 0.5 s: before 35 [-497..185] | 191 [-263..323] | 130 [-264..623]; after 1084 [-504..281] | 1736 [-259..325] | 1997 [-198..625]
  - 1 s: before -86 [-545..208] | 30 [-274..358] | 229 [-327..614]; after 532 [-510..263] | 1018 [-284..271] | 1653 [-147..628]
  - 2 s: before -28 [-485..310] | 100 [-305..333] | 292 [-352..574]; after 380 [-513..350] | 351 [-413..357] | 1040 [-336..506]
  - 5 s: before -89 [-557..271] | 37 [-309..268] | 41 [-363..531]; after 188 [-438..410] | -173 [-417..388] | 805 [-248..599]
  - 10 s: before -348 [-524..473] | 3 [-294..607] | -60 [-321..694]; after 80 [-507..470] | 180 [-298..285] | 529 [-311..486]
  - 20 s: before -124 [-637..252] | -307 [-298..309] | 211 [-470..756]; after 68 [-676..624] | -139 [-575..201] | 20 [-137..462]
  - 30 s: before 341 [-574..251] | -365 [-290..286] | 473 [-225..806]; after -201 [-663..314] | 93 [-397..378] | 252 [-308..588]
  - 60 s: before 80 [-737..395] | -81 [-332..290] | 676 [-105..671]; after -5983 [-810..471] | -6691 [-440..202] | -6221 [-189..441]
  - 120 s: before -242 [-735..279] | -8 [-320..275] | -85 [-63..459]; after 247 [-593..242] | 202 [-280..609] | 346 [-292..619]
  - 300 s: before -139 [-526..191] | -136 [-337..355] | 53 [-192..602]; after 134 [-554..139] | 5 [-353..489] | 211 [-186..832]
  - 600 s: before 88 [-693..107] | -68 [-155..348] | -1 [-222..664]; after -82 [-895..322] | 27 [-612..401] | 235 [-320..994]
  - 1800 s: before -36 [-731..317] | 136 [-290..149] | 226 [-295..547]; after -55 [-462..558] | -273 [-188..349] | -91 [-195..834]
- flow_300s_side: just before 4,350/4,268/103 | 4,939/4,330/68 | 3,365/6,468/74; since, with 2.88/123/443 | 4.25/160/555 | 3.29/99.3/487; since, against 5.66/136/569 | 7.82/132/557 | 9.52/183/568
  - 0.0001 s: before 79 [-2110..332] | 609 [-651..1813] | -3103 [-3360..863]; after 352 [-2110..330] | 808 [-651..1813] | -2914 [-3360..863]
  - 0.0002 s: before 71 [-2110..332] | 602 [-651..1813] | -3109 [-3360..863]; after 353 [-2110..330] | 811 [-651..1813] | -2914 [-3360..863]
  - 0.0005 s: before 45 [-2110..332] | 582 [-651..1813] | -3135 [-3360..863]; after 351 [-2110..330] | 812 [-651..1813] | -2913 [-3360..863]
  - 0.001 s: before 40 [-2110..332] | 559 [-651..1813] | -3153 [-3360..863]; after 351 [-2110..330] | 812 [-651..1810] | -2901 [-3360..863]
  - 0.002 s: before 20 [-2110..332] | 530 [-651..1813] | -3163 [-3360..863]; after 348 [-2110..331] | 811 [-651..1808] | -2900 [-3361..863]
  - 0.005 s: before 15 [-2110..331] | 501 [-651..1816] | -3162 [-3358..865]; after 343 [-2109..332] | 796 [-649..1810] | -2883 [-3361..864]
  - 0.01 s: before 9 [-2111..331] | 511 [-653..1815] | -3158 [-3358..865]; after 325 [-2108..331] | 798 [-649..1807] | -2898 [-3361..863]
  - 0.02 s: before -18 [-2111..334] | 517 [-658..1815] | -3148 [-3356..865]; after 318 [-2108..331] | 806 [-648..1806] | -2914 [-3360..863]
  - 0.05 s: before -12 [-2111..337] | 481 [-660..1812] | -3141 [-3355..861]; after 315 [-2109..340] | 827 [-649..1811] | -2922 [-3365..859]
  - 0.1 s: before -37 [-2103..343] | 461 [-668..1808] | -3112 [-3363..862]; after 319 [-2109..334] | 825 [-648..1804] | -2910 [-3365..851]
  - 0.2 s: before -73 [-2087..343] | 433 [-675..1795] | -3059 [-3356..872]; after 330 [-2112..335] | 809 [-651..1787] | -2899 [-3369..841]
  - 0.5 s: before -113 [-2097..334] | 480 [-670..1822] | -3037 [-3366..897]; after 318 [-2106..333] | 781 [-652..1777] | -2898 [-3372..851]
  - 1 s: before -148 [-2094..398] | 425 [-665..1803] | -3020 [-3380..929]; after 339 [-2155..320] | 778 [-667..1815] | -2848 [-3372..826]
  - 2 s: before -145 [-2124..358] | 422 [-670..1791] | -2984 [-3421..903]; after 270 [-2134..299] | 777 [-668..1824] | -2922 [-3374..828]
  - 5 s: before -108 [-2146..359] | 461 [-641..1791] | -3015 [-3450..842]; after 230 [-2156..333] | 731 [-718..1835] | -3017 [-3439..835]
  - 10 s: before -109 [-2079..400] | 431 [-721..1721] | -2974 [-3418..986]; after 351 [-2134..379] | 805 [-736..1853] | -3010 [-3474..701]
  - 20 s: before -113 [-2080..460] | 532 [-851..1790] | -2982 [-3453..970]; after 292 [-2232..426] | 778 [-734..1861] | -3117 [-3495..773]
  - 30 s: before -73 [-2222..541] | 609 [-986..1701] | -3089 [-3377..944]; after 240 [-2193..505] | 936 [-728..1883] | -3138 [-3620..773]
  - 60 s: before -93 [-2027..567] | 656 [-833..1776] | -3118 [-3336..907]; after 178 [-2264..569] | 980 [-751..1882] | -3068 [-3684..820]
  - 120 s: before -340 [-2009..460] | 721 [-1059..1840] | -3128 [-3180..715]; after 205 [-2375..656] | 768 [-681..2167] | -3097 [-3600..778]
  - 300 s: before -251 [-1842..625] | 382 [-1282..1222] | -2668 [-3255..1068]; after -224 [-2307..748] | 1315 [-1031..1826] | -3460 [-3445..655]
  - 600 s: before -122 [-2041..601] | 528 [-1045..1538] | -3124 [-3201..920]; after -732 [-2247..703] | 982 [-669..1386] | -3354 [-3380..994]
  - 1800 s: before -765 [-2253..720] | 692 [-1383..1146] | -2881 [-3394..713]; after -1402 [-2251..768] | 1688 [-1422..1305] | -3054 [-3385..858]
- flow_300s_turn: just before 5,283/3,436/2 | 5,891/3,443/3 | 5,943/3,957/7; since, with 0.000841/0.0493/6.67 | 0.00084/0.0372/5.11 | 0.000921/0.124/7.09; since, against 0.00342/0.202/8.21 | 0.00305/0.258/8.67 | 0.00446/0.359/8.06
  - 0.0001 s: before 1827 [-953..396] | 2430 [-672..256] | 1962 [-392..681]; after 5945 [-953..396] | 6788 [-674..258] | 6506 [-394..681]
  - 0.0002 s: before 1681 [-953..396] | 2222 [-672..256] | 1768 [-392..681]; after 5911 [-953..394] | 6748 [-674..258] | 6482 [-396..681]
  - 0.0005 s: before 1243 [-951..396] | 1756 [-672..252] | 1346 [-396..681]; after 5807 [-953..396] | 6632 [-674..264] | 6402 [-394..683]
  - 0.001 s: before 817 [-949..394] | 1316 [-672..252] | 912 [-392..681]; after 5615 [-955..396] | 6430 [-668..266] | 6256 [-394..685]
  - 0.002 s: before 419 [-953..394] | 938 [-668..246] | 535 [-388..681]; after 5231 [-957..398] | 6040 [-656..264] | 5998 [-400..685]
  - 0.005 s: before 154 [-955..394] | 488 [-660..252] | 281 [-382..683]; after 4384 [-957..398] | 5036 [-656..254] | 5272 [-392..685]
  - 0.01 s: before -6 [-957..392] | 158 [-656..238] | 159 [-382..681]; after 3453 [-957..408] | 4140 [-662..260] | 4440 [-398..689]
  - 0.02 s: before 42 [-965..392] | 21 [-662..278] | 101 [-406..677]; after 2589 [-963..412] | 3484 [-658..244] | 3692 [-408..695]
  - 0.05 s: before 150 [-959..404] | 163 [-657..248] | 86 [-406..665]; after 1935 [-963..430] | 2837 [-658..258] | 3160 [-416..685]
  - 0.1 s: before 66 [-966..410] | 60 [-619..240] | 192 [-374..645]; after 1589 [-957..440] | 2477 [-634..230] | 2912 [-424..689]
  - 0.2 s: before 76 [-970..422] | 136 [-595..180] | 208 [-408..625]; after 1379 [-931..368] | 2047 [-658..183] | 2672 [-400..703]
  - 0.5 s: before 121 [-958..406] | 124 [-633..252] | 264 [-442..621]; after 1129 [-939..380] | 1531 [-684..149] | 2143 [-380..733]
  - 1 s: before 113 [-919..333] | -118 [-615..212] | 369 [-385..600]; after 711 [-971..308] | 819 [-780..179] | 1575 [-550..633]
  - 2 s: before -31 [-916..321] | -142 [-551..276] | 627 [-323..596]; after 381 [-867..292] | 201 [-697..253] | 1054 [-568..526]
  - 5 s: before 102 [-818..425] | -110 [-635..373] | -52 [-161..647]; after 249 [-837..365] | -267 [-521..323] | 660 [-386..458]
  - 10 s: before 135 [-658..333] | -476 [-456..215] | 274 [-285..640]; after 51 [-978..531] | 87 [-604..131] | 210 [-229..452]
  - 20 s: before 120 [-734..257] | -222 [-678..303] | 175 [-343..832]; after 263 [-928..342] | -333 [-469..194] | 93 [-157..730]
  - 30 s: before 382 [-914..380] | -94 [-782..237] | -12 [-157..757]; after 119 [-788..249] | -90 [-520..188] | 217 [-283..674]
  - 60 s: before 2 [-522..354] | 6 [-607..361] | 445 [-147..577]; after -20 [-706..203] | -231 [-785..240] | -188 [-347..1106]
  - 120 s: before -34 [-792..159] | -390 [-469..204] | -114 [-384..714]; after 76 [-884..170] | -107 [-772..420] | -80 [-286..496]
  - 300 s: before 230 [-547..528] | -192 [-373..410] | -74 [-396..827]; after -6036 [-799..56] | -6809 [-537..398] | -6490 [-315..865]
  - 600 s: before -35 [-763..170] | -115 [-744..541] | -302 [-346..916]; after 52 [-801..241] | 50 [-779..212] | 53 [-449..440]
  - 1800 s: before -142 [-811..279] | -689 [-377..244] | -88 [-588..681]; after -29 [-969..55] | -169 [-471..246] | 5 [-180..764]

#### ask up (moves 8,916 | 9,373 | 9,245)

- size_at_the_best_quote: just before 8,197/361/358 | 8,594/408/371 | 8,088/661/496; since, with 0.000604/0.0119/4.53 | 0.000658/0.0165/5.02 | 0.000473/0.00845/3.07; since, against 0.00226/1.38/15.5 | 0.00126/1.11/14.9 | 0.00154/0.899/13.4
  - 0.0001 s: before 7573 [-751..818] | 7969 [-2014..1305] | 7175 [-1097..1317]; after -2122 [-748..820] | -1638 [-2017..1308] | -3215 [-1095..1316]
  - 0.0002 s: before 7408 [-751..818] | 7788 [-2015..1307] | 6956 [-1097..1317]; after -2397 [-748..818] | -1941 [-2017..1308] | -3434 [-1095..1316]
  - 0.0005 s: before 6693 [-750..816] | 7041 [-2015..1307] | 6082 [-1096..1317]; after -2668 [-749..821] | -2098 [-2017..1309] | -3440 [-1095..1316]
  - 0.001 s: before 5864 [-748..815] | 6272 [-2016..1308] | 5220 [-1088..1317]; after -2703 [-745..824] | -2101 [-2018..1308] | -3298 [-1096..1316]
  - 0.002 s: before 4875 [-747..817] | 5339 [-2022..1307] | 4169 [-1091..1318]; after -2455 [-743..820] | -1735 [-2014..1307] | -2982 [-1092..1314]
  - 0.005 s: before 3396 [-742..824] | 4057 [-2024..1314] | 2682 [-1104..1316]; after -1705 [-743..823] | -1319 [-2017..1309] | -2103 [-1099..1313]
  - 0.01 s: before 2432 [-745..813] | 3206 [-2027..1318] | 1651 [-1106..1317]; after -1099 [-734..820] | -792 [-2019..1307] | -1258 [-1085..1321]
  - 0.02 s: before 1874 [-730..820] | 2674 [-2028..1305] | 830 [-1107..1321]; after -542 [-712..802] | -405 [-2005..1296] | -765 [-1084..1312]
  - 0.05 s: before 1291 [-718..834] | 2178 [-2008..1322] | 430 [-1115..1317]; after -261 [-719..812] | -324 [-1982..1315] | -747 [-1101..1315]
  - 0.1 s: before 1065 [-698..833] | 2076 [-2016..1325] | 170 [-1116..1320]; after -187 [-674..791] | -211 [-2017..1317] | -494 [-1090..1309]
  - 0.2 s: before 665 [-714..846] | 2036 [-2004..1299] | -114 [-1089..1298]; after -149 [-665..765] | 36 [-2014..1244] | -486 [-1073..1297]
  - 0.5 s: before 716 [-746..842] | 1627 [-2039..1290] | -266 [-1099..1310]; after -135 [-669..821] | 207 [-2039..1251] | -545 [-1099..1325]
  - 1 s: before 491 [-670..757] | 1521 [-2062..1255] | -424 [-1037..1334]; after -13 [-616..771] | 298 [-2055..1277] | -472 [-1028..1322]
  - 2 s: before 481 [-737..733] | 1313 [-2058..1224] | -631 [-1093..1372]; after 197 [-666..786] | 653 [-2047..1263] | -581 [-1023..1378]
  - 5 s: before 141 [-559..874] | 867 [-1957..1297] | -584 [-1168..1355]; after 612 [-926..854] | 812 [-1953..1468] | -899 [-1135..1411]
  - 10 s: before 285 [-651..825] | 730 [-1927..1505] | -868 [-1287..1424]; after 113 [-575..929] | 617 [-1879..1307] | -545 [-1131..1414]
  - 20 s: before 252 [-691..822] | 658 [-1975..1401] | -914 [-901..1400]; after 11 [-722..970] | 581 [-1925..1455] | -660 [-1147..1254]
  - 30 s: before 265 [-915..1130] | 385 [-2042..1232] | -1087 [-1309..1387]; after -4 [-667..883] | 789 [-1875..1632] | -834 [-1105..1368]
  - 60 s: before 371 [-683..905] | 889 [-1824..1539] | -838 [-982..1564]; after 578 [-663..926] | 627 [-2054..1465] | -890 [-1188..1214]
  - 120 s: before 167 [-554..775] | 729 [-2262..1741] | -966 [-1167..1404]; after 474 [-483..865] | 674 [-2033..1516] | -928 [-1041..1262]
  - 300 s: before 226 [-557..1104] | 930 [-2337..1710] | -1253 [-1000..1457]; after -130 [-808..864] | 638 [-2453..1848] | -734 [-1190..1389]
  - 600 s: before -29 [-472..1309] | 768 [-2193..1599] | -777 [-951..1116]; after 45 [-400..1151] | 730 [-2284..1960] | -854 [-1217..1347]
  - 1800 s: before 16 [-558..958] | 682 [-2267..1365] | -917 [-1165..1400]; after -469 [-336..962] | 613 [-2529..1402] | -931 [-1421..1179]
- size_of_the_best_2_levels: just before 7,631/1,047/238 | 7,747/1,346/280 | 7,352/1,572/321; since, with 0.000751/0.0215/8.72 | 0.000787/0.0307/9.34 | 0.00064/0.0191/7.74; since, against 0.00291/1.37/34.5 | 0.00307/1.8/42.6 | 0.00239/0.907/18.4
  - 0.0001 s: before 6367 [-552..1010] | 6232 [-3694..1850] | 5598 [-638..2010]; after -1122 [-551..1012] | -1396 [-3694..1848] | -1503 [-639..2009]
  - 0.0002 s: before 6235 [-552..1011] | 6093 [-3694..1849] | 5456 [-637..2011]; after -1442 [-553..1011] | -1663 [-3694..1848] | -1829 [-639..2009]
  - 0.0005 s: before 5652 [-552..1011] | 5483 [-3694..1846] | 4851 [-636..2011]; after -1735 [-552..1012] | -1836 [-3694..1848] | -1950 [-640..2009]
  - 0.001 s: before 5004 [-548..1010] | 4890 [-3692..1845] | 4225 [-637..2011]; after -1744 [-549..1008] | -1810 [-3693..1848] | -1923 [-637..2010]
  - 0.002 s: before 4202 [-545..1008] | 4185 [-3693..1847] | 3485 [-635..2011]; after -1536 [-549..1009] | -1458 [-3693..1846] | -1768 [-635..2008]
  - 0.005 s: before 3025 [-534..1014] | 3194 [-3689..1849] | 2346 [-646..2010]; after -825 [-550..1012] | -853 [-3688..1844] | -933 [-633..2006]
  - 0.01 s: before 2344 [-541..1014] | 2493 [-3692..1851] | 1650 [-657..2010]; after -90 [-562..1014] | -225 [-3695..1838] | -252 [-636..2009]
  - 0.02 s: before 1884 [-540..1009] | 2120 [-3695..1850] | 1177 [-668..2010]; after 487 [-563..1014] | 285 [-3697..1831] | 406 [-630..2004]
  - 0.05 s: before 1500 [-535..996] | 1708 [-3698..1848] | 861 [-665..2007]; after 661 [-567..1035] | 242 [-3704..1833] | 546 [-619..2006]
  - 0.1 s: before 1432 [-554..998] | 1641 [-3695..1856] | 666 [-669..2014]; after 623 [-562..1013] | 214 [-3705..1821] | 572 [-623..2007]
  - 0.2 s: before 1156 [-589..1006] | 1551 [-3721..1870] | 453 [-669..2026]; after 689 [-568..987] | 349 [-3709..1820] | 621 [-607..1989]
  - 0.5 s: before 1141 [-588..1026] | 1267 [-3720..1839] | 280 [-588..2038]; after 715 [-574..973] | 201 [-3743..1857] | 485 [-629..1990]
  - 1 s: before 1116 [-623..1089] | 1261 [-3767..1838] | 192 [-553..2076]; after 749 [-611..960] | 404 [-3690..1854] | 469 [-551..1977]
  - 2 s: before 817 [-586..1039] | 1043 [-3821..1862] | 16 [-471..2063]; after 867 [-724..961] | 648 [-3701..1813] | 509 [-454..1971]
  - 5 s: before 708 [-624..1031] | 688 [-3848..1867] | 139 [-609..2033]; after 804 [-747..1062] | 501 [-3633..1876] | -115 [-476..2068]
  - 10 s: before 641 [-588..1077] | 861 [-3869..1963] | -186 [-629..2025]; after 293 [-672..1119] | 584 [-3606..1838] | 75 [-533..2084]
  - 20 s: before 591 [-599..1016] | 599 [-3782..1798] | -134 [-554..2085]; after 286 [-732..1253] | 456 [-3675..1948] | -96 [-496..1934]
  - 30 s: before 691 [-716..1353] | 187 [-3684..1728] | -323 [-484..1988]; after 343 [-701..1212] | 391 [-3639..2106] | -253 [-738..1962]
  - 60 s: before 638 [-363..1107] | 539 [-3632..2008] | 10 [-605..2128]; after 558 [-659..1250] | 550 [-3647..2157] | -242 [-605..1851]
  - 120 s: before 750 [-514..1154] | 588 [-3613..2225] | -76 [-582..1998]; after 734 [-550..1158] | 436 [-3669..2303] | -167 [-501..1774]
  - 300 s: before 320 [-335..1185] | 483 [-3467..2118] | -267 [-731..1970]; after 212 [-817..1149] | 480 [-3717..2217] | 366 [-580..1786]
  - 600 s: before 151 [-390..1283] | 458 [-3536..2345] | 224 [-424..1589]; after 510 [-493..933] | 357 [-3761..2351] | 42 [-402..1789]
  - 1800 s: before 403 [-481..1478] | 370 [-3610..2016] | -27 [-606..1829]; after -180 [-280..1113] | 390 [-3512..2058] | -240 [-443..1797]
- size_of_the_best_3_levels: just before 7,207/1,468/241 | 7,104/2,058/211 | 7,257/1,753/235; since, with 0.000837/0.0465/14.6 | 0.000822/0.062/14.2 | 0.000895/0.0671/14.2; since, against 0.004/0.945/29.9 | 0.00505/2.03/58.3 | 0.00337/0.868/28
  - 0.0001 s: before 5554 [-175..1444] | 4911 [-3019..2941] | 5371 [32..2358]; after -1248 [-174..1444] | -1933 [-3019..2941] | -770 [32..2357]
  - 0.0002 s: before 5435 [-175..1447] | 4762 [-3019..2941] | 5266 [32..2359]; after -1453 [-174..1444] | -2011 [-3017..2941] | -1098 [32..2357]
  - 0.0005 s: before 4965 [-175..1445] | 4204 [-3019..2941] | 4793 [30..2358]; after -1651 [-174..1444] | -2112 [-3016..2941] | -1153 [32..2357]
  - 0.001 s: before 4410 [-175..1446] | 3731 [-3018..2939] | 4303 [29..2358]; after -1683 [-176..1444] | -2027 [-3017..2942] | -1186 [33..2357]
  - 0.002 s: before 3773 [-174..1447] | 3136 [-3018..2939] | 3821 [35..2359]; after -1432 [-174..1452] | -1788 [-3017..2939] | -981 [33..2359]
  - 0.005 s: before 2808 [-174..1446] | 2432 [-3016..2940] | 2991 [26..2361]; after -691 [-173..1452] | -1093 [-3015..2935] | -193 [33..2357]
  - 0.01 s: before 2247 [-172..1450] | 1872 [-3018..2934] | 2435 [13..2361]; after 247 [-174..1457] | -397 [-3016..2932] | 717 [42..2357]
  - 0.02 s: before 1897 [-168..1448] | 1588 [-3015..2932] | 2089 [21..2358]; after 853 [-175..1456] | 60 [-3015..2932] | 1401 [53..2358]
  - 0.05 s: before 1706 [-173..1448] | 1210 [-3018..2962] | 1944 [5..2354]; after 1022 [-175..1453] | -8 [-3025..2940] | 1603 [36..2362]
  - 0.1 s: before 1675 [-162..1449] | 1070 [-2997..2916] | 1853 [-1..2349]; after 1096 [-175..1470] | 0 [-3018..2919] | 1720 [13..2365]
  - 0.2 s: before 1536 [-169..1438] | 970 [-3001..2908] | 1815 [-9..2366]; after 1068 [-154..1463] | 98 [-3013..2920] | 1751 [-7..2357]
  - 0.5 s: before 1519 [-145..1457] | 732 [-3002..2895] | 1737 [1..2373]; after 1093 [-162..1467] | 83 [-3057..2909] | 1843 [-45..2353]
  - 1 s: before 1445 [-145..1504] | 641 [-3027..2914] | 1561 [14..2445]; after 961 [-161..1541] | 195 [-3051..2887] | 1773 [25..2380]
  - 2 s: before 1320 [-180..1469] | 438 [-3117..3097] | 1473 [115..2467]; after 1067 [-166..1638] | 269 [-3071..2942] | 1820 [46..2391]
  - 5 s: before 1142 [-26..1492] | 375 [-3128..3027] | 1557 [-7..2426]; after 1229 [-132..1727] | 210 [-3027..2790] | 1527 [94..2539]
  - 10 s: before 1419 [-122..1459] | 305 [-3262..3011] | 1249 [105..2398]; after 993 [-136..1814] | 94 [-3095..2821] | 1461 [185..2707]
  - 20 s: before 1234 [-137..1651] | 283 [-3198..3021] | 1204 [131..2456]; after 1158 [-281..1761] | -11 [-3239..2824] | 1107 [98..2558]
  - 30 s: before 1283 [-132..1761] | 50 [-3293..2902] | 1162 [225..2553]; after 1024 [-143..1943] | 213 [-3102..2781] | 1055 [-133..2529]
  - 60 s: before 1250 [-175..1594] | 238 [-3335..3072] | 1285 [214..2412]; after 1170 [-50..1803] | 52 [-3030..2805] | 1400 [145..2415]
  - 120 s: before 1298 [-190..1383] | 254 [-3416..2898] | 1516 [11..2220]; after 846 [-415..1652] | -29 [-3066..2807] | 1549 [254..2368]
  - 300 s: before 960 [-272..1553] | 255 [-2949..2953] | 1314 [-77..2385]; after 828 [-500..1697] | 91 [-3461..3171] | 2037 [-8..2161]
  - 600 s: before 1001 [-133..1475] | 291 [-3217..3003] | 1545 [65..2592]; after 876 [-459..1571] | 200 [-3407..2539] | 1556 [326..2565]
  - 1800 s: before 1123 [-428..1621] | 288 [-3458..2756] | 1165 [-12..2292]; after 624 [-129..1254] | 40 [-3102..3040] | 1215 [300..2145]
- size_of_the_best_5_levels: just before 6,491/2,279/146 | 6,557/2,683/133 | 7,079/2,037/129; since, with 0.00104/0.37/39.5 | 0.00111/0.294/28.6 | 0.00139/0.529/36.9; since, against 0.0055/1.98/38.8 | 0.00423/1.96/76 | 0.00269/0.652/27.5
  - 0.0001 s: before 4112 [-615..1651] | 3786 [-3360..3343] | 4960 [-693..4269]; after -449 [-611..1649] | -1032 [-3360..3343] | 289 [-690..4268]
  - 0.0002 s: before 4033 [-615..1650] | 3688 [-3360..3343] | 4851 [-694..4271]; after -558 [-611..1649] | -1182 [-3360..3343] | 48 [-690..4268]
  - 0.0005 s: before 3621 [-615..1647] | 3298 [-3360..3345] | 4548 [-693..4269]; after -738 [-613..1651] | -1307 [-3360..3342] | -82 [-695..4268]
  - 0.001 s: before 3195 [-614..1651] | 2960 [-3364..3345] | 4199 [-698..4267]; after -765 [-615..1653] | -1246 [-3360..3345] | -74 [-694..4272]
  - 0.002 s: before 2798 [-614..1647] | 2516 [-3362..3343] | 3810 [-692..4267]; after -468 [-613..1653] | -980 [-3358..3345] | 112 [-695..4270]
  - 0.005 s: before 2143 [-609..1653] | 1920 [-3356..3346] | 3149 [-693..4271]; after 393 [-611..1653] | -183 [-3362..3344] | 964 [-695..4271]
  - 0.01 s: before 1796 [-610..1656] | 1506 [-3358..3337] | 2778 [-690..4268]; after 1387 [-616..1656] | 659 [-3362..3343] | 2016 [-691..4271]
  - 0.02 s: before 1559 [-608..1650] | 1382 [-3362..3329] | 2552 [-691..4271]; after 1812 [-613..1662] | 1171 [-3357..3336] | 2716 [-697..4271]
  - 0.05 s: before 1458 [-622..1639] | 1218 [-3345..3357] | 2395 [-676..4266]; after 1390 [-618..1679] | 750 [-3353..3353] | 2491 [-695..4275]
  - 0.1 s: before 1419 [-619..1634] | 1169 [-3353..3311] | 2372 [-703..4262]; after 1323 [-611..1665] | 610 [-3358..3356] | 2352 [-727..4267]
  - 0.2 s: before 1431 [-613..1661] | 1128 [-3353..3293] | 2343 [-686..4254]; after 1313 [-606..1666] | 627 [-3355..3366] | 2461 [-708..4253]
  - 0.5 s: before 1360 [-648..1698] | 996 [-3341..3244] | 2319 [-703..4279]; after 1235 [-596..1684] | 509 [-3381..3313] | 2470 [-739..4239]
  - 1 s: before 1369 [-680..1711] | 827 [-3350..3209] | 2166 [-697..4303]; after 1265 [-601..1711] | 604 [-3374..3253] | 2381 [-797..4281]
  - 2 s: before 1281 [-613..1710] | 720 [-3347..3197] | 2162 [-638..4272]; after 1332 [-483..1800] | 615 [-3430..3219] | 2471 [-733..4257]
  - 5 s: before 1014 [-595..1817] | 602 [-3343..3256] | 2254 [-593..4169]; after 1154 [-555..1783] | 515 [-3304..3138] | 2281 [-630..4341]
  - 10 s: before 1206 [-343..1608] | 441 [-3304..3299] | 2342 [-610..4152]; after 1018 [-451..1758] | 412 [-3348..3187] | 2261 [-771..4459]
  - 20 s: before 1095 [-325..1699] | 464 [-3386..3463] | 2393 [-644..4161]; after 1222 [-570..1742] | 535 [-3322..3258] | 2088 [-1088..4361]
  - 30 s: before 1121 [-392..1828] | 547 [-3386..3337] | 2380 [-565..4306]; after 1191 [-320..1735] | 640 [-3164..3413] | 2045 [-981..4324]
  - 60 s: before 1107 [-89..1931] | 817 [-3298..3338] | 2309 [-644..4262]; after 1115 [-314..1776] | 740 [-3248..3091] | 2233 [-937..4295]
  - 120 s: before 1283 [-232..1904] | 781 [-3355..3158] | 2241 [-728..4227]; after 1220 [-434..2059] | 716 [-3069..3315] | 2337 [-852..4083]
  - 300 s: before 1167 [-143..2257] | 744 [-3071..3520] | 2299 [-526..3719]; after 553 [-646..2013] | 450 [-3298..3270] | 2768 [-598..3850]
  - 600 s: before 894 [-714..1758] | 720 [-3204..3378] | 2568 [-771..4081]; after 992 [-705..1860] | 386 [-3378..3220] | 2624 [-502..3721]
  - 1800 s: before 1331 [-350..1678] | 566 [-3297..3131] | 2155 [-836..3794]; after 952 [-657..1871] | 401 [-3035..3568] | 2272 [-812..3614]
- size_of_the_best_10_levels: just before 5,758/3,074/84 | 5,560/3,718/95 | 6,474/2,683/88; since, with 0.00261/4.65/142 | 0.00152/1.37/59.7 | 0.00254/4.19/196; since, against 0.0148/8.77/117 | 0.0142/8.95/128 | 0.00644/3.7/106
  - 0.0001 s: before 2628 [680..4479] | 1760 [-2123..3922] | 3746 [-961..4610]; after 385 [680..4479] | -1336 [-2123..3922] | 1000 [-962..4612]
  - 0.0002 s: before 2574 [680..4479] | 1694 [-2123..3922] | 3714 [-961..4610]; after 255 [678..4480] | -1381 [-2123..3922] | 905 [-962..4612]
  - 0.0005 s: before 2362 [680..4479] | 1466 [-2121..3922] | 3491 [-959..4611]; after 188 [678..4480] | -1438 [-2123..3920] | 824 [-964..4611]
  - 0.001 s: before 2178 [678..4479] | 1240 [-2123..3922] | 3278 [-958..4611]; after 190 [676..4480] | -1367 [-2122..3922] | 861 [-962..4612]
  - 0.002 s: before 2010 [678..4479] | 921 [-2122..3923] | 3074 [-949..4611]; after 397 [670..4481] | -1142 [-2118..3922] | 1026 [-962..4609]
  - 0.005 s: before 1678 [678..4479] | 592 [-2114..3927] | 2717 [-947..4609]; after 961 [667..4481] | -567 [-2122..3920] | 1738 [-970..4612]
  - 0.01 s: before 1404 [683..4482] | 382 [-2114..3928] | 2495 [-938..4608]; after 1579 [670..4480] | 161 [-2123..3921] | 2421 [-968..4605]
  - 0.02 s: before 1263 [683..4480] | 260 [-2117..3930] | 2288 [-932..4613]; after 1889 [669..4491] | 622 [-2119..3915] | 2893 [-966..4602]
  - 0.05 s: before 1126 [688..4490] | 137 [-2113..3935] | 2267 [-930..4621]; after 1514 [677..4491] | 134 [-2120..3928] | 2662 [-969..4603]
  - 0.1 s: before 1054 [716..4491] | 31 [-2118..3940] | 2224 [-953..4626]; after 1450 [663..4482] | -80 [-2123..3906] | 2417 [-968..4578]
  - 0.2 s: before 1057 [731..4491] | -26 [-2129..3950] | 2151 [-946..4627]; after 1484 [674..4493] | -193 [-2113..3896] | 2356 [-960..4565]
  - 0.5 s: before 1056 [749..4497] | 0 [-2120..3942] | 2120 [-923..4614]; after 1374 [701..4496] | -311 [-2122..3900] | 2311 [-979..4565]
  - 1 s: before 1078 [789..4465] | -123 [-2121..3962] | 2061 [-950..4633]; after 1411 [698..4487] | -158 [-2124..3878] | 2184 [-941..4544]
  - 2 s: before 1051 [774..4503] | -235 [-2065..3943] | 1963 [-866..4610]; after 1437 [631..4487] | -150 [-2081..3906] | 2273 [-966..4523]
  - 5 s: before 951 [741..4391] | -374 [-2032..3942] | 1899 [-877..4621]; after 1269 [687..4408] | -269 [-2086..3844] | 2260 [-958..4544]
  - 10 s: before 1079 [732..4413] | -478 [-2050..3838] | 2090 [-821..4578]; after 1141 [618..4563] | -326 [-2024..3748] | 2211 [-871..4559]
  - 20 s: before 1095 [726..4471] | -608 [-2053..3815] | 2043 [-741..4637]; after 1342 [573..4550] | -235 [-2004..3857] | 2083 [-908..4619]
  - 30 s: before 1024 [673..4444] | -296 [-2058..3752] | 2338 [-728..4547]; after 1202 [765..4624] | -314 [-2030..3782] | 2298 [-701..4503]
  - 60 s: before 1011 [711..4400] | -138 [-2175..3818] | 2203 [-635..4526]; after 1095 [743..4440] | -271 [-2146..3756] | 2065 [-971..4472]
  - 120 s: before 1065 [659..4405] | -201 [-1880..3848] | 2543 [-920..4533]; after 1251 [406..4541] | -157 [-2014..3780] | 2133 [-802..4556]
  - 300 s: before 1171 [1047..4594] | -317 [-2107..4058] | 2302 [-1112..4402]; after 1090 [349..4459] | -425 [-2225..3726] | 2491 [-1143..4443]
  - 600 s: before 492 [414..4278] | -203 [-1957..3857] | 2321 [-807..4386]; after 1327 [499..4585] | -862 [-2285..3890] | 2088 [-726..4374]
  - 1800 s: before 1278 [420..4475] | -602 [-2126..3570] | 2136 [-902..4553]; after 1228 [222..4451] | -793 [-2265..3995] | 2362 [-810..4184]
- size_of_the_whole_book: just before 8,161/752/3 | 9,371/2/0 | 8,799/441/5; since, with 30.5/1.89e+03/2.99e+04 | 9.72e+03/2.1e+04/3.56e+04 | 43.3/2.61e+03/1.26e+04; since, against 0.024/3.13/79.5 | 0.0252/0.0252/0.0504 | 0.019/4.2/72.8
  - 0.0001 s: before 7405 [8268..8855] | 9369 [9373..9373] | 8356 [8593..9217]; after 7446 [8268..8855] | 9369 [9373..9373] | 8377 [8593..9217]
  - 0.0002 s: before 7404 [8268..8855] | 9369 [9373..9373] | 8353 [8593..9217]; after 7451 [8268..8855] | 9369 [9373..9373] | 8379 [8593..9217]
  - 0.0005 s: before 7401 [8268..8855] | 9369 [9373..9373] | 8343 [8593..9217]; after 7459 [8268..8855] | 9369 [9373..9373] | 8386 [8593..9217]
  - 0.001 s: before 7403 [8268..8855] | 9369 [9373..9373] | 8335 [8593..9217]; after 7456 [8268..8855] | 9369 [9373..9373] | 8395 [8593..9217]
  - 0.002 s: before 7398 [8266..8855] | 9369 [9373..9373] | 8326 [8593..9217]; after 7482 [8267..8855] | 9367 [9373..9373] | 8406 [8593..9217]
  - 0.005 s: before 7382 [8264..8857] | 9367 [9373..9373] | 8327 [8594..9217]; after 7533 [8266..8855] | 9369 [9373..9373] | 8428 [8599..9217]
  - 0.01 s: before 7386 [8266..8857] | 9367 [9373..9373] | 8319 [8594..9217]; after 7584 [8265..8855] | 9369 [9373..9373] | 8440 [8598..9216]
  - 0.02 s: before 7395 [8269..8859] | 9365 [9373..9373] | 8322 [8600..9217]; after 7621 [8265..8855] | 9365 [9371..9373] | 8488 [8598..9216]
  - 0.05 s: before 7434 [8268..8860] | 9366 [9373..9373] | 8342 [8600..9216]; after 7646 [8258..8855] | 9371 [9371..9373] | 8485 [8594..9216]
  - 0.1 s: before 7475 [8269..8864] | 9370 [9373..9373] | 8364 [8600..9216]; after 7654 [8259..8859] | 9373 [9373..9373] | 8497 [8600..9215]
  - 0.2 s: before 7522 [8267..8864] | 9368 [9373..9373] | 8370 [8596..9216]; after 7671 [8247..8859] | 9373 [9372..9373] | 8508 [8585..9215]
  - 0.5 s: before 7627 [8261..8862] | 9372 [9373..9373] | 8432 [8601..9218]; after 7707 [8226..8856] | 9371 [9363..9373] | 8533 [8577..9215]
  - 1 s: before 7651 [8247..8856] | 9367 [9370..9373] | 8462 [8587..9219]; after 7706 [8239..8860] | 9370 [9366..9373] | 8544 [8579..9211]
  - 2 s: before 7649 [8244..8862] | 9371 [9370..9373] | 8507 [8579..9219]; after 7699 [8228..8862] | 9370 [9365..9373] | 8556 [8568..9215]
  - 5 s: before 7752 [8270..8858] | 9371 [9367..9373] | 8546 [8606..9221]; after 7737 [8220..8870] | 9369 [9365..9373] | 8567 [8606..9213]
  - 10 s: before 7741 [8248..8871] | 9371 [9359..9373] | 8560 [8594..9221]; after 7695 [8220..8882] | 9369 [9365..9373] | 8559 [8612..9213]
  - 20 s: before 7817 [8248..8865] | 9371 [9354..9373] | 8618 [8575..9219]; after 7797 [8107..8868] | 9366 [9361..9373] | 8612 [8585..9207]
  - 30 s: before 7875 [8277..8865] | 9371 [9353..9373] | 8607 [8517..9211]; after 7955 [8159..8857] | 9365 [9356..9373] | 8659 [8513..9209]
  - 60 s: before 7881 [8253..8850] | 9371 [9318..9373] | 8620 [8570..9225]; after 7970 [8226..8859] | 9364 [9307..9373] | 8662 [8465..9209]
  - 120 s: before 7923 [8231..8854] | 9369 [9275..9373] | 8597 [8376..9222]; after 8022 [8144..8842] | 9349 [9289..9373] | 8587 [8574..9216]
  - 300 s: before 8011 [8183..8830] | 9366 [9234..9372] | 8680 [8573..9221]; after 8000 [8251..8861] | 9339 [9232..9370] | 8688 [8532..9192]
  - 600 s: before 7975 [8244..8844] | 9361 [9166..9367] | 8630 [8580..9197]; after 8156 [8026..8860] | 9325 [9148..9369] | 8822 [8589..9189]
  - 1800 s: before 8252 [8113..8784] | 9345 [8730..9354] | 8513 [8542..9170]; after 8113 [7844..8787] | 9293 [8647..9358] | 8743 [8418..9160]
- line_20s_side: just before 4,189/4,204/523 | 4,565/4,419/389 | 4,968/3,752/525; since, with 0.0117/6.58/26.6 | 0.0199/6.97/27.1 | 0.0224/8.26/31.7; since, against 0.0464/7.61/31 | 0.0423/8.89/31.7 | 0.0416/6.72/27.5
  - 0.0001 s: before -20 [-157..658] | 143 [-850..306] | 1214 [-197..1244]; after 905 [-157..659] | 1090 [-850..306] | 2181 [-197..1242]
  - 0.0002 s: before -53 [-157..658] | 110 [-850..306] | 1178 [-197..1244]; after 907 [-157..660] | 1090 [-850..306] | 2179 [-197..1242]
  - 0.0005 s: before -150 [-157..658] | 25 [-850..306] | 1078 [-197..1242]; after 910 [-157..660] | 1086 [-850..306] | 2182 [-195..1242]
  - 0.001 s: before -231 [-156..658] | -48 [-849..307] | 989 [-198..1241]; after 914 [-156..661] | 1090 [-848..306] | 2188 [-195..1240]
  - 0.002 s: before -311 [-157..658] | -128 [-849..309] | 913 [-198..1240]; after 908 [-156..661] | 1083 [-849..306] | 2177 [-195..1240]
  - 0.005 s: before -377 [-155..656] | -140 [-851..308] | 850 [-199..1242]; after 894 [-156..660] | 1071 [-846..305] | 2157 [-198..1239]
  - 0.01 s: before -401 [-156..657] | -196 [-849..307] | 853 [-199..1244]; after 874 [-163..662] | 1038 [-847..304] | 2132 [-194..1243]
  - 0.02 s: before -436 [-147..660] | -150 [-855..303] | 848 [-198..1236]; after 857 [-156..662] | 1011 [-849..299] | 2135 [-198..1250]
  - 0.05 s: before -487 [-145..660] | -164 [-838..308] | 838 [-210..1237]; after 855 [-158..661] | 974 [-852..303] | 2141 [-198..1249]
  - 0.1 s: before -398 [-156..653] | -237 [-824..311] | 795 [-204..1244]; after 868 [-163..648] | 925 [-850..308] | 2118 [-197..1244]
  - 0.2 s: before -256 [-167..634] | -275 [-826..322] | 747 [-205..1255]; after 863 [-150..645] | 924 [-823..320] | 2088 [-185..1225]
  - 0.5 s: before -184 [-134..653] | -222 [-797..348] | 747 [-214..1321]; after 839 [-155..670] | 840 [-790..356] | 2064 [-193..1246]
  - 1 s: before -150 [-167..597] | -178 [-827..406] | 687 [-246..1242]; after 853 [-186..676] | 861 [-743..322] | 1990 [-110..1229]
  - 2 s: before -177 [-221..597] | -251 [-832..381] | 741 [-244..1161]; after 806 [-30..683] | 738 [-826..357] | 2009 [-93..1123]
  - 5 s: before -198 [-303..594] | -173 [-829..329] | 1010 [-222..1153]; after 853 [-178..641] | 708 [-778..304] | 2182 [-65..1143]
  - 10 s: before 37 [-136..648] | -229 [-564..282] | 825 [-158..1039]; after 858 [-64..547] | 536 [-695..272] | 2164 [-57..1278]
  - 20 s: before -197 [-232..624] | -548 [-286..296] | 706 [-191..1258]; after 132 [-108..693] | -699 [-403..283] | 405 [-330..927]
  - 30 s: before -202 [-154..666] | -613 [-535..272] | 664 [-4..1174]; after -4 [-71..536] | -191 [-604..268] | 720 [-114..890]
  - 60 s: before 383 [-63..669] | -493 [-561..414] | 908 [-103..977]; after 45 [-56..745] | -439 [-822..379] | 1036 [-290..975]
  - 120 s: before -185 [-333..552] | -326 [-604..541] | 1085 [-103..836]; after -49 [61..706] | -353 [-643..246] | 771 [-116..914]
  - 300 s: before 386 [-132..587] | -260 [-728..339] | 551 [-174..771]; after 179 [-98..751] | -587 [-762..204] | 717 [-103..907]
  - 600 s: before 79 [-117..678] | -309 [-810..245] | 801 [-232..713]; after 109 [41..969] | -389 [-690..268] | 789 [-152..824]
  - 1800 s: before -22 [17..715] | -519 [-607..428] | 731 [-35..1054]; after 436 [-127..563] | -609 [-684..444] | 905 [-161..1004]
- line_20s_turn: just before 5,217/2,780/919 | 5,361/3,388/624 | 4,964/3,469/812; since, with 0.000766/0.0296/4.38 | 0.000746/0.0357/4.14 | 0.000881/0.0476/4.32; since, against 0.00294/0.102/4.89 | 0.00342/0.113/3.74 | 0.00373/0.222/5.09
  - 0.0001 s: before 2429 [-158..371] | 1961 [-464..204] | 1489 [-441..125]; after 6015 [-158..371] | 6338 [-468..202] | 5529 [-441..127]
  - 0.0002 s: before 2262 [-158..371] | 1799 [-466..204] | 1359 [-441..125]; after 5991 [-160..371] | 6293 [-466..202] | 5484 [-441..129]
  - 0.0005 s: before 1825 [-158..373] | 1332 [-470..206] | 961 [-441..125]; after 5908 [-163..373] | 6164 [-466..204] | 5391 [-441..131]
  - 0.001 s: before 1302 [-158..371] | 853 [-472..206] | 599 [-441..124]; after 5725 [-165..375] | 5943 [-460..212] | 5285 [-437..131]
  - 0.002 s: before 881 [-156..367] | 485 [-473..208] | 224 [-441..124]; after 5355 [-161..377] | 5523 [-464..210] | 4984 [-433..129]
  - 0.005 s: before 508 [-154..373] | 210 [-465..200] | 16 [-439..122]; after 4522 [-158..369] | 4725 [-459..210] | 4276 [-433..133]
  - 0.01 s: before 309 [-158..389] | 133 [-467..190] | -114 [-437..123]; after 3646 [-164..364] | 3725 [-448..214] | 3484 [-435..136]
  - 0.02 s: before 171 [-132..401] | 93 [-474..188] | -34 [-443..130]; after 2962 [-187..352] | 2737 [-420..216] | 2784 [-445..126]
  - 0.05 s: before 150 [-144..389] | 192 [-491..188] | -174 [-443..116]; after 2684 [-162..403] | 2110 [-401..232] | 2294 [-437..126]
  - 0.1 s: before 96 [-140..372] | 140 [-489..187] | -169 [-439..109]; after 2498 [-150..377] | 1753 [-411..262] | 2051 [-454..97]
  - 0.2 s: before 122 [-140..396] | 111 [-437..222] | -148 [-448..117]; after 2172 [-219..360] | 1672 [-394..187] | 1540 [-457..122]
  - 0.5 s: before 49 [-89..430] | 247 [-370..179] | -238 [-472..128]; after 1655 [-89..362] | 1079 [-240..230] | 1053 [-429..115]
  - 1 s: before 204 [-105..410] | 264 [-467..220] | -73 [-458..183]; after 1389 [-108..416] | 902 [-320..259] | 634 [-417..118]
  - 2 s: before 389 [-151..442] | 172 [-328..252] | -121 [-349..310]; after 873 [-82..342] | 645 [-213..315] | -195 [-325..34]
  - 5 s: before 58 [-111..359] | 34 [-392..205] | -45 [-352..13]; after 629 [-218..364] | 489 [-329..317] | -312 [-297..154]
  - 10 s: before 354 [-66..434] | 294 [-227..266] | -316 [-421..56]; after 494 [-39..451] | 41 [-111..265] | 139 [-427..225]
  - 20 s: before 49 [-107..505] | -212 [-153..394] | 0 [-302..45]; after -5358 [62..593] | -6119 [-250..149] | -5523 [-429..71]
  - 30 s: before -26 [-49..523] | 128 [-233..511] | -91 [-407..79]; after -167 [-105..408] | -50 [-186..244] | -106 [-526..146]
  - 60 s: before 231 [-47..469] | 5 [-170..225] | -443 [-348..-13]; after 379 [-98..500] | -6 [-424..353] | 65 [-362..64]
  - 120 s: before 199 [-124..419] | 329 [-206..245] | -173 [-267..172]; after 180 [-148..577] | -76 [-322..315] | -27 [-546..38]
  - 300 s: before 55 [-81..416] | -150 [-145..180] | -261 [-403..49]; after 226 [33..473] | -35 [-455..154] | -223 [-428..128]
  - 600 s: before 193 [-106..482] | -173 [-221..169] | -57 [-402..98]; after -182 [-164..512] | 52 [-269..301] | 19 [-382..92]
  - 1800 s: before 129 [52..348] | 92 [-269..300] | -293 [-377..225]; after 311 [35..389] | 53 [-317..286] | -20 [-508..1]
- line_60s_side: just before 4,229/4,427/260 | 4,448/4,717/208 | 5,310/3,661/274; since, with 0.0641/24.1/92.9 | 0.0818/20.4/81.5 | 0.12/27.1/110; since, against 0.221/23.6/96.7 | 0.391/28.8/96.7 | 0.394/20.6/76.1
  - 0.0001 s: before -200 [-221..1255] | -272 [-987..562] | 1646 [-93..1873]; after 389 [-221..1255] | 336 [-987..562] | 2219 [-93..1873]
  - 0.0002 s: before -218 [-221..1255] | -282 [-987..562] | 1625 [-93..1873]; after 392 [-221..1255] | 338 [-987..562] | 2218 [-93..1873]
  - 0.0005 s: before -271 [-221..1255] | -331 [-987..562] | 1570 [-92..1871]; after 396 [-221..1255] | 345 [-985..562] | 2220 [-93..1873]
  - 0.001 s: before -319 [-221..1255] | -371 [-987..562] | 1508 [-92..1871]; after 397 [-221..1255] | 342 [-986..562] | 2225 [-93..1873]
  - 0.002 s: before -358 [-221..1255] | -430 [-987..561] | 1472 [-92..1871]; after 397 [-221..1255] | 339 [-986..562] | 2224 [-93..1873]
  - 0.005 s: before -374 [-221..1255] | -458 [-987..561] | 1456 [-94..1869]; after 396 [-221..1255] | 322 [-989..562] | 2228 [-93..1873]
  - 0.01 s: before -394 [-220..1259] | -463 [-986..561] | 1439 [-95..1867]; after 398 [-222..1255] | 301 [-989..562] | 2230 [-94..1877]
  - 0.02 s: before -380 [-220..1255] | -428 [-988..561] | 1429 [-91..1874]; after 382 [-220..1253] | 280 [-988..567] | 2231 [-92..1883]
  - 0.05 s: before -347 [-223..1257] | -479 [-993..558] | 1369 [-98..1877]; after 405 [-230..1257] | 247 [-991..570] | 2264 [-88..1877]
  - 0.1 s: before -299 [-224..1257] | -542 [-991..566] | 1285 [-107..1884]; after 413 [-232..1256] | 273 [-989..580] | 2254 [-82..1880]
  - 0.2 s: before -273 [-226..1280] | -594 [-1012..568] | 1208 [-96..1875]; after 384 [-231..1259] | 269 [-994..571] | 2241 [-85..1878]
  - 0.5 s: before -170 [-218..1308] | -629 [-981..591] | 1155 [-112..1875]; after 444 [-212..1276] | 226 [-1031..587] | 2205 [-80..1904]
  - 1 s: before -134 [-154..1304] | -623 [-988..566] | 1181 [-141..1890]; after 451 [-229..1267] | 164 [-1047..562] | 2139 [-94..1935]
  - 2 s: before -91 [-166..1281] | -632 [-1005..607] | 1165 [-125..1927]; after 381 [-216..1188] | 115 [-1054..550] | 2136 [-96..1926]
  - 5 s: before 32 [-237..1225] | -730 [-1002..542] | 1211 [-175..1857]; after 380 [-145..1212] | 36 [-947..605] | 2069 [-34..1941]
  - 10 s: before -15 [-272..1218] | -811 [-896..510] | 1283 [-129..1914]; after 253 [-163..1122] | -20 [-1027..472] | 2103 [-59..2105]
  - 20 s: before 276 [-128..1230] | -788 [-828..591] | 1228 [-14..1796]; after 291 [-116..1088] | -4 [-889..406] | 2193 [-62..2049]
  - 30 s: before 365 [-99..1388] | -708 [-935..559] | 1296 [-39..1719]; after 342 [-199..1154] | -115 [-874..305] | 2189 [-13..2027]
  - 60 s: before 100 [-161..1260] | -525 [-1096..513] | 1529 [-158..1647]; after 65 [-241..1031] | -796 [-1080..357] | 1298 [-30..1610]
  - 120 s: before -187 [-363..1132] | -647 [-1018..568] | 1500 [-133..1732]; after 123 [-105..1259] | -594 [-1161..356] | 1546 [-139..1676]
  - 300 s: before 595 [-313..1029] | -473 [-1232..730] | 1176 [-39..1430]; after -10 [-297..1256] | -602 [-1086..252] | 1742 [-62..1212]
  - 600 s: before -80 [-286..1253] | -811 [-1074..427] | 984 [-156..1283]; after 534 [-8..1114] | -825 [-1158..477] | 1305 [-141..1490]
  - 1800 s: before 102 [-402..1334] | -553 [-1027..528] | 973 [-264..1721]; after 719 [-294..1031] | -831 [-873..753] | 1447 [-537..1502]
- line_60s_turn: just before 5,538/3,087/291 | 5,543/3,666/164 | 5,248/3,711/286; since, with 0.000768/0.0341/5.64 | 0.000821/0.0461/5.07 | 0.000917/0.0685/5.14; since, against 0.00339/0.195/8.44 | 0.00354/0.164/5.22 | 0.00389/0.264/8.11
  - 0.0001 s: before 2439 [-300..556] | 1867 [-296..260] | 1535 [-570..307]; after 6319 [-298..556] | 6517 [-292..260] | 5788 [-570..307]
  - 0.0002 s: before 2255 [-300..556] | 1699 [-296..260] | 1401 [-570..307]; after 6293 [-298..556] | 6467 [-292..260] | 5742 [-570..307]
  - 0.0005 s: before 1776 [-298..554] | 1237 [-296..260] | 988 [-570..305]; after 6208 [-298..554] | 6331 [-294..260] | 5643 [-572..307]
  - 0.001 s: before 1242 [-296..554] | 784 [-296..260] | 601 [-570..303]; after 6017 [-300..556] | 6113 [-288..260] | 5526 [-570..309]
  - 0.002 s: before 782 [-298..552] | 367 [-296..257] | 186 [-570..305]; after 5640 [-300..557] | 5686 [-286..260] | 5217 [-570..309]
  - 0.005 s: before 353 [-292..548] | 69 [-292..249] | 8 [-574..302]; after 4810 [-302..561] | 4868 [-290..264] | 4488 [-570..311]
  - 0.01 s: before 178 [-286..546] | -36 [-288..245] | -119 [-578..304]; after 3883 [-300..562] | 3890 [-294..268] | 3676 [-566..313]
  - 0.02 s: before 58 [-286..549] | -81 [-280..255] | 8 [-576..292]; after 3171 [-313..558] | 2901 [-304..269] | 2949 [-568..301]
  - 0.05 s: before 22 [-298..537] | 109 [-280..253] | -25 [-572..272]; after 2887 [-349..562] | 2259 [-285..273] | 2419 [-566..309]
  - 0.1 s: before 34 [-297..516] | 116 [-270..281] | 11 [-558..250]; after 2661 [-356..546] | 1925 [-317..288] | 2192 [-560..297]
  - 0.2 s: before 64 [-335..499] | 157 [-288..255] | 26 [-585..251]; after 2294 [-345..556] | 1801 [-255..269] | 1646 [-552..253]
  - 0.5 s: before -22 [-293..499] | 314 [-304..238] | -111 [-547..262]; after 1818 [-433..477] | 1155 [-267..290] | 1222 [-535..196]
  - 1 s: before 175 [-383..446] | 221 [-225..262] | -120 [-589..211]; after 1546 [-509..470] | 788 [-304..301] | 688 [-566..200]
  - 2 s: before 122 [-301..470] | -36 [-421..330] | -53 [-558..310]; after 934 [-485..500] | 832 [-167..264] | 357 [-551..271]
  - 5 s: before -122 [-627..497] | 67 [-271..196] | -122 [-620..396]; after 537 [-493..457] | 697 [-441..447] | -304 [-446..187]
  - 10 s: before -7 [-477..563] | 101 [-695..355] | -301 [-702..263]; after 239 [-601..583] | -22 [-331..268] | 74 [-443..586]
  - 20 s: before 259 [-345..739] | -139 [-230..260] | -99 [-789..417]; after -142 [-546..621] | 133 [-254..441] | 149 [-504..96]
  - 30 s: before -110 [-329..487] | 225 [-311..445] | -402 [-762..193]; after 346 [-398..554] | 33 [-312..298] | 86 [-495..128]
  - 60 s: before 123 [-447..843] | -67 [-250..455] | -578 [-563..225]; after -5976 [-446..828] | -6514 [-347..453] | -5852 [-482..220]
  - 120 s: before 233 [-272..706] | 158 [-261..312] | 167 [-577..203]; after -424 [-264..677] | -206 [-520..325] | -329 [-627..166]
  - 300 s: before 109 [-273..474] | 4 [-308..340] | 29 [-523..169]; after -182 [-161..553] | 39 [-406..342] | -62 [-758..209]
  - 600 s: before -177 [-213..673] | -15 [-340..185] | 163 [-576..44]; after -77 [-354..899] | -139 [-455..289] | 88 [-808..166]
  - 1800 s: before 12 [-422..572] | -346 [-203..330] | -118 [-547..382]; after 260 [-422..456] | 187 [-330..294] | -20 [-788..136]
- flow_300s_side: just before 4,302/4,484/130 | 4,327/4,972/74 | 5,981/3,183/81; since, with 4.69/134/576 | 6.06/132/521 | 6.4/163/538; since, against 3.12/114/433 | 5.95/161/568 | 3.8/96.2/476
  - 0.0001 s: before -182 [-292..2144] | -645 [-1903..826] | 2797 [-846..3096]; after 98 [-293..2144] | -411 [-1902..826] | 3026 [-846..3096]
  - 0.0002 s: before -189 [-292..2144] | -651 [-1903..826] | 2791 [-846..3096]; after 100 [-293..2144] | -411 [-1902..826] | 3026 [-846..3096]
  - 0.0005 s: before -205 [-291..2144] | -673 [-1903..826] | 2778 [-846..3096]; after 101 [-293..2144] | -411 [-1902..826] | 3029 [-846..3096]
  - 0.001 s: before -218 [-290..2144] | -692 [-1904..826] | 2764 [-846..3096]; after 101 [-293..2144] | -415 [-1902..826] | 3031 [-846..3096]
  - 0.002 s: before -241 [-289..2144] | -716 [-1904..826] | 2739 [-846..3096]; after 106 [-291..2144] | -417 [-1902..826] | 3033 [-846..3096]
  - 0.005 s: before -262 [-289..2144] | -714 [-1904..828] | 2712 [-844..3096]; after 107 [-289..2144] | -420 [-1902..826] | 3030 [-849..3095]
  - 0.01 s: before -241 [-289..2144] | -705 [-1904..828] | 2699 [-844..3096]; after 114 [-288..2144] | -430 [-1902..826] | 3040 [-850..3095]
  - 0.02 s: before -265 [-287..2144] | -694 [-1902..828] | 2694 [-843..3096]; after 100 [-295..2140] | -430 [-1899..825] | 3046 [-850..3098]
  - 0.05 s: before -225 [-287..2144] | -651 [-1901..828] | 2682 [-841..3092]; after 106 [-294..2142] | -442 [-1902..823] | 3075 [-850..3100]
  - 0.1 s: before -217 [-278..2140] | -643 [-1884..838] | 2659 [-836..3088]; after 91 [-295..2150] | -432 [-1898..821] | 3067 [-851..3104]
  - 0.2 s: before -136 [-276..2134] | -630 [-1878..839] | 2599 [-833..3092]; after 69 [-314..2162] | -417 [-1884..821] | 3052 [-854..3105]
  - 0.5 s: before -70 [-278..2142] | -625 [-1900..831] | 2580 [-828..3108]; after 77 [-362..2160] | -413 [-1870..813] | 3058 [-873..3116]
  - 1 s: before -50 [-268..2179] | -584 [-1907..857] | 2559 [-792..3119]; after 60 [-350..2191] | -415 [-1887..847] | 3031 [-870..3119]
  - 2 s: before -25 [-276..2187] | -582 [-1863..846] | 2562 [-780..3191]; after 87 [-348..2168] | -429 [-1893..875] | 3099 [-887..3076]
  - 5 s: before -42 [-304..2170] | -556 [-1867..809] | 2616 [-770..3306]; after 108 [-310..2131] | -356 [-1909..909] | 3166 [-889..3072]
  - 10 s: before 29 [-333..2028] | -568 [-1777..862] | 2597 [-770..3290]; after 44 [-285..2203] | -347 [-1944..873] | 3098 [-834..3094]
  - 20 s: before 146 [-454..2084] | -795 [-1780..915] | 2521 [-934..3307]; after 92 [-366..2250] | -351 [-1888..869] | 3104 [-925..3003]
  - 30 s: before 172 [-349..2123] | -780 [-1717..1064] | 2628 [-962..3178]; after 134 [-378..2236] | -569 [-1767..825] | 3154 [-908..3095]
  - 60 s: before 34 [-295..1956] | -804 [-1788..902] | 2797 [-795..3092]; after 172 [-423..2227] | -607 [-1762..957] | 3059 [-941..3249]
  - 120 s: before 435 [-391..1856] | -641 [-1675..935] | 2776 [-717..2936]; after 247 [-527..2423] | -398 [-2053..993] | 3113 [-691..3228]
  - 300 s: before 407 [-501..1949] | -585 [-1339..1115] | 2463 [-689..3121]; after 187 [-728..2095] | -1375 [-1889..910] | 3022 [-558..3112]
  - 600 s: before 114 [-626..1967] | -572 [-1458..953] | 2906 [-763..3143]; after 807 [-458..2008] | -892 [-1436..701] | 2899 [-1155..3131]
  - 1800 s: before 961 [-571..2200] | -1022 [-1277..1564] | 2661 [-533..3149]; after 1353 [-618..2236] | -1754 [-1531..1563] | 2571 [-877..3054]
- flow_300s_turn: just before 5,677/3,237/2 | 5,727/3,642/4 | 5,433/3,805/7; since, with 0.000818/0.0403/7.26 | 0.0008/0.0543/5.9 | 0.00095/0.0794/6.93; since, against 0.00347/0.306/13.5 | 0.00345/0.173/6 | 0.00395/0.364/9.12
  - 0.0001 s: before 2430 [-471..768] | 2073 [-167..662] | 1620 [-786..372]; after 6436 [-471..766] | 6672 [-167..660] | 5936 [-786..370]
  - 0.0002 s: before 2238 [-471..768] | 1911 [-167..664] | 1488 [-786..370]; after 6410 [-473..766] | 6624 [-167..660] | 5888 [-786..372]
  - 0.0005 s: before 1780 [-471..766] | 1401 [-171..664] | 1058 [-786..368]; after 6326 [-473..764] | 6496 [-167..658] | 5798 [-788..370]
  - 0.001 s: before 1254 [-471..766] | 937 [-171..664] | 672 [-786..370]; after 6144 [-471..764] | 6282 [-167..658] | 5686 [-786..372]
  - 0.002 s: before 778 [-473..764] | 547 [-175..666] | 248 [-788..374]; after 5768 [-471..762] | 5846 [-165..656] | 5378 [-786..372]
  - 0.005 s: before 363 [-469..764] | 297 [-165..666] | 74 [-788..366]; after 4914 [-469..764] | 5032 [-165..648] | 4651 [-786..386]
  - 0.01 s: before 140 [-471..764] | 179 [-167..668] | -28 [-792..368]; after 4000 [-471..764] | 4045 [-165..654] | 3837 [-788..386]
  - 0.02 s: before -3 [-475..760] | 103 [-155..674] | 44 [-786..340]; after 3264 [-471..766] | 3050 [-165..642] | 3097 [-794..384]
  - 0.05 s: before -28 [-467..754] | 263 [-153..664] | 17 [-792..328]; after 2972 [-463..770] | 2390 [-175..614] | 2494 [-786..404]
  - 0.1 s: before -22 [-451..750] | 277 [-139..686] | -41 [-792..320]; after 2804 [-489..766] | 2050 [-165..620] | 2236 [-788..456]
  - 0.2 s: before -62 [-443..752] | 282 [-143..698] | 29 [-748..326]; after 2450 [-467..768] | 1962 [-207..656] | 1716 [-800..454]
  - 0.5 s: before -198 [-435..805] | 269 [-146..622] | -193 [-754..390]; after 1984 [-455..750] | 1364 [-183..700] | 1289 [-867..526]
  - 1 s: before -84 [-315..736] | 376 [-212..594] | -39 [-751..401]; after 1630 [-403..848] | 1109 [-251..630] | 809 [-799..538]
  - 2 s: before 16 [-267..806] | 110 [-221..455] | -293 [-744..287]; after 1132 [-343..788] | 1101 [-167..637] | 493 [-645..518]
  - 5 s: before -152 [-366..764] | 241 [-349..539] | -47 [-649..336]; after 447 [-337..701] | 904 [-229..474] | -232 [-621..361]
  - 10 s: before -153 [-364..821] | 479 [-283..374] | -273 [-722..261]; after 312 [-396..1024] | 278 [-119..541] | 197 [-587..218]
  - 20 s: before -93 [-316..712] | -140 [-368..646] | -65 [-764..278]; after -158 [-399..949] | 237 [-275..415] | 59 [-538..257]
  - 30 s: before -229 [-406..693] | -72 [-228..604] | 130 [-621..115]; after -211 [-359..855] | 192 [-106..394] | 37 [-533..354]
  - 60 s: before -132 [-417..534] | 119 [-196..466] | -215 [-386..245]; after 73 [-54..833] | 35 [-275..810] | 305 [-884..303]
  - 120 s: before 140 [-95..959] | 523 [-135..354] | 215 [-638..366]; after -98 [-44..812] | -86 [-568..746] | 223 [-580..265]
  - 300 s: before -157 [-691..507] | 133 [-457..508] | 67 [-596..184]; after -6308 [-100..689] | -6704 [-500..645] | -5963 [-738..187]
  - 600 s: before -31 [-335..821] | 31 [-619..683] | 313 [-902..396]; after 22 [-274..706] | 99 [-306..595] | -106 [-448..477]
  - 1800 s: before -20 [-438..780] | 478 [-168..367] | 319 [-565..198]; after 42 [-273..939] | 285 [-286..462] | -116 [-655..282]

#### ask down (moves 8,992 | 9,262 | 9,368)

- size_at_the_best_quote: just before 4,854/3,507/631 | 4,975/3,745/542 | 5,405/3,294/669; since, with 0.000494/0.0124/5.44 | 0.000466/0.0124/4.6 | 0.000447/0.0132/5.2; since, against 0.000201/0.00653/5.24 | 0.00019/0.00771/4.48 | 0.0002/0.00536/4.69
  - 0.0001 s: before 1363 [-799..754] | 1266 [-1362..1991] | 2128 [-1504..1048]; after -8504 [-797..753] | -8870 [-1364..1992] | -8775 [-1502..1047]
  - 0.0002 s: before 1617 [-799..756] | 1677 [-1362..1991] | 2318 [-1504..1048]; after -8286 [-798..756] | -8651 [-1364..1992] | -8462 [-1502..1047]
  - 0.0005 s: before 1808 [-800..755] | 1705 [-1362..1991] | 2301 [-1501..1049]; after -7705 [-799..756] | -8012 [-1365..1990] | -7730 [-1501..1049]
  - 0.001 s: before 1753 [-801..755] | 1606 [-1363..1991] | 2158 [-1501..1049]; after -6911 [-801..754] | -7243 [-1364..1992] | -6820 [-1502..1050]
  - 0.002 s: before 1684 [-802..756] | 1294 [-1366..1987] | 2045 [-1501..1051]; after -5949 [-803..755] | -6228 [-1363..1989] | -5722 [-1503..1054]
  - 0.005 s: before 1406 [-795..745] | 973 [-1375..1983] | 1767 [-1501..1050]; after -4508 [-807..747] | -4933 [-1371..1992] | -4050 [-1502..1061]
  - 0.01 s: before 1156 [-795..758] | 653 [-1374..1981] | 1629 [-1500..1044]; after -3408 [-805..742] | -3987 [-1367..1992] | -3080 [-1500..1063]
  - 0.02 s: before 642 [-798..740] | 416 [-1372..1992] | 1619 [-1505..1048]; after -2754 [-790..726] | -3318 [-1355..1981] | -2271 [-1494..1079]
  - 0.05 s: before 680 [-813..739] | 181 [-1386..1987] | 1679 [-1508..1038]; after -2470 [-777..728] | -2567 [-1354..1969] | -1852 [-1478..1069]
  - 0.1 s: before 765 [-805..721] | 20 [-1394..1996] | 1701 [-1481..1041]; after -2076 [-782..657] | -2339 [-1342..1984] | -1787 [-1483..1042]
  - 0.2 s: before 773 [-791..758] | -141 [-1337..1984] | 1667 [-1449..1039]; after -1842 [-792..672] | -2281 [-1319..1981] | -1548 [-1477..1010]
  - 0.5 s: before 587 [-833..755] | -180 [-1350..1966] | 1429 [-1445..1079]; after -1695 [-795..650] | -2242 [-1307..2016] | -1137 [-1543..952]
  - 1 s: before 473 [-770..674] | -515 [-1317..1983] | 1311 [-1474..981]; after -1357 [-776..642] | -1805 [-1367..2008] | -614 [-1533..919]
  - 2 s: before -68 [-840..818] | -658 [-1349..1983] | 1257 [-1468..1103]; after -867 [-797..708] | -1560 [-1283..2016] | -89 [-1556..1018]
  - 5 s: before 27 [-893..619] | -641 [-1370..1895] | 815 [-1507..1069]; after -829 [-858..1009] | -1124 [-1520..1891] | 603 [-1549..1137]
  - 10 s: before -129 [-893..683] | -592 [-1536..1888] | 1039 [-1547..1336]; after -122 [-1004..634] | -672 [-1400..1838] | 626 [-1691..1148]
  - 20 s: before -182 [-960..719] | -730 [-1408..1814] | 1081 [-1443..1065]; after 71 [-910..879] | -601 [-1508..1848] | 698 [-1450..1242]
  - 30 s: before -164 [-1279..936] | -497 [-1343..1961] | 1153 [-1510..1395]; after 228 [-959..769] | -644 [-1664..1885] | 775 [-1516..1052]
  - 60 s: before -305 [-965..727] | -802 [-1582..1859] | 865 [-1609..875]; after -486 [-916..715] | -561 [-1320..2034] | 1017 [-1321..1231]
  - 120 s: before -61 [-912..624] | -634 [-1692..2272] | 861 [-1517..1140]; after -249 [-1051..623] | -684 [-1378..1985] | 1040 [-1185..1133]
  - 300 s: before -222 [-1012..547] | -841 [-1611..2435] | 1219 [-1515..964]; after 160 [-890..812] | -643 [-1843..2526] | 794 [-1448..1176]
  - 600 s: before 58 [-1419..470] | -730 [-1700..2192] | 840 [-1082..885]; after -161 [-1148..427] | -829 [-1889..2292] | 1124 [-1374..1286]
  - 1800 s: before -20 [-1046..703] | -630 [-1307..2267] | 911 [-1450..1071]; after 372 [-943..342] | -612 [-1452..2477] | 955 [-1220..1372]
- size_of_the_best_2_levels: just before 4,447/4,224/321 | 4,873/4,081/308 | 4,714/4,267/387; since, with 0.000573/0.0308/11.4 | 0.000705/0.0487/13.3 | 0.000594/0.0442/10.1; since, against 0.000292/0.0246/13.3 | 0.000294/0.0366/12.7 | 0.000322/0.0273/10.3
  - 0.0001 s: before 225 [-1132..562] | 823 [-1804..3612] | 471 [-2135..618]; after -7362 [-1131..562] | -7023 [-1804..3612] | -7060 [-2134..618]
  - 0.0002 s: before 517 [-1132..562] | 1157 [-1804..3612] | 745 [-2135..620]; after -7172 [-1130..563] | -6845 [-1804..3612] | -6839 [-2134..616]
  - 0.0005 s: before 696 [-1131..561] | 1189 [-1804..3613] | 818 [-2133..622]; after -6669 [-1130..563] | -6288 [-1806..3614] | -6281 [-2132..615]
  - 0.001 s: before 690 [-1134..565] | 1063 [-1805..3615] | 780 [-2133..625]; after -5979 [-1132..563] | -5548 [-1807..3614] | -5616 [-2134..620]
  - 0.002 s: before 664 [-1132..563] | 830 [-1805..3616] | 808 [-2133..622]; after -5169 [-1132..564] | -4754 [-1808..3612] | -4810 [-2136..621]
  - 0.005 s: before 495 [-1137..562] | 635 [-1808..3617] | 665 [-2131..618]; after -3939 [-1140..562] | -3568 [-1808..3616] | -3361 [-2139..619]
  - 0.01 s: before 311 [-1141..564] | 409 [-1811..3606] | 508 [-2129..630]; after -2995 [-1142..567] | -2700 [-1804..3612] | -2436 [-2135..616]
  - 0.02 s: before -21 [-1137..559] | 231 [-1813..3602] | 443 [-2132..653]; after -2295 [-1141..570] | -2117 [-1795..3612] | -1750 [-2128..608]
  - 0.05 s: before -104 [-1130..547] | 28 [-1838..3608] | 502 [-2131..646]; after -2104 [-1145..571] | -1574 [-1782..3618] | -1633 [-2116..598]
  - 0.1 s: before -110 [-1109..566] | -123 [-1837..3602] | 546 [-2119..688]; after -1845 [-1150..565] | -1480 [-1790..3615] | -1619 [-2121..609]
  - 0.2 s: before -213 [-1103..578] | -146 [-1810..3615] | 564 [-2114..677]; after -1673 [-1158..580] | -1464 [-1791..3618] | -1298 [-2114..597]
  - 0.5 s: before -286 [-1185..614] | -204 [-1833..3615] | 472 [-2129..640]; after -1585 [-1114..608] | -1156 [-1798..3633] | -979 [-2149..616]
  - 1 s: before -462 [-1146..629] | -447 [-1804..3639] | 333 [-2152..595]; after -1440 [-1083..701] | -1046 [-1776..3606] | -719 [-2125..523]
  - 2 s: before -611 [-1054..604] | -629 [-1818..3745] | 265 [-2166..539]; after -1214 [-1032..689] | -1088 [-1777..3604] | -574 [-2113..426]
  - 5 s: before -525 [-1113..728] | -656 [-1836..3792] | 89 [-2101..575]; after -948 [-1041..778] | -648 [-1889..3530] | 11 [-2206..445]
  - 10 s: before -571 [-1160..659] | -779 [-1943..3800] | 332 [-2177..617]; after -462 [-1215..722] | -588 [-1931..3535] | -75 [-2138..491]
  - 20 s: before -560 [-1222..649] | -717 [-1737..3638] | 322 [-2108..600]; after -214 [-1319..899] | -535 [-2017..3644] | 48 [-2067..658]
  - 30 s: before -800 [-1542..846] | -320 [-1620..3654] | 430 [-1995..489]; after -153 [-1260..761] | -458 [-2145..3524] | 290 [-2181..696]
  - 60 s: before -731 [-1182..382] | -519 [-2050..3526] | 125 [-2103..477]; after -447 [-1288..725] | -601 [-2153..3615] | 332 [-2063..704]
  - 120 s: before -752 [-1145..520] | -598 [-2173..3618] | 29 [-2098..537]; after -413 [-1223..761] | -550 [-2117..3663] | 351 [-1699..479]
  - 300 s: before -360 [-1117..402] | -466 [-1998..3499] | 391 [-2203..776]; after -189 [-1217..855] | -537 [-2197..3636] | -222 [-1893..526]
  - 600 s: before -121 [-1274..390] | -392 [-2201..3548] | -48 [-1517..508]; after -428 [-969..448] | -408 [-2189..3699] | 172 [-1987..342]
  - 1800 s: before -343 [-1468..656] | -293 [-1905..3629] | -61 [-1801..562]; after 117 [-1018..256] | -382 [-2099..3442] | 272 [-1656..389]
- size_of_the_best_3_levels: just before 4,142/4,613/237 | 4,802/4,267/193 | 4,096/5,019/253; since, with 0.000719/0.049/14.6 | 0.000989/0.176/20.5 | 0.000645/0.0589/14.4; since, against 0.00033/0.122/21.1 | 0.000339/0.119/24.3 | 0.000413/0.156/16.9
  - 0.0001 s: before -474 [-1626..249] | 567 [-2872..2974] | -894 [-2472..-51]; after -6647 [-1624..250] | -5926 [-2872..2974] | -6654 [-2472..-49]
  - 0.0002 s: before -154 [-1625..249] | 860 [-2872..2974] | -584 [-2472..-51]; after -6495 [-1623..252] | -5783 [-2872..2974] | -6487 [-2472..-49]
  - 0.0005 s: before 33 [-1624..248] | 1004 [-2872..2971] | -479 [-2472..-52]; after -6070 [-1622..249] | -5295 [-2871..2972] | -6104 [-2473..-52]
  - 0.001 s: before 94 [-1620..248] | 1044 [-2874..2972] | -492 [-2472..-46]; after -5458 [-1626..250] | -4691 [-2871..2976] | -5607 [-2473..-47]
  - 0.002 s: before 112 [-1624..250] | 886 [-2873..2973] | -479 [-2470..-45]; after -4818 [-1619..251] | -4032 [-2871..2975] | -5015 [-2473..-53]
  - 0.005 s: before 9 [-1623..248] | 680 [-2880..2970] | -624 [-2469..-38]; after -3667 [-1626..247] | -2871 [-2870..2981] | -3771 [-2474..-45]
  - 0.01 s: before -102 [-1627..250] | 454 [-2880..2970] | -681 [-2468..-33]; after -2684 [-1620..248] | -1927 [-2868..2974] | -3050 [-2469..-59]
  - 0.02 s: before -450 [-1624..249] | 333 [-2875..2973] | -786 [-2469..-26]; after -2099 [-1627..247] | -1317 [-2864..2978] | -2404 [-2469..-74]
  - 0.05 s: before -613 [-1620..245] | 237 [-2883..2973] | -840 [-2474..-27]; after -1886 [-1647..257] | -798 [-2855..2975] | -2251 [-2469..-37]
  - 0.1 s: before -671 [-1628..243] | 199 [-2868..2976] | -831 [-2467..6]; after -1759 [-1670..255] | -651 [-2833..2985] | -2271 [-2480..-28]
  - 0.2 s: before -792 [-1609..242] | 135 [-2874..2957] | -948 [-2462..6]; after -1560 [-1661..230] | -638 [-2831..2974] | -2094 [-2467..-4]
  - 0.5 s: before -829 [-1605..230] | 60 [-2869..2931] | -1114 [-2465..5]; after -1525 [-1710..231] | -506 [-2847..2973] | -1989 [-2509..32]
  - 1 s: before -959 [-1646..222] | -114 [-2894..2888] | -1101 [-2493..-30]; after -1255 [-1738..227] | -344 [-2833..2977] | -1742 [-2473..-44]
  - 2 s: before -1103 [-1618..240] | -144 [-2961..2970] | -1152 [-2519..-75]; after -1122 [-1790..241] | -229 [-2851..3077] | -1675 [-2438..-46]
  - 5 s: before -1095 [-1682..115] | -301 [-2926..2995] | -1468 [-2569..-57]; after -1196 [-1853..228] | -92 [-2680..3008] | -1403 [-2525..-152]
  - 10 s: before -1354 [-1592..179] | -214 [-2918..3179] | -1252 [-2616..-92]; after -980 [-1973..186] | 24 [-2741..3052] | -1353 [-2633..-152]
  - 20 s: before -1137 [-1800..198] | -414 [-2762..3146] | -1150 [-2504..-101]; after -1047 [-1866..342] | -28 [-2767..3208] | -1083 [-2500..-3]
  - 30 s: before -1301 [-1941..107] | -127 [-2743..3215] | -1051 [-2501..-219]; after -922 [-2029..199] | -191 [-2723..3038] | -1063 [-2547..123]
  - 60 s: before -1339 [-1747..285] | -218 [-2867..3225] | -1292 [-2464..-229]; after -1107 [-1806..11] | -185 [-2723..2995] | -1274 [-2390..-64]
  - 120 s: before -1202 [-1439..397] | -269 [-2808..3306] | -1562 [-2302..-81]; after -601 [-1797..459] | -88 [-2798..3127] | -1323 [-2289..-235]
  - 300 s: before -1029 [-1511..229] | -258 [-2879..3073] | -1300 [-2438..55]; after -858 [-1657..500] | -108 [-3106..3444] | -1895 [-2245..109]
  - 600 s: before -1093 [-1417..177] | -225 [-2839..3167] | -1494 [-2694..-11]; after -789 [-1662..509] | -227 [-2498..3303] | -1448 [-2687..-398]
  - 1800 s: before -1131 [-1654..419] | -221 [-2558..3402] | -1327 [-2382..2]; after -562 [-1129..173] | 33 [-2975..3063] | -1244 [-1987..-294]
- size_of_the_best_5_levels: just before 4,264/4,564/164 | 4,694/4,430/138 | 4,004/5,202/162; since, with 0.0012/0.404/24.5 | 0.00125/0.341/36.1 | 0.000857/0.115/17.4; since, against 0.000698/1.18/47.5 | 0.000523/0.629/47.2 | 0.000916/1.63/50
  - 0.0001 s: before -268 [-1761..513] | 267 [-3272..3394] | -1183 [-4292..783]; after -5109 [-1761..513] | -4721 [-3272..3395] | -6223 [-4291..783]
  - 0.0002 s: before -136 [-1761..513] | 489 [-3272..3394] | -1030 [-4292..783]; after -5011 [-1761..513] | -4585 [-3272..3395] | -6107 [-4291..783]
  - 0.0005 s: before -14 [-1761..510] | 587 [-3274..3390] | -968 [-4290..783]; after -4645 [-1761..509] | -4125 [-3272..3393] | -5794 [-4289..783]
  - 0.001 s: before -49 [-1763..512] | 584 [-3276..3389] | -1028 [-4291..785]; after -4201 [-1755..514] | -3632 [-3275..3395] | -5368 [-4289..785]
  - 0.002 s: before -98 [-1757..514] | 416 [-3278..3392] | -1157 [-4292..788]; after -3597 [-1755..515] | -3041 [-3275..3393] | -4790 [-4294..785]
  - 0.005 s: before -258 [-1753..511] | 164 [-3278..3384] | -1290 [-4289..778]; after -2481 [-1754..514] | -1893 [-3272..3395] | -3437 [-4289..783]
  - 0.01 s: before -408 [-1751..515] | 51 [-3284..3391] | -1427 [-4284..767]; after -1609 [-1748..522] | -954 [-3272..3388] | -2596 [-4295..781]
  - 0.02 s: before -505 [-1754..510] | -156 [-3274..3390] | -1549 [-4279..773]; after -982 [-1753..513] | -437 [-3272..3384] | -1955 [-4308..783]
  - 0.05 s: before -604 [-1747..516] | -245 [-3276..3386] | -1542 [-4290..756]; after -1132 [-1758..505] | -703 [-3273..3392] | -2277 [-4302..790]
  - 0.1 s: before -662 [-1756..529] | -294 [-3247..3399] | -1602 [-4278..793]; after -1246 [-1760..517] | -693 [-3285..3382] | -2396 [-4299..779]
  - 0.2 s: before -774 [-1758..527] | -403 [-3210..3380] | -1667 [-4251..778]; after -1265 [-1757..502] | -680 [-3304..3375] | -2328 [-4279..798]
  - 0.5 s: before -763 [-1740..530] | -355 [-3183..3366] | -1735 [-4278..754]; after -1070 [-1759..483] | -461 [-3272..3412] | -2241 [-4253..816]
  - 1 s: before -910 [-1728..586] | -450 [-3169..3360] | -1782 [-4298..765]; after -1061 [-1761..503] | -381 [-3249..3412] | -2123 [-4308..865]
  - 2 s: before -980 [-1740..551] | -518 [-3130..3350] | -1947 [-4289..700]; after -1027 [-1836..367] | -319 [-3155..3425] | -2151 [-4292..822]
  - 5 s: before -881 [-1815..578] | -580 [-3123..3354] | -2198 [-4153..634]; after -673 [-1896..464] | -174 [-3095..3318] | -2074 [-4355..725]
  - 10 s: before -1113 [-1845..330] | -382 [-3219..3315] | -2283 [-4162..716]; after -743 [-1888..382] | -164 [-3128..3397] | -1964 [-4465..856]
  - 20 s: before -1067 [-1844..346] | -507 [-3279..3345] | -2196 [-4168..789]; after -916 [-1721..447] | -421 [-3193..3318] | -1897 [-4362..1060]
  - 30 s: before -1059 [-2028..419] | -546 [-3273..3356] | -2372 [-4351..688]; after -881 [-1677..270] | -560 [-3272..3183] | -1896 [-4298..1030]
  - 60 s: before -1077 [-1948..34] | -737 [-3264..3196] | -2358 [-4346..755]; after -932 [-1754..321] | -773 [-2997..3257] | -2073 [-4340..1038]
  - 120 s: before -1319 [-1999..157] | -753 [-3056..3230] | -2281 [-4325..773]; after -987 [-2134..422] | -753 [-3298..3084] | -2221 [-4156..936]
  - 300 s: before -1150 [-2335..204] | -733 [-3487..3076] | -2339 [-3909..612]; after -605 [-2127..645] | -515 [-3191..3242] | -2818 [-3823..682]
  - 600 s: before -1049 [-1707..770] | -621 [-3257..3195] | -2533 [-4108..694]; after -902 [-1916..719] | -524 [-3117..3308] | -2590 [-3803..404]
  - 1800 s: before -1238 [-1731..340] | -531 [-2941..3266] | -2307 [-3737..791]; after -854 [-1838..619] | -346 [-3505..3062] | -2332 [-3510..863]
- size_of_the_best_10_levels: just before 4,219/4,680/93 | 5,128/4,043/91 | 4,016/5,243/109; since, with 0.00298/3.87/87.2 | 0.00284/3.31/99.3 | 0.00172/1.37/69.6; since, against 0.00379/9.54/186 | 0.0018/3.16/83.9 | 0.0031/8.21/267
  - 0.0001 s: before -447 [-4446..-740] | 1091 [-3845..2075] | -1244 [-4620..961]; after -2980 [-4446..-740] | -2197 [-3845..2075] | -4299 [-4620..962]
  - 0.0002 s: before -352 [-4446..-740] | 1165 [-3847..2075] | -1160 [-4619..961]; after -2918 [-4446..-740] | -2095 [-3845..2075] | -4215 [-4620..962]
  - 0.0005 s: before -328 [-4446..-740] | 1194 [-3847..2075] | -1160 [-4619..962]; after -2712 [-4446..-738] | -1824 [-3846..2075] | -3969 [-4621..962]
  - 0.001 s: before -409 [-4446..-740] | 1110 [-3848..2075] | -1171 [-4621..958]; after -2426 [-4446..-738] | -1490 [-3843..2077] | -3615 [-4623..962]
  - 0.002 s: before -455 [-4446..-740] | 1034 [-3848..2074] | -1284 [-4621..957]; after -2068 [-4447..-740] | -1036 [-3844..2076] | -3201 [-4621..962]
  - 0.005 s: before -544 [-4447..-742] | 844 [-3848..2072] | -1366 [-4621..962]; after -1334 [-4449..-736] | -238 [-3850..2077] | -2279 [-4624..967]
  - 0.01 s: before -598 [-4449..-738] | 711 [-3855..2073] | -1437 [-4616..963]; after -703 [-4450..-729] | 439 [-3848..2077] | -1628 [-4616..969]
  - 0.02 s: before -685 [-4448..-746] | 575 [-3852..2069] | -1575 [-4623..945]; after -314 [-4453..-726] | 747 [-3854..2074] | -1321 [-4616..978]
  - 0.05 s: before -742 [-4454..-751] | 592 [-3861..2067] | -1611 [-4634..931]; after -568 [-4465..-725] | 582 [-3851..2072] | -1668 [-4610..987]
  - 0.1 s: before -701 [-4458..-775] | 641 [-3852..2064] | -1640 [-4636..963]; after -750 [-4466..-727] | 567 [-3851..2055] | -1894 [-4604..987]
  - 0.2 s: before -736 [-4453..-772] | 635 [-3866..2060] | -1653 [-4626..947]; after -781 [-4468..-710] | 609 [-3843..2052] | -1846 [-4578..991]
  - 0.5 s: before -781 [-4486..-767] | 500 [-3870..2048] | -1704 [-4607..935]; after -633 [-4467..-711] | 736 [-3865..2069] | -1803 [-4584..976]
  - 1 s: before -886 [-4469..-816] | 440 [-3894..2061] | -1733 [-4624..946]; after -683 [-4499..-715] | 719 [-3868..2042] | -1657 [-4598..956]
  - 2 s: before -963 [-4489..-786] | 481 [-3896..2009] | -1756 [-4599..910]; after -652 [-4488..-736] | 810 [-3912..2013] | -1657 [-4489..978]
  - 5 s: before -973 [-4388..-763] | 470 [-3832..1973] | -1858 [-4583..974]; after -503 [-4405..-741] | 901 [-3849..2013] | -1678 [-4470..950]
  - 10 s: before -1062 [-4412..-830] | 544 [-3753..2036] | -2046 [-4633..925]; after -471 [-4525..-691] | 872 [-3756..1986] | -1658 [-4535..901]
  - 20 s: before -981 [-4457..-758] | 541 [-3706..1970] | -2045 [-4623..797]; after -732 [-4574..-651] | 600 [-3814..1932] | -1630 [-4565..905]
  - 30 s: before -986 [-4461..-616] | 271 [-3668..2041] | -2365 [-4570..766]; after -666 [-4623..-759] | 527 [-3692..2010] | -1898 [-4498..713]
  - 60 s: before -1040 [-4347..-578] | 271 [-3694..2084] | -2276 [-4570..661]; after -790 [-4439..-706] | 360 [-3750..2051] | -1663 [-4525..987]
  - 120 s: before -1189 [-4427..-630] | 287 [-3732..1886] | -2638 [-4551..1050]; after -903 [-4662..-485] | 129 [-3787..1966] | -1964 [-4623..938]
  - 300 s: before -1116 [-4666..-919] | 345 [-3957..2120] | -2340 [-4441..1231]; after -1038 [-4475..-333] | 211 [-3717..2233] | -2463 [-4535..1146]
  - 600 s: before -632 [-4366..-283] | 198 [-3725..1897] | -2236 [-4549..792]; after -1250 [-4619..-574] | 668 [-3854..2215] | -2192 [-4330..813]
  - 1800 s: before -1325 [-4447..-312] | 685 [-3475..2164] | -2182 [-4582..867]; after -1188 [-4451..-157] | 844 [-3884..2288] | -2559 [-4198..642]
- size_of_the_whole_book: just before 770/8,212/10 | 4/9,258/0 | 507/8,856/5; since, with 0.0105/2.47/79.3 | 0.000197/0.00209/0.0428 | 0.00697/1.2/65.4; since, against 30.1/1.9e+03/2.99e+04 | 9.74e+03/2.1e+04/3.56e+04 | 49.7/2.68e+03/1.27e+04
  - 0.0001 s: before -7445 [-8919..-8299] | -9254 [-9262..-9261] | -8349 [-9343..-8664]; after -7406 [-8919..-8299] | -9254 [-9262..-9261] | -8332 [-9343..-8664]
  - 0.0002 s: before -7451 [-8919..-8299] | -9255 [-9262..-9261] | -8353 [-9343..-8664]; after -7398 [-8920..-8299] | -9252 [-9262..-9261] | -8329 [-9343..-8664]
  - 0.0005 s: before -7451 [-8918..-8299] | -9256 [-9262..-9261] | -8357 [-9343..-8664]; after -7383 [-8920..-8299] | -9252 [-9262..-9261] | -8331 [-9343..-8664]
  - 0.001 s: before -7466 [-8918..-8299] | -9256 [-9262..-9262] | -8365 [-9343..-8664]; after -7376 [-8920..-8299] | -9252 [-9262..-9260] | -8325 [-9343..-8664]
  - 0.002 s: before -7470 [-8918..-8299] | -9256 [-9262..-9262] | -8376 [-9343..-8665]; after -7353 [-8920..-8299] | -9252 [-9262..-9260] | -8303 [-9343..-8664]
  - 0.005 s: before -7479 [-8918..-8298] | -9254 [-9262..-9262] | -8382 [-9343..-8666]; after -7308 [-8920..-8297] | -9254 [-9262..-9260] | -8252 [-9343..-8666]
  - 0.01 s: before -7492 [-8918..-8297] | -9256 [-9262..-9260] | -8411 [-9343..-8666]; after -7307 [-8920..-8297] | -9253 [-9262..-9262] | -8235 [-9343..-8667]
  - 0.02 s: before -7522 [-8920..-8297] | -9255 [-9262..-9260] | -8424 [-9343..-8672]; after -7302 [-8920..-8299] | -9252 [-9262..-9262] | -8207 [-9343..-8663]
  - 0.05 s: before -7549 [-8920..-8297] | -9259 [-9262..-9260] | -8480 [-9343..-8669]; after -7419 [-8920..-8301] | -9252 [-9262..-9262] | -8283 [-9344..-8670]
  - 0.1 s: before -7582 [-8922..-8295] | -9259 [-9262..-9262] | -8524 [-9343..-8673]; after -7491 [-8923..-8294] | -9260 [-9262..-9260] | -8352 [-9344..-8669]
  - 0.2 s: before -7630 [-8922..-8305] | -9258 [-9262..-9261] | -8567 [-9343..-8671]; after -7525 [-8923..-8285] | -9262 [-9262..-9262] | -8388 [-9344..-8657]
  - 0.5 s: before -7736 [-8926..-8312] | -9259 [-9262..-9261] | -8617 [-9344..-8683]; after -7570 [-8920..-8285] | -9261 [-9262..-9256] | -8441 [-9341..-8647]
  - 1 s: before -7770 [-8926..-8316] | -9257 [-9262..-9258] | -8624 [-9342..-8665]; after -7569 [-8926..-8289] | -9260 [-9262..-9258] | -8451 [-9343..-8682]
  - 2 s: before -7746 [-8945..-8312] | -9258 [-9262..-9258] | -8667 [-9342..-8671]; after -7565 [-8932..-8277] | -9260 [-9262..-9258] | -8464 [-9339..-8655]
  - 5 s: before -7860 [-8932..-8328] | -9258 [-9262..-9256] | -8689 [-9348..-8693]; after -7629 [-8932..-8266] | -9260 [-9262..-9258] | -8525 [-9341..-8687]
  - 10 s: before -7854 [-8956..-8278] | -9258 [-9262..-9253] | -8736 [-9344..-8691]; after -7625 [-8942..-8275] | -9260 [-9262..-9258] | -8520 [-9339..-8695]
  - 20 s: before -7925 [-8951..-8326] | -9256 [-9262..-9248] | -8750 [-9334..-8655]; after -7749 [-8943..-8189] | -9258 [-9262..-9255] | -8593 [-9343..-8670]
  - 30 s: before -7974 [-8945..-8382] | -9256 [-9262..-9243] | -8769 [-9335..-8604]; after -7978 [-8922..-8217] | -9257 [-9262..-9243] | -8668 [-9333..-8644]
  - 60 s: before -7953 [-8923..-8334] | -9256 [-9262..-9211] | -8763 [-9339..-8681]; after -8008 [-8944..-8267] | -9254 [-9262..-9200] | -8699 [-9325..-8552]
  - 120 s: before -8076 [-8935..-8280] | -9255 [-9262..-9168] | -8745 [-9335..-8509]; after -8046 [-8919..-8273] | -9243 [-9262..-9178] | -8633 [-9325..-8683]
  - 300 s: before -8066 [-8920..-8227] | -9251 [-9262..-9131] | -8832 [-9347..-8698]; after -8022 [-8937..-8269] | -9232 [-9260..-9133] | -8742 [-9312..-8638]
  - 600 s: before -8049 [-8919..-8306] | -9246 [-9257..-9055] | -8703 [-9327..-8666]; after -8210 [-8923..-8102] | -9221 [-9260..-9054] | -8894 [-9311..-8696]
  - 1800 s: before -8286 [-8847..-8128] | -9229 [-9242..-8609] | -8664 [-9298..-8603]; after -8151 [-8855..-7894] | -9187 [-9248..-8548] | -8881 [-9278..-8498]
- line_20s_side: just before 4,830/3,660/502 | 4,867/4,027/368 | 4,494/4,356/518; since, with 0.00547/6.02/30.1 | 0.00618/7.1/30.7 | 0.00499/5.57/25.4; since, against 0.0447/8.38/27.8 | 0.0561/7.9/28.1 | 0.122/9.3/33.3
  - 0.0001 s: before 1167 [-731..109] | 837 [-333..759] | 134 [-1355..147]; after 1301 [-731..109] | 965 [-333..760] | 227 [-1355..147]
  - 0.0002 s: before 1164 [-731..109] | 833 [-333..759] | 132 [-1356..147]; after 1300 [-731..109] | 962 [-333..760] | 230 [-1355..146]
  - 0.0005 s: before 998 [-731..111] | 650 [-333..760] | 12 [-1356..147]; after 1236 [-731..109] | 915 [-333..760] | 169 [-1353..145]
  - 0.001 s: before 822 [-731..112] | 512 [-334..760] | -175 [-1356..147]; after 1180 [-731..109] | 888 [-331..759] | 139 [-1353..145]
  - 0.002 s: before 656 [-730..112] | 347 [-334..758] | -313 [-1356..147]; after 1161 [-731..108] | 853 [-330..759] | 114 [-1352..144]
  - 0.005 s: before 472 [-726..110] | 141 [-332..759] | -502 [-1355..146]; after 1118 [-728..108] | 853 [-331..759] | 83 [-1353..144]
  - 0.01 s: before 406 [-724..112] | 64 [-330..763] | -568 [-1354..146]; after 1095 [-726..103] | 833 [-331..765] | 35 [-1362..142]
  - 0.02 s: before 399 [-721..102] | 5 [-329..769] | -613 [-1352..145]; after 1074 [-727..101] | 797 [-331..764] | -4 [-1368..142]
  - 0.05 s: before 402 [-712..87] | 99 [-330..763] | -673 [-1364..153]; after 1071 [-720..101] | 770 [-332..786] | -63 [-1360..141]
  - 0.1 s: before 316 [-694..93] | 201 [-331..759] | -675 [-1371..147]; after 1038 [-710..103] | 774 [-338..781] | -43 [-1357..144]
  - 0.2 s: before 194 [-677..104] | 262 [-334..744] | -641 [-1380..149]; after 1006 [-712..99] | 760 [-346..767] | -44 [-1340..145]
  - 0.5 s: before 160 [-687..58] | 197 [-361..733] | -667 [-1403..149]; after 1008 [-728..110] | 776 [-373..733] | -27 [-1366..153]
  - 1 s: before 157 [-643..51] | 147 [-380..709] | -615 [-1295..124]; after 951 [-697..118] | 762 [-341..685] | 48 [-1371..138]
  - 2 s: before 165 [-594..98] | 260 [-336..740] | -724 [-1207..139]; after 929 [-687..-56] | 866 [-379..812] | -30 [-1277..118]
  - 5 s: before 143 [-587..266] | 285 [-273..753] | -908 [-1172..229]; after 933 [-607..171] | 1056 [-342..692] | -216 [-1201..23]
  - 10 s: before -50 [-665..26] | 239 [-249..510] | -846 [-1073..217]; after 1029 [-617..16] | 1039 [-363..653] | -286 [-1280..46]
  - 20 s: before 208 [-618..298] | 480 [-336..313] | -789 [-1196..264]; after -753 [-664..76] | 12 [-339..391] | -988 [-893..222]
  - 30 s: before 282 [-802..209] | 545 [-271..555] | -733 [-913..48]; after 4 [-586..59] | 142 [-239..565] | -869 [-859..138]
  - 60 s: before -255 [-624..24] | 518 [-382..621] | -943 [-967..56]; after -150 [-771..58] | 507 [-328..732] | -1054 [-976..202]
  - 120 s: before 173 [-513..276] | 251 [-464..483] | -1199 [-909..86]; after -2 [-677..-84] | 255 [-128..568] | -605 [-930..108]
  - 300 s: before -469 [-605..119] | 223 [-340..742] | -723 [-730..174]; after -153 [-821..145] | 502 [-205..672] | -856 [-956..66]
  - 600 s: before -68 [-670..89] | 300 [-241..770] | -880 [-727..222]; after -123 [-1004..-106] | 464 [-259..521] | -792 [-911..120]
  - 1800 s: before 112 [-616..3] | 539 [-360..627] | -698 [-1115..43]; after -391 [-598..226] | 684 [-401..712] | -989 [-1042..193]
- line_20s_turn: just before 5,140/2,952/900 | 5,697/2,977/588 | 5,547/2,998/823; since, with 0.000688/0.0291/3.82 | 0.000627/0.0282/3.37 | 0.000697/0.0655/4.46; since, against 0.00154/0.0625/4.74 | 0.00184/0.0616/3.92 | 0.00159/0.0793/4.4
  - 0.0001 s: before 2184 [-413..101] | 2711 [-246..453] | 2541 [-169..454]; after 2511 [-417..105] | 3035 [-246..453] | 2913 [-167..454]
  - 0.0002 s: before 2170 [-411..99] | 2685 [-246..451] | 2489 [-169..454]; after 2453 [-417..105] | 2981 [-246..455] | 2853 [-169..454]
  - 0.0005 s: before 1656 [-411..97] | 1970 [-246..449] | 1963 [-167..454]; after 1923 [-417..105] | 2474 [-245..455] | 2428 [-169..454]
  - 0.001 s: before 1229 [-409..93] | 1494 [-242..451] | 1557 [-169..454]; after 1558 [-415..103] | 2111 [-245..455] | 2100 [-167..450]
  - 0.002 s: before 836 [-405..89] | 1100 [-242..453] | 1136 [-165..454]; after 1029 [-413..97] | 1555 [-241..453] | 1702 [-167..449]
  - 0.005 s: before 420 [-411..81] | 637 [-246..453] | 678 [-163..456]; after 215 [-403..93] | 713 [-241..453] | 974 [-165..453]
  - 0.01 s: before 153 [-401..97] | 312 [-244..462] | 554 [-159..450]; after -520 [-394..119] | 100 [-242..431] | 304 [-160..447]
  - 0.02 s: before 12 [-413..82] | 26 [-234..464] | 361 [-139..454]; after -940 [-377..125] | -150 [-241..410] | -88 [-162..446]
  - 0.05 s: before -16 [-427..92] | -71 [-219..497] | 313 [-151..460]; after -1105 [-367..73] | -388 [-260..394] | -245 [-178..447]
  - 0.1 s: before -12 [-455..97] | -115 [-205..516] | 240 [-154..465]; after -1252 [-358..66] | -354 [-267..406] | -402 [-159..449]
  - 0.2 s: before -51 [-437..72] | -44 [-248..468] | 189 [-169..481]; after -1298 [-344..164] | -508 [-239..371] | -281 [-127..464]
  - 0.5 s: before -11 [-413..92] | -152 [-235..340] | 287 [-125..488]; after -1083 [-403..36] | -433 [-290..289] | -257 [-156..437]
  - 1 s: before -71 [-407..131] | -165 [-292..402] | 271 [-175..462]; after -1014 [-391..32] | -562 [-288..351] | -42 [-129..452]
  - 2 s: before -119 [-456..176] | -84 [-163..336] | 175 [-272..448]; after -763 [-365..76] | -570 [-335..211] | 396 [-114..395]
  - 5 s: before -95 [-404..85] | 138 [-235..399] | 45 [-49..433]; after -613 [-412..232] | -501 [-311..317] | 316 [-192..293]
  - 10 s: before -314 [-406..77] | -264 [-222..288] | 305 [-186..495]; after -366 [-467..117] | -168 [-336..132] | 46 [-85..394]
  - 20 s: before 50 [-530..116] | 236 [-329..145] | 150 [57..350]; after -3275 [-532..-1] | -3333 [-238..239] | -2995 [-137..431]
  - 30 s: before 15 [-533..88] | -192 [-388..199] | 57 [-59..425]; after 15 [-468..100] | 92 [-240..172] | 100 [-167..582]
  - 60 s: before -252 [-514..80] | 88 [-365..180] | 487 [-61..332]; after -330 [-512..108] | -65 [-420..294] | 56 [21..395]
  - 120 s: before -126 [-442..70] | -333 [-205..180] | -6 [-122..350]; after -3 [-669..133] | -12 [-329..385] | 21 [-55..615]
  - 300 s: before 50 [-396..101] | 88 [-211..118] | 247 [-96..370]; after -232 [-460..36] | -29 [-219..397] | 80 [-105..385]
  - 600 s: before -174 [-566..85] | 151 [-169..261] | 124 [-177..398]; after 95 [-440..84] | 80 [-339..207] | 92 [-187..370]
  - 1800 s: before -64 [-390..-58] | -93 [-275..225] | 371 [-131..447]; after -291 [-395..-44] | -115 [-265..264] | -22 [33..427]
- line_60s_side: just before 4,804/3,920/268 | 4,983/4,100/179 | 4,093/4,976/299; since, with 0.0355/21.1/93.7 | 0.0391/25.7/94.9 | 0.0311/17.6/72.4; since, against 0.369/25/96.5 | 0.184/23.1/82.2 | 0.909/29.9/114
  - 0.0001 s: before 880 [-1314..112] | 879 [-452..963] | -882 [-1710..36]; after 968 [-1314..112] | 933 [-452..963] | -840 [-1710..36]
  - 0.0002 s: before 878 [-1314..112] | 871 [-452..963] | -885 [-1710..36]; after 968 [-1314..112] | 934 [-452..963] | -843 [-1710..36]
  - 0.0005 s: before 796 [-1314..112] | 765 [-452..965] | -961 [-1710..36]; after 944 [-1314..112] | 915 [-452..963] | -874 [-1710..36]
  - 0.001 s: before 699 [-1314..112] | 668 [-452..965] | -1042 [-1710..36]; after 905 [-1313..111] | 900 [-452..963] | -882 [-1710..36]
  - 0.002 s: before 581 [-1314..112] | 595 [-452..964] | -1148 [-1710..36]; after 889 [-1313..111] | 878 [-452..963] | -900 [-1706..36]
  - 0.005 s: before 467 [-1318..112] | 451 [-452..964] | -1260 [-1710..35]; after 867 [-1312..112] | 865 [-452..961] | -911 [-1708..37]
  - 0.01 s: before 402 [-1317..111] | 405 [-451..963] | -1311 [-1710..37]; after 846 [-1312..113] | 849 [-453..966] | -932 [-1707..35]
  - 0.02 s: before 379 [-1318..107] | 367 [-450..967] | -1363 [-1710..37]; after 832 [-1311..112] | 819 [-453..963] | -961 [-1705..34]
  - 0.05 s: before 310 [-1315..112] | 482 [-449..971] | -1386 [-1708..41]; after 809 [-1311..114] | 799 [-456..961] | -1037 [-1699..29]
  - 0.1 s: before 283 [-1302..108] | 560 [-450..967] | -1353 [-1710..41]; after 808 [-1300..111] | 772 [-465..973] | -1054 [-1700..17]
  - 0.2 s: before 256 [-1315..94] | 626 [-460..953] | -1245 [-1701..35]; after 824 [-1284..102] | 777 [-459..983] | -1056 [-1698..3]
  - 0.5 s: before 165 [-1364..92] | 641 [-498..954] | -1206 [-1710..42]; after 729 [-1315..74] | 792 [-473..986] | -1024 [-1730..-5]
  - 1 s: before 133 [-1346..91] | 620 [-474..964] | -1213 [-1725..46]; after 728 [-1303..75] | 843 [-448..1003] | -972 [-1753..4]
  - 2 s: before 169 [-1323..101] | 661 [-534..972] | -1217 [-1791..17]; after 788 [-1290..59] | 880 [-381..1008] | -971 [-1773..-2]
  - 5 s: before 12 [-1260..258] | 722 [-481..989] | -1219 [-1746..122]; after 807 [-1301..80] | 998 [-448..1002] | -894 [-1725..19]
  - 10 s: before 7 [-1289..313] | 829 [-432..915] | -1249 [-1772..117]; after 888 [-1135..186] | 944 [-396..955] | -887 [-1942..14]
  - 20 s: before -86 [-1320..115] | 722 [-514..745] | -1253 [-1779..-124]; after 869 [-1091..47] | 1010 [-300..856] | -1005 [-1944..77]
  - 30 s: before -238 [-1483..132] | 709 [-448..926] | -1323 [-1640..-142]; after 838 [-1182..91] | 1049 [-253..865] | -1055 [-2004..-50]
  - 60 s: before -77 [-1226..192] | 555 [-446..1052] | -1620 [-1666..22]; after -402 [-1096..271] | 457 [-265..1028] | -1724 [-1572..70]
  - 120 s: before 167 [-1090..379] | 479 [-523..991] | -1558 [-1674..98]; after -171 [-1278..62] | 598 [-316..1065] | -1672 [-1623..28]
  - 300 s: before -680 [-1039..287] | 353 [-730..1266] | -1239 [-1416..72]; after -21 [-1512..354] | 574 [-206..1077] | -1889 [-1179..132]
  - 600 s: before 38 [-1288..313] | 669 [-476..1052] | -1015 [-1455..43]; after -414 [-1172..21] | 831 [-529..1057] | -1430 [-1475..170]
  - 1800 s: before -25 [-1288..391] | 514 [-514..986] | -984 [-1696..122]; after -652 [-1189..174] | 907 [-770..858] | -1613 [-1453..548]
- line_60s_turn: just before 5,565/3,148/279 | 6,018/3,081/163 | 5,910/3,149/309; since, with 0.00074/0.0457/5.86 | 0.00066/0.0357/4.25 | 0.000738/0.0763/6.21; since, against 0.00165/0.0803/6.46 | 0.00186/0.0832/4.57 | 0.00164/0.111/5.54
  - 0.0001 s: before 2411 [-588..275] | 2925 [-278..466] | 2753 [-188..556]; after 2789 [-588..273] | 3261 [-280..462] | 3134 [-188..556]
  - 0.0002 s: before 2399 [-588..275] | 2897 [-278..466] | 2707 [-188..556]; after 2727 [-588..273] | 3209 [-280..462] | 3076 [-188..556]
  - 0.0005 s: before 1865 [-588..273] | 2178 [-278..466] | 2162 [-188..556]; after 2177 [-586..273] | 2668 [-280..466] | 2626 [-186..558]
  - 0.001 s: before 1423 [-588..267] | 1685 [-278..468] | 1729 [-186..556]; after 1799 [-588..269] | 2290 [-280..468] | 2283 [-182..556]
  - 0.002 s: before 1005 [-586..271] | 1314 [-272..472] | 1247 [-184..556]; after 1256 [-588..267] | 1728 [-282..462] | 1849 [-185..556]
  - 0.005 s: before 584 [-587..265] | 780 [-264..474] | 732 [-178..562]; after 399 [-590..267] | 872 [-278..478] | 1097 [-191..556]
  - 0.01 s: before 323 [-583..260] | 473 [-274..468] | 555 [-179..562]; after -367 [-586..267] | 247 [-280..478] | 429 [-187..556]
  - 0.02 s: before 202 [-577..258] | 237 [-286..476] | 344 [-171..558]; after -788 [-588..289] | -53 [-282..496] | 45 [-184..560]
  - 0.05 s: before 124 [-574..265] | 61 [-284..502] | 162 [-145..561]; after -991 [-587..337] | -310 [-299..474] | -106 [-185..559]
  - 0.1 s: before 98 [-564..240] | -18 [-298..504] | 147 [-122..540]; after -1144 [-570..339] | -317 [-312..488] | -255 [-158..568]
  - 0.2 s: before 83 [-579..260] | 2 [-283..473] | 171 [-152..553]; after -1169 [-549..362] | -440 [-292..413] | -157 [-123..558]
  - 0.5 s: before 104 [-543..250] | -154 [-249..440] | 269 [-177..517]; after -993 [-558..422] | -377 [-287..456] | -246 [-155..524]
  - 1 s: before -44 [-540..345] | -170 [-268..342] | 237 [-221..585]; after -978 [-548..528] | -405 [-282..384] | -13 [-113..581]
  - 2 s: before 2 [-542..398] | 157 [-273..411] | 163 [-190..553]; after -615 [-528..441] | -696 [-240..312] | 39 [-205..506]
  - 5 s: before 30 [-571..518] | 122 [-203..302] | 159 [-363..644]; after -274 [-505..437] | -575 [-434..470] | 335 [-183..503]
  - 10 s: before -30 [-713..434] | 57 [-273..651] | 21 [-372..745]; after -232 [-483..559] | -51 [-271..316] | 66 [-480..445]
  - 20 s: before -230 [-681..348] | 138 [-185..329] | 133 [-367..839]; after 163 [-679..594] | -147 [-590..240] | -172 [-36..499]
  - 30 s: before 114 [-526..225] | -153 [-275..393] | 261 [-172..844]; after -316 [-582..335] | -80 [-288..316] | 34 [-195..497]
  - 60 s: before -91 [-949..396] | 7 [-447..272] | 695 [-264..565]; after -3074 [-880..487] | -3359 [-338..260] | -3121 [-137..485]
  - 120 s: before -285 [-763..265] | -83 [-233..272] | -123 [-183..599]; after 445 [-767..188] | 239 [-393..571] | 363 [-94..668]
  - 300 s: before -31 [-459..304] | 0 [-389..341] | -108 [-166..539]; after 73 [-568..238] | -133 [-431..363] | 161 [-206..732]
  - 600 s: before 158 [-645..126] | -53 [-180..362] | -167 [-319..533]; after 88 [-862..388] | 78 [-441..356] | 5 [-292..882]
  - 1800 s: before 6 [-590..395] | 167 [-325..242] | 147 [-407..534]; after -260 [-495..579] | -185 [-328..382] | -74 [-180..799]
- flow_300s_side: just before 4,693/4,181/118 | 4,973/4,226/63 | 3,369/5,919/80; since, with 1.36/104/419 | 2.61/153/556 | 1.92/90.9/474; since, against 6.07/138/570 | 7.89/138/543 | 9.56/174/552
  - 0.0001 s: before 512 [-2151..254] | 747 [-780..1935] | -2550 [-3137..838]; after 547 [-2151..254] | 765 [-780..1935] | -2536 [-3137..838]
  - 0.0002 s: before 512 [-2151..254] | 749 [-780..1935] | -2553 [-3137..838]; after 550 [-2151..254] | 764 [-780..1935] | -2537 [-3137..838]
  - 0.0005 s: before 457 [-2151..254] | 701 [-780..1935] | -2561 [-3137..838]; after 535 [-2151..254] | 752 [-780..1935] | -2551 [-3137..838]
  - 0.001 s: before 417 [-2151..254] | 667 [-780..1934] | -2590 [-3137..838]; after 525 [-2151..254] | 748 [-780..1937] | -2550 [-3137..840]
  - 0.002 s: before 377 [-2151..254] | 640 [-780..1934] | -2643 [-3137..836]; after 516 [-2151..254] | 742 [-779..1937] | -2549 [-3137..840]
  - 0.005 s: before 333 [-2152..254] | 572 [-780..1934] | -2684 [-3137..834]; after 494 [-2151..254] | 730 [-779..1939] | -2541 [-3137..843]
  - 0.01 s: before 320 [-2152..254] | 550 [-781..1934] | -2697 [-3138..834]; after 461 [-2151..254] | 736 [-779..1938] | -2554 [-3139..843]
  - 0.02 s: before 291 [-2152..256] | 505 [-781..1934] | -2708 [-3138..833]; after 467 [-2147..254] | 744 [-778..1938] | -2560 [-3139..843]
  - 0.05 s: before 212 [-2152..257] | 472 [-781..1930] | -2745 [-3136..834]; after 472 [-2149..254] | 748 [-776..1943] | -2597 [-3139..843]
  - 0.1 s: before 206 [-2144..257] | 466 [-790..1919] | -2756 [-3131..829]; after 487 [-2147..252] | 743 [-771..1941] | -2588 [-3143..842]
  - 0.2 s: before 137 [-2134..249] | 457 [-789..1905] | -2682 [-3136..826]; after 507 [-2154..265] | 721 [-774..1922] | -2587 [-3135..845]
  - 0.5 s: before 92 [-2140..252] | 453 [-789..1917] | -2680 [-3161..823]; after 480 [-2157..322] | 692 [-773..1907] | -2576 [-3162..861]
  - 1 s: before 65 [-2169..240] | 431 [-792..1906] | -2643 [-3169..799]; after 499 [-2188..298] | 691 [-805..1926] | -2543 [-3153..873]
  - 2 s: before 67 [-2183..251] | 456 [-769..1878] | -2629 [-3245..807]; after 449 [-2171..280] | 711 [-834..1917] | -2610 [-3151..880]
  - 5 s: before 77 [-2203..288] | 436 [-756..1908] | -2689 [-3343..838]; after 417 [-2130..284] | 648 [-886..1922] | -2693 [-3155..887]
  - 10 s: before -11 [-2081..341] | 434 [-851..1820] | -2632 [-3296..844]; after 518 [-2153..252] | 657 [-820..1959] | -2666 [-3115..823]
  - 20 s: before -130 [-2061..420] | 629 [-923..1853] | -2627 [-3300..989]; after 467 [-2240..318] | 688 [-851..1901] | -2704 [-3113..924]
  - 30 s: before -144 [-2157..354] | 617 [-1058..1751] | -2758 [-3180..1017]; after 412 [-2188..370] | 880 [-794..1827] | -2774 [-3225..859]
  - 60 s: before -84 [-2029..362] | 663 [-869..1825] | -2872 [-3127..859]; after 342 [-2171..359] | 907 [-902..1792] | -2671 [-3403..845]
  - 120 s: before -480 [-1907..414] | 486 [-936..1700] | -2790 [-2932..822]; after 289 [-2460..578] | 786 [-872..2095] | -2713 [-3360..652]
  - 300 s: before -451 [-1935..560] | 475 [-1156..1311] | -2515 [-3255..659]; after -303 [-2150..795] | 1246 [-862..1911] | -3279 [-3220..599]
  - 600 s: before -69 [-2086..660] | 544 [-980..1449] | -2937 [-3247..756]; after -682 [-2039..434] | 1017 [-819..1438] | -3044 [-3234..1076]
  - 1800 s: before -888 [-2200..491] | 994 [-1564..1189] | -2759 [-3251..526]; after -1321 [-2167..730] | 1815 [-1512..1379] | -2791 [-3057..854]
- flow_300s_turn: just before 5,734/3,255/3 | 6,085/3,175/2 | 6,078/3,285/5; since, with 0.000747/0.0542/8.68 | 0.000666/0.0356/4.7 | 0.000744/0.0982/7.13; since, against 0.0017/0.104/8.68 | 0.00203/0.108/5.95 | 0.00185/0.17/7.53
  - 0.0001 s: before 2469 [-889..440] | 2902 [-647..197] | 2787 [-375..772]; after 2821 [-889..440] | 3234 [-647..197] | 3177 [-375..772]
  - 0.0002 s: before 2461 [-889..440] | 2876 [-647..197] | 2741 [-375..772]; after 2763 [-889..440] | 3180 [-649..197] | 3119 [-373..772]
  - 0.0005 s: before 1893 [-889..440] | 2132 [-647..195] | 2179 [-379..772]; after 2195 [-889..440] | 2642 [-645..195] | 2653 [-377..774]
  - 0.001 s: before 1443 [-889..438] | 1618 [-643..193] | 1719 [-375..772]; after 1777 [-891..442] | 2246 [-641..195] | 2315 [-377..774]
  - 0.002 s: before 1037 [-889..434] | 1214 [-645..199] | 1217 [-371..772]; after 1232 [-891..440] | 1694 [-637..195] | 1901 [-377..774]
  - 0.005 s: before 600 [-891..436] | 684 [-641..197] | 685 [-373..774]; after 384 [-887..442] | 817 [-649..193] | 1141 [-377..774]
  - 0.01 s: before 356 [-889..434] | 362 [-625..199] | 465 [-367..774]; after -377 [-883..452] | 183 [-641..191] | 455 [-371..774]
  - 0.02 s: before 266 [-893..432] | 62 [-643..187] | 283 [-363..768]; after -787 [-883..454] | -101 [-637..193] | 31 [-381..778]
  - 0.05 s: before 203 [-889..438] | -38 [-648..177] | 125 [-367..770]; after -1012 [-891..468] | -360 [-639..231] | -98 [-409..766]
  - 0.1 s: before 199 [-883..440] | -105 [-678..179] | 173 [-359..756]; after -1196 [-885..482] | -336 [-621..231] | -236 [-421..756]
  - 0.2 s: before 194 [-893..456] | -16 [-690..201] | 174 [-365..718]; after -1220 [-857..472] | -528 [-647..235] | -139 [-419..756]
  - 0.5 s: before 298 [-924..440] | -167 [-636..144] | 305 [-395..746]; after -1096 [-841..468] | -531 [-669..223] | -150 [-463..782]
  - 1 s: before 242 [-834..281] | -303 [-598..216] | 203 [-312..785]; after -974 [-937..430] | -632 [-649..201] | 28 [-537..761]
  - 2 s: before 128 [-863..372] | 8 [-446..199] | 305 [-250..780]; after -766 [-839..374] | -838 [-659..263] | 56 [-591..654]
  - 5 s: before 185 [-874..516] | -59 [-419..368] | 76 [-247..726]; after -303 [-774..406] | -730 [-406..287] | 321 [-427..596]
  - 10 s: before 170 [-872..342] | -447 [-380..292] | 152 [-228..699]; after -151 [-1086..320] | -344 [-542..153] | -115 [-234..500]
  - 20 s: before 198 [-770..402] | 139 [-553..330] | 158 [-349..828]; after 310 [-1157..253] | -253 [-386..240] | 14 [-354..590]
  - 30 s: before 354 [-806..486] | 47 [-617..223] | -179 [-149..578]; after 147 [-931..215] | -218 [-411..134] | 124 [-294..570]
  - 60 s: before 49 [-567..385] | -58 [-554..229] | 178 [-280..455]; after -188 [-876..135] | -5 [-812..335] | -214 [-256..947]
  - 120 s: before -71 [-930..62] | -464 [-368..182] | -230 [-354..658]; after 98 [-856..111] | -4 [-741..559] | -94 [-229..552]
  - 300 s: before 198 [-540..582] | -282 [-539..434] | -104 [-196..638]; after -3017 [-818..-35] | -3341 [-527..564] | -3193 [-182..646]
  - 600 s: before 52 [-876..258] | -25 [-606..516] | -368 [-294..937]; after -132 [-580..343] | 41 [-633..226] | 57 [-419..385]
  - 1800 s: before -34 [-779..454] | -587 [-372..322] | -245 [-254..548]; after -83 [-932..270] | -295 [-423..210] | 178 [-223..588]

#### print up (moves 4,845 | 5,343 | 4,896)

- size_at_the_best_quote: just before 2,327/2,231/287 | 2,902/2,126/315 | 2,266/2,229/401; since, with 0.00134/0.142/9.3 | 0.00136/0.479/10 | 0.00077/0.0419/6.89; since, against 0.00187/0.491/11.4 | 0.00214/0.712/12.5 | 0.00176/0.464/10.9
  - 0.0001 s: before 91 [-559..660] | 765 [-1011..682] | 15 [-709..584]; after -301 [-559..656] | 235 [-1011..681] | -654 [-710..584]
  - 0.0002 s: before 96 [-559..660] | 750 [-1011..682] | 15 [-709..584]; after -356 [-559..657] | 146 [-1011..681] | -764 [-714..584]
  - 0.0005 s: before 64 [-559..659] | 674 [-1011..682] | -86 [-711..584]; after -723 [-559..656] | -201 [-1009..682] | -1021 [-710..584]
  - 0.001 s: before 54 [-559..657] | 614 [-1012..682] | -153 [-709..586]; after -788 [-561..655] | -437 [-1009..682] | -1092 [-708..584]
  - 0.002 s: before -40 [-559..657] | 556 [-1011..681] | -172 [-707..585]; after -755 [-559..651] | -501 [-1006..680] | -1123 [-705..582]
  - 0.005 s: before -120 [-546..656] | 534 [-1014..681] | -288 [-705..584]; after -617 [-553..651] | -528 [-1008..683] | -836 [-711..583]
  - 0.01 s: before -178 [-539..656] | 388 [-1008..679] | -380 [-707..584]; after -399 [-548..653] | -282 [-1005..687] | -581 [-704..587]
  - 0.02 s: before -247 [-537..653] | 317 [-999..671] | -600 [-712..586]; after -187 [-541..659] | 27 [-1003..683] | -332 [-704..587]
  - 0.05 s: before -307 [-539..656] | 243 [-991..666] | -577 [-700..594]; after -163 [-531..646] | 149 [-995..696] | -268 [-711..586]
  - 0.1 s: before -295 [-537..650] | 250 [-1001..649] | -696 [-708..594]; after -105 [-516..644] | 212 [-1010..691] | -36 [-718..592]
  - 0.2 s: before -291 [-521..621] | 278 [-982..667] | -684 [-690..580]; after -140 [-499..635] | 324 [-1008..694] | -47 [-702..582]
  - 0.5 s: before -235 [-527..577] | 192 [-1012..600] | -614 [-677..595]; after -114 [-476..659] | 214 [-991..716] | -43 [-642..589]
  - 1 s: before -158 [-482..574] | 204 [-1018..666] | -603 [-644..601]; after -71 [-449..685] | 303 [-1023..737] | -91 [-612..609]
  - 2 s: before -115 [-545..573] | 191 [-1090..640] | -587 [-651..632]; after 0 [-457..652] | 465 [-1068..760] | -175 [-622..607]
  - 5 s: before 28 [-400..574] | 287 [-1048..731] | -510 [-628..596]; after 258 [-566..688] | 481 [-990..792] | -356 [-711..688]
  - 10 s: before 76 [-485..561] | 311 [-1046..785] | -563 [-663..598]; after -44 [-432..664] | 377 [-914..791] | -223 [-637..679]
  - 20 s: before -8 [-472..525] | 325 [-950..755] | -495 [-505..709]; after 3 [-570..691] | 369 [-943..777] | -272 [-551..625]
  - 30 s: before 65 [-594..547] | 172 [-961..641] | -585 [-794..661]; after 81 [-513..613] | 509 [-999..1018] | -368 [-592..713]
  - 60 s: before -17 [-482..512] | 482 [-1023..822] | -433 [-570..808]; after 187 [-399..683] | 289 [-1056..850] | -379 [-697..681]
  - 120 s: before 20 [-350..589] | 534 [-1170..904] | -563 [-591..769]; after 55 [-355..607] | 342 [-1112..895] | -377 [-700..600]
  - 300 s: before 66 [-402..653] | 579 [-1157..1078] | -636 [-605..748]; after -55 [-582..619] | 354 [-1244..987] | -396 [-628..694]
  - 600 s: before -74 [-255..566] | 364 [-1147..873] | -439 [-525..686]; after -33 [-338..646] | 502 [-1217..1038] | -369 [-580..709]
  - 1800 s: before 98 [-537..582] | 464 [-1208..683] | -540 [-654..830]; after -443 [-478..564] | 314 [-1310..862] | -541 [-830..663]
- size_of_the_best_2_levels: just before 2,500/2,143/202 | 2,935/2,232/176 | 2,492/2,204/200; since, with 0.00225/0.421/17.3 | 0.00293/0.881/16.4 | 0.0016/0.245/14.1; since, against 0.00268/0.717/16.8 | 0.00328/1.28/26.6 | 0.00207/0.809/15.1
  - 0.0001 s: before 370 [-415..584] | 700 [-2034..1073] | 273 [-380..983]; after -8 [-415..584] | -6 [-2034..1073] | -398 [-381..983]
  - 0.0002 s: before 364 [-415..584] | 693 [-2034..1072] | 273 [-381..983]; after -96 [-415..584] | -77 [-2034..1073] | -515 [-381..983]
  - 0.0005 s: before 319 [-415..584] | 644 [-2034..1072] | 191 [-380..983]; after -449 [-415..584] | -329 [-2034..1073] | -728 [-381..983]
  - 0.001 s: before 301 [-415..584] | 587 [-2035..1072] | 156 [-380..984]; after -535 [-415..584] | -497 [-2036..1073] | -820 [-381..983]
  - 0.002 s: before 270 [-414..584] | 555 [-2042..1069] | 165 [-383..983]; after -567 [-415..584] | -500 [-2036..1070] | -811 [-382..981]
  - 0.005 s: before 233 [-411..586] | 508 [-2034..1074] | 129 [-391..983]; after -393 [-416..583] | -371 [-2034..1071] | -604 [-386..981]
  - 0.01 s: before 121 [-410..585] | 431 [-2035..1074] | 9 [-394..983]; after -84 [-418..586] | -14 [-2040..1073] | -220 [-385..982]
  - 0.02 s: before 68 [-411..594] | 350 [-2041..1070] | -78 [-401..983]; after 180 [-417..587] | 424 [-2041..1064] | 266 [-391..982]
  - 0.05 s: before 42 [-404..603] | 267 [-2050..1079] | -139 [-393..984]; after 296 [-420..585] | 470 [-2043..1074] | 325 [-393..981]
  - 0.1 s: before 82 [-406..597] | 274 [-2036..1068] | -203 [-396..993]; after 314 [-414..598] | 373 [-2042..1062] | 459 [-387..988]
  - 0.2 s: before 87 [-412..596] | 291 [-2039..1070] | -238 [-368..992]; after 302 [-412..591] | 410 [-2046..1065] | 570 [-390..981]
  - 0.5 s: before 121 [-436..595] | 238 [-2039..1053] | -263 [-321..1006]; after 377 [-419..594] | 307 [-2048..1085] | 479 [-398..963]
  - 1 s: before 220 [-396..603] | 248 [-2059..1053] | -307 [-266..1027]; after 344 [-389..591] | 391 [-2044..1019] | 414 [-362..961]
  - 2 s: before 142 [-403..604] | 216 [-2078..1013] | -331 [-260..1012]; after 368 [-384..597] | 454 [-1999..1023] | 382 [-309..980]
  - 5 s: before 189 [-457..575] | 111 [-2056..1060] | -116 [-394..971]; after 357 [-396..635] | 376 [-2032..1051] | -71 [-227..1054]
  - 10 s: before 178 [-490..626] | 321 [-2051..1110] | -287 [-355..947]; after 68 [-311..655] | 312 [-1981..1084] | 74 [-169..970]
  - 20 s: before 218 [-361..744] | 199 [-2041..1034] | -96 [-308..1020]; after 170 [-318..666] | 98 [-1968..1120] | -147 [-228..929]
  - 30 s: before 264 [-456..715] | 95 [-1984..1002] | -201 [-316..1018]; after 272 [-344..724] | 64 [-1913..1248] | -217 [-433..941]
  - 60 s: before 168 [-479..514] | 134 [-1996..1055] | -63 [-367..1097]; after 377 [-414..733] | 237 [-1990..1260] | -150 [-281..903]
  - 120 s: before 282 [-546..603] | 358 [-1929..1251] | -59 [-359..1083]; after 159 [-396..757] | 130 [-1993..1315] | -21 [-286..960]
  - 300 s: before 124 [-272..666] | 95 [-1888..1189] | -67 [-467..918]; after 32 [-586..640] | 178 [-1990..1209] | 225 [-407..859]
  - 600 s: before 101 [-206..728] | 225 [-2002..1355] | 154 [-199..895]; after 174 [-391..694] | 238 [-1988..1389] | 20 [-233..955]
  - 1800 s: before 402 [-267..666] | 315 [-2004..1194] | -49 [-393..1024]; after -261 [-215..629] | 331 [-1814..1207] | -116 [-338..928]
- size_of_the_best_3_levels: just before 2,642/2,056/147 | 2,832/2,378/133 | 2,737/2,033/126; since, with 0.00356/0.989/24.4 | 0.00398/1.29/25.7 | 0.00318/0.721/22.1; since, against 0.00283/0.873/19 | 0.00482/1.78/36.8 | 0.0023/0.881/22
  - 0.0001 s: before 605 [-100..744] | 467 [-1730..1542] | 722 [-30..1232]; after 42 [-100..743] | -258 [-1730..1542] | -141 [-30..1232]
  - 0.0002 s: before 601 [-100..744] | 453 [-1730..1542] | 718 [-30..1232]; after -12 [-100..743] | -285 [-1726..1542] | -239 [-30..1230]
  - 0.0005 s: before 573 [-100..744] | 395 [-1732..1542] | 676 [-32..1232]; after -280 [-100..743] | -515 [-1726..1542] | -451 [-30..1230]
  - 0.001 s: before 550 [-100..744] | 354 [-1732..1542] | 651 [-32..1232]; after -427 [-100..742] | -617 [-1728..1542] | -584 [-30..1230]
  - 0.002 s: before 538 [-98..743] | 332 [-1732..1540] | 641 [-31..1232]; after -473 [-100..743] | -681 [-1727..1540] | -560 [-30..1230]
  - 0.005 s: before 465 [-96..744] | 316 [-1728..1543] | 630 [-31..1230]; after -230 [-98..748] | -460 [-1726..1543] | -328 [-28..1228]
  - 0.01 s: before 377 [-96..745] | 252 [-1727..1537] | 546 [-34..1229]; after 204 [-96..741] | -41 [-1726..1544] | 222 [-32..1234]
  - 0.02 s: before 327 [-98..745] | 176 [-1726..1534] | 534 [-31..1225]; after 541 [-96..747] | 366 [-1729..1547] | 791 [-28..1233]
  - 0.05 s: before 354 [-107..744] | 101 [-1736..1554] | 477 [-49..1235]; after 645 [-91..747] | 437 [-1729..1554] | 939 [-34..1235]
  - 0.1 s: before 376 [-108..746] | 78 [-1723..1532] | 472 [-52..1241]; after 709 [-89..746] | 395 [-1723..1540] | 1101 [-30..1245]
  - 0.2 s: before 399 [-83..736] | 87 [-1728..1520] | 513 [-51..1242]; after 714 [-104..750] | 294 [-1730..1540] | 1069 [-52..1233]
  - 0.5 s: before 419 [-81..727] | 78 [-1730..1551] | 491 [-60..1225]; after 743 [-96..730] | 196 [-1727..1549] | 1099 [-111..1237]
  - 1 s: before 509 [-67..737] | 82 [-1759..1564] | 428 [-14..1249]; after 631 [-101..773] | 204 [-1709..1531] | 1017 [-48..1267]
  - 2 s: before 526 [-69..751] | 51 [-1803..1683] | 488 [49..1254]; after 627 [-92..841] | 266 [-1703..1606] | 1036 [-67..1248]
  - 5 s: before 435 [-88..757] | 8 [-1794..1640] | 630 [-41..1239]; after 751 [-136..871] | 217 [-1680..1518] | 779 [29..1286]
  - 10 s: before 598 [-88..883] | 10 [-1893..1612] | 449 [-1..1260]; after 595 [-129..931] | 20 [-1715..1538] | 702 [117..1377]
  - 20 s: before 592 [-125..807] | 103 [-1835..1562] | 571 [48..1226]; after 750 [-158..889] | -68 [-1771..1519] | 408 [95..1365]
  - 30 s: before 650 [-121..961] | -95 [-1916..1602] | 533 [72..1317]; after 731 [-132..896] | 61 [-1657..1493] | 424 [-64..1337]
  - 60 s: before 573 [-105..852] | -11 [-1904..1685] | 610 [104..1237]; after 634 [-117..1032] | -74 [-1708..1591] | 667 [125..1204]
  - 120 s: before 570 [-135..822] | 118 [-1879..1634] | 693 [-67..1150]; after 396 [-165..828] | -34 [-1623..1495] | 833 [43..1234]
  - 300 s: before 486 [-103..1016] | -1 [-1521..1632] | 650 [-84..1253]; after 429 [-207..929] | -16 [-1856..1792] | 1063 [-85..1090]
  - 600 s: before 454 [-261..776] | 66 [-1769..1663] | 858 [-64..1485]; after 419 [-423..925] | 111 [-1888..1511] | 775 [207..1448]
  - 1800 s: before 861 [-370..819] | 210 [-1916..1628] | 547 [-74..1266]; after 340 [-266..795] | 187 [-1592..1668] | 695 [92..1102]
- size_of_the_best_5_levels: just before 2,710/2,033/102 | 2,911/2,342/90 | 2,968/1,835/93; since, with 0.00515/2.3/53.3 | 0.00631/2.13/44.8 | 0.00489/1.93/45.4; since, against 0.00526/1.61/32.2 | 0.00846/2.71/49.7 | 0.00284/1.07/26.1
  - 0.0001 s: before 682 [-198..1042] | 578 [-1812..1894] | 1133 [-405..2180]; after 339 [-199..1042] | 88 [-1812..1894] | 488 [-404..2180]
  - 0.0002 s: before 689 [-198..1042] | 570 [-1812..1894] | 1126 [-405..2180]; after 275 [-201..1042] | 33 [-1812..1894] | 409 [-404..2180]
  - 0.0005 s: before 672 [-199..1042] | 567 [-1814..1896] | 1103 [-405..2180]; after 51 [-199..1042] | -180 [-1812..1894] | 229 [-402..2180]
  - 0.001 s: before 663 [-201..1042] | 564 [-1813..1896] | 1099 [-411..2180]; after -66 [-201..1042] | -249 [-1809..1896] | 126 [-402..2180]
  - 0.002 s: before 657 [-199..1040] | 577 [-1812..1894] | 1079 [-407..2182]; after -1 [-197..1040] | -229 [-1807..1896] | 119 [-401..2182]
  - 0.005 s: before 580 [-196..1037] | 482 [-1807..1892] | 1051 [-404..2182]; after 365 [-198..1031] | 100 [-1810..1894] | 449 [-407..2182]
  - 0.01 s: before 525 [-198..1039] | 400 [-1806..1892] | 968 [-411..2184]; after 763 [-198..1029] | 547 [-1806..1896] | 1090 [-406..2180]
  - 0.02 s: before 497 [-198..1035] | 352 [-1804..1892] | 902 [-404..2184]; after 1096 [-199..1030] | 1005 [-1805..1887] | 1644 [-406..2178]
  - 0.05 s: before 453 [-215..1038] | 362 [-1799..1903] | 904 [-400..2188]; after 1002 [-194..1013] | 793 [-1799..1904] | 1539 [-395..2181]
  - 0.1 s: before 452 [-215..1027] | 365 [-1797..1890] | 855 [-409..2174]; after 969 [-193..1008] | 706 [-1798..1908] | 1508 [-421..2175]
  - 0.2 s: before 427 [-225..1035] | 391 [-1795..1874] | 903 [-387..2178]; after 922 [-193..1014] | 610 [-1794..1916] | 1490 [-417..2187]
  - 0.5 s: before 492 [-229..1045] | 395 [-1794..1868] | 925 [-418..2170]; after 859 [-218..1055] | 568 [-1820..1890] | 1524 [-406..2168]
  - 1 s: before 587 [-218..1022] | 317 [-1780..1814] | 886 [-411..2187]; after 844 [-222..1055] | 560 [-1844..1865] | 1366 [-423..2194]
  - 2 s: before 632 [-209..1003] | 288 [-1816..1855] | 872 [-392..2185]; after 859 [-184..1046] | 591 [-1859..1815] | 1351 [-377..2153]
  - 5 s: before 556 [-231..1063] | 255 [-1808..1898] | 988 [-330..2161]; after 758 [-227..1011] | 504 [-1808..1777] | 1189 [-330..2226]
  - 10 s: before 651 [-240..991] | 339 [-1836..1867] | 1013 [-374..2147]; after 756 [-172..1039] | 342 [-1802..1797] | 1186 [-360..2259]
  - 20 s: before 575 [-208..1088] | 281 [-1842..1919] | 1172 [-386..2120]; after 848 [-238..1121] | 255 [-1812..1821] | 1029 [-545..2291]
  - 30 s: before 544 [-194..1033] | 324 [-1844..1822] | 1130 [-320..2244]; after 969 [-222..1108] | 385 [-1695..1884] | 912 [-500..2247]
  - 60 s: before 491 [-137..932] | 392 [-1816..1950] | 1101 [-373..2187]; after 750 [-286..1101] | 295 [-1728..1752] | 1146 [-466..2210]
  - 120 s: before 610 [-154..938] | 282 [-1833..1825] | 1051 [-233..2234]; after 645 [-223..1137] | 320 [-1759..1800] | 1205 [-427..2134]
  - 300 s: before 629 [-162..1235] | 270 [-1598..2014] | 1175 [-308..1964]; after 340 [-363..1087] | 74 [-1809..1867] | 1366 [-350..2022]
  - 600 s: before 374 [-340..1137] | 301 [-1788..2003] | 1370 [-428..2270]; after 614 [-272..1084] | 56 [-1863..1930] | 1246 [-265..1986]
  - 1800 s: before 981 [-207..1001] | 288 [-1865..1930] | 1063 [-473..2046]; after 398 [-277..1300] | 357 [-1502..1947] | 1249 [-423..1844]
- size_of_the_best_10_levels: just before 2,771/2,019/55 | 2,779/2,503/61 | 2,983/1,856/57; since, with 0.0154/10.1/180 | 0.0121/4.04/77.5 | 0.0133/7.99/200; since, against 0.021/6.74/75.1 | 0.0201/7.13/105 | 0.00986/4.4/100
  - 0.0001 s: before 745 [165..2487] | 286 [-1134..2267] | 1126 [-544..2440]; after 510 [165..2487] | 4 [-1134..2267] | 762 [-543..2440]
  - 0.0002 s: before 737 [165..2487] | 283 [-1134..2267] | 1117 [-544..2440]; after 478 [167..2487] | -19 [-1134..2267] | 719 [-543..2440]
  - 0.0005 s: before 728 [165..2487] | 291 [-1134..2267] | 1090 [-547..2440]; after 329 [167..2489] | -156 [-1134..2267] | 619 [-543..2440]
  - 0.001 s: before 742 [165..2488] | 282 [-1134..2267] | 1077 [-547..2440]; after 303 [167..2489] | -161 [-1134..2267] | 576 [-543..2440]
  - 0.002 s: before 727 [165..2486] | 280 [-1134..2267] | 1090 [-549..2440]; after 418 [163..2489] | -15 [-1132..2267] | 619 [-544..2440]
  - 0.005 s: before 696 [168..2486] | 221 [-1134..2269] | 1086 [-552..2440]; after 739 [163..2489] | 246 [-1132..2267] | 946 [-544..2440]
  - 0.01 s: before 635 [168..2492] | 167 [-1134..2264] | 1027 [-547..2440]; after 1096 [166..2485] | 611 [-1125..2269] | 1395 [-541..2440]
  - 0.02 s: before 570 [168..2492] | 113 [-1132..2269] | 1034 [-545..2440]; after 1254 [163..2489] | 953 [-1124..2268] | 1757 [-537..2445]
  - 0.05 s: before 464 [182..2492] | 36 [-1138..2270] | 998 [-545..2437]; after 1081 [162..2479] | 688 [-1121..2273] | 1627 [-531..2443]
  - 0.1 s: before 468 [199..2485] | -42 [-1135..2271] | 934 [-541..2440]; after 977 [167..2483] | 580 [-1126..2266] | 1495 [-523..2439]
  - 0.2 s: before 455 [214..2482] | 2 [-1131..2294] | 918 [-529..2436]; after 987 [163..2485] | 484 [-1129..2259] | 1401 [-534..2437]
  - 0.5 s: before 507 [201..2480] | 51 [-1144..2293] | 910 [-506..2450]; after 978 [200..2498] | 401 [-1129..2242] | 1384 [-533..2441]
  - 1 s: before 530 [248..2482] | -3 [-1160..2293] | 882 [-468..2461]; after 1016 [192..2505] | 415 [-1120..2230] | 1207 [-559..2472]
  - 2 s: before 530 [218..2460] | -35 [-1139..2284] | 801 [-437..2474]; after 1049 [239..2519] | 320 [-1107..2243] | 1217 [-499..2464]
  - 5 s: before 484 [229..2471] | -155 [-1131..2286] | 816 [-409..2458]; after 920 [175..2420] | 219 [-1097..2207] | 1225 [-411..2481]
  - 10 s: before 566 [203..2475] | -174 [-1159..2234] | 862 [-386..2463]; after 913 [117..2464] | 120 [-1093..2206] | 1147 [-378..2469]
  - 20 s: before 595 [273..2527] | -276 [-1103..2234] | 868 [-425..2485]; after 980 [102..2427] | -52 [-1127..2256] | 1080 [-461..2497]
  - 30 s: before 477 [234..2482] | -113 [-1106..2196] | 1056 [-445..2471]; after 984 [215..2472] | 20 [-1189..2192] | 1167 [-519..2444]
  - 60 s: before 476 [397..2481] | 22 [-1220..2234] | 967 [-514..2488]; after 809 [127..2449] | -24 [-1245..2121] | 1086 [-467..2435]
  - 120 s: before 496 [310..2577] | -59 [-1044..2220] | 1181 [-466..2379]; after 877 [-67..2457] | -156 [-1163..2142] | 1210 [-385..2391]
  - 300 s: before 722 [477..2563] | -171 [-1105..2381] | 1147 [-587..2316]; after 501 [177..2361] | -288 [-1263..2096] | 1202 [-676..2336]
  - 600 s: before 178 [113..2272] | -232 [-1076..2249] | 1116 [-517..2314]; after 847 [150..2440] | -541 [-1213..2174] | 943 [-434..2376]
  - 1800 s: before 903 [304..2615] | -290 [-1236..1919] | 984 [-459..2364]; after 740 [122..2651] | -357 [-1288..2250] | 1197 [-413..2093]
- size_of_the_whole_book: just before 4,364/480/1 | 5,341/2/0 | 4,649/245/2; since, with 17.3/1.54e+03/2.86e+04 | 9.65e+03/2.2e+04/3.56e+04 | 35.9/2.31e+03/1.33e+04; since, against 0.0355/3.79/83.5 | 0.0234/0.0234/0.041 | 0.0246/5.55/97.5
  - 0.0001 s: before 3886 [4496..4825] | 5339 [5342..5343] | 4402 [4524..4894]; after 3910 [4496..4825] | 5339 [5342..5343] | 4425 [4524..4894]
  - 0.0002 s: before 3886 [4496..4825] | 5339 [5343..5343] | 4401 [4524..4894]; after 3913 [4496..4825] | 5339 [5342..5343] | 4429 [4524..4894]
  - 0.0005 s: before 3886 [4496..4825] | 5339 [5343..5343] | 4404 [4524..4894]; after 3934 [4496..4825] | 5339 [5342..5343] | 4441 [4524..4894]
  - 0.001 s: before 3887 [4496..4825] | 5339 [5343..5343] | 4394 [4524..4894]; after 3945 [4496..4825] | 5339 [5342..5343] | 4449 [4524..4894]
  - 0.002 s: before 3888 [4496..4825] | 5339 [5343..5343] | 4396 [4524..4894]; after 3963 [4496..4825] | 5337 [5343..5343] | 4457 [4524..4894]
  - 0.005 s: before 3886 [4497..4825] | 5337 [5343..5343] | 4386 [4524..4894]; after 4010 [4496..4825] | 5339 [5341..5343] | 4476 [4523..4894]
  - 0.01 s: before 3888 [4498..4825] | 5337 [5343..5343] | 4392 [4521..4894]; after 4020 [4494..4825] | 5339 [5343..5343] | 4484 [4523..4894]
  - 0.02 s: before 3858 [4497..4827] | 5335 [5341..5343] | 4386 [4523..4894]; after 4006 [4494..4825] | 5339 [5343..5343] | 4500 [4523..4894]
  - 0.05 s: before 3877 [4495..4829] | 5337 [5341..5343] | 4367 [4525..4894]; after 4021 [4491..4823] | 5339 [5343..5343] | 4500 [4523..4894]
  - 0.1 s: before 3914 [4500..4829] | 5339 [5343..5343] | 4374 [4527..4894]; after 4056 [4487..4823] | 5341 [5343..5343] | 4514 [4523..4892]
  - 0.2 s: before 3946 [4500..4829] | 5339 [5343..5343] | 4364 [4521..4894]; after 4066 [4499..4827] | 5343 [5342..5343] | 4539 [4524..4891]
  - 0.5 s: before 4000 [4486..4829] | 5341 [5343..5343] | 4388 [4527..4894]; after 4068 [4482..4827] | 5343 [5333..5343] | 4539 [4520..4893]
  - 1 s: before 4013 [4474..4825] | 5337 [5343..5343] | 4419 [4526..4894]; after 4072 [4492..4823] | 5342 [5340..5343] | 4558 [4501..4890]
  - 2 s: before 4008 [4453..4825] | 5340 [5342..5343] | 4433 [4505..4894]; after 4071 [4469..4819] | 5342 [5340..5343] | 4556 [4512..4888]
  - 5 s: before 4060 [4488..4826] | 5340 [5340..5343] | 4446 [4533..4894]; after 4117 [4420..4823] | 5341 [5340..5343] | 4536 [4536..4887]
  - 10 s: before 4007 [4472..4825] | 5340 [5333..5343] | 4456 [4540..4894]; after 4102 [4422..4829] | 5341 [5339..5343] | 4530 [4525..4889]
  - 20 s: before 4055 [4511..4827] | 5340 [5332..5343] | 4496 [4551..4891]; after 4189 [4367..4819] | 5339 [5336..5343] | 4542 [4515..4886]
  - 30 s: before 4097 [4525..4829] | 5340 [5331..5343] | 4493 [4501..4888]; after 4260 [4400..4822] | 5338 [5335..5343] | 4557 [4466..4886]
  - 60 s: before 4073 [4487..4820] | 5339 [5313..5343] | 4476 [4505..4894]; after 4262 [4433..4823] | 5338 [5318..5343] | 4550 [4433..4884]
  - 120 s: before 4113 [4448..4825] | 5337 [5293..5343] | 4506 [4417..4891]; after 4283 [4310..4820] | 5327 [5305..5343] | 4526 [4517..4884]
  - 300 s: before 4363 [4367..4815] | 5335 [5271..5343] | 4562 [4511..4885]; after 4277 [4436..4820] | 5315 [5262..5342] | 4574 [4503..4875]
  - 600 s: before 4264 [4474..4805] | 5332 [5228..5342] | 4620 [4533..4872]; after 4413 [4273..4814] | 5306 [5222..5340] | 4619 [4532..4867]
  - 1800 s: before 4473 [4374..4798] | 5317 [4996..5335] | 4537 [4499..4861]; after 4429 [4213..4783] | 5280 [4922..5335] | 4592 [4443..4842]
- line_20s_side: just before 2,204/2,256/385 | 2,494/2,465/384 | 2,578/1,915/403; since, with 0.0447/7.76/27.4 | 0.104/8.73/29.9 | 0.0646/8.16/31.7; since, against 0.0764/6.99/29.7 | 0.186/9.29/33.8 | 0.129/7.32/28.1
  - 0.0001 s: before -62 [-110..377] | 23 [-464..166] | 657 [-58..721]; after 750 [-111..378] | 1073 [-464..166] | 1554 [-58..722]
  - 0.0002 s: before -65 [-110..378] | 26 [-464..166] | 654 [-58..721]; after 761 [-111..378] | 1087 [-464..166] | 1569 [-58..722]
  - 0.0005 s: before -64 [-110..378] | 24 [-464..166] | 651 [-58..721]; after 792 [-111..378] | 1104 [-464..166] | 1611 [-56..722]
  - 0.001 s: before -64 [-110..378] | 22 [-465..166] | 652 [-59..721]; after 817 [-111..378] | 1137 [-464..166] | 1631 [-56..722]
  - 0.002 s: before -55 [-111..377] | 30 [-463..166] | 656 [-59..720]; after 858 [-113..378] | 1167 [-465..166] | 1658 [-57..722]
  - 0.005 s: before -56 [-112..378] | 36 [-467..166] | 644 [-62..720]; after 891 [-111..379] | 1207 [-463..166] | 1683 [-57..720]
  - 0.01 s: before -52 [-112..377] | 31 [-465..166] | 629 [-59..720]; after 886 [-111..379] | 1208 [-462..166] | 1673 [-53..719]
  - 0.02 s: before -89 [-105..378] | 3 [-470..164] | 595 [-59..724]; after 861 [-105..380] | 1217 [-464..163] | 1661 [-52..722]
  - 0.05 s: before -155 [-105..379] | -38 [-462..162] | 492 [-63..713]; after 862 [-105..381] | 1211 [-464..168] | 1653 [-52..718]
  - 0.1 s: before -131 [-91..382] | -83 [-451..167] | 472 [-63..718]; after 867 [-101..388] | 1180 [-469..170] | 1649 [-48..706]
  - 0.2 s: before -98 [-88..382] | -119 [-450..171] | 408 [-64..698]; after 862 [-98..392] | 1178 [-466..164] | 1637 [-36..701]
  - 0.5 s: before -77 [-80..387] | -93 [-464..183] | 332 [-65..692]; after 877 [-94..396] | 1143 [-465..169] | 1630 [-44..698]
  - 1 s: before -54 [-70..373] | -78 [-487..203] | 290 [-70..668]; after 863 [-73..396] | 1120 [-473..166] | 1574 [-18..702]
  - 2 s: before 32 [-92..383] | -103 [-465..227] | 284 [-69..622]; after 835 [-64..414] | 1080 [-464..161] | 1610 [-19..672]
  - 5 s: before 67 [-112..370] | 13 [-497..225] | 398 [-22..673]; after 896 [8..393] | 1105 [-501..165] | 1673 [-25..704]
  - 10 s: before 158 [-164..309] | -55 [-392..217] | 281 [-27..650]; after 913 [-62..509] | 991 [-494..220] | 1696 [-54..827]
  - 20 s: before -76 [-84..338] | -174 [-260..251] | 401 [-121..746]; after 339 [-127..482] | -23 [-312..164] | 450 [-199..680]
  - 30 s: before -81 [-132..366] | -344 [-331..229] | 348 [-81..723]; after 137 [-124..396] | -212 [-354..286] | 270 [-128..491]
  - 60 s: before 212 [-107..411] | -136 [-377..219] | 177 [-144..633]; after 52 [-45..402] | -120 [-496..303] | 481 [-142..555]
  - 120 s: before -138 [-188..367] | -53 [-372..322] | 560 [-177..397]; after -70 [-125..391] | -372 [-428..266] | 543 [-35..531]
  - 300 s: before 138 [-230..330] | -79 [-376..327] | 191 [-100..452]; after 136 [-100..377] | -335 [-340..274] | 394 [-90..527]
  - 600 s: before 112 [-24..348] | -187 [-498..105] | 427 [-108..520]; after 64 [-19..480] | -307 [-465..167] | 421 [-77..486]
  - 1800 s: before -18 [-2..468] | -344 [-341..363] | 379 [-3..557]; after 228 [-40..406] | -369 [-331..226] | 408 [-150..592]
- line_20s_turn: just before 1,706/2,646/493 | 1,750/3,107/486 | 1,719/2,639/538; since, with 0.00986/0.616/6.92 | 0.0104/0.787/5.76 | 0.00972/0.653/6.28; since, against 0.00447/0.416/5.63 | 0.00672/0.453/5.07 | 0.00537/0.49/5.59
  - 0.0001 s: before -976 [-146..257] | -1385 [-157..164] | -930 [-287..51]; after 3833 [-148..257] | 4294 [-157..160] | 3592 [-285..51]
  - 0.0002 s: before -960 [-146..257] | -1378 [-157..166] | -906 [-287..51]; after 3829 [-148..257] | 4282 [-155..160] | 3586 [-285..51]
  - 0.0005 s: before -916 [-142..257] | -1350 [-157..160] | -907 [-287..51]; after 3777 [-146..257] | 4226 [-155..160] | 3553 [-285..51]
  - 0.001 s: before -891 [-142..257] | -1313 [-155..160] | -868 [-287..55]; after 3684 [-144..257] | 4124 [-155..160] | 3496 [-287..53]
  - 0.002 s: before -813 [-144..257] | -1248 [-157..162] | -791 [-285..55]; after 3539 [-144..255] | 3906 [-157..162] | 3367 [-289..55]
  - 0.005 s: before -632 [-150..247] | -1092 [-161..159] | -670 [-283..53]; after 3102 [-142..251] | 3493 [-159..166] | 3007 [-277..61]
  - 0.01 s: before -486 [-144..250] | -943 [-157..157] | -561 [-287..55]; after 2556 [-136..253] | 2894 [-151..170] | 2524 [-283..59]
  - 0.02 s: before -445 [-130..250] | -795 [-163..163] | -432 [-289..49]; after 2009 [-137..251] | 2140 [-153..182] | 1996 [-289..59]
  - 0.05 s: before -505 [-124..261] | -745 [-171..167] | -500 [-284..32]; after 1887 [-141..242] | 1672 [-120..171] | 1599 [-269..54]
  - 0.1 s: before -489 [-115..239] | -755 [-145..165] | -469 [-313..17]; after 1689 [-125..244] | 1369 [-137..189] | 1392 [-268..54]
  - 0.2 s: before -514 [-119..216] | -630 [-128..175] | -442 [-314..20]; after 1408 [-133..271] | 1262 [-135..195] | 1044 [-302..61]
  - 0.5 s: before -395 [-96..189] | -514 [-158..178] | -404 [-302..122]; after 1070 [-93..252] | 948 [-145..204] | 792 [-281..56]
  - 1 s: before -318 [-100..230] | -433 [-197..177] | -339 [-299..133]; after 978 [-123..275] | 749 [-160..241] | 610 [-309..90]
  - 2 s: before -126 [-84..259] | -311 [-228..193] | -291 [-290..155]; after 528 [-69..218] | 404 [-99..287] | -10 [-221..122]
  - 5 s: before -39 [-65..284] | -107 [-228..210] | -83 [-234..3]; after 325 [-59..225] | 395 [-144..202] | -97 [-195..79]
  - 10 s: before 216 [-68..235] | 33 [-137..169] | -166 [-310..96]; after 230 [16..305] | 85 [-128..172] | 84 [-264..156]
  - 20 s: before -16 [-74..359] | -19 [-127..186] | -23 [-189..71]; after -3576 [23..322] | -4094 [-147..156] | -3609 [-224..77]
  - 30 s: before -73 [-67..334] | 149 [-142..334] | -28 [-212..45]; after -136 [30..243] | -30 [-157..279] | 0 [-303..44]
  - 60 s: before 95 [-16..264] | 1 [-145..145] | -254 [-168..38]; after 161 [-7..274] | -62 [-291..215] | 4 [-215..34]
  - 120 s: before 147 [-50..207] | 125 [-153..129] | -141 [-162..175]; after 134 [-176..284] | -203 [-145..146] | 19 [-262..85]
  - 300 s: before 68 [-64..239] | 138 [-164..166] | -35 [-235..100]; after 119 [9..305] | 60 [-150..105] | -123 [-307..93]
  - 600 s: before 138 [16..270] | -56 [-112..127] | -54 [-290..57]; after -74 [-51..273] | 125 [-317..190] | 98 [-213..174]
  - 1800 s: before 69 [27..241] | 23 [-308..224] | -219 [-195..90]; after 241 [-17..227] | 74 [-269..135] | -85 [-220..16]
- line_60s_side: just before 2,316/2,340/189 | 2,524/2,658/161 | 2,794/1,918/184; since, with 0.631/25.7/93.4 | 0.563/23.8/81.3 | 0.258/27.5/103; since, against 0.283/24.3/100 | 1.06/28.2/95.7 | 1.31/24.1/76
  - 0.0001 s: before -35 [-261..715] | -141 [-543..326] | 869 [-81..1090]; after 451 [-261..716] | 491 [-543..326] | 1414 [-81..1090]
  - 0.0002 s: before -35 [-261..715] | -141 [-543..326] | 868 [-81..1090]; after 458 [-261..716] | 506 [-543..326] | 1425 [-81..1090]
  - 0.0005 s: before -35 [-261..715] | -143 [-543..326] | 864 [-81..1090]; after 482 [-261..716] | 530 [-543..326] | 1448 [-81..1090]
  - 0.001 s: before -31 [-261..715] | -147 [-543..326] | 860 [-81..1090]; after 494 [-261..716] | 545 [-542..326] | 1465 [-81..1090]
  - 0.002 s: before -30 [-261..715] | -143 [-543..325] | 863 [-82..1090]; after 515 [-261..716] | 567 [-542..326] | 1478 [-79..1090]
  - 0.005 s: before -31 [-261..715] | -134 [-541..324] | 846 [-82..1088]; after 533 [-259..716] | 579 [-542..326] | 1507 [-77..1091]
  - 0.01 s: before -30 [-263..715] | -137 [-543..324] | 845 [-82..1087]; after 523 [-259..716] | 595 [-545..323] | 1502 [-77..1092]
  - 0.02 s: before -37 [-264..717] | -147 [-546..324] | 793 [-82..1088]; after 515 [-257..716] | 580 [-547..326] | 1520 [-76..1102]
  - 0.05 s: before -62 [-258..716] | -217 [-543..323] | 711 [-81..1089]; after 521 [-268..715] | 543 [-551..326] | 1551 [-73..1097]
  - 0.1 s: before -50 [-258..718] | -262 [-537..332] | 635 [-81..1090]; after 531 [-270..712] | 575 [-561..328] | 1536 [-78..1104]
  - 0.2 s: before -10 [-257..715] | -283 [-542..339] | 600 [-62..1088]; after 491 [-270..704] | 593 [-552..319] | 1532 [-94..1119]
  - 0.5 s: before 35 [-254..728] | -292 [-533..335] | 560 [-54..1078]; after 513 [-269..688] | 580 [-529..332] | 1501 [-109..1123]
  - 1 s: before 22 [-210..732] | -298 [-551..358] | 550 [-57..1117]; after 459 [-280..693] | 563 [-546..340] | 1465 [-105..1144]
  - 2 s: before 60 [-209..772] | -272 [-576..363] | 540 [-93..1171]; after 453 [-275..686] | 505 [-536..328] | 1463 [-86..1115]
  - 5 s: before 113 [-152..737] | -260 [-572..371] | 596 [-52..1157]; after 562 [-233..721] | 499 [-569..380] | 1447 [-36..1199]
  - 10 s: before 61 [-98..724] | -248 [-555..392] | 576 [-45..1172]; after 558 [-250..701] | 438 [-624..354] | 1512 [-32..1234]
  - 20 s: before 148 [-21..746] | -247 [-579..412] | 599 [-144..1121]; after 514 [-248..780] | 494 [-622..234] | 1510 [-47..1228]
  - 30 s: before 150 [-60..729] | -286 [-521..317] | 618 [-152..1066]; after 601 [-255..811] | 388 [-623..236] | 1461 [-8..1140]
  - 60 s: before 6 [-120..706] | -312 [-582..284] | 610 [-54..866]; after 328 [-121..787] | -147 [-702..370] | 758 [-58..869]
  - 120 s: before -90 [-236..762] | -287 [-574..307] | 606 [-148..906]; after -44 [-99..785] | -329 [-673..174] | 722 [-42..824]
  - 300 s: before 343 [-203..594] | -223 [-667..506] | 616 [31..878]; after 70 [-211..581] | -500 [-517..202] | 896 [-132..705]
  - 600 s: before -30 [-150..753] | -437 [-584..194] | 508 [-225..768]; after 276 [-87..677] | -494 [-618..337] | 746 [-6..785]
  - 1800 s: before 138 [-226..733] | -270 [-561..338] | 542 [-157..989]; after 289 [-184..684] | -456 [-473..380] | 646 [-276..869]
- line_60s_turn: just before 1,848/2,820/177 | 1,894/3,304/145 | 1,895/2,820/181; since, with 0.0103/0.707/7.9 | 0.0134/0.99/8.65 | 0.0106/0.801/7.53; since, against 0.00484/0.524/7.53 | 0.00705/0.585/6.79 | 0.00625/0.611/8.62
  - 0.0001 s: before -1002 [-252..381] | -1430 [-114..226] | -943 [-303..148]; after 4019 [-250..383] | 4498 [-114..226] | 3800 [-303..148]
  - 0.0002 s: before -988 [-252..381] | -1422 [-114..226] | -921 [-303..148]; after 4011 [-250..383] | 4484 [-114..226] | 3796 [-303..148]
  - 0.0005 s: before -949 [-252..383] | -1390 [-114..228] | -924 [-303..146]; after 3963 [-250..377] | 4438 [-114..224] | 3767 [-303..148]
  - 0.001 s: before -918 [-250..383] | -1353 [-114..226] | -882 [-301..146]; after 3871 [-246..377] | 4338 [-114..224] | 3707 [-301..152]
  - 0.002 s: before -847 [-248..385] | -1281 [-112..226] | -814 [-301..146]; after 3725 [-244..377] | 4115 [-111..222] | 3573 [-301..154]
  - 0.005 s: before -665 [-246..385] | -1121 [-108..232] | -697 [-301..144]; after 3289 [-248..379] | 3685 [-111..218] | 3196 [-301..160]
  - 0.01 s: before -489 [-234..383] | -982 [-106..232] | -604 [-301..146]; after 2733 [-242..383] | 3073 [-108..226] | 2691 [-301..160]
  - 0.02 s: before -467 [-234..383] | -777 [-100..235] | -490 [-304..144]; after 2155 [-244..383] | 2295 [-102..229] | 2131 [-299..149]
  - 0.05 s: before -551 [-244..373] | -740 [-108..235] | -523 [-306..136]; after 2017 [-249..394] | 1822 [-104..231] | 1698 [-298..164]
  - 0.1 s: before -525 [-230..374] | -673 [-123..228] | -427 [-310..123]; after 1819 [-233..390] | 1537 [-109..229] | 1473 [-297..166]
  - 0.2 s: before -547 [-196..366] | -618 [-144..205] | -384 [-326..136]; after 1492 [-240..380] | 1437 [-116..222] | 1084 [-294..101]
  - 0.5 s: before -475 [-241..338] | -431 [-123..183] | -390 [-307..209]; after 1152 [-249..370] | 1003 [-124..208] | 848 [-298..80]
  - 1 s: before -305 [-237..301] | -434 [-150..187] | -280 [-297..245]; after 1008 [-228..372] | 715 [-155..281] | 590 [-324..88]
  - 2 s: before -178 [-249..288] | -449 [-273..198] | -251 [-275..190]; after 692 [-251..283] | 668 [-138..317] | 291 [-271..155]
  - 5 s: before -78 [-288..277] | -65 [-199..148] | -115 [-264..265]; after 293 [-280..314] | 478 [-273..297] | -46 [-301..108]
  - 10 s: before 51 [-229..409] | -65 [-394..197] | -263 [-372..158]; after 80 [-315..427] | 63 [-127..209] | 8 [-263..230]
  - 20 s: before 78 [-98..497] | 9 [-148..189] | -151 [-437..208]; after -100 [-281..310] | 255 [-126..212] | 42 [-295..84]
  - 30 s: before -122 [-156..277] | 79 [-220..202] | -272 [-370..89]; after 230 [-211..277] | -46 [-195..238] | 95 [-358..55]
  - 60 s: before -71 [-269..390] | -61 [-223..306] | -282 [-445..92]; after -3941 [-196..425] | -4446 [-216..190] | -3835 [-232..85]
  - 120 s: before 80 [-177..426] | 175 [-213..190] | 88 [-323..87]; after -148 [-274..300] | -191 [-305..180] | -161 [-313..171]
  - 300 s: before 77 [-171..280] | 68 [-194..184] | 78 [-252..167]; after -187 [-181..312] | -26 [-321..238] | -86 [-438..175]
  - 600 s: before -80 [-103..462] | -118 [-181..141] | 54 [-337..75]; after -102 [-208..546] | -43 [-202..235] | 31 [-424..191]
  - 1800 s: before 30 [-156..361] | -151 [-146..140] | -67 [-282..96]; after 66 [-316..388] | 74 [-274..252] | 3 [-419..165]
- flow_300s_side: just before 2,410/2,386/49 | 2,557/2,749/37 | 3,128/1,710/58; since, with 5.61/134/565 | 7.05/126/542 | 5.58/159/565; since, against 3.69/114/434 | 8.58/162/581 | 3.78/102/473
  - 0.0001 s: before 19 [-300..1298] | -194 [-1033..462] | 1414 [-434..1609]; after 211 [-300..1298] | 21 [-1032..462] | 1658 [-434..1609]
  - 0.0002 s: before 19 [-300..1298] | -194 [-1033..462] | 1413 [-434..1609]; after 215 [-300..1298] | 26 [-1032..462] | 1661 [-434..1609]
  - 0.0005 s: before 20 [-300..1298] | -196 [-1033..462] | 1411 [-434..1609]; after 220 [-300..1298] | 33 [-1032..462] | 1661 [-434..1609]
  - 0.001 s: before 16 [-300..1298] | -195 [-1034..462] | 1415 [-434..1609]; after 234 [-300..1298] | 45 [-1032..462] | 1669 [-434..1609]
  - 0.002 s: before 13 [-300..1298] | -198 [-1034..462] | 1414 [-434..1609]; after 240 [-300..1298] | 59 [-1032..462] | 1679 [-434..1609]
  - 0.005 s: before 12 [-300..1298] | -189 [-1034..464] | 1406 [-434..1609]; after 247 [-299..1297] | 72 [-1032..462] | 1692 [-434..1609]
  - 0.01 s: before 17 [-300..1298] | -188 [-1034..463] | 1417 [-434..1609]; after 250 [-299..1297] | 68 [-1032..462] | 1704 [-435..1609]
  - 0.02 s: before 2 [-303..1302] | -177 [-1035..463] | 1410 [-434..1610]; after 237 [-299..1294] | 69 [-1029..458] | 1711 [-436..1609]
  - 0.05 s: before -9 [-301..1298] | -164 [-1039..466] | 1355 [-441..1613]; after 233 [-300..1294] | 51 [-1029..457] | 1716 [-440..1609]
  - 0.1 s: before 20 [-300..1297] | -186 [-1031..474] | 1322 [-445..1618]; after 236 [-303..1297] | 42 [-1031..455] | 1725 [-439..1616]
  - 0.2 s: before 54 [-305..1300] | -188 [-1027..476] | 1278 [-455..1621]; after 215 [-297..1302] | 49 [-1029..458] | 1717 [-436..1624]
  - 0.5 s: before 91 [-312..1300] | -193 [-1035..478] | 1257 [-454..1622]; after 205 [-298..1303] | 48 [-1039..445] | 1717 [-428..1610]
  - 1 s: before 99 [-300..1298] | -199 [-1055..501] | 1241 [-469..1634]; after 199 [-288..1314] | 44 [-1054..460] | 1690 [-425..1603]
  - 2 s: before 120 [-295..1302] | -215 [-1030..510] | 1243 [-477..1612]; after 211 [-271..1317] | 19 [-1045..482] | 1711 [-415..1601]
  - 5 s: before 84 [-296..1268] | -179 [-1039..480] | 1288 [-475..1683]; after 244 [-290..1305] | -6 [-1071..483] | 1682 [-406..1591]
  - 10 s: before 89 [-341..1227] | -191 [-1021..485] | 1267 [-481..1725]; after 256 [-348..1371] | 54 [-1090..452] | 1698 [-399..1725]
  - 20 s: before 150 [-368..1264] | -329 [-1056..515] | 1257 [-439..1635]; after 299 [-365..1402] | 12 [-1088..422] | 1720 [-435..1749]
  - 30 s: before 126 [-361..1237] | -419 [-1041..608] | 1290 [-440..1673]; after 352 [-398..1398] | -92 [-1020..437] | 1724 [-389..1751]
  - 60 s: before 99 [-340..1152] | -406 [-982..536] | 1317 [-327..1572]; after 378 [-306..1382] | -82 [-1005..542] | 1717 [-442..1768]
  - 120 s: before 211 [-363..1093] | -313 [-1016..629] | 1364 [-314..1530]; after 400 [-356..1388] | 120 [-1049..534] | 1686 [-390..1741]
  - 300 s: before 112 [-227..1082] | -237 [-835..629] | 1317 [-363..1542]; after 186 [-354..1289] | -761 [-1212..486] | 1582 [-265..1628]
  - 600 s: before 200 [-438..1140] | -174 [-773..555] | 1514 [-361..1537]; after 628 [-359..1205] | -452 [-902..384] | 1668 [-591..1573]
  - 1800 s: before 718 [-296..1208] | -642 [-736..749] | 1425 [-382..1639]; after 843 [-338..1255] | -840 [-1008..837] | 1453 [-340..1618]
- flow_300s_turn: just before 1,896/2,948/1 | 1,956/3,382/5 | 1,982/2,908/6; since, with 0.0115/0.906/11.2 | 0.0135/1.11/9.15 | 0.0108/1.04/12.7; since, against 0.00523/0.643/10.1 | 0.00721/0.702/8.56 | 0.00614/0.666/9.75
  - 0.0001 s: before -1088 [-225..570] | -1450 [-262..415] | -944 [-507..389]; after 4103 [-225..570] | 4589 [-260..415] | 3921 [-507..389]
  - 0.0002 s: before -1074 [-225..570] | -1444 [-262..417] | -922 [-507..389]; after 4097 [-225..570] | 4575 [-262..415] | 3917 [-507..389]
  - 0.0005 s: before -1036 [-225..568] | -1418 [-262..417] | -918 [-507..389]; after 4045 [-225..566] | 4513 [-262..415] | 3887 [-507..389]
  - 0.001 s: before -1008 [-221..568] | -1385 [-262..417] | -876 [-505..391]; after 3953 [-225..566] | 4417 [-262..415] | 3819 [-505..391]
  - 0.002 s: before -936 [-223..572] | -1307 [-268..421] | -806 [-507..393]; after 3821 [-223..566] | 4195 [-264..415] | 3687 [-505..393]
  - 0.005 s: before -732 [-223..574] | -1129 [-262..409] | -678 [-507..391]; after 3377 [-221..564] | 3775 [-266..405] | 3316 [-505..391]
  - 0.01 s: before -568 [-219..578] | -987 [-264..411] | -604 [-511..399]; after 2817 [-215..564] | 3169 [-262..403] | 2820 [-507..399]
  - 0.02 s: before -512 [-229..572] | -833 [-270..413] | -490 [-511..401]; after 2229 [-211..564] | 2398 [-262..397] | 2260 [-507..403]
  - 0.05 s: before -640 [-237..572] | -761 [-260..411] | -553 [-517..383]; after 2085 [-212..564] | 1900 [-264..363] | 1824 [-511..407]
  - 0.1 s: before -570 [-236..582] | -679 [-248..390] | -579 [-511..395]; after 1935 [-222..576] | 1632 [-264..367] | 1574 [-519..375]
  - 0.2 s: before -550 [-221..580] | -637 [-154..354] | -529 [-489..361]; after 1641 [-220..576] | 1514 [-278..393] | 1209 [-531..343]
  - 0.5 s: before -524 [-224..556] | -575 [-123..358] | -525 [-490..329]; after 1283 [-208..598] | 1124 [-236..461] | 935 [-559..321]
  - 1 s: before -457 [-252..510] | -377 [-150..400] | -384 [-422..302]; after 1069 [-182..622] | 927 [-176..455] | 709 [-513..237]
  - 2 s: before -166 [-282..520] | -289 [-229..353] | -536 [-406..225]; after 725 [-146..589] | 695 [-98..413] | 449 [-395..249]
  - 5 s: before -153 [-200..476] | -142 [-182..302] | -265 [-509..243]; after 153 [-176..556] | 600 [-109..325] | 42 [-403..304]
  - 10 s: before -150 [-236..496] | 70 [-247..212] | -227 [-469..229]; after 104 [-246..692] | 98 [-102..431] | 187 [-385..204]
  - 20 s: before -137 [-296..557] | 126 [-167..457] | -149 [-507..224]; after -87 [-214..569] | 248 [-218..243] | 7 [-301..103]
  - 30 s: before -196 [-341..558] | 73 [-213..450] | 65 [-382..58]; after -21 [-199..694] | 99 [-177..276] | 37 [-288..142]
  - 60 s: before -109 [-207..317] | -29 [-192..295] | -181 [-309..68]; after -11 [-111..590] | 129 [-262..450] | 336 [-333..236]
  - 120 s: before -55 [-110..410] | 268 [-172..244] | 97 [-381..304]; after -98 [-92..535] | -67 [-362..386] | 165 [-388..103]
  - 300 s: before -25 [-304..299] | 174 [-270..303] | 69 [-403..182]; after -4095 [-99..386] | -4549 [-259..288] | -3903 [-485..186]
  - 600 s: before 19 [-205..592] | 58 [-344..414] | 247 [-552..177]; after -21 [-152..479] | 35 [-188..401] | -12 [-244..224]
  - 1800 s: before 117 [-109..445] | 300 [-166..272] | 237 [-250..230]; after 130 [-129..524] | 39 [-413..342] | -24 [-536..103]

#### print down (moves 5,000 | 5,229 | 4,977)

- size_at_the_best_quote: just before 2,535/2,144/321 | 2,228/2,667/334 | 2,624/1,954/399; since, with 0.00134/0.23/9.32 | 0.00112/0.16/9.01 | 0.00109/0.182/6.7; since, against 0.00183/0.515/10.2 | 0.00219/0.532/9.44 | 0.00123/0.294/9.48
  - 0.0001 s: before 388 [-657..633] | -423 [-752..960] | 680 [-725..615]; after -43 [-656..636] | -709 [-750..960] | -173 [-725..614]
  - 0.0002 s: before 390 [-657..633] | -410 [-752..959] | 682 [-725..615]; after -45 [-656..634] | -763 [-750..960] | -228 [-725..615]
  - 0.0005 s: before 329 [-657..633] | -498 [-750..961] | 602 [-725..613]; after -374 [-656..633] | -1203 [-749..960] | -632 [-725..614]
  - 0.001 s: before 306 [-659..633] | -513 [-751..959] | 574 [-725..611]; after -554 [-656..637] | -1279 [-748..960] | -835 [-725..612]
  - 0.002 s: before 232 [-659..630] | -550 [-757..959] | 489 [-725..605]; after -658 [-658..635] | -1237 [-748..957] | -910 [-726..611]
  - 0.005 s: before 181 [-656..626] | -585 [-765..955] | 324 [-726..607]; after -633 [-662..637] | -1050 [-747..956] | -766 [-725..620]
  - 0.01 s: before 14 [-666..628] | -656 [-762..950] | 263 [-727..617]; after -339 [-656..635] | -711 [-751..966] | -407 [-725..625]
  - 0.02 s: before -153 [-668..631] | -527 [-752..948] | 243 [-727..604]; after -111 [-654..630] | -617 [-744..954] | -85 [-726..628]
  - 0.05 s: before -120 [-647..647] | -673 [-733..962] | 257 [-738..590]; after -140 [-638..618] | -420 [-757..938] | 125 [-723..619]
  - 0.1 s: before -56 [-654..643] | -632 [-734..962] | 322 [-731..610]; after -55 [-644..586] | -424 [-753..940] | 60 [-726..611]
  - 0.2 s: before -56 [-601..630] | -599 [-724..943] | 313 [-728..665]; after -21 [-620..608] | -556 [-744..933] | -14 [-730..615]
  - 0.5 s: before -119 [-587..589] | -513 [-743..938] | 277 [-726..648]; after -67 [-622..577] | -612 [-773..985] | 17 [-772..575]
  - 1 s: before -178 [-568..582] | -518 [-748..923] | 374 [-768..535]; after -16 [-642..523] | -575 [-765..979] | 206 [-762..557]
  - 2 s: before -239 [-608..630] | -457 [-711..937] | 372 [-750..617]; after 156 [-634..533] | -440 [-762..973] | 296 [-774..677]
  - 5 s: before -268 [-580..557] | -497 [-798..954] | 348 [-717..575]; after -111 [-654..677] | -252 [-864..887] | 462 [-738..783]
  - 10 s: before -59 [-575..497] | -323 [-824..941] | 530 [-733..698]; after 165 [-651..458] | -208 [-832..827] | 542 [-850..653]
  - 20 s: before 36 [-560..456] | -443 [-772..918] | 546 [-764..591]; after 161 [-654..597] | -254 [-816..902] | 413 [-746..645]
  - 30 s: before -45 [-710..580] | -297 [-715..982] | 486 [-803..863]; after 156 [-643..532] | -368 [-993..963] | 320 [-818..590]
  - 60 s: before 77 [-674..425] | -456 [-901..984] | 357 [-843..636]; after -123 [-718..507] | -273 [-784..1025] | 439 [-721..666]
  - 120 s: before 133 [-613..441] | -401 [-908..1148] | 498 [-870..697]; after 137 [-540..438] | -380 [-841..1154] | 468 [-537..805]
  - 300 s: before -168 [-608..436] | -435 [-887..1193] | 601 [-770..500]; after 188 [-533..610] | -320 [-978..1337] | 355 [-708..640]
  - 600 s: before 62 [-673..246] | -318 [-1007..1143] | 446 [-683..484]; after -86 [-681..345] | -515 [-978..1204] | 631 [-749..549]
  - 1800 s: before -87 [-647..500] | -378 [-582..1213] | 572 [-754..542]; after 371 [-511..354] | -339 [-869..1215] | 552 [-642..729]
- size_of_the_best_2_levels: just before 2,502/2,294/204 | 2,447/2,588/194 | 2,628/2,107/242; since, with 0.00189/0.494/14.9 | 0.00218/0.549/20.1 | 0.00187/0.404/11.2; since, against 0.003/0.969/18.3 | 0.00345/0.915/18.2 | 0.00197/0.712/15.5
  - 0.0001 s: before 194 [-723..472] | -119 [-1023..1880] | 546 [-1037..341]; after -284 [-721..472] | -480 [-1021..1879] | -385 [-1037..340]
  - 0.0002 s: before 172 [-723..472] | -120 [-1023..1880] | 548 [-1037..341]; after -316 [-722..472] | -501 [-1021..1879] | -454 [-1037..340]
  - 0.0005 s: before 132 [-723..472] | -174 [-1023..1880] | 464 [-1035..339]; after -545 [-724..472] | -864 [-1021..1879] | -818 [-1037..339]
  - 0.001 s: before 118 [-721..472] | -207 [-1029..1879] | 466 [-1035..337]; after -666 [-725..472] | -993 [-1021..1883] | -1027 [-1037..337]
  - 0.002 s: before 69 [-716..472] | -207 [-1027..1884] | 434 [-1035..337]; after -793 [-724..472] | -988 [-1019..1885] | -1117 [-1037..336]
  - 0.005 s: before 48 [-712..473] | -277 [-1028..1882] | 268 [-1034..335]; after -708 [-717..474] | -755 [-1016..1885] | -915 [-1035..338]
  - 0.01 s: before -99 [-717..471] | -318 [-1026..1877] | 183 [-1034..333]; after -362 [-721..475] | -450 [-1011..1884] | -424 [-1034..335]
  - 0.02 s: before -193 [-715..469] | -194 [-1027..1878] | 173 [-1034..334]; after -107 [-722..472] | -243 [-1010..1879] | -67 [-1036..332]
  - 0.05 s: before -261 [-720..457] | -324 [-1023..1877] | 162 [-1041..322]; after -149 [-723..472] | -144 [-1006..1876] | -20 [-1033..334]
  - 0.1 s: before -244 [-715..464] | -338 [-1010..1874] | 157 [-1038..332]; after -117 [-745..462] | -216 [-1005..1877] | -112 [-1042..324]
  - 0.2 s: before -277 [-699..463] | -324 [-1017..1875] | 178 [-1046..330]; after -130 [-747..474] | -288 [-1016..1880] | -110 [-1040..307]
  - 0.5 s: before -302 [-722..484] | -286 [-1013..1869] | 212 [-1041..340]; after -210 [-715..462] | -279 [-1018..1901] | -39 [-1055..297]
  - 1 s: before -406 [-731..480] | -326 [-1070..1862] | 198 [-1062..297]; after -208 [-717..454] | -312 [-1018..1906] | 45 [-1037..300]
  - 2 s: before -354 [-654..492] | -297 [-1038..1923] | 164 [-1056..326]; after -237 [-719..438] | -397 [-1027..1878] | 6 [-1050..291]
  - 5 s: before -286 [-638..524] | -233 [-1036..1942] | 103 [-1003..333]; after -248 [-670..509] | -252 [-1077..1889] | 252 [-1146..234]
  - 10 s: before -197 [-665..518] | -323 [-1077..1936] | 269 [-1071..344]; after -135 [-712..437] | -214 [-1080..1850] | 197 [-1112..274]
  - 20 s: before -149 [-639..471] | -346 [-1058..1884] | 248 [-1041..348]; after -7 [-675..583] | -105 [-1075..1818] | 186 [-989..375]
  - 30 s: before -395 [-905..487] | -163 [-1021..1949] | 194 [-984..371]; after -143 [-706..380] | -17 [-1163..1746] | 213 [-1080..376]
  - 60 s: before -257 [-581..459] | -184 [-1124..1851] | 97 [-1037..335]; after -350 [-772..513] | -260 [-1187..1896] | 250 [-1051..398]
  - 120 s: before -255 [-661..542] | -353 [-1273..1831] | 1 [-1104..364]; after 72 [-801..520] | -263 [-1106..1938] | 295 [-840..275]
  - 300 s: before -172 [-693..378] | -122 [-1038..1886] | 181 [-1097..436]; after 26 [-743..611] | -239 [-1319..1935] | -176 [-903..358]
  - 600 s: before -25 [-755..210] | -176 [-1243..1877] | -3 [-916..211]; after -128 [-706..396] | -212 [-1314..1892] | 223 [-1162..125]
  - 1800 s: before -387 [-769..317] | -179 [-1105..1962] | -104 [-1019..377]; after 237 [-624..286] | -289 [-1206..1729] | 109 [-840..327]
- size_of_the_best_3_levels: just before 2,379/2,470/151 | 2,540/2,537/152 | 2,364/2,484/129; since, with 0.00233/0.665/17.7 | 0.00377/0.795/29.6 | 0.00207/0.49/15.2; since, against 0.00467/1.86/26.8 | 0.00515/1.45/30.3 | 0.005/1.43/22.8
  - 0.0001 s: before -111 [-870..141] | 16 [-1544..1514] | -106 [-1353..34]; after -622 [-868..141] | -509 [-1544..1513] | -1083 [-1351..36]
  - 0.0002 s: before -121 [-873..141] | 21 [-1544..1514] | -104 [-1353..32]; after -631 [-868..141] | -552 [-1544..1513] | -1120 [-1351..36]
  - 0.0005 s: before -160 [-872..141] | -38 [-1544..1514] | -168 [-1352..30]; after -838 [-871..141] | -856 [-1544..1513] | -1414 [-1351..33]
  - 0.001 s: before -170 [-873..141] | -22 [-1543..1514] | -183 [-1352..33]; after -931 [-870..141] | -907 [-1543..1513] | -1501 [-1351..32]
  - 0.002 s: before -193 [-875..141] | -20 [-1543..1516] | -228 [-1352..30]; after -984 [-869..139] | -866 [-1543..1518] | -1541 [-1352..33]
  - 0.005 s: before -226 [-867..141] | -73 [-1547..1518] | -316 [-1353..27]; after -860 [-865..139] | -603 [-1543..1519] | -1260 [-1351..34]
  - 0.01 s: before -289 [-866..134] | -121 [-1544..1511] | -408 [-1352..26]; after -508 [-871..141] | -203 [-1539..1513] | -825 [-1346..26]
  - 0.02 s: before -387 [-865..132] | -62 [-1538..1514] | -422 [-1347..22]; after -143 [-871..140] | 117 [-1548..1513] | -459 [-1345..26]
  - 0.05 s: before -464 [-868..134] | -119 [-1537..1524] | -509 [-1336..4]; after -216 [-874..145] | 221 [-1545..1514] | -382 [-1343..33]
  - 0.1 s: before -458 [-877..142] | -64 [-1543..1518] | -532 [-1341..23]; after -177 [-885..143] | 210 [-1545..1511] | -491 [-1348..21]
  - 0.2 s: before -465 [-856..137] | -91 [-1540..1525] | -556 [-1326..27]; after -208 [-899..136] | 162 [-1540..1509] | -502 [-1339..31]
  - 0.5 s: before -504 [-885..124] | -76 [-1538..1513] | -578 [-1293..18]; after -327 [-894..131] | 120 [-1540..1528] | -503 [-1321..64]
  - 1 s: before -636 [-917..83] | -162 [-1547..1518] | -516 [-1312..-7]; after -234 [-974..125] | 96 [-1556..1543] | -457 [-1351..38]
  - 2 s: before -535 [-920..78] | -108 [-1628..1605] | -555 [-1286..-34]; after -266 [-1029..174] | 77 [-1584..1555] | -533 [-1339..22]
  - 5 s: before -616 [-999..83] | -84 [-1596..1623] | -647 [-1279..13]; after -463 [-1005..164] | 96 [-1451..1551] | -422 [-1320..-19]
  - 10 s: before -602 [-1012..138] | 3 [-1540..1690] | -508 [-1281..-3]; after -446 [-1128..255] | 170 [-1498..1600] | -421 [-1322..-62]
  - 20 s: before -449 [-939..173] | -246 [-1391..1647] | -540 [-1278..-28]; after -593 [-1044..259] | 88 [-1520..1665] | -359 [-1306..22]
  - 30 s: before -608 [-1093..150] | 74 [-1491..1744] | -502 [-1338..-90]; after -600 [-1009..255] | -24 [-1492..1585] | -442 [-1296..118]
  - 60 s: before -618 [-916..111] | 16 [-1550..1753] | -631 [-1292..-96]; after -662 [-1200..148] | -28 [-1575..1533] | -536 [-1269..-45]
  - 120 s: before -486 [-877..241] | -83 [-1584..1699] | -781 [-1202..-29]; after -236 [-951..223] | -83 [-1481..1677] | -611 [-1208..-32]
  - 300 s: before -557 [-999..112] | -32 [-1637..1517] | -661 [-1304..3]; after -463 [-917..296] | -25 [-1752..1731] | -990 [-1156..176]
  - 600 s: before -578 [-813..164] | -38 [-1556..1624] | -798 [-1526..59]; after -377 [-967..410] | -39 [-1487..1764] | -640 [-1568..-168]
  - 1800 s: before -800 [-877..439] | -157 [-1461..1807] | -714 [-1274..39]; after -256 [-808..298] | -115 [-1591..1543] | -733 [-1032..-175]
- size_of_the_best_5_levels: just before 2,383/2,505/112 | 2,501/2,644/84 | 2,199/2,680/98; since, with 0.00319/1.37/28.1 | 0.00486/1.42/46.6 | 0.00276/0.55/18.4; since, against 0.00927/3.25/59.2 | 0.00598/2.17/53.5 | 0.00792/3.15/53.6
  - 0.0001 s: before -142 [-1049..186] | -118 [-1905..1799] | -474 [-2198..384]; after -473 [-1048..186] | -443 [-1905..1797] | -1110 [-2198..382]
  - 0.0002 s: before -155 [-1049..186] | -124 [-1905..1799] | -489 [-2200..384]; after -500 [-1048..186] | -493 [-1905..1797] | -1135 [-2198..382]
  - 0.0005 s: before -195 [-1049..186] | -182 [-1907..1801] | -524 [-2200..382]; after -674 [-1048..187] | -733 [-1905..1798] | -1414 [-2198..380]
  - 0.001 s: before -203 [-1050..186] | -201 [-1907..1800] | -540 [-2198..382]; after -760 [-1048..187] | -706 [-1906..1797] | -1537 [-2198..382]
  - 0.002 s: before -263 [-1048..186] | -226 [-1911..1802] | -568 [-2198..384]; after -730 [-1045..188] | -580 [-1905..1803] | -1507 [-2198..382]
  - 0.005 s: before -320 [-1050..186] | -256 [-1914..1797] | -664 [-2198..384]; after -478 [-1048..188] | -237 [-1904..1806] | -1126 [-2200..385]
  - 0.01 s: before -378 [-1045..189] | -256 [-1906..1801] | -680 [-2194..376]; after -30 [-1053..187] | 196 [-1905..1804] | -621 [-2203..383]
  - 0.02 s: before -465 [-1044..185] | -270 [-1900..1798] | -754 [-2200..365]; after 334 [-1053..187] | 523 [-1915..1804] | -116 [-2210..379]
  - 0.05 s: before -493 [-1045..187] | -358 [-1890..1798] | -824 [-2205..372]; after 107 [-1052..187] | 204 [-1911..1805] | -407 [-2215..378]
  - 0.1 s: before -500 [-1052..178] | -326 [-1895..1795] | -855 [-2202..379]; after 4 [-1040..186] | 96 [-1922..1800] | -626 [-2212..378]
  - 0.2 s: before -472 [-1051..191] | -394 [-1875..1797] | -845 [-2196..379]; after -89 [-1057..184] | 38 [-1928..1805] | -654 [-2208..393]
  - 0.5 s: before -452 [-1084..181] | -343 [-1845..1767] | -897 [-2188..378]; after -67 [-1084..186] | 57 [-1908..1811] | -675 [-2199..377]
  - 1 s: before -537 [-1011..222] | -382 [-1789..1759] | -835 [-2192..371]; after -143 [-1091..186] | 94 [-1897..1802] | -685 [-2213..393]
  - 2 s: before -583 [-1008..220] | -305 [-1809..1761] | -919 [-2178..322]; after -194 [-1099..174] | -22 [-1820..1783] | -727 [-2203..351]
  - 5 s: before -466 [-1070..181] | -288 [-1793..1752] | -1086 [-2126..292]; after -184 [-1165..219] | -37 [-1747..1758] | -827 [-2216..371]
  - 10 s: before -554 [-1012..213] | -250 [-1804..1759] | -1082 [-2184..402]; after -365 [-1198..237] | -8 [-1771..1801] | -824 [-2255..384]
  - 20 s: before -512 [-1121..182] | -332 [-1790..1754] | -1032 [-2145..419]; after -532 [-1122..208] | -185 [-1750..1804] | -765 [-2272..475]
  - 30 s: before -524 [-1087..230] | -259 [-1770..1759] | -1173 [-2279..336]; after -716 [-1085..231] | -293 [-1823..1656] | -788 [-2139..512]
  - 60 s: before -409 [-1030..137] | -283 [-1867..1651] | -1157 [-2225..436]; after -627 [-1096..297] | -344 [-1695..1676] | -941 [-2259..509]
  - 120 s: before -626 [-1082..158] | -277 [-1727..1653] | -1132 [-2270..290]; after -419 [-1185..269] | -383 [-1778..1671] | -1069 [-2127..492]
  - 300 s: before -535 [-1432..209] | -345 [-2001..1524] | -1237 [-2100..392]; after -349 [-1253..368] | -223 [-1776..1636] | -1442 [-2007..360]
  - 600 s: before -504 [-1078..384] | -240 [-1920..1695] | -1398 [-2273..369]; after -445 [-1102..309] | -117 [-1860..1722] | -1192 [-2067..199]
  - 1800 s: before -870 [-1006..229] | -260 [-1696..1726] | -1158 [-1999..434]; after -339 [-1262..334] | -275 [-1953..1540] | -1345 [-1870..411]
- size_of_the_best_10_levels: just before 2,429/2,525/46 | 2,703/2,475/51 | 2,222/2,679/76; since, with 0.012/5.06/81.2 | 0.011/5.54/111 | 0.00715/2.59/77.3; since, against 0.0257/12.4/200 | 0.0112/4.32/93.7 | 0.0304/9.86/257
  - 0.0001 s: before -94 [-2481..-248] | 231 [-2192..1040] | -464 [-2499..387]; after -303 [-2481..-248] | 57 [-2192..1040] | -850 [-2499..386]
  - 0.0002 s: before -90 [-2481..-250] | 231 [-2192..1040] | -455 [-2499..387]; after -304 [-2481..-248] | 21 [-2192..1040] | -885 [-2499..386]
  - 0.0005 s: before -132 [-2481..-250] | 201 [-2192..1040] | -471 [-2499..386]; after -425 [-2481..-248] | -134 [-2192..1041] | -1053 [-2499..384]
  - 0.001 s: before -114 [-2481..-250] | 201 [-2192..1040] | -489 [-2499..388]; after -389 [-2481..-248] | -92 [-2192..1042] | -1093 [-2499..388]
  - 0.002 s: before -142 [-2481..-250] | 175 [-2192..1042] | -513 [-2500..388]; after -314 [-2483..-250] | -24 [-2190..1042] | -1012 [-2498..387]
  - 0.005 s: before -164 [-2481..-252] | 161 [-2197..1042] | -578 [-2499..392]; after -118 [-2480..-249] | 212 [-2194..1042] | -690 [-2498..386]
  - 0.01 s: before -215 [-2481..-252] | 178 [-2192..1044] | -632 [-2499..392]; after 218 [-2481..-250] | 586 [-2197..1041] | -279 [-2498..381]
  - 0.02 s: before -259 [-2482..-253] | 170 [-2187..1045] | -667 [-2501..388]; after 538 [-2484..-243] | 845 [-2194..1035] | 84 [-2497..389]
  - 0.05 s: before -310 [-2493..-253] | 148 [-2190..1036] | -711 [-2497..386]; after 244 [-2489..-236] | 570 [-2191..1037] | -220 [-2496..389]
  - 0.1 s: before -291 [-2494..-265] | 192 [-2192..1032] | -763 [-2495..385]; after 161 [-2488..-232] | 500 [-2202..1035] | -469 [-2492..394]
  - 0.2 s: before -296 [-2485..-278] | 181 [-2191..1031] | -730 [-2502..392]; after 67 [-2485..-231] | 437 [-2199..1029] | -470 [-2482..416]
  - 0.5 s: before -286 [-2497..-263] | 129 [-2191..1045] | -768 [-2493..390]; after 50 [-2484..-255] | 477 [-2211..1039] | -525 [-2497..392]
  - 1 s: before -369 [-2529..-292] | 136 [-2212..1056] | -706 [-2516..391]; after -34 [-2491..-252] | 459 [-2218..1034] | -471 [-2499..402]
  - 2 s: before -441 [-2501..-258] | 125 [-2223..1059] | -722 [-2494..395]; after -90 [-2499..-273] | 521 [-2224..1013] | -499 [-2498..388]
  - 5 s: before -518 [-2473..-309] | 161 [-2164..1075] | -816 [-2460..408]; after -86 [-2440..-274] | 495 [-2196..1004] | -566 [-2478..382]
  - 10 s: before -487 [-2466..-312] | 221 [-2093..1096] | -851 [-2569..417]; after -196 [-2490..-140] | 472 [-2189..973] | -525 [-2485..346]
  - 20 s: before -409 [-2558..-222] | 208 [-2107..993] | -906 [-2493..339]; after -325 [-2473..-222] | 389 [-2182..1016] | -676 [-2544..411]
  - 30 s: before -412 [-2534..-152] | 89 [-2071..1058] | -1080 [-2417..370]; after -393 [-2539..-310] | 208 [-2121..1057] | -773 [-2478..545]
  - 60 s: before -468 [-2440..-368] | 19 [-2083..1071] | -1086 [-2394..473]; after -497 [-2487..-215] | 104 [-2083..1055] | -700 [-2386..425]
  - 120 s: before -563 [-2548..-334] | 153 [-2115..965] | -1264 [-2379..537]; after -525 [-2526..-45] | 154 [-2154..1055] | -991 [-2425..452]
  - 300 s: before -650 [-2655..-368] | 196 [-2273..1019] | -1237 [-2398..663]; after -425 [-2348..-115] | 5 [-2058..1130] | -1259 [-2334..622]
  - 600 s: before -328 [-2319..-12] | 236 [-2034..925] | -1058 [-2454..445]; after -718 [-2439..-228] | 394 [-2083..1079] | -1031 [-2433..498]
  - 1800 s: before -847 [-2624..-256] | 377 [-1799..1199] | -986 [-2355..449]; after -630 [-2678..-42] | 359 [-2110..1251] | -1402 [-2147..314]
- size_of_the_whole_book: just before 488/4,507/5 | 4/5,225/0 | 312/4,662/3; since, with 0.0325/3.77/83.6 | 0.0012/0.00532/0.0432 | 0.0148/2.19/68.8; since, against 16/1.56e+03/2.92e+04 | 9.64e+03/2.22e+04/3.59e+04 | 42.7/2.44e+03/1.32e+04
  - 0.0001 s: before -4021 [-4974..-4628] | -5221 [-5229..-5228] | -4353 [-4967..-4575]; after -3968 [-4974..-4628] | -5221 [-5229..-5228] | -4305 [-4967..-4573]
  - 0.0002 s: before -4021 [-4974..-4628] | -5221 [-5229..-5228] | -4349 [-4967..-4575]; after -3962 [-4974..-4628] | -5221 [-5229..-5228] | -4303 [-4967..-4573]
  - 0.0005 s: before -4024 [-4974..-4628] | -5221 [-5229..-5228] | -4353 [-4967..-4575]; after -3941 [-4974..-4628] | -5221 [-5229..-5228] | -4296 [-4967..-4573]
  - 0.001 s: before -4027 [-4974..-4628] | -5221 [-5229..-5228] | -4347 [-4967..-4575]; after -3931 [-4974..-4628] | -5221 [-5229..-5228] | -4287 [-4967..-4573]
  - 0.002 s: before -4032 [-4974..-4629] | -5221 [-5229..-5228] | -4342 [-4967..-4575]; after -3895 [-4974..-4628] | -5223 [-5229..-5228] | -4274 [-4967..-4573]
  - 0.005 s: before -4023 [-4974..-4629] | -5223 [-5229..-5228] | -4357 [-4967..-4575]; after -3834 [-4974..-4628] | -5221 [-5229..-5228] | -4230 [-4967..-4573]
  - 0.01 s: before -4021 [-4974..-4627] | -5223 [-5229..-5228] | -4366 [-4967..-4575]; after -3806 [-4974..-4628] | -5221 [-5229..-5228] | -4225 [-4967..-4573]
  - 0.02 s: before -4014 [-4974..-4627] | -5225 [-5229..-5228] | -4384 [-4967..-4573]; after -3760 [-4974..-4628] | -5221 [-5229..-5228] | -4184 [-4967..-4571]
  - 0.05 s: before -4061 [-4974..-4623] | -5223 [-5229..-5228] | -4416 [-4967..-4572]; after -3842 [-4974..-4632] | -5223 [-5229..-5228] | -4250 [-4967..-4576]
  - 0.1 s: before -4097 [-4974..-4620] | -5226 [-5229..-5228] | -4431 [-4967..-4574]; after -3949 [-4973..-4627] | -5229 [-5229..-5227] | -4291 [-4965..-4578]
  - 0.2 s: before -4113 [-4972..-4629] | -5226 [-5229..-5228] | -4462 [-4965..-4574]; after -3970 [-4973..-4627] | -5229 [-5229..-5229] | -4359 [-4963..-4574]
  - 0.5 s: before -4179 [-4975..-4638] | -5226 [-5229..-5228] | -4497 [-4968..-4572]; after -4005 [-4972..-4619] | -5229 [-5229..-5223] | -4393 [-4963..-4567]
  - 1 s: before -4195 [-4973..-4620] | -5226 [-5229..-5227] | -4533 [-4969..-4563]; after -3998 [-4974..-4625] | -5229 [-5229..-5228] | -4416 [-4963..-4580]
  - 2 s: before -4167 [-4981..-4612] | -5228 [-5229..-5227] | -4529 [-4969..-4563]; after -3990 [-4973..-4623] | -5229 [-5229..-5228] | -4416 [-4963..-4570]
  - 5 s: before -4227 [-4978..-4619] | -5227 [-5229..-5226] | -4554 [-4962..-4587]; after -4085 [-4978..-4588] | -5229 [-5229..-5228] | -4461 [-4965..-4594]
  - 10 s: before -4200 [-4982..-4626] | -5227 [-5229..-5225] | -4583 [-4965..-4601]; after -4085 [-4982..-4559] | -5229 [-5229..-5227] | -4461 [-4966..-4595]
  - 20 s: before -4243 [-4980..-4650] | -5227 [-5229..-5224] | -4569 [-4963..-4589]; after -4181 [-4983..-4551] | -5228 [-5229..-5225] | -4481 [-4969..-4582]
  - 30 s: before -4262 [-4975..-4674] | -5226 [-5229..-5220] | -4605 [-4961..-4575]; after -4334 [-4974..-4560] | -5228 [-5229..-5219] | -4519 [-4963..-4560]
  - 60 s: before -4212 [-4966..-4636] | -5225 [-5229..-5207] | -4574 [-4963..-4599]; after -4371 [-4982..-4621] | -5225 [-5229..-5200] | -4552 [-4955..-4487]
  - 120 s: before -4326 [-4987..-4570] | -5223 [-5229..-5189] | -4606 [-4960..-4532]; after -4406 [-4966..-4513] | -5221 [-5229..-5181] | -4529 [-4951..-4581]
  - 300 s: before -4502 [-4968..-4480] | -5220 [-5229..-5170] | -4667 [-4970..-4606]; after -4352 [-4967..-4535] | -5207 [-5229..-5160] | -4584 [-4955..-4578]
  - 600 s: before -4387 [-4975..-4580] | -5217 [-5228..-5121] | -4625 [-4960..-4610]; after -4536 [-4964..-4425] | -5197 [-5229..-5111] | -4635 [-4945..-4588]
  - 1800 s: before -4551 [-4925..-4468] | -5200 [-5222..-4875] | -4643 [-4951..-4546]; after -4527 [-4928..-4318] | -5170 [-5220..-4827] | -4695 [-4924..-4490]
- line_20s_side: just before 2,363/2,247/390 | 2,386/2,514/329 | 2,143/2,477/357; since, with 0.0579/7.61/30.3 | 0.0665/9.48/35.5 | 0.0808/6.48/28; since, against 0.195/8.81/28.7 | 0.0852/8.16/29.4 | 0.172/8.46/33.2
  - 0.0001 s: before 111 [-350..89] | -132 [-202..403] | -333 [-826..57]; after 1004 [-350..89] | 645 [-202..403] | 476 [-826..57]
  - 0.0002 s: before 114 [-350..89] | -133 [-202..403] | -331 [-826..57]; after 1017 [-350..89] | 666 [-202..403] | 492 [-826..57]
  - 0.0005 s: before 115 [-350..89] | -133 [-202..403] | -333 [-826..57]; after 1056 [-350..87] | 691 [-202..403] | 520 [-826..57]
  - 0.001 s: before 113 [-350..91] | -129 [-202..403] | -330 [-826..57]; after 1089 [-350..86] | 725 [-202..403] | 549 [-826..57]
  - 0.002 s: before 112 [-350..89] | -139 [-202..403] | -320 [-826..57]; after 1119 [-350..86] | 763 [-202..403] | 589 [-826..57]
  - 0.005 s: before 127 [-347..86] | -120 [-200..401] | -318 [-822..57]; after 1152 [-351..86] | 802 [-199..400] | 603 [-825..57]
  - 0.01 s: before 105 [-347..90] | -121 [-196..401] | -323 [-823..57]; after 1175 [-353..86] | 830 [-199..400] | 588 [-822..59]
  - 0.02 s: before 56 [-346..84] | -157 [-192..402] | -342 [-825..55]; after 1172 [-353..88] | 836 [-200..398] | 563 [-822..61]
  - 0.05 s: before -22 [-349..69] | -178 [-197..389] | -409 [-824..57]; after 1177 [-351..88] | 808 [-201..406] | 521 [-821..61]
  - 0.1 s: before -78 [-357..65] | -111 [-200..395] | -417 [-806..52]; after 1165 [-352..85] | 818 [-203..403] | 546 [-805..65]
  - 0.2 s: before -94 [-362..56] | -40 [-204..379] | -393 [-796..53]; after 1152 [-344..91] | 809 [-196..395] | 532 [-796..61]
  - 0.5 s: before -64 [-384..35] | -26 [-216..392] | -346 [-795..42]; after 1131 [-345..102] | 813 [-201..405] | 532 [-774..47]
  - 1 s: before -55 [-353..47] | -47 [-223..420] | -333 [-730..25]; after 1117 [-347..84] | 822 [-203..437] | 614 [-809..42]
  - 2 s: before -154 [-365..22] | -37 [-217..404] | -369 [-690..68]; after 1093 [-394..27] | 848 [-214..403] | 551 [-765..42]
  - 5 s: before -167 [-358..72] | -12 [-202..439] | -379 [-727..94]; after 1116 [-465..-1] | 860 [-209..377] | 463 [-730..32]
  - 10 s: before -145 [-362..7] | -10 [-193..349] | -344 [-652..146]; after 1140 [-574..83] | 907 [-217..453] | 452 [-713..66]
  - 20 s: before 29 [-394..78] | 108 [-215..258] | -449 [-707..174]; after 108 [-505..14] | 404 [-201..242] | -186 [-436..73]
  - 30 s: before 113 [-433..143] | 288 [-173..372] | -500 [-477..65]; after -145 [-468..48] | 189 [-234..309] | -370 [-512..96]
  - 60 s: before -114 [-404..34] | 101 [-203..431] | -268 [-639..176]; after -165 [-438..58] | 176 [-307..439] | -415 [-549..118]
  - 120 s: before 138 [-301..233] | 69 [-279..306] | -685 [-471..82]; after -11 [-322..4] | 210 [-227..348] | -407 [-619..40]
  - 300 s: before -256 [-381..203] | 136 [-329..364] | -282 [-329..93]; after -76 [-468..148] | 220 [-218..355] | -513 [-587..69]
  - 600 s: before -85 [-360..8] | 164 [-126..499] | -515 [-454..70]; after -72 [-506..-31] | 383 [-211..416] | -424 [-513..58]
  - 1800 s: before 122 [-471..-75] | 377 [-263..364] | -362 [-623..30]; after -237 [-426..115] | 408 [-195..360] | -476 [-551..164]
- line_20s_turn: just before 1,642/2,837/521 | 1,786/2,986/457 | 1,893/2,551/533; since, with 0.0097/0.749/6.05 | 0.00923/0.465/4.61 | 0.0109/0.821/5.67; since, against 0.00516/0.518/6.23 | 0.00474/0.428/5.1 | 0.00642/0.585/5.85
  - 0.0001 s: before -1218 [-247..77] | -1212 [-282..217] | -684 [-52..311]; after 3698 [-249..77] | 4228 [-282..221] | 3855 [-48..307]
  - 0.0002 s: before -1204 [-247..77] | -1210 [-282..217] | -664 [-54..311]; after 3676 [-249..77] | 4212 [-282..221] | 3845 [-48..307]
  - 0.0005 s: before -1176 [-249..77] | -1196 [-282..219] | -654 [-54..311]; after 3637 [-249..76] | 4192 [-280..221] | 3811 [-48..303]
  - 0.001 s: before -1123 [-251..77] | -1138 [-280..219] | -608 [-54..307]; after 3566 [-249..78] | 4098 [-278..223] | 3737 [-50..305]
  - 0.002 s: before -1108 [-249..77] | -1030 [-282..219] | -572 [-50..303]; after 3388 [-249..76] | 3919 [-282..223] | 3645 [-52..305]
  - 0.005 s: before -913 [-239..77] | -827 [-296..225] | -502 [-47..305]; after 2940 [-244..82] | 3459 [-286..221] | 3320 [-48..305]
  - 0.01 s: before -812 [-233..79] | -677 [-280..241] | -385 [-43..303]; after 2383 [-248..78] | 2954 [-290..222] | 2754 [-46..309]
  - 0.02 s: before -667 [-241..87] | -670 [-280..246] | -330 [-41..309]; after 1906 [-248..76] | 2428 [-278..216] | 2150 [-50..315]
  - 0.05 s: before -616 [-247..77] | -666 [-273..253] | -362 [-38..315]; after 1383 [-230..88] | 1991 [-274..224] | 1764 [-66..307]
  - 0.1 s: before -571 [-265..78] | -664 [-281..243] | -395 [-44..318]; after 1201 [-224..90] | 1795 [-275..198] | 1558 [-64..308]
  - 0.2 s: before -481 [-249..87] | -578 [-308..213] | -342 [-70..331]; after 970 [-253..89] | 1519 [-231..169] | 1482 [-89..299]
  - 0.5 s: before -469 [-254..93] | -469 [-278..196] | -285 [-62..293]; after 748 [-317..90] | 1059 [-218..211] | 1163 [-96..259]
  - 1 s: before -354 [-236..87] | -404 [-261..168] | -158 [-151..234]; after 408 [-255..65] | 667 [-219..191] | 842 [-128..210]
  - 2 s: before -194 [-271..85] | -350 [-259..177] | -113 [-151..220]; after 172 [-252..119] | 305 [-184..184] | 772 [-178..185]
  - 5 s: before -182 [-270..75] | -134 [-172..192] | -128 [-64..238]; after 111 [-249..13] | 64 [-207..142] | 453 [-156..196]
  - 10 s: before -268 [-277..97] | -154 [-98..101] | 25 [-86..242]; after -39 [-372..12] | 126 [-214..141] | 355 [-28..228]
  - 20 s: before -56 [-372..119] | 58 [-157..116] | 42 [36..214]; after -3733 [-273..39] | -4139 [-178..92] | -3597 [-70..212]
  - 30 s: before -21 [-333..90] | -181 [-189..129] | -37 [-23..221]; after 42 [-351..33] | -81 [-176..131] | -80 [-35..381]
  - 60 s: before -126 [-360..6] | 7 [-196..138] | 253 [-55..176]; after -232 [-308..35] | 24 [-209..207] | 146 [-56..209]
  - 120 s: before -38 [-173..83] | -109 [-123..134] | -21 [-151..186]; after -7 [-380..116] | 114 [-198..172] | 93 [-98..339]
  - 300 s: before 32 [-259..54] | -12 [-172..105] | 55 [-43..269]; after -120 [-326..72] | -112 [-144..158] | 74 [-95..303]
  - 600 s: before -151 [-360..-11] | -22 [-144..216] | 107 [-117..267]; after -19 [-276..12] | -77 [-229..220] | 165 [-196..175]
  - 1800 s: before -13 [-310..-12] | 56 [-91..174] | 204 [-165..242]; after -208 [-261..-17] | -9 [-172..176] | -10 [-53..218]
- line_60s_side: just before 2,495/2,328/177 | 2,565/2,492/172 | 2,060/2,765/152; since, with 0.325/23.1/101 | 0.691/27.9/95.7 | 0.582/21.6/75; since, against 0.915/25.7/95.1 | 0.42/24.3/80.8 | 0.818/27.6/106
  - 0.0001 s: before 163 [-742..128] | 73 [-228..511] | -706 [-883..-13]; after 692 [-742..128] | 525 [-228..511] | -232 [-883..-13]
  - 0.0002 s: before 163 [-742..128] | 73 [-228..511] | -706 [-883..-13]; after 698 [-742..128] | 532 [-228..511] | -226 [-883..-13]
  - 0.0005 s: before 163 [-742..128] | 80 [-228..511] | -707 [-883..-13]; after 721 [-742..128] | 545 [-228..511] | -194 [-883..-13]
  - 0.001 s: before 163 [-742..128] | 82 [-228..511] | -701 [-883..-13]; after 746 [-742..128] | 560 [-228..511] | -168 [-883..-13]
  - 0.002 s: before 162 [-742..128] | 87 [-228..511] | -692 [-883..-14]; after 773 [-742..126] | 589 [-228..511] | -153 [-883..-13]
  - 0.005 s: before 175 [-743..128] | 108 [-229..510] | -687 [-883..-14]; after 807 [-742..125] | 603 [-228..511] | -127 [-881..-13]
  - 0.01 s: before 173 [-741..126] | 113 [-228..512] | -697 [-881..-13]; after 824 [-742..125] | 612 [-228..509] | -122 [-882..-12]
  - 0.02 s: before 158 [-739..129] | 112 [-224..514] | -698 [-879..-14]; after 798 [-741..124] | 617 [-229..507] | -142 [-884..-12]
  - 0.05 s: before 82 [-734..129] | 127 [-227..514] | -706 [-872..-23]; after 804 [-743..126] | 615 [-232..503] | -184 [-885..-8]
  - 0.1 s: before 56 [-734..125] | 170 [-234..509] | -707 [-879..-20]; after 800 [-744..127] | 595 [-229..505] | -190 [-884..-15]
  - 0.2 s: before 34 [-734..114] | 207 [-235..517] | -645 [-875..-30]; after 835 [-743..122] | 599 [-231..500] | -201 [-887..-20]
  - 0.5 s: before 29 [-752..110] | 195 [-256..501] | -648 [-911..-29]; after 757 [-770..117] | 581 [-224..498] | -174 [-930..-11]
  - 1 s: before 29 [-796..116] | 207 [-269..545] | -642 [-936..-2]; after 807 [-725..135] | 594 [-228..522] | -151 [-951..-8]
  - 2 s: before 13 [-819..100] | 223 [-288..529] | -586 [-991..29]; after 868 [-750..139] | 600 [-235..516] | -149 [-995..-28]
  - 5 s: before -63 [-828..59] | 241 [-293..545] | -627 [-1020..-12]; after 761 [-791..94] | 680 [-286..526] | -165 [-974..-14]
  - 10 s: before -52 [-799..73] | 246 [-258..544] | -643 [-1036..25]; after 735 [-766..102] | 703 [-285..547] | -133 [-1028..8]
  - 20 s: before -16 [-842..-12] | 193 [-333..532] | -648 [-1024..60]; after 707 [-760..123] | 696 [-179..568] | -177 [-1078..21]
  - 30 s: before -27 [-869..-6] | 267 [-258..495] | -688 [-972..62]; after 693 [-842..151] | 736 [-193..549] | -164 [-1113..-55]
  - 60 s: before -2 [-812..162] | 338 [-245..582] | -741 [-906..-16]; after -157 [-778..134] | 449 [-236..541] | -681 [-788..20]
  - 120 s: before 95 [-701..264] | 255 [-299..557] | -710 [-825..76]; after -44 [-815..142] | 259 [-138..641] | -852 [-826..-23]
  - 300 s: before -488 [-585..306] | 170 [-504..639] | -639 [-825..-50]; after -15 [-783..287] | 382 [-204..604] | -1053 [-672..93]
  - 600 s: before 34 [-881..189] | 273 [-209..681] | -493 [-772..131]; after -109 [-697..106] | 484 [-410..501] | -879 [-825..60]
  - 1800 s: before -77 [-747..203] | 235 [-272..574] | -504 [-936..31]; after -315 [-698..79] | 428 [-420..470] | -806 [-770..239]
- line_60s_turn: just before 1,816/2,997/187 | 1,959/3,125/145 | 2,064/2,717/196; since, with 0.0105/0.976/8.43 | 0.0094/0.518/6.47 | 0.0113/0.894/8.21; since, against 0.00571/0.587/7.27 | 0.00499/0.544/6.72 | 0.00673/0.661/7.72
  - 0.0001 s: before -1203 [-357..194] | -1182 [-221..209] | -681 [-83..331]; after 3903 [-357..194] | 4419 [-221..207] | 4049 [-85..331]
  - 0.0002 s: before -1187 [-357..194] | -1180 [-221..207] | -665 [-83..331]; after 3881 [-357..194] | 4393 [-221..207] | 4039 [-85..329]
  - 0.0005 s: before -1158 [-357..194] | -1154 [-221..207] | -655 [-83..331]; after 3847 [-357..194] | 4373 [-221..213] | 4003 [-85..329]
  - 0.001 s: before -1102 [-357..196] | -1114 [-221..203] | -616 [-83..331]; after 3779 [-357..194] | 4265 [-221..211] | 3935 [-85..329]
  - 0.002 s: before -1077 [-357..196] | -1008 [-219..209] | -583 [-83..329]; after 3593 [-357..196] | 4085 [-221..221] | 3838 [-81..329]
  - 0.005 s: before -886 [-357..200] | -801 [-213..207] | -499 [-77..324]; after 3129 [-353..200] | 3624 [-217..223] | 3514 [-89..329]
  - 0.01 s: before -811 [-355..202] | -647 [-223..207] | -404 [-67..324]; after 2560 [-353..200] | 3118 [-217..215] | 2933 [-91..330]
  - 0.02 s: before -682 [-354..208] | -644 [-228..213] | -347 [-60..334]; after 2058 [-363..198] | 2574 [-219..237] | 2306 [-89..320]
  - 0.05 s: before -613 [-346..220] | -665 [-216..197] | -407 [-66..352]; after 1521 [-361..224] | 2087 [-229..235] | 1920 [-111..309]
  - 0.1 s: before -609 [-347..220] | -720 [-220..221] | -512 [-76..345]; after 1343 [-369..237] | 1887 [-238..257] | 1699 [-103..317]
  - 0.2 s: before -526 [-356..260] | -618 [-208..222] | -393 [-43..327]; after 1087 [-377..283] | 1619 [-202..276] | 1625 [-99..299]
  - 0.5 s: before -443 [-366..259] | -596 [-178..240] | -356 [-64..309]; after 872 [-374..231] | 1168 [-157..322] | 1332 [-56..301]
  - 1 s: before -417 [-334..228] | -480 [-194..197] | -335 [-184..306]; after 555 [-388..232] | 780 [-180..308] | 984 [-139..323]
  - 2 s: before -215 [-327..139] | -212 [-150..276] | -140 [-114..310]; after 262 [-325..236] | 240 [-181..251] | 714 [-166..270]
  - 5 s: before -217 [-337..184] | -118 [-112..102] | -109 [-161..290]; after 230 [-341..212] | 9 [-211..344] | 418 [-118..359]
  - 10 s: before -218 [-346..242] | -61 [-170..240] | -174 [-281..341]; after -56 [-411..250] | 76 [-183..151] | 308 [-122..300]
  - 20 s: before -156 [-379..191] | -78 [-227..195] | -48 [-253..425]; after 128 [-368..312] | -194 [-257..118] | 8 [-56..295]
  - 30 s: before 29 [-361..118] | -98 [-185..300] | 134 [-57..485]; after -105 [-418..177] | -2 [-243..162] | 143 [-98..316]
  - 60 s: before 14 [-469..280] | 22 [-274..227] | 408 [-113..443]; after -3948 [-433..224] | -4356 [-179..201] | -3906 [-101..249]
  - 120 s: before -106 [-383..308] | -93 [-129..193] | -155 [-81..265]; after 211 [-391..267] | 146 [-252..383] | 168 [-211..332]
  - 300 s: before -4 [-290..136] | 51 [-233..229] | -87 [-108..313]; after 132 [-307..186] | -134 [-295..256] | 69 [-174..413]
  - 600 s: before 121 [-489..142] | 61 [-83..181] | -5 [-251..308]; after 31 [-579..275] | -110 [-300..184] | 177 [-148..495]
  - 1800 s: before 32 [-355..161] | -9 [-160..159] | 16 [-194..294]; after -18 [-402..443] | -36 [-239..261] | -115 [-147..390]
- flow_300s_side: just before 2,513/2,428/59 | 2,666/2,525/38 | 1,750/3,180/47; since, with 3.21/104/410 | 7.6/159/550 | 3.98/104/484; since, against 5.76/133/555 | 6.78/126/557 | 6.64/169/577
  - 0.0001 s: before 83 [-1284..252] | 139 [-486..1164] | -1435 [-1717..372]; after 332 [-1284..252] | 308 [-486..1164] | -1210 [-1717..372]
  - 0.0002 s: before 83 [-1284..252] | 139 [-486..1164] | -1435 [-1717..372]; after 342 [-1284..252] | 314 [-486..1164] | -1209 [-1717..372]
  - 0.0005 s: before 80 [-1284..252] | 138 [-486..1164] | -1436 [-1717..372]; after 353 [-1284..252] | 323 [-486..1164] | -1194 [-1717..372]
  - 0.001 s: before 81 [-1284..252] | 140 [-486..1164] | -1436 [-1717..372]; after 359 [-1284..252] | 344 [-486..1164] | -1182 [-1717..372]
  - 0.002 s: before 77 [-1284..252] | 140 [-486..1164] | -1432 [-1717..372]; after 372 [-1284..252] | 358 [-486..1164] | -1177 [-1717..372]
  - 0.005 s: before 81 [-1284..252] | 129 [-486..1166] | -1441 [-1717..376]; after 378 [-1283..252] | 364 [-485..1163] | -1152 [-1717..373]
  - 0.01 s: before 85 [-1284..252] | 132 [-484..1166] | -1447 [-1717..377]; after 368 [-1283..252] | 373 [-485..1161] | -1178 [-1717..373]
  - 0.02 s: before 77 [-1284..252] | 114 [-483..1160] | -1453 [-1715..377]; after 370 [-1282..252] | 377 [-485..1162] | -1181 [-1717..373]
  - 0.05 s: before 41 [-1284..253] | 78 [-486..1161] | -1470 [-1715..377]; after 375 [-1283..257] | 377 [-485..1163] | -1190 [-1717..375]
  - 0.1 s: before 1 [-1281..253] | 73 [-491..1158] | -1469 [-1717..376]; after 374 [-1283..254] | 377 [-483..1163] | -1183 [-1717..374]
  - 0.2 s: before -22 [-1278..251] | 76 [-492..1146] | -1420 [-1712..385]; after 383 [-1273..249] | 373 [-481..1154] | -1179 [-1721..364]
  - 0.5 s: before -43 [-1266..254] | 100 [-491..1151] | -1411 [-1707..393]; after 368 [-1275..246] | 356 [-481..1157] | -1165 [-1731..368]
  - 1 s: before -78 [-1266..243] | 122 [-478..1159] | -1394 [-1720..402]; after 383 [-1302..244] | 359 [-485..1173] | -1128 [-1737..370]
  - 2 s: before -68 [-1286..252] | 152 [-469..1126] | -1346 [-1741..399]; after 360 [-1304..236] | 382 [-500..1156] | -1150 [-1730..356]
  - 5 s: before -6 [-1308..304] | 139 [-448..1140] | -1380 [-1791..368]; after 317 [-1317..265] | 385 [-522..1143] | -1146 [-1761..363]
  - 10 s: before -38 [-1271..341] | 118 [-492..1076] | -1351 [-1783..407]; after 363 [-1353..303] | 390 [-490..1152] | -1212 [-1778..305]
  - 20 s: before -115 [-1259..363] | 247 [-550..1088] | -1360 [-1725..408]; after 285 [-1452..298] | 455 [-472..1102] | -1245 [-1759..349]
  - 30 s: before -110 [-1283..354] | 318 [-627..1061] | -1410 [-1661..406]; after 224 [-1422..399] | 570 [-453..1114] | -1245 [-1836..320]
  - 60 s: before -125 [-1286..399] | 324 [-529..994] | -1371 [-1623..371]; after 178 [-1358..351] | 535 [-561..986] | -1234 [-1923..307]
  - 120 s: before -283 [-1137..413] | 251 [-609..1020] | -1348 [-1554..265]; after 209 [-1478..341] | 367 [-485..1125] | -1226 [-1814..375]
  - 300 s: before -189 [-1133..288] | 132 [-672..806] | -1321 [-1725..354]; after -119 [-1353..366] | 801 [-520..1036] | -1649 [-1704..419]
  - 600 s: before -124 [-1208..390] | 120 [-575..738] | -1540 [-1617..250]; after -511 [-1255..367] | 575 [-428..843] | -1725 [-1634..523]
  - 1800 s: before -658 [-1204..183] | 534 [-760..688] | -1462 [-1677..383]; after -839 [-1288..348] | 890 [-768..954] | -1661 [-1581..288]
- flow_300s_turn: just before 1,899/3,098/3 | 1,988/3,236/5 | 2,151/2,823/3; since, with 0.0109/1.18/11.8 | 0.0101/0.666/9.36 | 0.0122/0.999/11.1; since, against 0.0059/0.728/9.08 | 0.00506/0.588/7.79 | 0.00719/0.796/8.95
  - 0.0001 s: before -1219 [-689..251] | -1258 [-370..147] | -702 [-299..405]; after 3955 [-689..251] | 4463 [-370..151] | 4123 [-299..405]
  - 0.0002 s: before -1205 [-689..251] | -1256 [-370..147] | -686 [-299..405]; after 3935 [-689..252] | 4445 [-370..151] | 4115 [-299..405]
  - 0.0005 s: before -1175 [-689..251] | -1236 [-370..145] | -678 [-299..405]; after 3905 [-689..252] | 4407 [-368..151] | 4083 [-299..405]
  - 0.001 s: before -1135 [-689..251] | -1176 [-370..141] | -636 [-295..405]; after 3845 [-689..252] | 4315 [-368..155] | 4009 [-299..407]
  - 0.002 s: before -1111 [-691..251] | -1064 [-370..141] | -600 [-291..405]; after 3658 [-689..254] | 4137 [-362..159] | 3911 [-299..405]
  - 0.005 s: before -915 [-691..252] | -854 [-362..141] | -516 [-293..405]; after 3206 [-687..255] | 3680 [-360..155] | 3593 [-299..405]
  - 0.01 s: before -821 [-691..251] | -682 [-364..143] | -422 [-299..405]; after 2622 [-687..257] | 3169 [-360..155] | 2995 [-289..405]
  - 0.02 s: before -673 [-693..246] | -692 [-366..143] | -354 [-299..407]; after 2122 [-689..261] | 2641 [-374..159] | 2379 [-289..407]
  - 0.05 s: before -591 [-701..260] | -714 [-347..127] | -390 [-293..401]; after 1574 [-691..265] | 2171 [-362..185] | 1993 [-297..401]
  - 0.1 s: before -593 [-707..284] | -746 [-347..168] | -414 [-287..407]; after 1394 [-703..271] | 1985 [-348..180] | 1799 [-287..403]
  - 0.2 s: before -519 [-707..294] | -584 [-329..152] | -333 [-263..389]; after 1150 [-709..265] | 1649 [-372..172] | 1710 [-313..419]
  - 0.5 s: before -388 [-730..283] | -484 [-313..156] | -279 [-271..385]; after 956 [-697..235] | 1227 [-404..162] | 1379 [-313..441]
  - 1 s: before -339 [-661..234] | -414 [-393..103] | -247 [-269..391]; after 602 [-717..183] | 811 [-436..133] | 999 [-283..421]
  - 2 s: before -323 [-632..217] | -327 [-382..184] | 12 [-266..375]; after 342 [-657..189] | 317 [-402..138] | 719 [-361..404]
  - 5 s: before -1 [-631..329] | -231 [-368..209] | -125 [-214..459]; after 223 [-676..190] | -35 [-345..86] | 497 [-315..336]
  - 10 s: before -4 [-443..166] | -267 [-257..267] | -55 [-188..419]; after 71 [-719..211] | 31 [-362..63] | 215 [-70..305]
  - 20 s: before 35 [-592..210] | -122 [-428..211] | 68 [-84..441]; after 285 [-671..142] | -172 [-237..144] | 73 [-148..352]
  - 30 s: before 198 [-662..237] | -79 [-347..200] | -160 [-117..308]; after -11 [-718..173] | -156 [-343..153] | 180 [-161..310]
  - 60 s: before 64 [-280..236] | 31 [-401..200] | 199 [-63..313]; after -95 [-587..156] | -39 [-531..287] | -128 [-155..364]
  - 120 s: before 133 [-367..206] | -283 [-338..236] | -107 [-130..374]; after 67 [-603..177] | 1 [-395..201] | -117 [-93..301]
  - 300 s: before 79 [-315..267] | -209 [-354..238] | -75 [-169..401]; after -3997 [-466..55] | -4465 [-300..248] | -4100 [-125..347]
  - 600 s: before 50 [-594..145] | -23 [-378..266] | -264 [-164..660]; after -14 [-454..197] | 103 [-405..173] | 22 [-119..269]
  - 1800 s: before -147 [-469..278] | -369 [-226..197] | -228 [-284..325]; after -229 [-509..60] | 109 [-316..238] | 117 [-146..376]

## OWED (what is still to be copied into this file so that no other file is read for a result)

- The whole tables of the thirty-fifth to thirty-seventh sessions that an entry above names by its lines only: S-06 (the step-line tables of the three trade days), D-01 (every first-depth and second-depth group of the six pairs), H-02, H-04, H-05, H-07 and H-13 (the downs and the other marks beside the ups given), X-05. Their stored tables are in the daily files' `afterwards/` folders; the figures are copied here from those tables, not from the decisions file's prose.
- The sessions of the decisions file before the thirty-fifth: read for findings and open questions, entered under their jobs (section 9).
- A check that fails when a finding recorded in the decisions file names no entry of this file.
- This file read into the graph, so the text built for a research task comes from it.
