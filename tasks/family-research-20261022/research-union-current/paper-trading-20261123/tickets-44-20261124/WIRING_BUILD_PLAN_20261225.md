# THE WIRING BUILD PLAN (2026-12-25, forty-first session): what is built from the plan page, in what order, by whom

HIS GO: "Go with your recommendations on all six" (the plan page `research-union-current/THE_PLAN_PAGE_20261225.md`, section 4; the record:
`ROOT_GAMEPLAN_DECISIONS.md`, "## Forty-first session", "HIS ANSWER TO THE PLAN PAGE"). THE GO IS TO BUILD. NO RUN OF ANY KIND IS IN IT: no run
of the rules, the stretch, the deciders or on paper; every check a builder runs reads stored rows through the checks' own fixtures, as the checks
of these programs do today, and no builder starts `paper_from_rows`, `feed_rows`, a trial or a run. Trade day 2023-10-18 is never fetched or
opened. PROVISIONAL AND GROSS: no fee, fill, slippage or other cost enters anything built here.

THIS PLAN IS READ BY A REVIEWER BEFORE ANY BUILDER STARTS (it touches what a decider is handed at a tick). Where the code stands today, with file
and line: scout 991's report (`scout-20261124/SCOUT_RUN_991_THE_TRADING_PATH_AS_THE_CODE_HAS_IT_TODAY.md`). All of it is on Markets `a46a1c1` and
the platform's `43bd591`.

## What holds for every job

- NOTHING KNOWN ONLY AFTERWARDS IS HANDED TO A DECIDER. Everything carried to a tick is made from ticks at or before it (received time first, the
  tape position breaking a tie). A piece reads only columns the known-at table places in a packet (`tools/kgraph/known_at.py`, `IN_PACKET`);
  `closing_options.register` goes on refusing a read that begins `after.`; `AtTick.__post_init__` goes on refusing an opening tick later than
  the tick. Each new carried thing gets a check that it cannot hold a later tick.
- NO FIXED COUNT of ticks, tape trades or seconds is a start, a hold or an exit in anything built (the 20 and the 60 seconds of the two lines
  are the lines' own formulas). No cut-off figure on a line.
- NOTHING IS RANKED AND NOTHING IS LEFT OUT: every piece's saying is read and journaled at every tick it is asked; the picking is one named
  function, chosen by name, and the function in force before (`picking_as_run_9c738b13`) stays as it is.
- A NEW PIECE'S CLAIM IS REGISTERED WITH ITS MECHANISM BEFORE ANY OUTCOME IS SEEN (`closing_pieces.py`, the `register-claims` path), as the
  pieces before it were. A builder writes the claim lines as data in its working copy and does NOT write into the real graph.
- THE DIPOLE AND THE EXHAUSTION ARE THE STORED LINES (`calc-research_columns.dipole_60s`, `.exhaustion_20s`); nothing of `crypto_ng/` is
  imported or copied beyond what the standing rules allow, and no new line is made under those names.
- Test first: each job starts from a check that fails for the thing owed, on real stored rows (zero synthetic data), and a check is never made
  to pass by asserting less.

## JOB A (Markets; builder): what the decider is carried and handed at a start and during a hold (the plan page's wiring items 1, 2, 3; his answers 2 and 3)

Files: `tools/decider/row_deciders.py`, `tools/decider/closing_options.py`, `tools/decider/closing_pieces.py`, their check files
(`tests/agent_program/test_closing_options.py`, `test_closing_pieces_register_claims.py`, `test_feed_rows.py` where it names them).

A1. CARRIED TO THE TICK (item 1). The driver keeps, for every open trade (rule, trade id): the tick it opened at and the tick before it, the
    count of the walk's ticks since the opening tick, the journal's signal rows written at this tick, and the signs the 20-second line has had
    at any tick from the opening tick to this one. `_read` passes them into `AtTick` (`opened_tick`, `opened_before_tick`, `ticks_held`,
    `signals_now`, `line_signs_since_opening`: the fields exist and are None today). The opening tick of a trade is the tick its opening signal
    was journaled at (a timer signal: the last row before it, as `ask` already marks). Pieces 17, 19, 21, 22 and 23 then say what they read
    in place of "it is not carried".
A2. THE REGISTERS HANDED AT A START (item 2). `Decider.ask` reads, at the signal's tick, every entry piece of `closing_pieces`
    (`read_by_kind(state, "entry", rules=True, thirteen=False)`, with an `AtTick` built for the start tick) and writes every reading into the
    `decider reading` row and the driver's signals record. A READING, BEFORE ANY PICKING: the take or skip itself stays the program's
    (`decider_v2.decide`) in this job; which starts send an order is job D's.
A3. THE REGISTERS HANDED DURING A HOLD (item 2). `_read` reads, beside the 13 of `closing_options.read_all`, every piece and every rule entry
    (`closing_pieces.read_pieces(state, rules=True)`); `hold` and `hold_readings` carry them in the answer's options, the holds record and the
    readings handed to the platform, each with its saying, reason, columns read and reading. The 13 keep their order and their words.
A4. TWO EXIT PIECES NOT IN A REGISTER TODAY (item 3), each registered in `PIECES` with its claim: `hump_of_the_line_has_ended` (close where
    the hump of the 20-second line that was under way at the trade's opening tick has ended: read from the carried signs of the line, a sign
    change or a zero since the opening) and `hold_state_has_ended` (close where the hold state of piece 16, the line with the trade while the
    dipole is against it, has been seen at a tick since the opening and does not hold at this tick: the driver carries "the hold state has been
    seen since the opening" to the tick, a new field of `AtTick` made the same way as the signs). Both are the ends N-20 counted to
    (`hump_end`, `hold_state_end`); their record text names N-20 (g) and sets no count.
A5. THE PICKING FOR THE FIRST PAPER TEST (his answer 2). A second picking function in `closing_options.py`, beside the first and chosen by
    name: close when the exit state says close (`line_against_the_trade_once_the_dipole_is_with`, piece 16's exit, X-04) OR the give-back says
    close; every other option is "not picked" with its saying kept. Its name is written into the answer and the holds record as the picking in
    force is today. The run program takes the picking's name as an option; its default stays the picking of run 9c738b13.
A6. THE OTHER SIDE OF A START THAT LEANS AGAINST (his answer 3). Entry pieces registered with their claims: the other side of CL06's start,
    of CL15's start and of the stored program's start (up where the start is a sell, down where it is a buy; "no reading" at a tick with no
    such start). For CL06 and CL15 the start is the rule's own opening signal among the signals at the tick. FOR THE PROGRAM'S OWN STARTS the
    known-at table keeps the program's trades `out` of a packet: the piece is registered and says "no reading: the program's own trades are
    kept out of a packet by the known-at table" until that entry is changed, which is put to Greg first and is not part of this job.
HAND-BACK: its commits one a point, the checks run with their last lines and peaks, and for A1 to A4 the proof on real stored rows that no carried
thing holds a tick later than the one it is read at.

## JOB B (Markets; builder): the size traded and the trades counted in the last 20 seconds, at every tick (wiring item 4; H-17)

A new per-tick layer beside the rows, made at the tick from the tape through the rows gate like the research columns
(`root/research_columns.py` is the model; the builder says in its first hand-back where the 20-second line's bought and sold are made and
proposes the layer's writer before writing it): `size_bought_20s`, `size_sold_20s`, `size_traded_20s` (bought plus sold: the figure H-17 found
the "tape speed" to be) and `trades_20s` (the count of tape trades in the same 20 seconds: the piece H-17 names as not yet laid), each read
STRICTLY at the tick (the trades received at or before the tick's own place on the tape, within the 20 seconds before its nanosecond: never a
later place of the same nanosecond). Checked against the stored 20-second line's own bought and sold at every tick of a stretch, and against the
strict figures of N-20's starts files at every program start (the 11 | 11 | 9 starts where the stored word differs are the test). ITS KNOWN-AT
ENTRY (kind `tick`) is proposed in the hand-back, not written into `known_at.py` (builder 1010 holds that file; the main session places it).
THE PLACING AMONG A KIND'S STARTS SO FAR (few, middle, many) is NOT a column: it is made by the driver in job D, from this column and the starts
it has seen so far. THE FULL RUN over the three trade days and the placing in the daily files are the main session's, after a reviewer reads
the writer; the builder runs it on a stretch only.

## JOB C (Markets; builder, small): `paper_from_rows.py` (wiring items 7 and 9; his answers 4 and 5)

C1. WITHOUT A GO FILE IT REFUSES EVERY ROW: `MAX_WITHOUT_GO` and `--first N` without `--go` are taken out; the refusal says a go file of the
    main session, on Greg's word, is needed. The same in `feed_rows.py` (`MAX_WITHOUT_GO = 50`, line 632) where it runs rows through the
    platform's session. A check that used the 50 rows is given a go file of the checks' own making, marked as a check's, read by the same
    `read_go`; it is not made to pass by asserting less.
C2. TRADE DAY 2023-10-18 IS REFUSED IN ITS OWN CODE, before any path is built or folder made, in both programs, with or without a go file
    (the refusal names the standing rule; lifting it is his word and a code change, never an argument).
C3. CL01 AND CL02: the run's header, its summary and its README line say plainly that a run from stored rows is a run of 30 rules, not 32
    (they arm on the orders at a best level a tick moved; no stored column holds those order numbers); no column is built.

## JOB D (Markets; builder; AFTER JOB A IS IN, and after B for the size): every start laid beside every exit, and which starts send an order (his answer 1; wiring item 8)

D1. THE LAID LINES. For every start the walk sees at a tick, of every kind it can see at its tick (each rule's own opening signal as the engine
    journals it; the first and the second step of a trade leg, a bid run and an ask run and a hump begun on a trade, from the fact layers the
    feed hands at the tick; the other sides of job A6), the driver keeps a laid trade from THE END OF THE START'S OWN EVENT (the origin) and, at
    every later tick, reads every exit piece for it; at the FIRST tick each exit piece says close it writes one paper result line to the
    journal: the kind, the direction, the origin, the exit piece, the exit tick, and the best bid's and the best ask's change from the origin
    in price steps. No order is sent for a laid line. A laid trade open at the end of the stretch says so, each exit its own line. THE CHECK:
    on a stretch of a research trade day the laid lines' exit ticks and results for the exit state, the end of the hold state and the end of
    the hump equal the stored `afterwards/ends-20261225/starts/` lines of the same starts (read by the CHECK only, never by the driver).
    NOT LAID IN THIS JOB AND SAID IN THE RUN'S HEADER: the stored program's own starts and a hump begun with no trade (the program's trades
    are `out` of a packet; a hump with no trade is read at the first tick after its moment), each with its reason.
D2. WHICH STARTS SEND AN ORDER. The run program takes the list of rules whose starts send an order (the first paper test: CL14 and CL17);
    every other rule's orders are switched off by the platform's own switch (`answers_off`), its signals journaled and laid all the same. For
    a rule in the list the start is taken where the packet can be read at its tick (the cannot-read skip stays); the second decider's seven
    conditions are read and journaled as the pieces they are and do not skip a start of the list. This is a new named program beside
    `decider_v2` (which stays as it is), its claim registered before any outcome.
D3. THE SIZE TRADED PLACED AMONG THE KIND'S OWN STARTS SO FAR (few, middle, many by thirds of the starts seen so far on the trade day, the
    current one placed among them; known at the start tick) carried to the tick as the reading of ST-01's piece, from job B's column.
D4. THE BOOK IN THE ROW FEED'S PACKET (item 8). Today the packet built from stored rows carries the first level only
    (`row_deciders.py:94-96`). The builder lists what the platform's own question state carries (the levels, the MBO window:
    `paper_platform/session.py`, `_state_at`) against what the stored rows and the book pictures hold at the tick, and hands the same levels
    from the stored rows where they are stored at the tick; what cannot be handed from stored rows is said in the run's header, not invented.

## JOB E (the platform, on `43bd591`; builder; with tickets 50 and 42): wiring items 5 and 6

E1. THE HOLD QUESTION CARRIES EVERY OPTION'S READING (item 5; ticket 50's open line): the platform's hold-call question and its journal row
    hold the readings the decider's side hands it (`hold_readings`), every one, not only `rule_close` and `give_back`.
E2. THE STATE-HASH FAULT (item 6; ticket 42): the question's state is hashed without the platform's two exclusions
    (Markets `tools/kgraph/signal_packet.py:265-267`), so every question of the first trial was refused and the mailbox path still refuses:
    the hash is made as the platform makes it, proved on the kept journal of the first trial.
E3. TICKET 42's GATE IN A PACED RUN AND THE PATH THAT CARRIES AN ANSWER FROM A SESSION TO A RUN ON A RUNNER, as its page says, BUILT AND
    CHECKED WITHOUT A RUN: its real paced run, its token and the Pushover keys are his.

## The order, and who reads what

1. A reviewer reads THIS PLAN (one read; its points are mended here before a builder starts).
2. Jobs A, B and C side by side (three builders; never more than four agents at once), each in its own working copy on Markets `a46a1c1`
   plus what has been brought in by then. Job A's and job B's diffs are read by a reviewer (what is known at a tick); job C's by the main
   session's own run of its checks and a reviewer's short read.
3. Job D on top of A (and B), read by a reviewer; job E on the platform, read by a reviewer.
4. Every run audited; the main session runs every check file that names a changed program on the tip before anything is pushed; the boxes of
   tickets 50 and 42 are marked only by what their pages say shows them done. THEN, AND ONLY ON HIS GO: the first paper test.
