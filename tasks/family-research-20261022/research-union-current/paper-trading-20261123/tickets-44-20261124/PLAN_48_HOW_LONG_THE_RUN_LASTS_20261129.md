# Ticket 48, the new plan: how long the run lasts after a step, set beside everything in play at that step (2026-11-29, thirty-second session)

NOT RUN. NOTHING IS CALCULATED until the reviewer has read this plan (run 405) and Greg has given his go, told first
with the limits and the counts of lines below. The first plan (`PLAN_48_THE_NATURAL_GAS_FIGURE_20261129.md`, one
figure) is set aside and stays in git as written.

## His words this plan is held to (Greg, 2026-11-29)

"when we do a trade tracking whether it goes with or against us is the most important thing"; "If it's going with us
then we ride it as long as we can"; "That's what all of our dipole research and everything else is for to figure out
how long that run will last after we make the trade"; "We should be looking at all of the data depth that we have to
make decisions"; "I feel that the number was arbitrarily put in there and is now holding some significance it
shouldn't". So: no figure is sought and none is chosen by code. Every step gets its own line; how long its run went
on after it stands beside everything that was in play at it.

## What is already stored, and is NOT made again

- THE STEP LINES. `root/calcs/move_steps.py` (run 2026-11-17) wrote, for every step of a trade leg, of a run of the
  best bid and of a run of the best ask, one line of 32 columns with what was in play once that tick was done, and one
  closing line per ended move with its steps in all (`calc-move_steps-facts-<trade day>-part*.parquet` on the branches
  `root-rows-20231002`, `-20231003`, `-20231017`, `-20231018`). Lines stored: 78,468; 84,596; 82,827; 78,277.
- THE TWO NATURAL GAS LINES (the crypto formulas on the natural gas tape): `crypto-ng-tick-line-20s-<trade day>.parquet`
  (exhaustion, 20 seconds) and `crypto-ng-tick-lean-60s-<trade day>.parquet` (dipole, 60 seconds).
- THE COUNTS AT A MOVE'S FIRST STEP. `root/research_threads.py` (2026-11-23) laid the two lines beside each move's
  FIRST step and counted, per trade day: how much of a move was left at its first step; each line's SIDE at the first
  step against one step only or a second step (`strategy-20261123-claude/EVIDENCE_COUNTS.md`).
- THE OTHER STORED LAYERS of each trade day's branch (63 layers; `tickets-44-20261124/KNOWN_AT_TABLE_38_20261129.json`,
  held as data in Markets `tools/kgraph/known_at.py`), each with the rule that says at which tick a row of it is known.

WHAT IS NOT IN GIT, and is all this plan adds: the steps left after EVERY step (not only the first), the two lines'
VALUE at every step (only their side at the first step is counted), and every other layer in play at the step.

## How many lines it makes (from counts already in git; nothing was opened to get them)

One line for each stored STEP line. From `EVIDENCE_COUNTS.md` (its six tables "how much of a move was left at its
first step", each row "N steps in all" times its count): the ended moves are 33,128; 36,451; 34,334; 32,262 and their
step lines 45,337; 48,140; 48,489; 46,010. Those sums fall short of the stored facts lines by 3, 5, 4 and 5: the step
lines of moves still going at the last tick, which have no closing line. SO THE TABLE HAS, per trade day:

| Trade day | 2023-10-02 | 2023-10-03 | 2023-10-17 | 2023-10-18 |
|---|---:|---:|---:|---:|
| step lines (one line each in the new table) | 45,340 | 48,145 | 48,493 | 46,015 |

The program proves each count against the stored facts table before it writes (step lines read = the figure above;
if not, it stops and writes nothing). No trade day is added to another in any table.

## The table: `research-steps-<trade day>.parquet`, one line per step, three groups of columns

A. THE STEP, from its stored line as it is: the move (trade leg, run of the best bid, run of the best ask), its
   direction, the tick it started at, which step this is, the step's tick (place on the tape) and received
   nanosecond, the price reached; and whether the step falls in a marked settle stretch (kept, marked, counted apart).
B. IN PLAY AT THE STEP: only what was known at the step's own tick.
   1. The step line's own columns, unchanged: the 20-second flow bought and sold, the run of trades on one side (side,
      size, trades), the best bid and ask with size and orders at each, each side's total size, the nine peak columns.
   2. The two stored natural gas lines, each line's VALUE as stored, read BY PLACE ON THE TAPE (the last stored read at
      or before the step's place; `research_threads.line_at`, the reading corrected on 2026-11-23), each in its own
      column. No new line is made and nothing is called dipole or exhaustion but these two.
   3. Every other stored layer the known-at table places in the packet (its kinds `tick`, `known`, `moment`, `end`),
      placed by that table's own rule and columns, at or before the step's tick: for a layer with a row per tick, the
      row of the step's tick; for a layer of facts, the newest row known by then, with that row's own known place
      beside it so its age by place can be read. Columns as stored, each named `<layer>.<column>`. A layer with no row
      known yet at a step is empty there (empty, never 0).
   NOT LAID BESIDE A STEP: what the table keeps `afterwards` (18 of its 72 entries as `tools/kgraph/known_at.py` holds
   them at Markets `50b42f1`) and its four `out` entries (the crypto and ng program's own trades): as the table has
   them. Laid beside a step: its 50 entries of the kinds `tick` (21), `known` (17), `moment` (3) and `end` (9).
C. AFTERWARDS, known only after the step, every column named `after_...` and never read into group B:
   - `after_next`: WITH when the same move took another step; AGAINST when the move's closing line comes with no
     further step; `none` when the move was still going at the trade day's last tick. Read from the side of a trade
     taken with the step (a rule that trades against the step reads the same column from the other side).
   - `after_steps_left`: steps the same move made after this one (its stored steps in all minus this step's number);
     `none`, never 0, for a move still going. This is "how long the run lasted after".
   - the move's end as stored: the tick and nanosecond it ended at, the price it ended at, what it gave back.

## The counts (in the receipt `RESEARCH-STEPS-<trade day>.json`, each trade day alone)

For each column of group B that holds a word, a side or a sign: the count of step lines by move and direction, by
step number, by that column's stored word (for the two lines and the flow: with the move, against it, at zero,
empty, as `research_threads.sided` already does), and by `after_steps_left`. One table per layer. A column that holds
a size or a count along a scale gets NO cut-off: its values stand on the lines, every step its own line, and are not
tabled. No rate, no average, nothing pooled across trade days or across moves, nothing ranked, nothing capped.

## Where the code goes (the main session's choice, for the reviewer to speak to)

A NEW program `root/research_steps.py` beside `root/research_threads.py`, outside `root/calcs/` as that one is (it
calculates nothing on the tape; it lays stored lines side by side). It takes its readers from `research_threads`
(`parts`, `the_lines`, `line_at`, `the_quote`: the rows are read through the rows gate of `root/tape.py`, as now) and
writes its own table and its own receipt. `research_threads.py`, its two tables and its receipts are NOT touched, so
nothing stored is made again and no stored count changes. The known-at rule is read from `tools/kgraph/known_at.py`
(the table as data). Command: `python3 -m root.research_steps <yyyymmdd> --rows <folder of the trade day's stored
files> --out <folder>`.

## The rules it is held to

Only the four trade days, through the gates of `root/tape.py`. Everything at the tick, by place on the tape, timed
to the nanosecond; nothing on a time grid; no window chosen here (the 20 and the 60 seconds are the stored lines'
own). Each event its own line. Gross only. No made-up data: the check file reads real stored lines of 2023-10-02 at
a named commit of `root-rows-20231002`. THE LEAKAGE RULE, proved on EVERY line and not on a sample: for every value
of group B the program asserts that the place it was known at is at or before the step's place, and stops if one is
not; group C is written from the closing line only and is never an input to group B. Whether `odcore/leakage.py` is
also to be run here (it is the gate before a backtest; this makes no entry, no exit and no result figure) is a point
for the reviewer; if it says yes, the gate is run on group B before the table is written.

## The run, for his go (told with its limits; nothing starts before it)

- BUILD (no go needed beyond the reviewer's read): builder, `root/research_steps.py` and its check file, the failing
  check first; one reviewer read of the diff; their auditor. Limits are written and told when the reviewer is back.
- THE CALCULATION (HIS GO): the program run once per trade day from the stored files, 2023-10-02 FIRST AND ALONE as
  the canary, the other three only when its counts prove. It needs the four branches `root-rows-<trade day>` fetched
  by name into a scratch folder (stored files only: no tape file is opened, the engine is not started, no model, no
  tokens). Lines made: 45,340; 48,145; 48,493; 46,015. Limit told for the go: 30 minutes of wall clock for each trade
  day on the session's machine, one trade day at a time, about 15 GB of memory on the machine; the figure the canary
  takes is reported before the other three start. Where the four tables and receipts are kept (each trade day's own
  branch, beside `research-moves`) is said at the go.

## For the reviewer's one read (run 405)

1. Is `after_next` = AGAINST right for every way a stored move can end (`root/calcs/quote_runs.py`, `leg_peaks.py`,
   `move_steps.py`)? If a move can end without the price going the other way, name the line and what the column
   should say there.
2. Does the known-at rule of `tools/kgraph/known_at.py`, used at a STEP's tick instead of a signal's tick, hold the
   same (a step line's `known_position` is the tick the step became known at)? Any layer whose placing differs?
3. May `root/research_steps.py` import from `tools/kgraph/known_at.py`, or is the table to be read another way?
4. Is group B.3 right for a layer of facts (the newest row known by then), or does "in play" need more than the
   newest (for example every open one)? Name the layers where the newest row is the wrong reading.
5. The leakage rule as written: is the assertion on every line enough, and is the `odcore` gate to be run?
6. Anything here that averages, pools, caps, ranks, drops a layer, or puts an afterwards value where a decider at
   the instant could read it.

## WRITTEN AGAIN AS A READING OF STORED ROWS (2026-11-29, thirty-third session). NOT RUN. NOTHING IS CALCULATED.

Greg, 2026-11-29: "You need to find the single day excel sheets to see the different data layers. The calculation have
already been done for each tick"; "We don't know how many steps are left in the trade. That's what we need to be figuring
out from the data". From here to the foot these are the plan's words; where they differ from what stands above, these hold.

WHAT WAS WRONG ABOVE (the main session's fault, said to him): group B laid the layers beside a step by a joining program
(`line_at` for the two lines; "the newest row known by then" for every other layer), as if what was in play at a step
had to be worked out. It does not. A STEP'S TICK IS A ROW OF THE TRADE DAY'S SHEET, and everything in play at that tick
is already on that row and on the same row of the column files beside it.

THE READING, which replaces groups A, B and C and "Where the code goes" above:
- THE LINES are the stored step lines as before (`calc-move_steps-facts-<trade day>`, `fact` = step): 45,340; 48,145;
  48,493; 46,015, each count proved against the stored table before anything is written.
- FOR EACH STEP LINE, its `known_position` is a place on the tape, and that place is one row of the sheet (the stored
  rows `rows-<trade day>-part*.parquet`, 408 columns, with each calculation's column files beside them in the same row
  order, among them `calc-research_columns`: the exhaustion line, the dipole line and the information measure as they
  stood at that tick). THE LINE OF THE TABLE IS THAT ROW AS IT STANDS: the step line's own 32 columns, the row's 408
  columns, and the row of every per-tick column file at the same row, every column under its stored name
  (`<layer>.<column>`), nothing changed, nothing looked up at an earlier place, nothing worked out.
- WHAT IS KNOWN AT THE TICK AND WHAT ONLY AFTERWARDS is read from the known-at table, the same way the feeder of the 30
  minute test reads it (`tools/kgraph/known_at.py` `split`, used at `tools/decider/feed_rows.py`): the columns it places
  at a tick stand in the line as IN PLAY; the columns it keeps `afterwards` stand in their own group, each named
  `after.<layer>.<column>` (the research columns write how a move or a hump ENDED on the tick where it BEGAN: those are
  afterwards); the columns it marks `out` (the crypto and ng program's own trades) are not written.
- THE STEPS LEFT ARE THE UNKNOWN AND STAND ONLY AFTERWARDS: `after.steps_left` = the move's stored `steps_in_all` (its
  closing line in the same stored table, the same move, direction and `move_start_position`) minus this step line's own
  stored `step`; `none`, never 0, for a move with no closing line. `after.next` = WITH where a step is left, AGAINST
  where none is, `none` for a move still going. THESE TWO ARE THE ONLY VALUES NOT COPIED FROM A STORED ROW: one
  subtraction of two stored numbers of the same move, and its reading as a word. That is what his go is asked for.
- NOT LAID BESIDE A STEP by this plan: a stored layer that has no row for every tick (the tables of facts and the
  other files that are not row files), except where the sheet already pins it to a tick's row. Each is named in the
  receipt as not laid, with its count of rows: a list of what a later plan may add, not a silent drop.
- THE COUNTS are as above (each trade day alone; a column that holds a word, a side or a sign is counted against
  `after.steps_left`; a column along a scale gets no cut-off and no table; no rate, nothing pooled, ranked or capped).
- THE CODE is small: a program that walks the trade day's rows through the rows gate of `root/tape.py`
  (`rows_for_calculations`), keeps the rows whose place is a step line's `known_position`, splits each by the known-at
  table, and writes the line and the receipt. Whether it lives beside `root/research_threads.py` or uses the walk
  already built and read for the test (`tools/decider/feed_rows.py` `walk`) is for the reviewer to speak to.
  `research_threads.py`, its tables and its receipts are not touched; no tape file is opened; nothing stored is made again.
- THE LEAKAGE RULE: the IN PLAY group holds only columns of entries of the kinds `tick`, `known`, `moment` and `end`
  of the row at the step's own place; the program asserts it for every line and stops if one column is not; the
  afterwards group is never read into it. The run for his go, the canary (trade day 2023-10-02 alone, its rows are on
  the machine) and the limits told at the go stand as written above.

FOR THE REVIEWER'S ONE READ (run 405), in place of questions 2, 3 and 4 above; 1, 5 and 6 stand:
2. A step line says what was in play "once that tick was done", and its `known_position` names that tick. Is the row
   of the sheet at that place, and the row of each per-tick column file at that place, the state at the SAME moment
   for every layer the known-at table places at a tick? Name any column file whose row at a place is written before
   that tick's own effect, or after a later one.
3. Where the program lives, and whether it may use `feed_rows.walk` as it stands for a whole trade day.
4. Which stored afterwards columns already hold a move's steps in all or its steps left (the research columns of the
   prefixes `leg__`, `bid_run__`, `ask_run__` on the tick where the move began), so that `after.steps_left` is READ
   where it can be and subtracted only where it must be. Name the column for each kind of move.

## AFTER THE REVIEWER'S ONE READ (run 405, 2026-11-29, thirty-third session). NOT RUN. NOTHING IS CALCULATED.

Its report: `../reviews-20261124/REVIEW_RUN_405_TICKET_48_THE_ONE_READ_OF_THE_PLAN_AS_A_READING_OF_STORED_ROWS.md`. What it
read holds the plan in two things and changes it in four. These are the plan's words from here.
HOLDS: a stored move ends only when the price goes the other way (`quote_runs.py:140-142`, `leg_peaks.py:118-127`), so
AGAINST is right for every ended move and `none` for one still going; the one subtraction (the move's stored steps in
all minus the step's own number) is right for every kind of move when keyed on the move and its `move_start_position`.
The research columns hold a move's steps in all on its first step's row only, so from the second step on the
subtraction is needed.
CHANGED, each the reviewer's point:
1. NO LAYER IS LEFT OUT. "A stored layer with no row for every tick is not laid" breaks "everything in play at the step"
   and is withdrawn. Every layer the known-at table places at a tick is laid beside the step: the per-tick layers by
   the row at the step's place; each layer of facts by ITS OWN STORED COLUMN that ties it to a tick (the seventeen
   `known` layers by `known_position`; and the others as the reviewer's report names them, layer by layer, with the
   layers tied by a received time only placed as the feeder's walk already places them, `feed_rows.py:216-224`).
   That is a reading of stored rows by their stored place; nothing is worked out. What the table keeps afterwards or
   out stays as written above.
2. A per-tick column file is joined to a step BY ITS PLACE ON THE TAPE (`position_on_tape`), never by row number: the
   gate leaves rows out (`tape.py:243-248`).
3. THE LEAKAGE RULE compares, for every value laid in play, that value's OWN placing key (its place and received
   nanosecond) with the step's, and stops if one is later; it does not rest on the column's kind alone.
4. The afterwards columns are read on their own, not through the feeder's walk (which never gives them); and the
   program reads only the rows at the steps' places, column by column, so a whole trade day is never held in memory
   as rows.
THE GATE OF `odcore/leakage.py`: it stands before a backtest. This table opens no trade, closes none and states no
result; the rule that holds here is point 3, proved on every line. Said to him at the go; if he wants the gate run
as well, it is run on the in-play group before the table is written.
THE GO PUT TO HIM (nothing is built or calculated before it): a builder writes the program and its check file (the
failing check first, on real stored lines of 2023-10-02 at `360fdaa`), one reviewer read of the diff, their auditor;
then the program is run ONCE on trade day 2023-10-02 alone, from stored files only (45,340 lines), and its counts are
put to him before the other three trade days (48,145; 48,493; 46,015) are fetched and run. Limits told with the go.
