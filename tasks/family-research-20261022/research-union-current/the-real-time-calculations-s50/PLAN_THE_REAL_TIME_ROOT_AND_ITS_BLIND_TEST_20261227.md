# The plan: a real-time version of ROOT that makes only what the stack pieces need, and its blind test (fiftieth session, 2026-12-27 UTC)

Written by the main session. READ BY REVIEWER RUN 1095 BEFORE ANY BUILDER STARTS and MENDED from its read (its hand-back word
for word: `paper-trading-20261123/reviews-20261124/REVIEW_RUN_1095_THE_PLAN_OF_THE_REAL_TIME_ROOT_AND_ITS_BLIND_TEST_BEFORE_ANY_BUILDER_STARTS.md`;
audited by run 1096, which corrected eight of its line numbers: `audits-20261124/AUDIT_RUN_1096.md`). The first writing is in
git at markets-data `dfde2040`. Each of the reviewer's thirteen things to mend (M1 to M13) and its thirteen "should" (S1 to
S13) is named below where it was taken. Nothing is built, fetched or run by this page.

## A. His words, and what they do not decide

Greg, 2026-12-27, entry N-28: "Correct a real time version of root that only does necessary calcs and not the full list that he
did before. This would be a new list that starts from scratch. And let's test root on 1 of the 4 days that we already have calc
so we can test against it. Just make the old calcs blind to him." Before it: "We have to pare down what is actually needed first
and not just dump a lot of unnecessary calcs on him."

The record it stands on (`WHAT_THE_RECORD_SAYS_BY_DATE_ON_WHO_MAKES_THE_CALCULATIONS_IN_REAL_TIME_20261227.md`): 2026-11-23, "A
SECOND VERSION OF ROOT does the live calculations. It sits beside ROOT, never replaces it, and uses ROOT's own calculation code
so live and historical numbers come from the same math."

WHERE THIS PLAN DIFFERS FROM THAT SENTENCE, SAID PLAINLY (M13). The two lines are made by ROOT's and the crypto formula's own
code, called as it is. EVERYTHING ABOVE THEM (lows, starts, calls, standings, counts, members, ways out) IS WRITTEN A SECOND
TIME, forward, because the stored programs take a whole trade day at once and cannot be asked at a tick. The second writing
is shown equal to the stored tables on the trade days it is compared on, and on no other. This is put to him.

Not decided by his words, and not taken: which of the trade days is the test (2023-10-02 was told to him as taken unless he
says otherwise; he has not answered); a paper run with a decider or an order; trade days 2023-10-18 and 2023-10-16; more trade
days. The test is made only under a go file that holds his words.

## B. The list

`THE_NEW_LIST_FROM_SCRATCH_WHAT_THE_REAL_TIME_ROOT_MAKES_20261227.md` beside this page, as mended: the row columns taken as
they are (section 0), twelve calculations, THE TABLE OF EXACTLY WHAT IS MADE, layer by layer (M5), what is not on it, and
three things that cannot be known at the tick as they are stored.

## C. What is built: three programs, all in Markets on the session's branch (nothing to the trunk)

**C1. The package `root_real_time/`, beside `root/`.** The twelve calculations of the list, forward only.
- ITS DOOR: a class made for one trade day, with `seat(book or nothing)` (the book as it stands when the trade day's stored
  rows begin; nothing where they begin at the cleared book), `outside(row)` (a stored row that is not of the trade day: for
  the book alone, nothing is calculated on it), `tick(row)` (one row of the trade day, the columns of section 0 of the list,
  in tape order; it gives back what became known at that tick) and `end()` (the trade day has ended). It keeps its own state
  between ticks and never sees a row before it is handed.
- ITS OWN TEXT OPENS NOTHING (M4): no call that opens a file, a table or a folder, and no import of `pyarrow`, `pathlib` or
  `root.tape` in its own files. From `root/` it takes ONLY NAMED CONSTANTS AND WORDS, by `from root.<program> import <name>`,
  each on a written list in the package (step unit, the kinds of start and their order, the words for why no way out is read,
  the names of the forms and standings, the members' words, the book's level counts); never a function of those programs and
  never the module itself. A test reads the package's import lines and holds them to that list. This is a rule on the text;
  THE WALL is the folder of D1.
- THE TWO LINES (S1): `crypto_ng.tick.reads` is called itself, at a trade with a side and whenever the oldest trade inside
  the span is due to leave, on the trades still inside the span and the new one, with its end one nanosecond past the tick;
  only the new reads are kept. `crypto_ng.tick.line` gives every value. The spans are read from `root.leg_renders.LINES`.
  Nothing of either function is written again. The builder shows on real tape that the reads so made equal, read for read
  (moment, trade, trades left, bought, sold), those of one whole-day call; if they cannot be made equal it hands back.
  A read is made at EVERY moment trades leave (S4).
- EXACT FRACTIONS for the standings, their mean and the counts, as the stored program keeps them; a float only when handed (S5).
- THE ORDER INSIDE ONE TICK: the calls first, by line then hump (S6); then the closes; then the lines, by table and key. A
  call at an origin's own tick is worked before that origin's lines (list, item 11).
- KEYS (S7, S8). A start's key is its number in the order written in the list's item 5. A call's key is the line's index
  times a large fixed number plus the hump's number on that line; the package stops if a hump's number reaches the fixed
  number. `stack-calls.call_line`, `stack-lines.key` and `stack-closes.key` of one call are that one number.
- WHAT IT GIVES BACK at a tick: rows in the shape of the three stack layers, holding exactly the rows and columns of the
  list's table, the members as words, a call that is apart but free with its count member empty (M10), no close for a line
  that is apart (M9), `apart` and `apart_free` of a call fixed at its origin and not at its tick (M8).
- IT COUNTS, for the run's record (S11, S12): each case of the list's second thing, of either kind; reads made after the last
  tick; a clear of the book inside the trade day; a tick with one side of the book empty; which of the two seats was taken;
  the most lines open at once.
- ROOT IS NOT TOUCHED: no file under `root/`, `crypto_ng/` or `tests/root/` changes; the four-trade-day gate stays as it is.

**C2. `tools/decider/real_time_feed.py`.** The run program.
- THE FOLDER IT IS GIVEN (M3, the wall): a folder made for the run that holds ONLY the trade day's stored row files and its
  book picture files, and nothing else: no stack layer, no stored line, no research column, no `afterwards/`. The old
  calculations are not in it, so nothing can open them. It stops if the folder holds any other file.
- THE WALK: `tools.decider.feed_rows.Walk` with `only_layers=()` (an empty list: with nothing given the walk hands every
  layer but the stack layers, `feed_rows.py` 294). It stops if a tick arrives with a per-tick column or a fact on it.
- THE BOOK (M1, M2, S9): EVERY stored row of the folder goes to the book in tape order, the rows the calculation gate does
  not pass among them (`outside`); only the rows the gate passes go to the calculations (`tick`) and to the trader. TWO
  SEATS, as `root/look_ahead.py` 152: where the stored rows begin at the cleared book (by the reviewer's reading the files
  of 2023-10-02, a Monday, begin at the exchange's Sunday start-up) nothing is seated and the book is built from those rows;
  elsewhere the book picture of the first written row is seated. AT EVERY ROW the walked book is held to the row's own
  totals and level counts (the four check columns), and the run stops at the first row where they differ.
- TWO MODES (M12). FACTS ONLY: no trader is built; it writes every fact the real-time ROOT made, one file a layer, and what
  was made inside. WITH THE TRADER: the same, and each tick with its facts is handed to the stack trader's own class,
  UNCHANGED (`tools/decider/stack_trader.py` stays byte for byte the file of the first paper run; its sha256 is held to
  the first run's header).
- ITS OWN GO (M11): a go file that names THIS program (`tools.decider.real_time_feed`), the trade day, the mode and the
  number of runs allowed; the first paper run's go does not open it. The program itself holds the go to its number of runs
  (it refuses when that many runs of the go are already recorded) and refuses trade day 2023-10-18 by its parsed date and
  any path that holds `afterwards`. On trade days 2023-10-03 and 2023-10-17 the facts-only mode may be called by the build's
  checks without a go; on any other trade day nothing runs without one.
- IT WRITES, into a folder outside git: the facts, the trader's own outputs (in that mode), and a header that names every
  file in the folder it was given with its sha256, the counts of C1, the seconds taken, the memory at most.

**C3. `tools/decider/real_time_compare.py`.** Run only after a run has ended. It opens the old calculations then, and only then.
- (a) EVERYTHING MADE against the stored tables that hold it (M5, M6): the rows and columns of the list's table against the
  three placed layers (none missing, none extra among the rows made; the same tick; the same value in every column made,
  the keys and the origin columns among them), and what was made inside against the stored line files, the research columns,
  the join table and the fitting's two tables. What the stored layers hold and the list does not make is listed as NOT MADE,
  NOT COMPARED, with its count of rows and columns.
- CALLS ARE MATCHED by line, tick and way, then by their order inside the tick, never by the hump's number (M7). For each
  line the FIRST difference is named with its tick; every later difference of that line is still written whole, marked as
  standing after the first.
- (b) THE TRADES against the first paper run's `stack-trades.jsonl.gz`, field for field, the calls' keys translated by the
  match made in (a) (M6).
- Every difference is written whole, each on its own line with the tick, the row and both values; none is folded or counted
  in place of being shown; where the program can name the cause (the list's second thing) it does. Where a difference's
  cause is not plain, the stored programs' own functions are run on the tape cut at that exchange event's end (they are
  written to take a cut tape: `root/swing_trades.py` 745 to 747, `root/swing_fitting.py` 381, `root/look_ahead.py` 129) to
  see what was knowable by then (S10); they are not run otherwise. Nothing is tuned to make a difference go away: a
  difference is a finding.

## D. Blind: how the old calculations are kept from it

1. THE FOLDER (C2): the run is given the rows and the book picture and nothing else. This is the wall.
2. The walk is asked for no layer and the run stops if it is handed one.
3. The package's own text opens nothing and takes only named constants from `root/` (C1, held by a test).
4. The header names every file of the folder; the audit of the run holds that list to the rows and the picture.
5. The build never opens trade day 2023-10-02: the build's checks refuse it by its parsed date.
WHAT BLIND DOES NOT MEAN: the trade day is not new to the stacks (they were fitted on 2023-10-02) nor to the stored programs
(made and checked on it). It means the real-time ROOT, while it ran, could not open a calculation made afterwards.

## E. The build, in slices, each held to the stored tables of trade days 2023-10-03 and 2023-10-17 only

The daily files of those two trade days are fetched by name (`root-rows-20231003`, `root-rows-20231017`; never a fetch without
the branch's name, never a blob filter) and unpacked outside git; for each a second folder of the rows and the book picture
alone is made (links) for the facts-only mode. Checks are made on the real tape only; no made-up row.

1. Rows in; prints; the two lines by `reads` itself. Held to: one whole-day call of `crypto_ng.tick.reads`, read for read;
   the stored line files; the columns `exhaustion_20s` and `dipole_60s` at every tick.
2. Humps; lows; starts, origins, `no_start`, the starts' numbers. Held to: the join table and the starts of the placed
   `stack-lines`.
3. Calls in their two parts; the old stretch; standings; the count in its five forms. Held to: the fitting's calls table
   and the placed `stack-calls`, the rows and columns of the list's table.
4. The book walked from its seat and held to each row's own totals; its two readings; the ten members;
   `dipole_at_the_origin`. Held to: the fitting's two tables and the placed `stack-lines`, the rows and columns of the
   list's table.
5. The five ways out, for the lines made that are not apart. Held to: the placed `stack-closes`, the rows of the list's table.
6. The feed in its two modes and the compare; then, on each of the two trade days, one facts-only run over the whole day and
   the compare. No trade is made on those two days.

THE LEAKAGE GATE, before the test (S10; his rule: before any backtest). `odcore/leakage.py` DOES NOT FIT a program handed one
row at a time: it wants whole arrays and a value at an index, and it shuffles later prices and sizes, which makes a tape that
never was (zero synthetic data). IN ITS PLACE, on real rows: the stored row files of a build day are CUT IN THE FILE at
chosen rows (inside an exchange event; between two ticks that share a nanosecond; just before a call, an origin and a
close), the whole facts-only run is made on each cut folder, and every fact handed up to the cut is held to the whole day's
run. This is a substitution for the file his rule names; it is written here and told to him.

WHAT THE BUILD DAYS NEVER EXERCISED (S11) is named in the build's record from the counts of C1: at least the seat at the
cleared book, and any of the list's second thing that did not occur.

Slices 1 and 2 are one builder run, 3 and 4 a second, 5 and 6 a third; each has its plan and limits in git before it starts,
puts its diff in its hand-back, stops after the second failure of the same check, and is audited. The reviewer reads the
final diff before the test. On the first whole-day check the seconds, the memory and the most lines open at once are measured
under the heavy lock (S12).

## F. The test (on his go; the go file holds his words and names each step)

On one already-calculated trade day (2023-10-02 unless he names another; never 2023-10-18), from its first stored row to its
last (819,783 rows of the trade day on 2023-10-02), in a folder that holds its rows and its book picture alone:

- STEP 0, THE BOOK ALONE. The book is walked over the stored rows and held to each row's own totals. No calculation is made
  and no old calculation is opened. It is there because the seat at the cleared book is first met on this trade day (M1).
- STEP 1, THE FACTS. One facts-only run, blind; then the compare (a). THIS IS THE TEST HE ASKED FOR: whether the calculations
  made at the tick, blind, are the calculations made afterwards.
- STEP 2, THE TRADER. One run with the stack trader and the first paper run's file of 86 stacks; then the compare (b).
  Before it he is told the number of lines it will make: 7,343 if step 1 shows no difference in anything the trader reads.
  The trader is one unchanged program with no chance in it, so with the same facts it must make the same trades: step 2
  then shows only that the wiring holds. Where step 1 shows a difference, step 2 shows what it does to the trades.

WHAT IT SHOWS, AND WHAT IT DOES NOT.
- 7,343 is lines over 86 stacks side by side; one start can be in many stacks. It is not 7,343 different trades.
- A match repeats a known result. It is not a second confirmation that the stacks make anything: the stacks are fitted to
  this trade day.
- It does not show that the real-time ROOT keeps up with a live feed, nor that the book is kept rightly live: the rows and
  the book on them are the stored tape.
- A difference that comes from the list's second thing is not a mistake of the real-time ROOT: there the stored line knew
  something early.
- The stack trader excludes no settlement window (the reviewer found none in the trader or the walk); the test inherits
  what the first paper run did. Put to him.

The run's header, facts, trades and compare are placed in git in the session that makes them.

## G. Said before the build, so the result is not read for more than it is

- THE BOOK ON THE ROWS IS TAKEN AS THE TAPE. The real-time ROOT does not rebuild the order book from the exchange's messages;
  ROOT's book class does that, and the platform's draft already runs it message by message. It keeps the price levels above
  the best quote from what each row says it did to the book, as `root/look_ahead.py` does.
- THE TWO LINES ARE THE STORED FUNCTIONS, CALLED. Everything above them is a second writing (section A).
- THE HOME. The package is in Markets beside `root/`, not under `root/calcs/` (the standing rule's place for calculation
  modules, and the one folder its test searches): his word is a second version beside ROOT, and ROOT is not touched. It
  carries its own test of the same kind. `crypto_ng.tick.reads` and `line` are called from it, a new place for those two
  calls (the amendment of 2026-11-23 names the paper runner; `root/look_ahead.py` 68 already calls both). Both are put to him.
- THE PLATFORM'S DRAFT (`paper_platform/inputs.py`) is unchanged. It makes the two lines its own way (a value at each
  message, not every read), and its quote runs and legs are not on this list. Which of the two makes the lines when the
  platform is wired to live data is put to him then.
- SIZE. Three builder runs and more than one session.

## H. Put to Greg (each his; none blocks slices 1 and 2)

1. That everything above the two lines is a second writing held equal to the stored tables, not ROOT's own code run live.
2. Which trade day is the test (2023-10-02 proposed), and the test in three steps under one go.
3. The home of the package, and the two crypto functions called from it.
4. The leakage gate made as a cut tape in place of `odcore/leakage.py`.
5. The settlement window: nothing in the stack trader excludes it.

ANSWERED 2026-12-27 UTC: THE TEST'S TRADE DAY. Greg: "Yes carry on with the second builder run here and use whichever of our test days you want as long as we have the calcs we need already done to grade against what we do iin real time". The test is on trade day 2023-10-02 (the main session's choice; why: the decisions file, "HIS WORD ON THE TEST'S TRADE DAY"); with his words of the same day on the test this is taken as his go for it, in the three steps of section F, after the build and the reviewer's read of the whole diff. The other four points of section H stay put to him.

CORRECTED 2026-12-27 UTC FROM AUDITOR RUN 1100: the line above takes his words as his go for all three steps of section F; his words name no trader and no paper run. What stands: steps 0 and 1 (no trade is made) are made on his words, under a go file that allows those two modes only; STEP 2, THE STACK TRADER, IS NOT MADE UNTIL HE ANSWERS YES to one plain question, and then under a go file of its own that holds his answer. "One go" in sections C2, F and H is read as two.

ANSWERED 2026-12-27 UTC: STEP 2 HAS HIS GO, AND POINTS 1, 3 AND 4 OF SECTION H ARE ANSWERED YES. Greg: "Yes go for step 3, and yes to the first three questions. As long as we get the calcs that we need for our current steps, that's all that matters. I wasn't thinking about the different way we calced it originally. We can import from the crypto ng files as long as we aren't importing crypto data." (the decisions file, "HIS GO FOR THE TEST'S THIRD STEP, AND HIS YES TO THREE OF THE FOUR POINTS"; he was asked of "step 3" and "the first three questions" as his message numbered them: the test's steps counted one to three, which are steps 0 to 2 of section F, and the second writing, the package's home with the two crypto functions, and the cut tape). Point 5 of section H, the settlement window, stays put to him.

AMENDED 2026-12-27 UTC ON HIS WORD: THE THREE STEPS ARE RUN TO THEIR END WHATEVER THE COMPARE SHOWS. Greg: "And we need to remember that whatever doesn't work right or doesn't work or do what we want it to doesn't make it wrong or killed, it just means we have to adjust things. I would be surprised if everything works perfectly and that's ok. It just highlights what needs attention. We won't stop the run for things like that unless it completely malfunctions". Section F's condition on step 2 ("if step 1 shows no difference in anything the trader reads") is lifted: a difference is written down and adjusted after the test; a step is stopped only where it completely malfunctions (the decisions file, "WHAT DOES NOT WORK IS NOT WRONG OR KILLED: ADJUSTED").

DONE 2026-12-27 UTC: THE TEST IS MADE, ALL THREE PARTS, NO DIFFERENCE (the research file, entry N-28; the records: markets-data `paper-trading/test-of-the-real-time-root-on-trade-day-20231002-20261227/`). CORRECTED FROM AUDITOR RUN 1104: the line above that says section F made the trader's part wait on "no difference" read it wrongly: section F put those words on the NUMBER OF LINES said to him (7,343 if the calculations show no difference), not on whether the part is run; his word that a run goes to its end stands on its own.
