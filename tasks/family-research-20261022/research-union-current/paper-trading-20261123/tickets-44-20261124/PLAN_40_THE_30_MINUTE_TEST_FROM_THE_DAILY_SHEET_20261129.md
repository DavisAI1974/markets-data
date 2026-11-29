# Tickets 40, 41, 05: the 30 minute test, fed from the trade day's sheet one tick at a time, the decider looking at every tick (2026-11-29, thirty-second session)

NOT RUN. NOTHING IS STARTED until the reviewer has read this plan and Greg has given his go, told first with the
limits below. His go for the first trial is used.

## His words this plan is held to (Greg, 2026-11-29)

"the calcs should be exposed 1 tick at a time as the time moves for our 30 minute test. We will pretend that they are
being calculated in real time"; "We should use the excel sheets for the data feeds for the 30 minute tests because it
already has all of the mbo and other layers pinned together by timestamps"; "The decider should look at every tick like
they would in real trading. This is part of what we're trying to figure out is if this new agent setup can handle it
and what gaps we have"; "We don't know how many steps are left in the trade. That's what we need to be figuring out
from the data"; and before: with or against the trade is the first thing tracked; a trade going with us is ridden as
long as it goes; all the data depth is looked at to decide.

## What the first trial was, and why its fault is not mended

The first trial (kept in `../trials-20261129/`) replayed the raw tape through the platform's engine; the 32 rules fired
217 opening signals; at each one the platform built a state, hashed it and asked the door; the door hashed the state
again, the two hashes differed for all 217, and the decider program never read a question. The packet it would have
read was cut to a budget of 3,000 (49 to 58 lines kept, 4,817 to 34,319 cut). This plan does not mend that path. It
feeds the test another way, in which there is one state (the stored row), no second hash, and no cut.

## What exists (scout run 410, `../scout-20261124/SCOUT_RUN_410_...md`; each pointer its own)

- THE SHEET OF THE TRADE DAY: the stored rows of `root-rows-20231002` (commit `360fdaa`, on this machine in
  `/home/user/planes.git`): one row for every tick, 408 columns (the order message, the book, sections A to G), with
  each calculation's columns in files beside them in the same row order (`calc-<name>-20231002-partNNN.parquet`, among
  them `calc-research_columns`: 327 columns, the two natural gas lines and the information measure on every tick).
- READ IN TAPE ORDER THROUGH THE GATE: `root/tape.py:229` `rows_for_calculations(rows_folder, trade_day, columns, built)`
  yields each eligible row with its place on the tape, in order, and stops if places do not rise.
- WHAT IS KNOWN AT A TICK: `tools/kgraph/known_at.py` (72 entries: 50 placed at a tick by the kinds `tick`, `known`,
  `moment`, `end`; 18 kept `afterwards`; 4 `out`). `tools/kgraph/signal_packet.py:830` `plane_state`, `:901`
  `plane_lines`, `:956` `plane_since`, `:963` `plane_afterwards` read the stored planes at a moment.
- THE DOOR: `tools/decider/serve.py` (a question folder in, an answer out, every answer a line of `decisions.jsonl`
  with how long it took); a decider program is `decide(packet)` run by `tools/decider/_run_program.py`.
- NOT THERE, each a gap already: `signal_packet.build` (`:1120`) serves a rule's signal only, never a bare tick, and
  cuts to a budget; `trial_with_decider.py` can be fed by the engine only; the platform has no feed from stored rows;
  the second decider (`decider_v2.py:105`) answers ONE question, take or skip a written rule's signal, and reads a
  `rule` in every packet: it has nothing to say at a tick where no rule fired, and it has no words for stay or get out.

## What is built (a builder, on this plan after the reviewer's read; nothing runs on the stretch before his go)

1. THE FEEDER, `tools/decider/feed_rows.py`: for one trade day and one stretch (from a nanosecond, to a nanosecond) it
   walks the stored rows through `rows_for_calculations`, in tape order, and at EVERY tick hands the door one
   question that holds: the tick's own row whole (all 408 columns); the row of every per-tick column file at that
   tick; for every layer of facts the known-at table places at a tick, its rows known at or before this tick and
   after the tick before (so nothing is handed twice and nothing early); the paper position as it stands (flat, or
   in a trade: its side, the tick and the bid and offer it was opened at). NOTHING of a later row. NOTHING the
   known-at table keeps `afterwards` or `out`. NO BUDGET CUT: the whole row every time; if the door or a program
   cannot take a whole row, that is written down as a gap, not cut away. The feeder proves before it starts that the
   count of rows in the stretch is the count it was told, and stops if not.
2. THE TICK QUESTION (the contract of a decider that looks at every tick): given the question, answer one of
   `nothing`, `open buy`, `open sell` (when flat), `stay`, `close` (when in a trade), with its reasons and the
   columns it rested on. A trade is a record, not a fill: opened and closed at a tick, with that row's best bid and
   best offer written beside it, each on its own. No fill model, no fee, no slippage (gross only).
3. THE AFTERWARDS RECORD, written only after the stretch has ended and never handed to a decider: for every answer,
   whether the price then went WITH the trade or AGAINST it, and how many steps the move it stood in still had left
   (from the stored step lines and the rows after), laid beside the answer. This is what the answers are read for.
4. WHAT IS WRITTEN FOR EVERY TICK, because the test is also of the setup: the answer; the time from question to
   answer; the size of the question; anything the decider asked for and did not find; and whether the answer came
   before the next tick's own received time (could it have kept up, had the ticks come at their real pace).
5. THE FIRST EVERY-TICK DECIDER. None exists. THE MAIN SESSION'S CHOICE, his to correct: the second decider's own
   reading (the two natural gas lines and the depth, no number) put behind the tick question as a new program,
   `decider_v3.py`, with its claims registered and challenged before it is tried, as ticket 39 did for the second.

## The run, for his go (told with its limits; nothing starts before it)

- THE STRETCH: trade day 2023-10-02, 18:30 to 19:00 Eastern (tape nanoseconds 1696199400000000000 to
  1696201200000000000), the same as the first trial, whose receipt counts 9,699 tape messages in it. So about 9,700
  questions, one for each tick (the feeder's own count is told before the go is asked).
- WHO ANSWERS: A, the written program, no model, no tokens (the main session's lean, put to him). B, a model at every
  tick, is a token test and is not in this go.
- LIMITS told for the go: ONE run on the session's machine, from stored files only (no tape file opened, the engine
  not started, nothing pushed to the platform, nothing written to the graph); 30 minutes of wall clock at most; the
  output kept under `../trials-20261129/` with a README.
- BEFORE THE GO, built and checked on real stored rows at the named commit (a check file of its own; no made-up
  data): a row is handed whole; a later row is never in a question; an `afterwards` column is never in a question;
  the count of questions is the count of rows.

## For the reviewer's one read

1. Is anything known only afterwards reachable by a decider through what item 1 hands over (a column of the 408 or
   of a column file that is filled at a later tick)? Name the column and the line of code.
2. "Its rows known at or before this tick and after the tick before": is that right for every kind (`known`,
   `moment`, `end`), and for the first tick of the stretch (what of the trade day before 18:30 is handed, if any)?
3. Does the tick question keep his rules: no fill model, nothing averaged, pooled, capped or ranked, no layer dropped?
4. Is the door's guard on the state's hash still wanted when the question is the stored row itself?
5. Item 5: may a third decider be tried in the test before its claims are challenged, or is ticket 39's order kept?

## CHANGED ON HIS WORDS (Greg, 2026-11-29, thirty-second session, after this plan was written): three things settled

"The same 30 minutes is fine. And the decider reads every tick as it passes amd uses the 32 initial rules to decide what
to do. A works for me".
- THE STRETCH IS SETTLED: trade day 2023-10-02, 18:30 to 19:00 Eastern.
- WHO ANSWERS IS SETTLED: A, the written program; no model, no tokens.
- ITEM 5 ABOVE IS REPLACED. No third decider of the main session's making. THE DECIDER READS EVERY TICK AS IT PASSES AND
  USES THE 32 INITIAL RULES TO DECIDE WHAT TO DO (the seventeen CL and the fifteen CX rule versions the platform
  carries). So at every tick the program holds each rule's own state as the rows pass (a rule arms on a print, is
  confirmed or expires on the next, manages an open paper idea on every row after), and its answer at a tick is what
  the rules say there: nothing, open, stay, close, each naming the rule. What a rule reads is on the row: the print,
  the best bid and the best offer, the reported side, the exchange event, and the two natural gas lines.
- STILL TO LOCATE before a builder starts (scout 414): where the 32 rules stand as code today (the platform's rule
  programs and the execution plan `ngx3-...json`), what each reads from the engine, and whether that code can be
  handed rows instead of the engine's events as it is, so the rules are the same rules and are not written again.
  The first trial's journal is the cross-check that is already paid for: on the same stretch the engine's rules
  fired 217 opening and 217 closing signals; the rules fed from rows should fire at the same ticks, and every
  difference is listed.
- Question 5 for the reviewer is replaced by: does using the 32 rules as the decider's whole ground at every tick
  keep his rules (all the data depth looked at; nothing dropped), given that the rules read the prints, the quotes
  and the two lines only? What of the row do the rules not read? That list is one of the gaps the test is to show.

## CHANGED AGAIN ON HIS WORDS (Greg, 2026-11-29, thirty-second session): the limits are suspended; the second decider's plan goes

"And we are going to have to suspend the limits for the 30 minute test because I don't know how much it's going to take.
Go with your 2nd decider plan".
- THE LIMITS OF THE 30 MINUTE TEST ARE SUSPENDED. The line above "30 minutes of wall clock at most" does not hold. The
  run goes until the stretch is done; what it took (time for each tick, time in all, memory, the size of the
  questions) is written down as figures, none of them a stop. What still holds for the run: stored files only, the
  engine not started, no model, no tokens, nothing pushed to the platform, nothing written to the graph, one run.
- THE SECOND DECIDER'S PLAN GOES. TAKEN AS, his to correct, with his word of the same hour ("the decider reads every tick
  as it passes and uses the 32 initial rules to decide what to do"): at every tick the 32 rules are read on the row
  as it passes; where a rule gives a signal, THE SECOND DECIDER (`tools/decider/programs/decider_v2.py`, the two natural
  gas lines and the depth, no number; its sixteen claims registered and challenged, ticket 39) says take or skip, as
  it was built to; a trade that is open is stayed in or closed as its rule says on the rows after; at a tick where
  no rule speaks the answer is "nothing", written down like every other. The second decider's program is used as it
  stands, so no new claim is made and no new challenge round is owed.
- AFTER THE REVIEWER'S READ (run 412), these are the plan's words from here: a column file's row is handed only
  through the known-at table (`known_at.split`): what it keeps `afterwards` or `out` is never handed (the research
  columns write how a move or a hump ENDED on the tick where it began: handed whole they would give away the steps
  left); "strictly before" for the entries of the kind `end` that say so; the stretch is bounded by the row's
  received nanosecond and the gate's own test of the trade day stays on the exchange time; the first question of
  the stretch says what it carries of 18:00 to 18:30; nothing of a row's text is cut to a length; a stored layer
  that is not a row file is named as not handed, a gap on the list; the door is changed to take a tick's question
  (today it takes only a question tied to a journal's signal row), and its guard is kept as the fingerprint of the
  stored row each question names.

## THE CONTEXT HE POINTED TO (Greg, 2026-11-29, thirty-second session): the first paper runs, the 32 rules with no decider

"Look at the initial paper trade runs for context. We already ran some without any deciders but used the 32 initial
rules". READ, from the decisions file (twenty-third session, 2026-11-24), each run's own line:
- The platform fed the stored tape of trade day 2023-10-02 like live, on a GitHub runner, at the tape's own pace, the
  32 rules in force, NO DECIDER; signals, paper orders and paper fills (the platform's own matching of our orders
  against the order book) were journaled and pushed to a branch `paper-runs/<run>` of markets-data as they happened,
  and drawn on the phone page. Seven such branches stand: `036ed575`, `06ce6b90`, `064df1c2`, `058313bb`, `ea4c1d2e`,
  `0f33fec4`, and ticket 43's `7be0085a`.
- THE SAME HALF HOUR AS THE TEST (18:30 to 19:00 Eastern) was run twice to its end with no decider: `058313bb` (the
  rules' own closes) and `ea4c1d2e` with `0f33fec4` (the give-back plan: 9,707 messages, 4,033 journal rows each).
- WHAT HE SAW AND SAID then: on the rules' own closes, "We have lost on every trade and they are all .004 or .005 loss"
  (437 trades closed by the rules on the third run, each its own figure in the record); on the give-back run,
  "Except for latest trade this was really good"; and of the two lines on the page: "we are using the right signals.
  Just the timing is off. Like we're always late". DECIDED BY HIM then, standing: a paper trade is held until it gives
  back 20% of its highest open profit ("that is our hold strategy"), until research finds a better one; the rules'
  own closes stay in the journal as research signals.
WHAT THIS CHANGES IN THE PLAN, TAKEN AS, his to correct:
- THE TEST IS THE SAME KIND OF RUN AS THOSE, with two things added: the decider reads every tick as it passes, and
  what it reads at a tick is that tick's row of the trade day's sheet. So it is paced at the tape's own time, its
  trades are PAPER FILLS made the way those runs made them (not marks at the bid and offer: this replaces "a trade is
  a record, not a fill" above, which was the main session's and was wrong for a run meant to be laid beside those),
  and it is drawn on the same page.
- THE HOLD RULE of the test is the give-back plan, as he decided it stands; the rules' own closes are written as
  research signals.
- WHAT THE TEST IS LAID AGAINST, trade by trade, already stored and not run again: `ea4c1d2e` and `0f33fec4` (the same
  half hour, the same rules, the same hold rule, no decider). The difference a decider makes is read there: which
  of those trades it took, which it left, and for each whether the price then went with it or against it.
- FOR THE BUILD: what builder 416 is making stays as briefed (the walk through the known-at table, the message a
  stored row gives the platform's rules, the record of every tick, the pacing). The next point, planned when its
  hand-back shows the platform's seams: the platform's own paper orders and fills beside the feeder, and the door
  with the second decider at a rule's signal.

## THE NEXT BUILD POINT (2026-11-29, thirty-third session): the platform itself fed from the sheet's rows. NOT RUN.

Held to his words of the thirty-second session ("The difference in the new test should be us adding in the deciders ...
And we should be using the excel sheets as the feeder") and of this one, to reviewer 382's seven points: "A" (the second
decider runs as it stands; three of the points are counted at every signal). Stands on scout run 420's pointers
(`../scout-20261124/SCOUT_RUN_420_TICKETS_40_41_05_THE_PLATFORMS_SEAMS_FOR_THE_NEXT_BUILD_POINT.md`); each seam below is
its own. From here to the foot these are the plan's words. NOTHING RUNS ON THE STRETCH before his go.

WHAT LAST TIME'S RUN WAS, in the platform's own code: a session (`paper_platform/session.py:195`) takes one message at a
time from its one source, `self.stream` (`:315`, the tape's feed `HistoricalFeed.messages`, `feed.py:143`); for each
message `step` (`:472`) gives it to the paper venue (`execution.market`, `:538`: the platform's own matching of our paper
orders against the order book), then to the 32 rules (`engine.tick`, `:554`), and writes the journal (`write`, `:361`)
that the page draws from. The message itself is made by `MboTape.apply` (`feed.py:44`) from the plain fields of one tape
record; in making it the platform keeps ITS OWN order book and reads from it the order numbers at a best level the
tick moved (`entered_levels`), which CL01 and CL02 arm on and which no stored column holds.

THE TWO DIFFERENCES, AND NOTHING ELSE CHANGED:
1. THE FEEDER IS THE TRADE DAY'S SHEET. A new source of messages, the ROW FEED, takes the place of the tape's feed at that
   one seam. It walks the stored rows of the trade day in tape order through the rows gate, FROM THE TRADE DAY'S FIRST
   STORED ROW (the exchange's Sunday start-up: that is how the order book is seated), with the walk already built and
   read (`tools/decider/feed_rows.py` `walk`). From each row it takes the order message the row holds (action, side,
   price, size, order number, flags, the exchange and received nanoseconds, the sequence number, the place on the
   tape: every field `MboTape.apply` needs is a stored column) and hands those fields to `MboTape.apply` AS IT STANDS.
   So the message, the platform's order book, `entered_levels`, the paper venue, the rules and the journal are the
   platform's own code, unchanged; no tape file is opened. THE PLATFORM'S CHANGE (ticket 41) is that one seam: a session
   can be given its source of messages. Before 18:30 Eastern the rows seat the book and warm the rules' lines and
   nothing is asked, ordered or journaled as a trade; from the first row at or after 18:30:00 to the last before
   19:00:00 (2,271 rows, proved before the run starts) the run is the test.
   ROW FOR ROW (ticket 40's own done-line): after every row the platform's best bid and best offer are laid against
   that row's stored `best_bid` and `best_ask`; the platform's two natural gas lines against the stored ones; every
   difference is written with its place. A difference does not stop the run; it is the finding.
2. THE DECIDERS ARE ADDED.
   - AT EVERY TICK of the stretch the decider is handed that tick's row through the known-at table (what
     `feed_rows.Walk` hands today: the row's at-tick columns, each column file's row, the fact rows known since the tick
     before; nothing kept afterwards or out; nothing cut to a length) with the paper position as the platform holds
     it. It uses the 32 rules: its answer at the tick is what the rules said on that row (nothing; open, naming the
     rule; stay; close, naming the rule). Written for every tick: the answer, the size of what it was handed, the time
     the whole tick took (book, venue, rules, decider), and whether that was inside the gap to the next tick's own
     received time.
   - AT A RULE'S OPENING SIGNAL the second decider (`tools/decider/programs/decider_v2.py`, as it stands) says take or
     skip, at the platform's own hook (`session.py:391-395`, `_ask_decider` `:604`, the answer checked by
     `answers.validate_decision`). What it reads is built FROM THE TICK'S ROW AND THE ROWS BEFORE IT, not from a second
     state made by the platform: the signal's line, the two natural gas lines as stored on the row (and the earlier
     read it asks for, from the rows before), the book's levels as the row holds them. One state, so no second hash:
     the guard is the fingerprint of the stored row the question names. A skip places no paper order; a take lets
     the platform place it as last time. EVERY question and answer is a journal row and a line of the test's record.
   - HIS "A": the program is not changed. At every signal three things are counted beside its answer, from what it
     was handed: whether the earlier read of the exhaustion line had a time of its own (its line 283); whether it
     fell back to the book's first level with no check of level or price (line 310); whether the line's width
     reached it as anything but the text it compares (line 292). The other four points are written beside the
     run's record as they stand in reviewer 382's report.
THE HOLD RULE is the give-back plan as last time's runs `ea4c1d2e` and `0f33fec4` carried it (the execution plan file
`paper_platform/execution_plans/ngx3-12be6ea6e40347def5f574b1c2f36093bba99200-giveback20.json`; `paper_execution.py:285`); the
builder reads from those runs' own first journal rows which plan file they named and uses that one. A rule's own close
is journaled as a research signal, as then.
THE PAGE is the platform's own (`views.py`, `monitor.html`), drawing from the journal; a run is seen on it only if its
journal is published to a branch `paper-runs/<run>` of markets-data while it runs (`journal_publication.py:35`): that
publication and the tape's pace (30 minutes of rows take 30 minutes) are part of the run's go, not of the build.
WHAT THE INVENTORY ADDS (scout run 419; the list is put to him; what he says helps goes in) is added to the page or
to what the decider is handed AFTER his word, as its own point; nothing known only afterwards reaches the decider.
GROSS: the platform's paper venue carries a fill model and a maker and taker fee model of its own
(`paper_execution.py:52-57`), as last time. No figure of the test is stated net of a fee: a trade's figure is its
fill price in against its fill price out, each beside the row's own bid and offer; if the journal carries a fee
it is shown apart and never subtracted.
AFTER THE STRETCH, never handed to a decider: for every take and every skip, whether the price then went WITH or
AGAINST it and how many steps the move it stood in still had left (`tools/decider/afterwards.py`, the stored step
lines); and the trades laid one by one against `ea4c1d2e` and `0f33fec4` (which of those the decider took, which it
left).
A GO FILE as the platform reads one (`answers.py:328` `read_go`: `go_id`, `given_by`, `his_words`, `given_at`, and
`allows` with `program`, `trade_day`, `stretch`, `answers`); without one the command refuses to pass the first 50 rows
of the stretch.

WHAT THE BUILDER'S CHECKS TOUCH (told to him before the builder starts; real stored rows at `360fdaa`, no made-up
data, nothing kept as a result): the ROW FEED and the platform's ORDER BOOK ONLY (no rule, no order, no decider) on
the trade day's rows before 18:30, to show row for row that the book seated from rows gives each row's stored best
bid and offer; the whole chain (book, venue, rules, both deciders, journal to a scratch folder, no publication) on
AT MOST THE FIRST 50 ROWS of the stretch; the second decider's packet built from the real row of one real signal of
last time's kept journal, with no order placed. No tape file. No run of the stretch.

FOR THE REVIEWER'S ONE READ (run 422), each with the line of code:
1. Does a message made by `MboTape.apply` from a row's stored fields differ in any field from the one made from the
   tape record (units of price, the snapshot flag and `in_session` on the start-up rows, `period`, the UTC date change
   and `weekly_book_boundary`, `record_index` and `source_sha256`, which a row may not hold)? Name each field that a
   row cannot give and what the session does with it.
2. Is the trade day's first stored row the exchange's start-up, so that a book seated from it is whole at 18:30, or
   does the book need rows from before the stored ones? What does `HistoricalFeed.messages` do at `feed.py:151-159`
   (the vendor's restatement, `verify_queues`, the snapshot count) that a row feed would skip, and is it needed?
3. What `decider_v2.py` reads from a packet, key by key, and whether each can be given from the tick's row and the
   rows before it through the known-at table with nothing known afterwards and nothing left out that it asks for.
4. Where the every-tick answer is taken from: are the rules' events of one tick (`engine.tick`'s return and the
   journal's signal rows) enough to say nothing, open, stay or close for that tick, naming the rule?
5. Does warming the rules from 18:00 make a trade or a journal row before 18:30, and how is the stretch's first tick
   kept clean of it? Does anything in the session stop the run by a clock (`run_clock.py:20`) that the suspended
   limits must lift?
6. The paper venue's fill model and fee model (`paper_execution.py:52-57`): what they do to a fill's price, and
   whether "gross" as written above holds.
7. Anything here that averages, pools, caps, ranks or drops a layer, hands a decider what is known only afterwards,
   or replaces instead of adding.

## AFTER THE REVIEWER'S ONE READ OF THE NEXT BUILD POINT (run 422, 2026-11-29, thirty-third session). NOT RUN.

Its report: `../reviews-20261124/REVIEW_RUN_422_TICKETS_40_41_05_THE_ONE_READ_OF_THE_NEXT_BUILD_POINT.md`. These are the plan's
words from here; where they differ from the section above, these hold.
CHECKED BY THE MAIN SESSION, because the reviewer could not reconcile it: LAST TIME'S RUN AND THE TEST ARE THE SAME HALF
HOUR. The kept journal of `ea4c1d2e` (branch `paper-runs/ea4c1d2e7e0c43168c150c8b2aef3960`, fetched by name; 4,033 rows:
449 signals, 1,710 paper orders, 1,684 fills) has its first tape time at 18:30:00 Eastern and its last at 19:00:00
Eastern of 2023-10-01, the evening that opens trade day 2023-10-02. The 9,699 and 9,707 are places counted from the
start of the first tape file; the half hour itself holds 2,271 rows. Its own start record names the plan it ran on
(`give_back_fraction` 0.2, the plain give-back plan), the instrument (`databento_instrument_id` 150611, NGX3) and a
maker and taker fee of 0.
THE EIGHT POINTS FOR THE BUILDER, each the reviewer's:
1. A row's `action` and `side` are text; `MboTape.apply` wants bytes (`feed.py:40,90-91`): the row feed encodes them. No
   column holds the instrument id: it is taken from the execution plan's `databento_instrument_id`, the same source
   last time's run used, and named in the run's header.
2. THE BOOK IS FED EVERY STORED ROW FROM PLACE 0 (the first stored row is the exchange's Sunday start-up, 07:05
   Eastern; the places run without a gap to 820,669). The rows gate and the feeder's walk leave the start-up rows
   out, so a book seated through the walk would lack every order entered before 18:00. THE MAIN SESSION'S WORD on the
   reviewer's question: this is the one use his standing rule allows for rows outside the trade day (seating the
   order book). So the row feed reads the stored row files in place order for the BOOK; the rules and both deciders
   are given only the ticks the rows gate passes, and the run proves that (the places handed to them are the
   gate's places, none more).
3. What the second decider reads (`state:exhaustion`, `state:dipole`, `state:before`, `state:book:bid:1`,
   `state:book:ask:1`, the signal's own line, the journal rows of the same rule and of a suspend-additions warning)
   is made from the stored row and the rows before it, each line with the row's OWN known time; no line's text is
   cut and no budget is applied (`signal_packet.py:896, :1121` are not used for this question).
   A SIGNAL FIRED BY A TIMER BETWEEN TWO ROWS has no row at its own moment: the sheet cannot say what the two lines
   were then. It is handed the last row before it, marked as such; the second decider as it stands answers that it
   cannot read it, and that is COUNTED as a gap of the setup, signal by signal, not worked around.
4. The paper position handed to the decider is the venue's own (`paper_execution.py:62, 92-95`), not the rules' list.
5. EVERY difference of the row-for-row check is kept (`feed_rows.py:549` keeps twenty today).
6. The session's clock stop (`session.py:232`, `run_clock.py:10`) and its budgets (`session.py:440-443, 539-541`) are
   lifted for this run through the session's own settings; where no setting exists, by the smallest change that
   leaves last time's behaviour as the default.
7. The every-tick answer is read from the journal rows written since the tick before (a timer's signal comes out
   before the rules see the tick; a trade's real close is the give-back exit; a rule's own close places no order).
8. The platform's change is one argument where the session makes its feed (`session.py:312-316`); what else reads the
   feed (`check_prefix`, `:314`; `trial.py:334-342`) is found and named by the builder.
FOR THE AFTERWARDS RECORD: `tools/decider/afterwards.py` reads quotes and prints only. WITH or AGAINST after each take
and skip is written from it; THE STEPS LEFT are laid beside it from ticket 48's table when that has his go, by the
tick's place (it is the same reading of the same stored step lines), and until then the column is named and empty.
GROSS, as the reviewer read it: a fill's price is the venue's last price, no fee is in a fill row and the plan's fees
are 0; the fill itself rests on the venue's own fill model (its place in the queue), as last time. Each trade's figure
stands beside the row's own bid and offer.
USED AS BUILT: the walk (the known-at handing, the carried-in count, the count of rows), the size of a question, the
timing of a tick and whether it kept up, the go file's reader, the two lines' comparison; the feeder's own second
copy of the rules stays only as a cross-check.
