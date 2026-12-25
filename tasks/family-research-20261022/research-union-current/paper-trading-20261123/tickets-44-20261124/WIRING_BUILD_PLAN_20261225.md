# THE WIRING BUILD PLAN (2026-12-25, forty-first session): what is built from the plan page, in what order, by whom

MENDED AFTER REVIEWER 1012's ONE READ (its hand-back word for word: `reviews-20261124/REVIEW_RUN_1012_TICKETS_50_42_THE_ONE_READ_OF_THE_WIRING_BUILD_PLAN.md`;
it said NO to the plan as first written, markets-data `6199283f`, and gave 16 mends; all 16 are in below, each marked [m1] to [m16]).

HIS GO: "Go with your recommendations on all six" (the plan page `research-union-current/THE_PLAN_PAGE_20261225.md`, section 4; the record:
`ROOT_GAMEPLAN_DECISIONS.md`, "## Forty-first session", "HIS ANSWER TO THE PLAN PAGE"). THE GO IS TO BUILD. NO RUN OF ANY KIND IS IN IT: no run
of the rules, the stretch, the deciders or on paper, and no builder starts `paper_from_rows`, `feed_rows`, a trial or a run. THE ONE BOUND [m16]:
a builder's CHECK may put AT MOST 50 STORED ROWS through the platform's session with a decider, as the checks of these programs do today, and
only through a check's own go file (job C1); nothing more is a builder's. Trade day 2023-10-18 is never fetched or opened. PROVISIONAL AND GROSS:
no fee, fill, slippage or other cost enters anything built here.

Where the code stands today, with file and line: scout 991's report (`scout-20261124/SCOUT_RUN_991_THE_TRADING_PATH_AS_THE_CODE_HAS_IT_TODAY.md`)
and reviewer 1012's hand-back. All of it is on Markets `a46a1c1` and the platform's `43bd591`.

## Three things that go back to Greg (none stops a builder: each is built so that the choice is made by name when a run is set up, and a run is his go)

1. A CORRECTION TO WHAT HE WAS TOLD FOR HIS ANSWER 4 [m1]. "CL01 and CL02 cannot arm from stored rows" is true of `feed_rows.py` alone (it hands
   `entered_levels` empty). `paper_from_rows.py` puts each stored row through the platform's own book, which makes `entered_levels`: the kept run
   from stored rows `9c738b13` journaled 5 openings of CL01 and 12 of CL02 (counted again by the main session), and N-20's stored starts hold
   257 | 298 | 399 of CL01 and 359 | 235 | 346 of CL02. A PAPER RUN FROM STORED ROWS IS A RUN OF ALL 32 RULES. Nothing is built for it; the
   sentence "30 rules" stays only in `feed_rows.HEADER`, where it is true.
2. HIS ANSWER 2, "ended at the exit state, the give-back beside it", HAS TWO READINGS [m6], and both are built as named pickings (job A5):
   (i) the exit state OR the give-back closes; (ii) the exit state alone closes and the give-back's saying is journaled beside it. Ticket 50's
   record is that the give-back closes on the first tick back from a small high ("selling too quickly when things are in our favor"); under (i)
   it goes on doing so. Which one the first paper test uses is his.
3. FOR CL14 AND CL17 THE SECOND DECIDER'S SEVEN CONDITIONS DO NOT SKIP A START [m10] (job D2): that is a reading of his answer 1 ("send orders
   on CL14 and CL17 first"), built as a named program beside `decider_v2`, which stays as it is; which one the first paper test uses is his.
ANSWERED BY HIM THE SAME DAY ("Go with your recommendations on both"): for the first paper test THE EXIT STATE ALONE CLOSES (reading ii of point 2:
`picking_exit_state_alone`; the give-back journaled, closing nothing) and THE SEVEN CONDITIONS DO NOT SKIP a CL14 or CL17 start (point 3). Both other
ways are still built as named options. The run program's defaults stay the old ones (the picking of run 9c738b13, `decider_v2`): the first paper
test names the two he chose when it is set up, on his go.
STILL HIS, AS BEFORE: the stored program's own starts are kept out of a packet by the known-at table (`known_at.py:139`), so they are not laid and
their other side says "no reading" until he changes that entry.

## What holds for every job

- NOTHING KNOWN ONLY AFTERWARDS IS HANDED TO A DECIDER. Everything carried to a tick is made from ticks at or before it (received time first, the
  tape position breaking a tie). A piece reads only columns the known-at table places in a packet (`tools/kgraph/known_at.py`, `IN_PACKET`);
  `closing_options.register` goes on refusing a read that begins `after.`. THE GUARD OF `AtTick.__post_init__` IS EXTENDED TO EVERY CARRIED
  FIELD, old and new [m4]: each carried thing holds the place on the tape of the latest tick it was made from, and one later than the tick is
  refused; the guard is not skipped where `tick` is None (a carried thing with no tick is refused). Each carried thing gets a check, on real
  stored rows, that it cannot hold a later tick.
- A TIMER SIGNAL [m4]: at a timer signal the driver's `tick` is already the NEXT row (`on_message` runs before the timers fire); `ask` uses
  `prev_tick` for it. EVERY carried thing of a trade opened by a timer signal begins at `prev_tick` (the last row before the signal), the
  opening tick, the signs and the counts alike.
- NO FIXED COUNT of ticks, tape trades or seconds is a start, a hold or an exit in anything built (the 20 and the 60 seconds of the two lines
  are the lines' own formulas). No cut-off figure on a line.
- NOTHING IS RANKED AND NOTHING IS LEFT OUT: every piece's saying is read and recorded at every tick it is asked; a picking is one named
  function, chosen by name, and the function in force before (`picking_as_run_9c738b13`) stays as it is.
- A NEW PIECE'S CLAIM IS REGISTERED WITH ITS MECHANISM BEFORE ANY OUTCOME IS SEEN (`closing_pieces.py`, the `register-claims` path). A builder
  writes the claim lines as data in its working copy and does NOT write into the real graph. Said plainly in each new claim: N-20 has already
  counted the ends on the three research trade days, so the claim is new only for the paper test.
- THE DIPOLE AND THE EXHAUSTION ARE THE STORED LINES; nothing of `crypto_ng/` is imported or copied beyond what the standing rules allow, and
  no new line is made under those names.
- Test first, on real stored rows (zero synthetic data); a check is never made to pass by asserting less. WHERE A CHECK'S FIGURE CHANGES
  TRUTHFULLY [m16] (`test_closing_options.py` asserts exactly 13 options near line 97 and 13+13+64 near line 688; jobs A4 and A6 add pieces),
  the new figure is the count of what is registered, said in the hand-back with the pieces that make the difference.

## THE ORDER, AND WHICH FILES ARE WHOSE [m15]

1. JOB C first (small): it holds `tools/decider/paper_from_rows.py`, `feed_rows.py`, and the checks `test_row_feed_run.py`,
   `test_closing_options.py`, `test_feed_rows.py` while it runs. JOB B beside it (its files are its own).
2. JOB A on top of C (it takes those check files and `row_deciders.py`, `closing_options.py`, `closing_pieces.py`); read by a reviewer.
3. JOB D on top of A (and B); read by a reviewer.
4. Every run audited; the main session runs every check file that names a changed program on the tip before anything is pushed; the boxes of
   tickets 50 and 42 are marked only by what their pages say shows them done. THEN, AND ONLY ON HIS GO: the first paper test.

## JOB C (Markets; builder, small): the refusals, and the state hash (wiring items 6 and 7; his answer 5)

C1. WITHOUT A GO FILE EVERY ROW IS REFUSED, in `paper_from_rows.py` and in `feed_rows.py` where it runs rows through the platform's session:
    `MAX_WITHOUT_GO` and `--first N` without `--go` are taken out; the refusal says a go file of the main session, on Greg's word, is needed.
    A CHECK'S GO IS HELD TO THE CHECK'S ROWS BY THE PROGRAM ITSELF [m13]: a go file may carry `rows_at_most` (a whole number); the program stops
    at that many rows; a go whose `given_by` begins "a check" is honoured ONLY with `rows_at_most` of 50 or fewer and is refused without it; a
    go without `rows_at_most` is a go for the whole stretch (the main session's, on his word). The checks that used `--first` without a go
    (`test_row_feed_run.py` near 158, 166, 183, 436; `test_closing_options.py` near 78; `test_feed_rows.py` near 329-353, 445-447, 488) are
    given such a go of their own making, read by the platform's own `read_go` (it needs `his_words` and `given_by`: a check's go says in
    `his_words` that it is a check's and holds no word of his). New checks: no go, every row refused; a check's go without `rows_at_most`
    refused; a check's go with 51 refused; a check's go stops at its rows.
C2. TRADE DAY 2023-10-18 IS REFUSED IN ITS OWN CODE, by the PARSED date (`20231018` and `2023-10-18` alike) [m13], before `load_engine`,
    `RowFeed`, any path is built or any folder made, with or without a go file, in `paper_from_rows.py` and `feed_rows.py`; and the same
    refusal in `tools/decider/lay_cl_signals.py` and `rules_say.py` if they do not already hold it (the builder says which did). C1 does not
    reach those two (they lay the rules' signals for research and open no paper session).
C3. NOTHING IS BUILT FOR CL01 AND CL02 [m1] (the correction above). `feed_rows.HEADER` is left as it is.
C4. THE STATE-HASH FAULT (item 6; ticket 42) [m14], a Markets change: `tools/kgraph/signal_packet.py:265-267` hashes the question's state
    without the platform's two exclusions (`received_by_replay_ns`, `received_by_capture_ns`, taken out at every depth), so every question of
    the first trial was refused. The hash is made as the platform makes it. ITS PROOF is on the kept states of the first trial
    (`trials-20261129/30-minute-test-decider-v2-89be2dcca36f406aa4490669cadbcdaf/decider-mailbox.tar.gz`, read by the check from git, never
    unpacked into a repository): today 0 of its 217 questions' hashes match, mended all 217 match (reviewer 1012 measured both in reading; the
    check makes it a figure of the code).

## JOB B (Markets; builder): the trades counted in the last 20 seconds, at every tick (wiring item 4; H-17) [m2]

THE SIZE IS ALREADY THERE AND IS NOT MADE AGAIN: `calc-flow_peak` holds `flow_bought_20s`, `flow_sold_20s` and `flow_no_side_20s` at every tick
(`root/calcs/flow_peak.py:33-35`), kind `tick`, in the packet (`known_at.py:33`); bought plus sold there equals the 20-second line's own strict
figure at every tick of the three research trade days (819,783 | 878,671 | 845,246 ticks, none differs; reviewer 1012). H-17's "size traded in
the last 20 seconds" is `flow_bought_20s + flow_sold_20s` of that layer.
WHAT IS BUILT: the COUNT of tape trades in the same 20 seconds, at every tick, strictly at the tick (the trades received at or before the tick's
own place on the tape, within the 20 seconds before its nanosecond; never a later place of the same nanosecond), EACH SIDE ITS OWN COLUMN, none
left out: `trades_bought_20s`, `trades_sold_20s`, `trades_no_side_20s` (more than half of all ticks have size with no side inside their 20
seconds). A calculation module under `root/calcs/`, fed only through the gates of `root/tape.py` like `flow_peak.py` (its model: the builder
says in its first hand-back how `flow_peak` makes its figures and proposes the module before writing it; that proposal is read by a reviewer,
because it is `root/calcs`). CHECKS, on real tape: wherever a side's size in `calc-flow_peak` is zero its count is zero and wherever the size is
above zero the count is at least one and at most the size; the counts against a count made straight from the stored rows' trades on a stretch;
strictness on the program's starts where the stored figure and the strict figure differ (26 | 28 | 33 starts, not only the 11 | 11 | 9 where
the word differs). ITS KNOWN-AT ENTRY (kind `tick`) is proposed in the hand-back, not written into `known_at.py`. THE FULL RUN over the three
research trade days and the placing in the daily files are the main session's, after the reviewer; the builder runs it on a stretch only, and
the module's own runs by the builder refuse trade day 2023-10-18.

## JOB A (Markets; builder; after C): what the decider is carried and handed at a start and during a hold (wiring items 1, 2, 3; his answers 2 and 3)

A1. CARRIED TO THE TICK (item 1) [m4]. The driver keeps, for every open trade (rule, trade id), and `_read` passes into `AtTick`:
    - `opened_tick`, `opened_before_tick`: the tick the trade's opening signal was journaled at and the tick before it (a timer signal: as
      above). A MANAGER'S TRADE (`<parent's id>/<manager>`) has no opening signal line of its own: it is carried its PARENT's opening tick, said
      so in the reading; where the parent's is not known, None ("no reading").
    - `ticks_held`: the ticks of the walk since the opening tick.
    - `line_signs_since_opening`: the signs the 20-second line has had at any tick from the opening tick to this one (as the field says today).
    - `signals_now`, GIVEN ITS TRUE MEANING: AT A HOLD CALL the journal's signal rows written SINCE THE HOLD CALL BEFORE for this trade (or
      since its opening). The platform makes the hold calls of a tick BEFORE the engine writes that tick's signals
      (`session.step`: `execution.market` then `_apply(engine.tick)`), so "written at this tick" is always empty at a hold and a rule firing
      against the trade at tick k would never be read: it is read at k+1, the first hold call that can know it. AT A START the signal rows
      journaled before it at its tick (the order path of `ask`; job D's laid lines read all of the tick's). The field's comment and the pieces'
      record text say so.
    Pieces 17, 19, 21, 22 and 23 then say what they read in place of "it is not carried".
    CHECKS: a rule signal at tick k is read by the hold call at k+1; a timer signal's carried things begin at the row before; the guard refuses
    each field holding a later tick.
A2. THE ENTRY PIECES READ AT A START (item 2). At a start's tick every entry piece is read
    (`closing_pieces.read_by_kind(state, "entry", rules=True, thirteen=False)`, with an `AtTick` built for the start tick). MADE BY THE DRIVER
    OUTSIDE `Decider.ask` [m10] (a function of the driver that takes the start's signal row and its tick), because a rule whose orders are
    switched off never reaches `ask`; `ask` calls the same function for the starts it is asked about. Every reading goes into the
    `decider reading` row (for a start that reaches `ask`) and the driver's signals record (for every start). A READING, BEFORE ANY PICKING.
A3. THE PIECES READ DURING A HOLD (item 2) [m3]. The platform refuses an answer holding an option that says anything but close, stay or
    no reading, or a name given twice (`paper_execution.py`, near 329-332), and a refused answer leaves the trade open. SO: beside the 13 of
    `closing_options.read_all`, the EXIT forms and the HOLD forms of every piece and every rule entry are read by
    `read_by_kind(state, "exit", rules=True, thirteen=False)` and `read_by_kind(state, "hold", rules=True, thirteen=False)` and go into the
    answer's options, the holds record and the readings handed to the platform, each form under ONE NAME OF ITS OWN (`<name> (exit)`,
    `<name> (hold)`; a piece of two kinds, like piece 15, is read in each of its forms). THE ENTRY forms ("up", "down") are read at every hold
    call too and are recorded APART from the options, in the holds record (`entry_readings`), never in the options list. The 13 keep their
    order, their names and their words. CHECK: a hold call with every register read, put through the platform's own refusal function, that
    ends in a close.
A4. TWO EXIT PIECES NOT IN A REGISTER TODAY (item 3) [m5], each registered in `PIECES` with its claim. BOTH COUNT FROM THE ORIGIN, as N-20
    counted: the last row of the opening tick's own exchange event, read from the stored row's flag `ends_exchange_event` (it equals the
    event's last row at every row of the three research trade days), so the origin is known at its own tick. For CL14 the origin is the opening
    tick at every start; for CL17 it is later at every start. Before the origin both say "no reading: the start's own exchange event has not
    ended". The driver carries, in new fields of `AtTick` made and guarded like the others: `origin_tick`; `hump_at_origin` (the sign of the
    20-second line's hump under way at the origin, or none) with `hump_at_origin_ended_at` (the first read of the line since the origin whose
    sign is not the origin's, zero and an empty read included); `hold_state_seen_since_origin`.
    - `hump_of_the_line_has_ended` (N-20's `hump_end`): close where the hump under way at the origin has ended. READ FROM THE 20-SECOND LINE'S
      OWN READS handed at the tick (layer `crypto-ng-tick-line-20s`, kind `moment`: every read at or before the tick), NOT from the line's sign
      at ticks: a hump often ends between two ticks, when a trade leaves the 20 seconds, and may begin again on the same side (on 2023-10-02
      the sign at ticks misses 722 of CL14's 5,646 hump ends by more than one tick). No hump at the origin: "no reading: no hump under way at
      the origin". (`crypto-ng-tick-humps` is strict on its end time and is not used for this.)
    - `hold_state_has_ended` (N-20's `hold_state_end`): close where the hold state of piece 16 (the line with the trade while the dipole is
      against it) has been seen at a tick since the origin and does not hold at this tick. The signs at ticks are enough for it (0 starts
      differ on five kinds, all three trade days).
    CHECK: a hump that ends between two ticks and begins again on the same side is read as ended.
A5. TWO PICKINGS FOR THE FIRST PAPER TEST (his answer 2) [m6], in `closing_options.py` beside the first, each chosen by name:
    `picking_exit_state_or_give_back` (close when the exit state `line_against_the_trade_once_the_dipole_is_with` says close OR the give-back
    says close; WHEN BOTH SAY CLOSE THE EXIT STATE IS THE ONE PICKED and the give-back is "not picked: the exit state says close at this tick
    too and is the one picked") and `picking_exit_state_alone` (close when the exit state says close; the give-back's saying is kept and "not
    picked"). Every other option is "not picked" with its saying kept. THE NAME IN FORCE BECOMES A VALUE OF THE DRIVER (today `hold` writes the
    constant `PICKING_IN_FORCE`): the driver is given the picking by name, its default the picking of run 9c738b13, and writes that name into
    the answer and the holds record. The run program's option for it is job D's (job A does not touch `paper_from_rows.py`).
A6. THE OTHER SIDE OF A START THAT LEANS AGAINST (his answer 3). Entry pieces registered with their claims: the other side of CL06's start,
    of CL15's start and of the stored program's start (up where the start is a sell, down where it is a buy; "no reading" where no such start
    is among the signals the tick's reading holds). FOR THE PROGRAM'S OWN STARTS the piece says "no reading: the program's own trades are kept
    out of a packet by the known-at table" until that entry is changed, which is Greg's.
HAND-BACK: its commits one a point, the checks run with their last lines and peaks, and for A1 to A4 the proof on real stored rows that no
carried thing holds a tick later than the one it is read at.

## JOB D (Markets; builder; after A, and B for the counts): every start laid beside every exit, and which starts send an order (his answer 1; wiring item 8)

D1. THE LAID LINES.
    THE STARTS [m7], each read at its own tick: every rule's own opening signal as the engine journals it (all of the tick's signals: the
    reading is made after the engine's step of that tick); the first and the second step of a trade leg, of a bid run and of an ask run
    (`calc-move_steps-facts`, kind `known`); A HUMP'S BEGINNING read from the 20-second line's own reads handed at the tick (both hump layers
    are kind `end` and arrive only after the hump has ended: they are not used): a hump begun on a trade at that trade's tick, AND A HUMP BEGUN
    WITH NO TRADE AT THE FIRST TICK AFTER ITS MOMENT, which is N-20's own start for it (2,133 | 2,163 | 1,911 starts); the other sides of job
    A6. NOT LAID, said in the run's header with the reason: the stored program's own starts (`known_at.py:139`).
    THE ORIGIN: the last row of the start's own exchange event, by the stored row's `ends_exchange_event`.
    A LAID TRADE'S STATE [m8]. No order is sent and there is no fill, so a laid trade has NO open profit and NO platform question: its
    `AtTick` holds a question of the driver's own making with the side in the words `AtTick.long` reads ("long" for up, "short" for down; a
    check for each direction), the quotes of the tick, and NO `rule_close` and `give_back` readings of the platform. The exits that need a
    position, a fill or an open profit (the give-back, the entry that reads the profit before it, any other the builder lists by name) say
    "no reading: a laid trade has no order and no open profit"; the rule's own close is read from the journal's close signal of the start's
    own rule since the origin ("no reading" for a start that is not a rule's). Every other exit piece is read as for an open trade.
    WHAT IS WRITTEN: at the FIRST tick each exit piece says close for a laid trade, one paper result line: the kind, the direction, the start
    tick, the origin, the exit piece, the exit tick, and the best bid's and the best ask's change from the origin in price steps. A laid trade
    open at the end of the stretch says so, each exit its own line.
    THE CHECK [m9], on a stretch of a research trade day, against the stored `afterwards/ends-20261225/starts/` lines of the same starts (read
    by the CHECK only, never by the driver): the exit state and the end of the hold state at the SAME tick and result; the end of the hump
    against THE FIRST TICK AT OR AFTER the stored end's moment (the stored file holds the last tick at or before it, which nobody could act
    on), its result compared only where the quotes are the same at the two ticks, the others listed; an end the stored file has later than the
    stretch compared as "open at the end of the stretch"; CX starts that differ from the stored ones (the stored table walked the whole trade
    day; a session clears its open ideas at every warming row and a CX rule is blocked while its own idea stands) LISTED, each with its reason,
    never dropped from the comparison silently.
D2. WHICH STARTS SEND AN ORDER [m10]. The run program takes the list of rules whose starts send an order (the first paper test: CL14 and
    CL17) and SETS `session.answers_off` ITSELF to every other name, THE MANAGERS' NAMES AMONG THEM (the platform fills that set only from a
    `rule_off` answer today, and a manager's orders on a CL14 or CL17 trade stop only if the manager's own name is in it); every other rule's
    signals are journaled, read (A2) and laid all the same. For a rule in the list the start is taken where the packet can be read at its tick
    (the cannot-read skip stays); the second decider's seven conditions are read and journaled as the pieces they are and do not skip it: a
    new named program beside `decider_v2` (which stays as it is), its claim registered before any outcome, chosen by name by the run program
    with `decider_v2` the default. The run program's options: the order list, the program's name, the picking's name (A5).
D3. THE SIZE TRADED PLACED AMONG THE KIND'S OWN STARTS SO FAR [m11]: few, middle, many by thirds of the starts OF THE SAME KIND AND THE SAME
    DIRECTION the driver has seen so far IN THIS RUN (its warm-up rows included where the driver sees their signals), the current one placed
    among them; known at the start tick; the size is `flow_bought_20s + flow_sold_20s` of `calc-flow_peak` at the tick. The reading's words
    say "so far in this run" (for a run of a whole trade day that is "so far on the trade day", as ST-01 was counted; for a stretch it is not,
    and the header says so).
D4. THE BOOK IN THE ROW FEED'S PACKET (item 8) [m12]. The whole book is already in the process: `RowFeed` carries the platform's own book
    (`self.stream.book`), and `_state_at` looks for `feed.book` (`session.py:740`), which neither `Source` (`paper_from_rows.py:84-103`) nor
    `RowFeed` exposes. It is exposed, so the question's state holds every level at the tick behind the platform's own guard
    (`_book_is_not_at`, `session.py:782`); the builder shows whether that guard passes at every start of its check's rows. The stored book
    pictures are NOT used (they are made at trades only: none of CL14's starts has one at its own tick).
SAID IN THE HAND-BACK: the bytes a tick's readings and laid lines add to the journal and the time a tick takes with them, measured on the
check's rows (about 90 readings an open trade a tick, and every start laid beside every exit: the journal and the wall time may grow past what
the run page and the pushing hold; a figure for the main session before a run is planned, not a reason to leave a reading out).

## JOB E (the platform): what is left of wiring items 5 and 6 [m14]

E1. THE HOLD QUESTION ALREADY CARRIES EVERY FURTHER READING: `readings_hook` puts them into `question["offered"]` and the hold-call row
    (`paper_execution.py:398-419`) and `Driver.hold_readings` hands them. Ticket 50's open line on it is out of date and is corrected on its
    page. Nothing is built on the platform for it: job A3 keeps the options' sayings to the three words the platform takes.
E2. Is job C4 (a Markets change).
E3. TICKET 42's GATE AND MAILBOX PATH ARE LARGELY BUILT AND NOT DISPATCHED (`paper_platform/run.py:256` `--decider-mailbox`; Markets
    `tools/decider/mailbox_git.py`, `.github/workflows/paced_run_decider_mailbox.yml`, the checks `test_paced_gate.py`,
    `test_paced_mailbox_workflow.py`, `test_mailbox_git.py`). NO BUILDER ON IT NOW: after C4 a scout lists, against ticket 42's page, what is
    still missing that is not his real paced run, its token or the Pushover keys; only what that list holds is built.

## AMENDED BY HIS WORDS AFTER THE GO FOR THE PAPER TEST ("And we test every possibility. Nothing is observed. We will have to test the exits after we do the starts"; the record: the decisions file, "EVERY POSSIBILITY IS TESTED; THE STARTS FIRST, THEN THE EXITS")

These three points stand over the jobs above where they differ.
- JOB D2, THE DEFAULT: EVERY RULE'S STARTS SEND AN ORDER (the platform as it runs: `answers_off` empty, the managers as they are). The list of rules that send an order stays an option of the run program (and, when given, the run program sets `answers_off` to every other name, managers among them, as D2 says), but its default is every rule and the first paper test gives no list. THE PROGRAM THAT DOES NOT SKIP (D2's new named program: a start is taken wherever its packet can be read at its tick; the seven conditions read and journaled) holds for EVERY rule, not CL14 and CL17 alone.
- JOB A5, A THIRD PICKING: `picking_one_named_exit`, given the name of ONE exit option (any of the 13 or any exit form of a piece or a rule entry, by the name it has in the options list): close when that option says close, it is the one picked; every other option "not picked" with its saying kept; a name that is not among the options is refused when the driver is set up, never at a tick. `picking_exit_state_alone` is this picking with the exit state's name and stays as its own named function. With it every exit can be THE ONE THAT CLOSES, a run each: the exits are tested after the starts.
- JOB D1 STANDS AS IT IS: the starts the platform has no rule for are paper trades laid by the run program and written as result lines; every start, ordered or laid, is laid beside every exit.
- THE STORED PROGRAM'S OWN STARTS AND ENDINGS (his words the same day: "You can change the known at"): the known-at entries that keep the program's trades out of a packet are placed by when each column is known (proposed by builder 1010 with the proof for each column, read by a reviewer, placed by the main session; the columns made with the program's fees or its fill rule stay out). UNTIL THAT IS PLACED job A6's piece for the program's start says "no reading" as written above. ONCE IT IS PLACED (job D, or a small job after it): the program's starts are laid like every other kind (D1), the other side of a program start is read from the start's own row at its tick (A6), and the program's own ending is an exit piece (close at the tick the program's trade under way at the start is known to have ended).

