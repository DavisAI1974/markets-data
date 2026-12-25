# THE PLAN PAGE, PUT TO GREG BEFORE ANY WIRING IS BUILT (2026-12-25, forty-first session)

PROVISIONAL AND GROSS. Each trade day its own (2023-10-02; 2023-10-03; 2023-10-17). Nothing here gates and nothing is ranked: every piece is offered
to the deciders and tested in paper trades; the counts are each piece's record. The results themselves are in ONE place and are not written twice:
`ALL_RESEARCH_IN_ONE_PLACE.md`, N-20 (g) with its corrections and (h), H-16, H-17, X-04, S-18. Nothing is built and nothing is run from this page
until he answers it; no run of any kind without his go.

## 1. THE PLAN: ONE TRADE FROM ITS START TO ITS END, EVERY PART A STATE OR A STEP OF THE DATA KNOWN AT ITS TICK (no count of ticks, trades or seconds)

- START (41 kinds, all offered): each of the 32 rules' own starts, the stored program's starts, the first and the second step of a trade leg, of a
  bid run and of an ask run, a hump of the 20-second line begun on a trade and begun with no trade. A trade is counted from THE END OF THE START'S
  OWN EVENT. Their record (N-20 g; with the trade / no change / against it, both quotes, to the exit state):
  CL14 up 1,258/902/840; 1,301/846/691; 993/702/649, down 1,323/746/576; 1,301/1,035/767; 1,285/567/504. CL17 up 247/167/175; 228/94/129;
  406/223/248, down 440/219/185; 297/232/240; 490/175/201. THESE TWO ARE WITH THE TRADE AT EVERY END, BOTH DIRECTIONS, ALL THREE TRADE DAYS, with
  overlap taken out, beyond every moved-along set of the guard (the 12 lines at the exit state, its beginning and the end of the hold state are the
  cleaner evidence; a move's or a hump's own end is not like for like with the guard). With the trade at several ends: CL04, CL05, CL07, CL09, CL03, CL08, CL13, the second
  step of a trade leg, a hump begun on a trade. AGAINST the trade at several ends: CL06, CL15 and the stored program's own starts (as S-18 found).
- DIRECTION: the start's own side. Beside it, offered: the larger size at the best quote against the quote's next change (piece 12), the quote
  run's direction (pieces 13, 14).
- HOLD, read tick by tick: the hold state (the 20-second line with the trade while the dipole is against it: stay; piece 16), the side of the line
  and of the dipole at the start (N-03; pieces 19, 22, 23), the size traded in the last 20 seconds placed among the trade day's so far (ST-01, the
  strict figure of H-17), whether the line has crossed zero since the start (piece 21). FOUND IN PRICE ON CL14 AND CL17 (point 5): to the end of
  the hold state the dipole's side just before the start splits the ups: dipole on the OTHER side, CL14 up 733/432/415; 841/401/302; 526/264/292
  (with on all three); dipole on the trade's OWN side 567/232/578; 643/237/364; 422/167/637 (against on two of the three).
- EXIT, each its own end, all offered: the exit state (the line back against the trade once the dipole is with it: X-04, piece 16), the end of the
  hold state, the end of the hump, the move's first step back (the 13's O4 and O5), the rule's own close (O1), the give-back (O2), the end of the
  stretch. WHAT THE LENGTH SAYS (N-20 g): to the exit state, the shortest third of CL14's trades mostly ends with no change, the middle third
  (about 17 to 60 seconds on 2023-10-02) holds most of the lean, the longest third goes either way for ups: a length is a result known afterwards,
  never a rule; which exit a trade is ended at is the deciders' pick and the paper trades' test.
- NOT A PLAN YET: how the decider picks (his); the skip criteria (his); what a trade gains in size (the tables count one step, two to four, five
  and more; not read here).

## 2. WHAT STANDS BEHIND IT AND WHAT IS STILL OWED TO IT

- THE TABLES (N-20 a, b): made by builder 993, every cell counted again by reviewer 1002 from the stored rows: none differs. Placed in the daily files.
- WHAT CL14 AND CL17 ARE AT THEIR TICK (point 4): made and counted again by reviewer 1007 (2,034,610 cells, none differs). CL14 is a start AGAINST
  a quote run's latest step and WITH the side of the trade that has just printed at it (a buy when the best offer has been stepping down and the
  first buy prints at its latest level), decided at the last row of that exchange event, the larger size on the trade's side for most of its
  starts. CL17 is a print with no side taken WITH the side of the quote it traded at, most often a quote that had last stepped against that side.
  They never stand on the same tick. The rules that go WITH a move's steps (CL06: both quotes stepped the same way; CL15: the return after one
  step back) are the ones that lean AGAINST the trade.
- THE CELLS ON EVERY START (point 5): reviewer 1007 read the code and said the run may be made as it stands; the run was made ONCE (380 seconds,
  peak 1,796 MB, 142 files); every cell counted again by the reviewer: 196,759,260 cells, NONE DIFFERS; PLACED in the daily files of the three
  research trade days at 2026-12-25T18:04:29Z. WHAT IT SHOWS FOR CL14 AND CL17: to the exit state and to the hump's end the cells of N-03, ST-01,
  ST-03 and the larger size DO NOT PICK OUT A BETTER GROUP (the starts taken by cells go as the whole does); to the end of the hold state the
  dipole's side before the start splits the ups (section 1, HOLD). FOR THE PROGRAM'S OWN STARTS the cells with a lean on both other trade days
  lean mostly AGAINST the program's direction. The other 38 kinds' cells and the lengths are not read yet. Entered: N-20 (h).
- THE DIGEST BEHIND SECTION 1 (N-20 g): every count and total counted again by reviewer 1007, none differs; six sentences of it corrected and the
  reading of the guard given its cautions (N-20 "(g) CORRECTED").
- STILL OWED: the reviewer's fifteen wording points on the program (none is a wrong figure); N-20 (d) and (e), the pieces that read at a fixed tick
  read again where the data says; the size of a change; the known-at entries for the layers that have none (ticket 44, proposed again on the safe
  side, read by a reviewer before anything is placed).

## 3. THE WIRING LIST: WHERE THE CODE STANDS TODAY (scout 991's report, with file and line) AND WHAT WOULD BE BUILT, IN THIS ORDER

1. THE OPENING TICK, THE TICKS HELD, THE SIGNALS NOW AND THE LINES' SIGNS SINCE THE OPENING, CARRIED TO THE DECIDER. Today the run program builds
   what a decider reads at a tick without them (`row_deciders.py:316-322`), so pieces 17, 19, 21, 22 and 23 answer "it is not carried".
2. THE PIECES AND THE RULES REGISTERS HANDED TO THE DECIDER AT A START AND DURING A HOLD. Today `closing_pieces.py` is read by no running module
   (its checks only); at a start the decider is the fixed seven conditions of `decider_v2.py`, which reads no register; during a hold only the 13
   of `closing_options.py` are read, and the picking in force closes on the give-back alone (as run 9c738b13).
3. THE ENDS OF N-20 AS PIECES AT THE TICK. The exit state and the hold state are pieces already (16); the move's first step back is O4. NOT in a
   register: the end of the hump of the 20-second line as an exit, the end of the hold state as an exit.
4. A COLUMN, AT EVERY TICK, FOR THE SIZE TRADED IN THE LAST 20 SECONDS PLACED AMONG THE TRADE DAY'S SO FAR (H-17: the strict one), and a count of
   trades in the same 20 seconds as its own piece. Today no stored column holds either at its tick (piece 28 says so).
5. THE PLATFORM'S QUESTION DURING A HOLD carries only `rule_close` and `give_back` (ticket 50's page): every option's reading goes into the
   question, a change on the platform's side.
6. THE STATE-HASH FAULT (ticket 42): the question's state is hashed without the platform's two exclusions (`signal_packet.py:265-267`), so every
   question of the first trial was refused, and it is still so on ticket 42's mailbox path.
7. `paper_from_rows.py`: no refusal of trade day 2023-10-18 in its own code, and up to 50 rows of a stretch run with no go file.
8. THE ROW FEED'S BOOK: the packet built from stored rows carries the first level of the book only (`row_deciders.py:94-96`); the platform's own
   question carries the levels and the MBO window.
9. CL01 AND CL02 CANNOT ARM FROM STORED ROWS: they arm on the orders at a best level a tick moved, and no stored column holds those order numbers;
   a run from stored rows is a run of 30 rules, not 32.
   CORRECTED 2026-12-25 BY REVIEWER 1012's READ, counted again by the main session: THIS IS TRUE OF `feed_rows.py` ALONE. `paper_from_rows.py` puts
   each stored row through the platform's own book, which makes the orders at a level: the kept run from stored rows `9c738b13` journaled 5 openings
   of CL01 and 12 of CL02. A PAPER RUN FROM STORED ROWS IS A RUN OF ALL 32 RULES; nothing is to be built for it.
10. AFTER THESE (step 4 of the order of the work): the record text of pieces 16 and 17 that still names the 50th to the 400th tick, read again
   where the data says.
THEN tickets 50 and 42 on the platform's `43bd591` (42's real paced run, its token and the Pushover keys are his).

## 4. PUT TO HIM, EACH WITH WHAT I WOULD DO

1. WHAT THE FIRST PAPER TEST SENDS ORDERS ON. I would: lay EVERY kind of start beside EVERY exit as its own paper result line in the journal (no
   order needed, so all 41 kinds and every end are tested at once and none is held back), and send ORDERS on the starts the record already calls:
   CL14 and CL17 first. The skip criteria stay his.
2. HOW AN ORDER'S TRADE IS ENDED (how the decider picks is his). The picking in force closes on the give-back alone (as run 9c738b13). I would
   close at THE EXIT STATE (X-04), the give-back beside it, every other exit's reading journaled at every tick of the hold.
3. A START WHOSE RECORD LEANS AGAINST THE TRADE (CL06, CL15, the stored program's own starts): I would also offer its OTHER SIDE as a piece of its
   own, its claim registered with its mechanism before any outcome is seen.
4. CL01 AND CL02 FROM STORED ROWS: I would say plainly that a run from stored rows is 30 rules and build no column now (the live platform arms
   them from the MBO messages itself).
   CORRECTED (as item 9 above): the premise was wrong for a paper run from stored rows, which is a run of all 32 rules. His answer to this point
   rested on it; the correction is put to him and nothing is built.
5. `paper_from_rows.py` WITH NO GO FILE: I would have it refuse every row (not 50), and refuse trade day 2023-10-18 in its own code.
6. HIS GO TO BUILD THE WIRING LIST in the order written (items 1 to 4 and 7 to 9 in Markets, each read by a reviewer where it touches what is
   known at a tick; items 5 and 6 on the platform with tickets 50 and 42). No run of any kind is in that go.

## 5. After his answer ("Go with your recommendations on all six"): the build plan, and what a reviewer's read of it sent back to him

THE BUILD PLAN: `paper-trading-20261123/tickets-44-20261124/WIRING_BUILD_PLAN_20261225.md` (read by reviewer 1012 before any builder started; its
16 mends are in). THREE THINGS GO BACK TO HIM, none of which stops the building: (1) the correction to point 4 above; (2) his answer 2 has two
readings, the exit state OR the give-back closes, or the exit state alone closes with the give-back's saying journaled: both are built as named
pickings and which one the first paper test uses is his; (3) for CL14 and CL17 the second decider's seven conditions are read and journaled and do
not skip a start: built as a named program beside the second decider, which one the first paper test uses is his. ALSO FOUND: the size traded in the
last 20 seconds is already a column at every tick (`calc-flow_peak`), strict, none of 2.5 million ticks differing from the line's own figure, so
wiring item 4 is only the COUNT of trades; the hold question already carries every further reading on the platform (wiring item 5 is built).
