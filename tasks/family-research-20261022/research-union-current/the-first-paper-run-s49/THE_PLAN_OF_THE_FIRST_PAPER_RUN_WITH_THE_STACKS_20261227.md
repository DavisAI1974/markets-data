# THE PLAN OF THE FIRST PAPER RUN WITH THE STACKS (forty-ninth session, job 1; 2026-12-27 UTC)

IT IS A PLAN. Nothing in it is built, nothing was run, no agent was started when it was written. No paper run is made on it: each
run waits for a go file of its own that holds Greg's words, and before each run it is said how many trades it will make a line for.

HIS WORDS IT STANDS ON. The page of the session, job 1: "THE FIRST PAPER RUN IS THE PAPER RUNNER WITH THE DECIDERS OVER A STORED
RESEARCH TRADE DAY"; "the SHORTEST PATH from the stacks to a paper run: only the steps a run cannot be made without"; "the stacks and
their pieces as entries the deciders are offered, each with its known-at word (nothing known only afterwards is handed to a
decider)"; "No run without my go". His answer of 2026-12-27: "Thinking is down, 2023-10-02 and yes, go ahead with job 1" (the first
run on trade day 2023-10-02; only the parts of U1 and U6 the new pieces touch). His answer 4 of the seven (2026-12-26): the readings
the fitting names that are known at a tick but stored under `afterwards/` "get a known-at entry checked on the real rows and read by
a reviewer (it touches the guard against knowing ahead), and are then handed". Standing: we build, we do not pick a winner; his
stacks are the base; nothing ranked, pooled or averaged; each trade day its own; gross (no fee, fill, slippage, cost, no mid price);
all pieces are valid and the paper trades test them; trade day 2023-10-18 unseen and 2023-10-16 not touched; AWS not used.

## 1. WHAT THE FIRST RUN OFFERS

A FILE OF 86 STACKS in the walk's own form (`root.fitting_walk.from_file` reads it back equal):
`scratch-kept-s49-20261227/main-session/first-paper-run/first-paper-run-stacks.json`, made by `make_first_run_stacks.py` beside it
(each stack's words: `first-paper-run-stacks-said.json`). NOTHING IS PICKED ANEW AND NOTHING IS RANKED. The list is:

| part | stacks | trades in the walk, 2023-10-02 / 2023-10-03 / 2023-10-17 |
|---|---|---|
| 1. his five bases as they stand (the walk's own `BASES`, his count) | 5 | 85 / 58 / 40 |
| 2. the same five with the count on our low | 5 | 155 / 60 / 38 |
| 3. every row the entry "N-27, THE THIRD LAY OF THE WALK" names in its kept output K.6: part A (the positive numbers better) | 16 | 852 / 813 / 709 |
| 3. the same, part B (the negative numbers to level; both sides of a layer where the entry laid both; conditions C-2 to C-6 are among them) | 47 | 4,651 / 4,636 / 3,815 |
| 3. the same, part C (the count on our low as the count, his count's side at the origin as a layer) | 9 | 59 / 38 / 17 |
| 4. the cell of condition C-1 (the five kinds left at the first of x3p and the turning; each count; with `prove`) | 4 | 1,541 / 1,601 / 1,784 |
| ALL | 86 | 7,343 / 7,206 / 6,403 |

All 86 are in a placed lay of the walk (`count_first_run_trades.py`, its output beside it; it reads the column `trades` only).
7,343 IS THE NUMBER OF STACK TRADES A RUN OF THE WHOLE OF TRADE DAY 2023-10-02 MAKES A LINE FOR, if the runner's trades equal the
walk's (section 4, the check). A condition (C-1 to C-6) is offered as its own cell, traded on paper like every other: the skip
criteria are his and are not made here.

EVERY STACK IS ITS OWN WAY OF PICKING: it takes a start where its layers pass and leaves at the first of its ways out, one trade at
a time, as the walk does. The 86 trade side by side, each its own book; none is set over another. How a decider picks among them
stays his.

## 2. WHAT WAS FOUND IN THE RUNNER AS BUILT, AND THE SHAPE THAT FOLLOWS

Read in the code and in the kept run's own header (run `13dd4a06`, the half hour 18:30 to 19:00 Eastern of trade day 2023-10-02:
2,271 rows of the stretch, 9,699 rows fed from the trade day's first row, 1,969 seconds, 3,442 MB):

1. THE FEED NEVER OPENS `afterwards/` (`tools/decider/feed_rows.py`, `unread_afterwards`), and every table of the fitting and the
   walk lies there. So what a stack reads at a start has to lie BESIDE THE ROWS, each row placed by the time it is known, with a
   known-at entry (his answer 4; the rule "a column lives by when its value is known").
2. THE TIME OF THE KEPT RUN IS THE HOLD CALLS OF THE 32 RULES' ORDER TRADES: 1,775 of 1,801 seconds (the architect's measure), 845
   trades, 460,981 hold calls; his estimate for a whole trade day that way is 360 hours and 18 TB. A stack takes one trade at a time.
3. THE FEED HOLDS A WHOLE STRETCH IN MEMORY AT ONCE: `Walk.__iter__` reads every per-tick layer for the whole span into Python
   rows before the first tick, `_fact_rows` every fact layer, and the rows gate (`root/tape.py`, not changed here) reads a whole
   rows file's columns into lists. Beside the rows of 2023-10-02 lie 1,321,096,721 cells (820,670 stored rows; 4 rows files); the
   machine has 16 GB. A WHOLE TRADE DAY DOES NOT FIT IN MEMORY AS BUILT, whatever the rules do.

THE SHAPE: (a) the first run is the paper runner over the WHOLE of trade day 2023-10-02 with the stack trader added and THE 32
RULES' OWN ORDERS OFF FOR THIS RUN (their signals fire and are journaled, their starts and the other kinds of start are laid
beside every exit as the runner lays them today under `--order-rules`; they send no order, so no hold call is made). That is this plan's reading of "the shortest path", HIS
TO CORRECT; the rules' orders over a whole trade day wait on MEASURE FIRST and R1 to R4 of the forty-seventh session's page, which
stay where they are. (b) A STACK'S TRADE IS LAID, AS D1'S LAID TRADES ARE: a direction, an origin, a close; both readings at the
quote (own; across); no order through the platform's venue and no fill. Sending a stack's trade as an order needs a rule in the
platform's own rulebook; it is not built here, and whether ticket 42's page is to show them is his then. (c) The feed is mended to
read forward in pieces, shown old against new on the kept half hour to lose nothing.

WHAT THE FIRST RUN CAN AND CANNOT SAY, SAID BEFORE IT IS MADE: over a stored research trade day, at the quote and gross, a stack's
paper trades are the walk's trades of that trade day if everything is right. The run does not find new figures for 2023-10-02. It
shows (i) that the stacks trade AT THE TICK from what the feed hands, with nothing known later (any line that differs from the walk
is a fault in the runner or something the walk knew ahead: both are worth finding); (ii) a runner that can carry them over a whole
trade day, for the other trade days and for ticket 42's paced run.

## 3. WHAT IS BUILT (five pieces; the names and columns below are a contract between them)

### B1. THE LAYERS BESIDE THE ROWS: `root/stack_layers.py` (new) and its check

`python3 -m root.stack_layers <trade day> --rows <daily files> --out <a folder outside them>`; trade days 2023-10-02, 2023-10-03,
2023-10-17 (2023-10-18 and 2023-10-16 refused before anything is read). It makes NOTHING NEW: it builds the walk's own day
(`root.fitting_walk.Day`, NOT CHANGED: its `U`, `C`, `members`, `one_of_the_ten`) and writes what the walk read AT A START, each row
with the time it is known. THREE FILES, each sorted by its placing key, small row groups (at most 2,000 rows):

- `stack-lines-<yyyymmdd>.parquet`: one row for every line of the walk's two tables that has an origin (the starts' lines, then
  the calls'). PLACED AT ITS ORIGIN: `origin_received_ns`, `origin_position_on_tape`. Columns: `table` (0 the starts, 1 the calls),
  `key` (`trade_line` or `call_line`), `kind` (the walk's nine words), `side` (+1 a buy, -1 a sell), `apart`, `apart_free` (the
  walk's two words for "no start"), `dipole_at_the_origin`, `origin_own_quote_steps`, `origin_other_quote_steps` (for a
  difference check against the feed's own row; the trader reads the quote from the row), `at_the_origin__<x>` for each of the ten
  ways out (`closed at the origin`, `no life at the quote`, or empty: the walk's `cat` AT_ORIGIN and NO_LIFE and nothing else of
  `cat`), and `m__<member>` for EVERY member of `Day.members`: the member's group on the line (its word, its sign word, or
  `not on this table`), exactly what a `member` layer tests.
- `stack-calls-<yyyymmdd>.parquet`: one row for every call of the two stored lines that has a tick (`Day.C`). PLACED AT THE
  CALL'S TICK: `tick_received_ns`, `tick_position_on_tape`. Columns: `call_line`, `line`, `hump`, `way`, `is_a_flip`, `began_by`,
  `seen_at_its_tick`, `standing__<s>` for the five standings, `flips_buying_less_selling_<form>` for the 51 forms. Written in the
  order (tick, line, hump).
- `stack-closes-<yyyymmdd>.parquet`: one row for every line and each of the ten ways out that closed it AFTER its origin
  (`cat` in CLOSED_LATER). PLACED AT THE CLOSING TICK: `close_received_ns`, `close_position_on_tape`. Columns: `table`, `key`,
  `way`. No result is in it: the quote at a close is read from the feed's rows by the trader.

A RECEIPT `STACK-LAYERS-<yyyymmdd>.json`: the tables read by sha256, the program by sha256, and FOR EVERY COLUMN ITS SOURCE AND
ITS KNOWN WORD as the tables' own receipts hold it (`X["known"]`), and the counts of rows. WHAT IS REFUSED, in the program: a
column of the calls layer whose known word is not "at the call's own place on the tape" or "at the call's tick" (or a key); a
column of the lines layer whose word is not one of `fitting_counts.EARLY` (or a key); a member that `Day.members` does not hold (a
third, a tenth, a later-known word); the trade day's own net way; a close at or before its line's origin; a tick, an origin or a
closing tick that is not a stored row the gate passes. A refusal stops the program and is handed back; nothing is written round it.
THE CHECK (real stored tables only, no made-up number): every row of each layer equals the walk's own arrays read a second way
(straight from the placed parquet files for the stored columns); the three files' keys are in order; the counts in the receipt.

### B2. THE KNOWN-AT ENTRIES

Three entries, each `columns='ALL'`, `kind='known'`: `stack-lines` (`time='origin_received_ns'`, `pos='origin_position_on_tape'`),
`stack-calls` (`tick_received_ns`, `tick_position_on_tape`), `stack-closes` (`close_received_ns`, `close_position_on_tape`); each
`shown_by` the receipt's known words and the program's lines. Added to the source file
(`paper-trading-20261123/tickets-44-20261124/KNOWN_AT_TABLE_38_20261129.json`, a dated change, entries only added) and mirrored in
`tools/kgraph/known_at.py` as that module's own rule says; its check extended.

### B3. THE FEED READS FORWARD IN PIECES: `tools/decider/feed_rows.py` (`root/tape.py` is not changed)

(a) the copy of the rows the walk makes for itself is written in parts of at most 20,000 rows, so the rows gate holds one part at a
time; (b) the per-tick layers are read a window of ticks at a time; (c) a fact layer whose file is in the order of its placing key
is read forward a row group at a time (the key columns alone are read whole first and their order checked; a layer not in order
is read as today); (d) `Walk(..., only_layers=None)`: with a list, only those layers are opened and every other is named in
`not_handed` with the words "not asked for by this run" (the default hands everything, as today). THE PROOF, old against new: over
the span of the kept half hour (the 9,699 rows from the trade day's first row) every tick the new walk yields equals the old
walk's (position, received time, row, per-tick rows, facts in their order, what the first tick of the stretch carries in), and
the walk's own receipt fields are equal; the peak memory of each is written. Reading stored rows through the feed with no decider,
no order and no trade is a check of the feed, not a paper run.

### B4. THE STACK TRADER: `tools/decider/stack_trader.py` (new)

It is handed ticks (`feed_rows.Tick`) and nothing else: it opens no file but the file of stacks, and never anything under
`afterwards/`. From `root.fitting_walk` it takes only words and names (`from_file`, `key_of`, `words_of`, `why_not_said`, the
constants); it never builds a `Day`.

AT EVERY TICK THE GATE PASSES (the rows before the stretch too: they bring the calls up to date; no trade is taken before the
stretch), in this order:
1. THE CALLS handed at this tick (`stack-calls`), in the order handed: for each stored line the count's sign in every form
   (empty counts as zero) and its last side kept through zero; the last flip to each side; the last flip at or above each tenth of
   each standing, either way; and, for each count a stack names, whether "the count came over at this call" (the call's way times
   the side after it above zero, and the call's way times the side before it not).
2. THE CLOSES: for an open trade (origin p0, this tick p > p0) a part of its way out says close at this tick when: (the one of
   the ten) a `stack-closes` row of its line and that way is handed; (the count turning) a call of the count's line is handed
   whose tick is after p0 and after which the count has turned (ours: side times sign at or below zero; his: below zero); (C14) a
   flip of the named line against the trade at or above the tenth is handed, its tick after p0; (C15) the row is a print strictly
   on the side against the trade of the trade day's first print.
3. AT THE LAST ROW OF AN EXCHANGE EVENT: a trade a part closed in this event is closed HERE: the own-side quote on this row less
   the own-side quote at the origin (`own`), `across` = `own` less the gap at the origin; closed by the part that is not one of
   the ten where two spoke in one event (the walk's order of parts); an empty own-side quote is said, with no figure.
4. THE LINES handed at this tick (`stack-lines`; a line handed at a tick that is not its origin is an alignment error and stops
   the run), the starts' before the calls', then by key. For each stack that names the line's kind and for which it is a start
   (`apart` where the way out holds one of the ten, `apart_free` where it holds none): the count with the trade, each layer as the
   walk reads it (`dipole`, `push`, `brought`, `member`, `last flip at or above`, `came over`), both quotes standing on the row,
   the way out not closed at the origin and with life at the quote. TAKEN where all hold and the stack is free: no trade of its
   own open, this origin at or after the row its last trade closed on and after that trade's origin; under `prove`, after a trade
   closed by its one of the ten, a line on that side is passed over until its quote to be opened at stands strictly beyond that
   trade's.
AT THE END OF THE RUN an open trade is marked at the last event's end that held both quotes.

WHAT IT WRITES. `stack-trades.jsonl.gz` in the run's folder: one line when a trade is taken and one when its record ends, with the
walk's own names (`table`, `key`, `kind`, `side`, `origin_position_on_tape`, `close_event_end_position_on_tape`, `closed_by`,
`no_own_side_quote_at_the_close`, `own_steps`, `gap_steps`, `across_steps`), the seconds, every layer's reading at the origin, and
`record_ends` in U6's FOUR WORDS: closed; open; cut by the end of the stretch; cut by the end of the trade day. U1, the part the
new pieces touch: a layer with no reading says which kind in a field `kind` it sets (`none yet`; `not on this table`; `empty`),
once, at the origin; it does not pass, as in the walk. In the run's header, for each stack, the walk's own counts by their names
(`lines_offered`, `passing`, `passing_while_a_trade_was_open`, `passed_over_by_prove`, `trades`, `closed`, `open`, the four sums),
the sha256 of the file of stacks (U5: one version a run, named on the run), and `stack-pieces.json`: every piece the stacks read
(start kinds, layers, counts, ways out) as an entry with its kind (entry, hold or exit), its mechanism in the walk's words, the
code that reads it, and THE LAYER AND COLUMN IT READS WITH THAT COLUMN'S KNOWN-AT ENTRY. A difference between a line's stored
origin quote and the feed's own row is written whole to the run's differences file.

### B5. THE RUNNER'S OPTIONS, THE CHECK BY THE FEED ALONE, AND THE COMPARE

- `tools/decider/paper_from_rows.py`: `--stacks <file>` (off unless given: without it the run is byte for byte what it is today)
  joins the trader to the driver's tick; `--order-rules none` (new word): every rule's and every manager's start sends no order;
  the header gains the time spent in each part of a tick (the feed, the platform's step, the laid lines, the stacks) and the
  memory at the stages of the run.
- `python3 -m tools.decider.stack_trader --rows .. --trade-day .. --from-ns .. --to-ns .. --stacks .. --go .. --out ..`: THE
  TRADER OVER THE FEED ALONE (`only_layers`: the rows and the three stack layers; no platform session, no rule, no order, no
  journal). It is refused without a go file, as the runner is.
- `tools/decider/stack_compare.py` (research side: it reads `afterwards/` and is never imported by the runner or the trader; run
  after a run has ended): for every stack, the walk's own `Day.walked` and `Walked.go` over the lines whose origin lies in the
  run's stretch, against the run's `stack-trades` line by line (the line, the side, the origin, the row it closed on, what closed
  it, `own`, the gap, `across`; for a trade cut by the end of a stretch only the first four); for a run of a whole trade day also
  against the walk's placed file of trades. Every line that differs is written whole; none is counted away.

## 4. THE GUARD AGAINST KNOWING AHEAD: WHAT THE REVIEWER READS BEFORE ANYTHING IS BUILT

G1. That a LINE EXISTS is known at its origin: each of the five kinds of start is a print decided at its own tick
    (`root/swing_lows.py`, `root/swing_trades.py`); a call is a hump's first read; nothing later makes or unmakes a line.
G2. Every column of `stack-lines` is known at the origin: the walk's own rule for a member (`fitting_counts.EARLY`; words or sign;
    never a third or a tenth); `apart` and `apart_free`; `at_the_origin__<x>` (only the two that read the settled quote can close
    at the origin; "no life" is the quote bail's own word at the origin). That a line is NOT closed at the origin is known there.
G3. Every column of `stack-calls` is known at the call's tick: the count after the call in each form, a flip's standing "among the
    flips of the line before it", how it began; a call not seen at its tick.
G4. A row of `stack-closes` says only that a way out closed at a tick, handed at that tick: each of the ten is decided at its own
    tick from prints, quotes and the two lines up to it. That a way out never closes is in no row and no column.
G5. THE ORDER AT ONE TICK (calls, closes, the event's end, lines) gives what the walk's `searchsorted` sides give: a call at the
    origin's own tick counts for the count at the origin and is no turning; a close on the row a line's origin lies on frees the
    stack for that line.
G6. `prove`: the walk sets its rule's side when the trade is taken from whether it will be closed by its one of the ten; the
    trader sets it when the trade closes. No line is weighed between the two moments.
G7. An empty cell is carried forward only, never back (U4); a layer that reads nothing does not pass.
G8. THE KIND `known` in the feed (`Walk._known`): a row is handed at the first tick at or after its (time, place), never before.
G9. What the compare proves and what it does not: with the closes handed from the stored table, equality proves the handing, the
    order, the one-at-a-time rule and the quotes; it does not prove again that each of the ten is decided at its tick (that rests
    on the join table's own program and its reviews). A maker of the ten at the tick from the tape alone, which a live tape needs,
    is NOT built here and is listed as owed before any live run.

## 5. THE ORDER OF THE WORK, WHO DOES IT, AND WHAT WAITS FOR HIS GO

| step | who | what | waits for his go |
|---|---|---|---|
| 1 | reviewer, run 1065 | reads this plan (section 4 above all) before anything is built | no |
| 2 | builder, run 1066 | B1 and B2 with their checks | no |
| 2 | builder, run 1067 (beside 1066; no file in common) | B3, B4 and B5 with the checks that can be made without a run (the feed's old against new; the runner without `--stacks` unchanged; a check's go of at most 50 rows) | no |
| 3 | reviewer, run 1068 | the whole diff; the known-at entries on the real rows | no |
| 4 | performance auditor, run 1069 | runs 1065 to 1068, each its own row, the report kept word for word | no |
| 5 | main session | the three layers and their receipt made for the three research trade days and PLACED beside the rows (one new commit on each `root-rows-<trade day>` branch, pushed by its name without force) | no (it is job 1's known-at work; not a paper run) |
| 6 | main session | THE CHECK BY THE FEED ALONE over the whole of trade day 2023-10-02 (7,343 stack trades expected), then the compare | YES, a go file of its own |
| 7 | main session | THE MEASURE on the kept half hour with the paper runner: `--order-rules none`, `--stacks`; time by part, memory, bytes; from it the time and the size of the whole trade day are said | YES, a go file of its own |
| 8 | main session | THE FIRST PAPER RUN: the paper runner over the whole of trade day 2023-10-02, then the compare | YES, a go file of its own |

Steps 6 and 7 are put to him together when step 5 is done, each with its count. A mend that a step shows is needed is a builder's
short run with its plan and brief, and the step is made again for the mended part.

## 6. NOT BUILT HERE, SAID SO THAT NOTHING IS LOST

The 32 rules' orders over a whole trade day (his two named measures: one hold call taken apart; how many trades stand open through
a whole trade day; then R4, R3, R1, R2); a stack's trade as an order through the platform's venue; the stacks' start lines laid
beside every exit of the register; the stack pieces joined to the hold call's options; the stack pieces' claims read into the
graph (ticket 28, job 2); a maker of the three layers at the tick from the tape alone (G9); the rest of U1, U5 and U6 (the
forty-seventh session's page, job 3) and that page's other short runs; more stacks than the 86 (any file in the walk's form can be
offered to a later run).

## 7. DATED NOTE (2026-12-27 UTC): REVIEWER RUN 1065'S READ, TAKEN. WHERE THIS NOTE AND THE BODY ABOVE DIFFER, THE NOTE HOLDS

The read, word for word: `paper-trading-20261123/reviews-20261124/REVIEW_RUN_1065_THE_PLAN_OF_THE_FIRST_PAPER_RUN_WITH_THE_STACKS_BEFORE_ANYTHING_IS_BUILT.md`
(it read this plan at markets-data `24792e5b`, Markets `4e9eb27`, the platform `7cf28a1`). IN SHORT, ITS WORDS: no look-ahead found
in the three layers; no place found where the walk takes or refuses a line by something not known at that line's origin; the
order of B4 written out event by event over the walk's own arrays gives, for all 86 stacks on 2023-10-02, the walk's own lines,
closing rows and `closed_by` (7,343 against 7,343; no stack differs) ONCE `prove` IS SAID WHOLE (M5). SIX MUSTS, none of which
changes the shape. COUNTS OF LINES IT MEASURED ON 2023-10-02 (no result among them), for the builders to hold theirs against:
28,954 lines, all with an origin, every origin an event's last row; 317 members; 258,286 closes, none at or before its origin;
only `bq` and `x3q` hold a word at the origin (7,133 lines each); 8,951 origins hold more than one line (12 at most); 1,954 of the
7,343 trades are taken on the very row the stack's trade before closed on; in 100 trades two parts spoke in one event; 50 trades
stand open at the end.

### THE SIX MUSTS, EACH TAKEN AS A CHANGE OF THE PLAN'S WORDS

M1 (B1, the refusals). `at_the_origin__<x>` is THE ONE DERIVED COLUMN WHOSE SOURCE COLUMN'S WORD IS LATER (the column `<x>` is
"at its tick"). It may hold only `closed at the origin` or `no life at the quote`; the program refuses if it is filled for any
way out but `bq` and `x3q` (the two that read the settled quote at the origin); its known word in the receipt is the origin, with
that reason; on every other line it is empty, and an empty cell says nothing of a later close. In `stack-closes` the only source
words allowed are the ten's own "at its tick" word and keys; no row is written for a way out that did not close.

M2 (B2, its check). `tests/agent_program/test_known_at.py` holds today that the table's layers are EXACTLY those the three
branches hold. Until step 5 (the placing) the check names the three layers in a list `NOT_PLACED_YET` and holds everything else
exactly as today; in the change that records the placing the main session empties the list and brings the counts up to the
branches' new tips. The check is green at both, and never asserts less of a placed layer.

M3 (B3 and B5: "byte for byte what it is today"). Once the layers are placed, every run would be handed them. So: THE THREE STACK
LAYERS ARE HANDED ONLY WHEN ASKED FOR. `feed_rows.ONLY_WHEN_ASKED = ("stack-lines", "stack-calls", "stack-closes")`;
`Walk(..., only_layers=None, asked_layers=())`: a layer of that list is opened and handed only when `asked_layers` or
`only_layers` names it; otherwise the walk opens none of them and names each in `not_handed` with the words "not asked for by
this run". Without `--stacks` every record of a run is what it is today BUT FOR those three names in `not_handed` and the
receipt's name (`STACK-LAYERS-<yyyymmdd>.json`) in the list of documents. The check is made with the three files IN the folder.

M4 (B3, the proof). The span of the kept half hour (9,699 rows) crosses no border of the mend. So the part size and the window
are PARAMETERS, and the proof is: (i) old against new over the kept span with a part and a window small enough that several
borders fall inside it, and once with the sizes a run uses; (ii) old against new over a short window across EACH of the three
borders of the stored part files of the rows (parts of 262,144, 262,144, 262,144 and 34,238 rows) and over the trade day's last
rows (the old walk with no rows before the window, so it holds the window alone); (iii) FOR EACH LAYER, OVER THE WHOLE TRADE DAY,
the new walk's count of rows handed and of rows with no time equals the count read from the files' keys: a small program
`tools/decider/feed_counts.py` (new; through the feed only: no decider, no order, no trade), checked by the builder on the kept
span, and RUN OVER THE WHOLE TRADE DAY BY THE MAIN SESSION AS PART OF THE MEASURE (step 7; it makes no trade line, and it gives
the feed's own time and memory over a whole trade day as a measure).

M5 (B4 and G6, `prove`). The walk replaces the remembered side at EVERY trade taken. So: under `prove`, TAKING any trade, on
either side, CLEARS the remembered side; when a trade closes and its `closed_by`, settled at the event's end, is its one of the
ten, the side and that trade's quote to be opened at (the ask for a buy, the bid for a sell) are remembered. (Measured by the
reviewer with no clearing: one `prove` stack differs, 7,341 trades against 7,343.)

M6 (the shape; SAID TO HIM, HIS TO CORRECT; the builders do not wait on it). IN THIS RUN NO DECIDER IS ASKED ANYTHING: not the
second decider at a start (a rule whose orders are off never reaches it: the platform's `session.py`, lines 433 to 449), not the
hold call (no order's trade is open). The stacks trade by their own rules, side by side; `stack-pieces.json` lists the pieces
with their known-at entries and offers them to no one. His page's words are "THE PAPER RUNNER WITH THE DECIDERS" and the stacks
"as entries the deciders are offered": THE STACK PIECES AS OPTIONS IN FRONT OF THE DECIDERS ARE THE NEXT STEP (section 6), and how
a decider picks among them is his and is not answered.

### THE NOTES, TAKEN

N1. B3 reads "a batch of rows at a time" (`iter_batches`), each file opened once and read forward once; never a whole part read
again for each window (every fact layer stored today is one file of ONE row group, and a part of a per-tick layer is 262,144
rows by up to 328 columns). N2. THE ORDER OF EACH LAYER'S FILE IS PART OF THE CONTRACT (rows that share one key are handed in the
file's order): `stack-lines` by (origin time, origin place, table, key); `stack-calls` by (tick time, tick place, line, hump);
`stack-closes` by (closing time, closing place, table, key, way). The parts B3 writes of the rows keep names that sort in the
rows' order. N3. The trader over the feed alone ALWAYS builds `Walk(..., warm_ns=None)` (from the trade day's first row), and its
command line takes `--platform` (the go file's reader needs it). N4. The runner's header writes the bytes of the opening records
at the stages of the run; step 7 says the whole trade day's memory from the measure before step 8 is put to him. THE REVIEWER'S
ARITHMETIC, NOT A MEASURE: every rule's opening keeps two whole ticks to the run's end, orders on or off (16,671,831 bytes for
the kept half hour's 2,271 rows); at that rate a whole trade day is about 6 GB beside the run's own memory. STEP 6 DOES NOT CARRY
THIS (no rule, no platform). N5. The compare also holds, for each stack, the walk's own counts (`lines_offered`, `passing`,
`passing_while_a_trade_was_open`, `passed_over_by_prove`) and the seconds. N6. A PRINT is a row whose action is T (other rows hold
a price too). N7. The trader's header names every branch a stack of the run used; a branch no stack of the run used (among the
86: `bq`, `x3q` and so `at_the_origin__<x>`; the print across; `brought`; the count read above zero) is said there as BUILT, NOT
SHOWN EQUAL ON A RUN. The compare is made after every run, so a later run that offers a stack using such a branch shows it then.
N8. THE 86 STACKS WERE REACHED AFTER SUMS WERE SEEN: they are FITTED to these three trade days (the walk's own head and
`READ-FIRST.txt` say so; the first lays walked between 5,559 and 5,774 stacks on each trade day and the third lay 18,225 on each). A run over the same
trade day shows the trading at the tick, never that a stack holds on a day it was not fitted to. N9. A CORRECTION OF SECTION 2,
POINT 2: "1,775 of 1,801 seconds", "360 hours" and "18 TB" are THE ARCHITECT'S figures, not ours, and are not checked by us; what
our own kept header holds is 1,968.774 seconds of wall clock, 1,815.4 seconds in the ticks, 460,981 hold calls and 845 order
trades. Step 7 gives our own split.

### THE BUILD IS SPLIT IN THREE, AND WHAT STEP 6 NEEDS COMES FIRST

| step | who | what | waits for his go |
|---|---|---|---|
| 1 | reviewer, run 1065 | DONE: this note | no |
| 2a | builder, run 1066, beside builder, run 1067 (no file in common) | 1066: B1 and B2 (M1, M2, N2). 1067: B3 alone (M3, M4, N1, N2) with `feed_counts.py` | no |
| 2b | builder, run 1068, after both hand back | B4 (M5, N3, N6, N7), the trader over the feed alone, the compare (N5): ALL THAT STEP 6 NEEDS | no |
| 3 | reviewer, the next free number | the diff of 2a and 2b; the known-at entries on the real rows | no |
| 4 | performance auditor | every run, each its own row | no |
| 5 | main session | the three layers made and PLACED for the three research trade days; the list of M2 emptied | no |
| 6 | main session | THE STACKS TRADED AT THE TICK BY THE FEED ALONE over the whole of trade day 2023-10-02 (7,343 stack trades expected), then the compare | YES, a go file of its own |
| 7 | main session | THE MEASURE: `feed_counts` over the whole trade day (no trade line); and, once the runner's options are built, the kept half hour with the paper runner | YES |
| 2c | a builder's short run, with its own read by the reviewer | the runner's options (B5's first point: `--stacks`, `--order-rules none`, the header; N4) | no; NOT STARTED BEFORE HIS WORD ON THE QUESTION BELOW |
| 8 | main session | the paper runner over the whole of trade day 2023-10-02 with the stacks, then the compare | YES, a go file of its own |

PUT TO HIM (the reviewer: "which of them he calls the first paper run is his"): EVERY STACK TRADE OF THIS SHAPE IS MADE AT STEP 6.
Step 8 is the same stacks inside the paper runner with the 32 rules signalling beside them: with no decider asked (M6) its stack
trades are the same lines; it adds the rules' signals journaled and their starts laid, the platform's time, and a memory over a
whole trade day that is not yet shown to fit (N4). His page names the paper runner; so the runner's options stay in the plan and
are built unless he says step 6 is the first paper run and the paper runner waits for the step in which the deciders are offered
the pieces.

## 8. DATED NOTE (2026-12-27 UTC): HIS ANSWER ON WHICH RUN IS THE FIRST PAPER RUN. THIS NOTE HOLDS OVER SECTIONS 1 TO 7 WHERE THEY DIFFER

HIS WORDS, to the question "Do you want the feed-alone run to be the first paper run, with the paper runner held for the step
where the deciders are offered the pieces?": "Yes, make the feed-alone run the first paper run".

SO: THE FIRST PAPER RUN IS STEP 6: the 86 stacks traded at the tick by the feed alone over the whole of trade day 2023-10-02,
each stack by its own rules, side by side, each trade laid at the quote in both readings, then the compare with the walk. 7,343
stack trades are expected. No decider is asked anything in it (M6); no order, no fill, no platform session, no rule of the 32.
IT STILL WAITS FOR HIS GO, on a go file of its own that holds his words. BESIDE IT, in the same pass or just before it and under
the same go: `feed_counts` over the whole trade day for the three stack layers alone (M4 (iii) for the layers this run reads; it
makes no trade line).

HELD, NOT BUILT NOW, FOR THE STEP IN WHICH THE DECIDERS ARE OFFERED THE PIECES: the runner's options (step 2c: `--stacks`,
`--order-rules none`, the header's time by part and memory); the measure on the kept half hour with the paper runner and
`feed_counts` over the whole trade day for every layer (step 7); the paper runner over the whole trade day with the stacks
(step 8). They stay in section 6's list of what is not built here, with what the reviewer said of the memory (N4).

THE ORDER NOW: builder runs 1066 (done: the three layers), 1067 (the feed) and 1069 (the known-at entries of the 25 layers under
`afterwards/`); then builder run 1068 (the stack trader, the trader over the feed alone, the compare); the reviewer's read of all
of it and of the known-at entries on the real rows; the performance auditor; the three layers placed on the daily files; then
THE FIRST PAPER RUN on his go.

## 9. DATED NOTE (2026-12-27 UTC): A COUNT CORRECTED, THE LAYERS PLACED, HIS GO, AND WHAT STILL STANDS BEFORE THE RUN

A COUNT OF THIS PLAN CORRECTED (auditor run 1071, the fourth of its lines; builder run 1067 found it): where sections 1 to 7 say
"9,699 rows" of the kept half hour's run, those are the PLACES FED, 0 to 9,698; the rows gate passes 9,230 of them as ticks (places
469 to 9,698: the 469 places before are no tick of the gate), 2,271 of those in the stretch. A walk of the feed over that span
yields 9,230 ticks.

REVIEWER RUN 1070 read the three layers as built and made, on the real stored rows of the three research trade days, and the
known-at entries, BEFORE THE PLACING: nothing in the layers to mend; one must in words (a sentence of the 25 afterwards entries),
taken by one added line of the source file (markets-data `663db103`) and the table's note (Markets `efd71d1`). THE THREE LAYERS AND
THEIR RECEIPT ARE PLACED beside the rows, one new commit a branch: `root-rows-20231002` `16990a8`, `root-rows-20231003` `b0c7be8`,
`root-rows-20231017` `9a7fc2e` (the placing script and its outputs: `scratch-kept-s49-20261227/main-session/first-paper-run/`).
The list `NOT_PLACED_YET` is empty and the known-at check passes whole on the new tips (15 passed, 2026-12-27T03:00:45Z).
ITS NOTES, NOT TAKEN INTO A PROGRAM (each kept here so that it is not lost): the comment at `root/stack_layers.py:48` is not exact
(four members' source words are later than the origin; their values are known at the origin) and is left, because changing the
program's text would make the receipts name another text; the layers' check holds 307 of the 317 members and the whole choice of
the closes only against the walk's own arrays (the reviewer's own second reading covers these three trade days); the planes path
of the decider door would now put the three stack layers in every packet it builds, and `root/research_steps.py` run again would
lay them beside every step (nothing in them is later than the tick; neither is run for the first paper run); a figure check of
`tests/agent_program/test_decider.py` (lines 675 to 679) was behind the branches before this session and is brought up after the
trader is built.

HIS GO: "Yes go", to the question whether the first paper run may be made as soon as the reviewer has read what is built and has
nothing left to mend (the go file: markets-data `paper-trading/go/go-20261227-first-paper-run-the-stacks-by-the-feed-alone.json`;
one run).

WHAT STILL STANDS BEFORE THE RUN, in order: builder run 1068 ends (it stopped once: its check's own stretch of 50 rows held no
trade; three stretches were chosen on the research side by a kept script and given to it); the unpacked daily files of this
machine are brought to the new tips and the feed's checks are run once on them (the daily files changed); ONE READ BY THE REVIEWER
of the feed's mend (Markets `1093767`), the trader, the compare and their check: his condition names it, and auditor run 1071 says
it too; the audit of runs 1068, 1070 and that reviewer; then the run. A WHOLE TRADE DAY HAS NOT BEEN WALKED BY THE NEW FEED: its
time and memory have no measure yet (auditor run 1071); the run itself is the first measure, and it is started in the background
under the two locks with its peak read.
