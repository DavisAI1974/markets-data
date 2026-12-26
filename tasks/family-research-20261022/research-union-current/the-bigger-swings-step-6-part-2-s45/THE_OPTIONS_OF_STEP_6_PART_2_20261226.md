# The bigger swings, step 6, part 2: the options, said exactly (forty-fifth session, 2026-12-26; third writing)

WHAT THIS PAGE IS. The design of step 6, part 2, as it was put to Greg and as he took it ("Take recommendations and you have my go"), with every
start, bail, hold and way out said exactly enough to be built ONE way only. IT IS WRITTEN AND COMMITTED BEFORE ANY JOINED RESULT EXISTS: no
table that joins a way out to a start has been made, on any trade day, when this page is committed. The claim files beside it (`claim-files/`)
name this page, at its commit, as the thing they are about. Nothing here is a result. Results stay in `ALL_RESEARCH_IN_ONE_PLACE.md` only.

THE SECOND WRITING (the first is markets-data `0a4b4769`; git keeps it). It takes in (1) the twelve points reviewer run 1048 said must be mended
before the join table is built (its hand-back, word for word: `paper-trading-20261123/reviews-20261124/REVIEW_RUN_1048_...md`; marked M1 to M12
below where each is mended), and (2) the four options for step 6 of the architect's addendum 1, which Greg sent on 2026-12-26 ("Part of it is
step 6 part isn't. Focus on the step 6 stuff first"): A8, B8, C6 and D7 (`architect-options-20261226/ARCHITECT_OPTIONS_ADDENDUM_1.md`). No joined
result existed when either writing was committed.

THE THIRD WRITING (the second is markets-data `ada92f6b`; git keeps it). Reviewer run 1049 read the mend (its hand-back, word for word:
`paper-trading-20261123/reviews-20261124/REVIEW_RUN_1049_...md`): eleven of the twelve stood, and three things in words were left, marked R1 to
R3 below where each is mended (the guard at the origin; what the holds' record holds; "at or after" in the handover's claim), with its notes
(which "first seen" for S4; the addendum's A8 said one way; which line of step 3; the sides of step 3 at a higher print). Still no joined result.

HOW IT IS READ (his words, 2026-12-26): there is no right or wrong, only why and how; a count says what stood and what came; a piece may explain
one case only; nothing is dropped or ranked; everything is there to select from and the deciders pick; anything that goes further is better.
EVERY OPTION BELOW IS AN OPTION, each with its counts as its record, never a gate. PROVISIONAL AND GROSS: no fee, fill, slippage or other cost
is in any figure, and no fill is assumed. Each trade day and each way its own. No fixed count of ticks, trades or seconds is a start, a hold or
an exit (the 20 and the 60 seconds of the two lines are the lines' own formulas).

WHAT HAS ALREADY BEEN SEEN, SAID ONCE FOR ALL OF IT. The starts and the two plain bails were counted on all three research trade days by entry
BS-06 (how far price went before a bail), bail 2 and bail 3 by BS-05, the ride by BS-04, and the architect looked at all three trade days before
anything was registered, for his first page and for addendum 1 (A8's two readings and C6 among them). Entry PT-01 (e) holds laid lines of OTHER
kinds of start beside every exit, the exit state among them, on one half hour of 2023-10-02: an exit with none of these bails. So for the three
research trade days these options were not registered before they were seen. WHAT HAS NOT BEEN SEEN BY ANYONE when this page is committed: what
came of a trade, in steps at the quote, once a way out when right is joined to a bail on these starts. That is the new thing.

A WORD ON "WHAT CAME OF A TRADE" (so no one reads more into it). The claims count THE OWN-SIDE QUOTE'S CHANGE from the origin to the close. A buy
opened by taking at the ask and closed by taking at the bid stands lower than that by the gap at the origin (entry BS-06 says so; in the half-hour
paper run the gap at the fills was 1 to 7 steps, 2 most often). So "closed with the own-side quote one step above" is NOT a trade that made a
step. No fill is assumed and none enters a figure: both quotes are on every line, and the other-side quote's change is written beside.

Everything is said for a BUY AT A LOW. A SELL AT A HIGH is the same trade turned over: for it low, below, above, higher, bid, buyers mean high,
above, below, lower, ask, sellers.

## 1. The readings: price, the two lines, a tick

- THE PRINTS: the trade prints of the tape. THE PRINT STANDING at a tick is the last print at or before it.
- A TICK is a stored row of the trade day (the rows gate). EVERY WAY OUT IS READ AT TICKS, the places a decider is asked, and nowhere between
  them (M4). A way out that reads prints speaks at the tick of that print.
- THE SETTLED QUOTE: the best bid and the best ask on the last row of an exchange event (the book after the whole event). The row of a trade shows
  the book before its event's trades took from it, so no reading at the quote is made inside an event. AN EMPTY QUOTE IS WRITTEN EMPTY: it is
  never filled from an earlier one, it is neither a bail nor a result, and a line that lacks a quote at its origin or at a close says so (M4).
- THE OWN-SIDE QUOTE is the side a trade would be closed at by taking (the bid for a buy); THE OTHER-SIDE QUOTE the side it would be opened at by
  taking (the ask for a buy). Which side a trade is opened or closed at is not said: both are on every line.
- THE TWO LINES AT A TICK are the columns `exhaustion_20s` (the 20-second line) and `dipole_60s` (the 60-second dipole) of the daily files'
  `calc-research_columns`: each line as it stood at that tick by place on the tape, at a print with the read that print made. They are the very
  columns a decider is handed. A line is WITH a buy where it is above zero and AGAINST it where it is below zero; at zero or empty it is neither.
- A TRADE'S ORIGIN is the settled moment of its start: the last row of the start print's own exchange event. A trade begins at its origin. Every
  way out is read at the ticks AFTER the origin; the two that read the settled quote (BQ, X3Q) are read AT the origin as well.
- THE TRADE'S OWN BOOKKEEPING OF PRICE (its highest print, a dip, a guard) begins at the start's own print, that print counted (M3, M8).

## 2. The starts (four kinds; each says "up" at a low and "down" at a high; none over another)

- S1, AT THE LOW. A LOW is a first print at a price below the print before it. The start is the low's own print. Its bail level is the low's
  price. His word: "We don't need to leave room for the bail. We want to get in as low or high as possible." It stays, and the other three are
  laid beside it.
- S2, ABOVE. The first print above the low, before the low broke. Its bail level is the low's price.
- S3, HIGHER (a higher low), BEFORE THE LOW BROKE (M6). After a print above the low, price dipped below its highest print so far, the dip's lowest
  print stayed above the low, and price then printed above that highest print, all of it before any print below the low. The start is that
  print. TWO BAIL LEVELS, each its own trade: under the first low (S3 under the low); under the higher low, the dip's lowest print (S3 under the
  higher low).
- S4, BACK (back over after a break). The low broke, and price printed back at or above the low: the first such print after the first break. The
  start is that print. Its bail level is the deepest print of the stay below the low.
- A BREAK INSIDE THE START'S OWN EXCHANGE EVENT (M3), for all four kinds alike: where a print of the start print's own exchange event, after the
  start print, is below the trade's bail level, no decider could act between the start and the break. The line is kept and written "no start: its
  level broke inside the start's own event"; no way out is read on it.
- A start that waits is not given by every low. A low that never gave a start keeps its line (in the lows table) with that said.
- WHAT NAMES ONE START (M1): THE KIND OF START, THE START PRINT, THE SIDE AND THE BAIL LEVEL'S PRICE. Two kinds at one print, side and bail level
  (the print back over a low at 99 after a print at 98 is S4 of the low at 99 and S2 of the low at 98, both with the bail level 98) are two
  lines, and each names the other.
- TWO TIMES ON EVERY START (the addendum's B8): FIRST SEEN and KNOWN. First seen is where the last piece of its pattern first stood on the tape:
  the low's print for S1 and S2, the higher low's print for S3, and for S4 the first print at the deepest price of the stay below OF THE EARLIEST
  LOW THE START STANDS FOR (two lows of one start can each have their own stay below). Known is the start print. THE START'S
  TIME IS ALWAYS THE SECOND, and the trade begins at its origin. No reading on a start's line is taken from before it is known as read there:
  the level's word "still standing" is known only when the low's own event has ended (for S1 that is the origin).
- THE VALLEY OF A TRADE (M2) IS ITS OWN BAIL LEVEL'S PRICE: the low for S1, S2 and S3 under the low; the higher low for S3 under the higher low;
  the deepest print of the stay below for S4. Every valley is itself a low of the lows table.
- WHICH LOW A LINE'S READINGS "AT THE LOW" COME FROM (M2): the EARLIEST low the start stands for (S3 and S4 can stand for many: up to 22 for S3
  and 34 for S4). The line names every low it stands for, so each low's own readings are one look-up away in the lows table (BS-06).
- EVERY LINE NAMES WHERE IT CAME FROM (the addendum's D7): the trade day, the way, and the candidate line or lines (the lows' numbers in step 3's
  table). A paper trade laid from a start carries the same three, on the start and on the trade, so the paper record and the research record
  join by name.
- WHAT STOOD AT THE START rides on every line as a reading, never a gate. Known at the origin: the own-side and the other-side quote and THE SIZE
  ON EACH SIDE at the best quote; the two lines' sides; the seconds left in the trade day; the tape's speed (the count of prints in the 20 and in
  the 60 seconds up to the start print, the two lines' own spans; the addendum's C6); and the addendum's A8, two readings with no count of ticks
  or seconds in them, each said ONE way, the architect's own (his program `active2.py`), at the PRINT STANDING where it is read (the start
  print at the start; the print standing at a bail's place):
  HOW MANY EARLIER LOWS STILL STAND UNBROKEN: the lows of the lows table, of the trade's way, printed BEFORE the print standing, under whose
  price no print has come up to and including it. Each of them stands at or below that print's price; two lows at one price are two, and the
  distinct prices are written beside. At the start, how many of them are THE TRADE'S OWN (the lows the line stands for, and the low at its bail
  level: the higher low of S3, the deepest print of S4) is written beside, so "beneath the trade" is the one less the other.
  HOW FAR PRICE STANDS ABOVE THE TRADE DAY'S LOW SO FAR: the print standing less the lowest print of the trade day BEFORE it, in steps (so at a
  print that is itself a new low of the trade day the figure is below zero, as in his program); its place in the trade day's range so far (the
  same figure over the highest less the lowest print before it) beside.
  HIS OWN LIMITS RIDE WITH THEM: the two are mostly one reading; a trade day has only one low, so they rest on few separate stretches; a lead,
  with no mechanism offered yet. Known at the end of the low's own event: the level's word (five words:
  broke inside the event, still standing, level gone, no own-side level at the print, no own-side quote) and the size at the low's price before
  and after. Through step 3's line OF THE EARLIEST LOW THE START STANDS FOR (the low's own candidate line, whose direction is the trade's way;
  for S2, S3 and S4 the start print's own line in step 3 is a candidate of the opposite way and is not the one meant): the seconds and the
  steps of the way in and every column the known-at table places at the low's tick.

## 3. The bails (four; each is carried the trade's own bail level)

- B1, THE PRINT BAIL: the first print after the origin below the level. A print AT the level is not a bail.
- BQ, THE QUOTE BAIL: the first event's end, the origin included, where the own-side quote stands below the level (no print need be below it).
  An event's end with no own-side quote is no reading. Where the own-side quote already stands below the level at the origin, the quote bail is
  the origin itself and the trade HAS NO LIFE AT THE QUOTE: it is written as that, not left out, and it is counted in no claim's "part closed".
- B2, THE LEVEL BREAKS AND THE SELLERS ARE BACK (his bail 2): the first tick after the origin at which the print standing is below the level
  while the 20-second line is against the trade and the 60-second dipole is not with it (against, at zero or empty). By his rule this one
  closes. Entry BS-05 read the same thing by the clock, at prints and at the moments trades leave a line's span; a decider is asked at ticks, so
  the tick is the place here, and where the clock's moment came earlier it is written beside (M4).
- B3, A SECOND LOWER LOW (his bail 3): after B1, a print above the lowest print since the start (a bounce of any size), then a print below that
  lowest print. By his rule the backstop. From print to print it never closes less than two steps under the level.
- For S3 under the higher low and for S4, bail 2 and bail 3 on their own bail levels are new work: step 5's table laid them on the low only.

## 4. The ways out when right, and the holds

- X1, THE EXIT STATE (entry X-04; already an entry of the options register, `line_against_the_trade_once_the_dipole_is_with (exit)`): the first
  tick after the origin at which the 20-second line is against the trade and the 60-second dipole is with it.
- X2, THE RIDE EXIT (entry BS-04): at a print after the origin that stands below the trade's highest print, WHERE THAT HIGHEST PRINT STANDS ABOVE
  THE VALLEY (there has been a way up; M7): both lines are against the trade and price has come back MORE THAN HALF of the way up (highest minus
  print is greater than print minus valley). So for S1 it cannot speak before a print above the low; for S2, whose start is already one step up,
  the first print back at the low closes by it where both lines are against; and after a way up it also speaks at a print below the valley with
  both lines against, where bail 2 speaks too.
- X3, THE GUARD MOVES UP (the architect's option C1; price alone). The guard begins at the trade's bail level. The trade keeps its highest print
  (from the start print on) and, since that highest print, its lowest print (the dip). At a print above the highest print: where there was a dip
  and its lowest print is above the guard, that lowest print becomes the guard; then the print becomes the highest print and the dip is empty.
  TWO FORMS, EACH ITS OWN OPTION (M8):
  - X3P, THE PRINT FORM: the first print after the origin below the guard as it stood before that print.
  - X3Q, THE QUOTE FORM: the first event's end, the origin included, where the own-side quote stands below the guard as it stands after every
    print up to that event's end (a guard moved by a print of an event holds at that event's own end). AT THE ORIGIN (R1) the guard is as it stands after
    the prints of the start's own event from the start print on: mostly the bail level, and higher where that event itself printed a dip and
    then a new high. Where the own-side quote stands below the guard at the origin, X3Q closes there (its result is "unchanged" by what it is,
    and the line says "closed at the origin"); where the guard there is still the bail level, that is BQ's "no life at the quote".
- H1, A HOLD: at a print after the origin above the trade's highest print (a new high of the ride) at which both lines are against the trade:
  stay. "Still against" is read at that print only.
- H2, A HOLD: at a print after the origin below the trade's highest print, where that highest print stands above the valley, the 20-second line
  is with the trade and price has come back half or less of the way up (highest minus print is no greater than print minus valley): stay.
- A hold piece says stay or nothing; it closes nothing.
- EVERY OTHER EXIT ALREADY IN THE OPTIONS REGISTER (the hump of the line has ended, the hold state has ended, the rules' own closes and the rest)
  stays there and is read at every tick of every trade in a paper run, as it is today. None is dropped by this page.

## 5. One way out

EVERY WAY OUT IS READ AT EVERY TICK OF EVERY TRADE, AS IF NO OTHER EXISTED, AND THE FIRST PLACE IT SAYS CLOSE IS WRITTEN ON THE TRADE'S OWN LINE.
So "the bail and the exit when right as one way out" is whichever of the two speaks first, and every pairing is read from the same line: none
has to be chosen beforehand and none is dropped. A trade a way out never closes is written "open at the end of the trade day" for that way out,
never as a close.

TWO WAYS OUT AT ONE PLACE (M5). The closing place is the same whichever spoke. Where a count asks WHICH piece closed a trade, a tie is its own
group named by all that spoke ("bail 2 and bail 3 at the same tick"), never given to one of them.

THREE JOINED WAYS OUT ARE NAMED, each an option:
- J1, HIS RULE OR THE EXIT STATE, WHICHEVER SPEAKS FIRST: the first of bail 2, bail 3 and the exit state. Bail 2 and the exit state can never
  speak at one tick (bail 2 needs the dipole NOT with the trade, the exit state needs it WITH; both read the same two columns), so no memory is
  needed. It follows that below its level J1 leaves a trade open only while the 20-second line is not against it.
- J2, THE HANDOVER (the architect's C2, as he wrote it; M9): until the dipole has come over to the trade, bail 2 closes with bail 3 behind it;
  from the first tick at or after the origin at which the dipole is with the trade, ONLY the exit state closes, whatever the dipole does after.
  It carries a memory (whether the dipole has come over), and it differs from J1 where the dipole comes over, falls back, and price then breaks
  the level with the sellers back: J1 closes there by bail 2, J2 does not. The first writing of this page took the two for one; they are two.
- X3 (both forms), the guard that moves up, which carries its own memory (the guard's level).

## 6. What a record counts, and what a run sends

- A RECORD COUNTS DISTINCT STARTS, EACH KIND AND BAIL LEVEL ITS OWN (M1, M10): one line for a kind of start, a start print, a side and a bail
  level. A count is made cell by cell AND START BY START (S1; S2; S3 under the low; S3 under the higher low; S4): the kinds are never added
  together, which would count one print more than once.
- THE COUNT BY LOWS STAYS BESIDE IT, on the research tables (one line a low), so every record folds either way and nothing is lost.
- A RUN SENDS ONE laid start for each line: one, not 34, for a print that is the start of 34 lows; two for a print that is the start of two
  kinds, or of S3 with its two bail levels.
- AT ONE PRINT TWO STARTS CAN SPEAK FOR OPPOSITE SIDES (an up-print is a new high, a sell for S1, and can be the first print above a low, a buy
  for S2). Both stand. Laid with no order, both are laid; in a run that sends orders the picking decides, and the picking is his.
- THE HOLDS AND THE RIDE EXIT HAVE A RECORD OF THEIR OWN (M10), beside each trade's line: they speak at prints inside a ride, so their record is
  counted on the stored table of step 4 (`afterwards/swing-rides/`: one line for every print at a new price inside every swing's life, with
  whether it is a new high of the ride, how far the ride has come and come back, and whether the high so far was the peak), joined to step 3's
  line of the same print for the two lines' sides. ONCE FOR EACH SWING AND PRINT: a print inside several swings is counted in each. Three things
  can follow a print there, each its own group, read from two columns: a new high of the ride came (`after_the_peak` false); the low broke
  first (`after_the_peak` true and `seconds_to_the_low_breaking` filled); neither by the trade day's end (true and empty).
  WHAT THAT RECORD HOLDS AND DOES NOT (R2): the table holds the prints AT A NEW PRICE (a price other than the print before) INSIDE A SWING'S
  LIFE (from its low to the print before the low breaks). X2 also speaks at a print at the same price as the print before and at a print
  below the valley, and H2 at a print at the same price: those are on the trades' own lines (the join table) and are NOT in this count.
  [CORRECTED 2026-12-26 after reviewer run 1052 read the built program (entry BS-07 (7)(c)): for X2 this is so (the join table reads X2 at every tick); for H2
  IT IS NOT SO: the join table holds no column of a hold, so H2 at a print at the same price as the print before is counted NOWHERE yet. The page as the
  reviewers read it is markets-data acd5f299.] It is
  a record of RIDES, not of trades: a swing is a low's ride whether or not a start was taken there (the prints before S2's, S3's and S4's
  starts are in it), and two touches of one low are two swings. X2 and H2 are counted at EVERY print of the record below the ride's high so
  far, the higher prints among them (BS-04's first look counted the lower prints only; that count is written beside). For H1, "the peak" is
  the table's own (`the_peak`: the last new high of a swing whose low never broke is its peak by the trade day's end); the count with those
  swings apart is written beside.
  THE SIDES OF THE TWO LINES THERE: step 3's `line20_stands` and `line60_stands` are said of THE CANDIDATE'S OWN DIRECTION, and the rides table
  joins a higher print to step 3's line of the OTHER way (`step_3_direction`). So at a higher print "on this side" means AGAINST the ride and
  at a lower print it means WITH it. The program that counts the record turns each to with / against the ride before anything is counted.
  HOW LONG, THERE TOO (the addendum's C6): the record is read in seconds, in prints and in steps side by side (the table holds the seconds
  riding, the prints riding and the steps still to come), with the tape's speed at each print (the prints in the 20 and in the 60 seconds up
  to it) laid beside. His pointer is kept: H-03 on the ups leans more by seconds than by ticks; S-08, H-03 and H-07 are worth reading beside
  the tape's speed.

## 7. Which figure a result is read by (his open question 1, answered by "Take recommendations")

THE SETTLED QUOTE, from the trade's origin to the end of the closing tick's own exchange event: the own-side quote's change and the other-side
quote's change, EACH ITS OWN, in whole price steps, the trade's way counted up. THE PRINT-TO-PRINT FIGURE (from the start's print to the print
standing at the closing tick) stands beside it on every line. An order's two fills stay the paper venue's record and enter no research figure.
A RESULT AT THE OWN-SIDE QUOTE FALLS IN ONE OF FIVE GROUPS, each written (M11): above its place at the origin; unchanged; below; open at the end
of the trade day; no own-side quote (at the origin or at the close). "More above than below" never counts the unchanged as either.
HOW LONG, SIDE BY SIDE (the addendum's C6; the house rule of no one measurement for everything): every close carries the seconds, the ticks, the
exchange events and the prints from the origin, beside the steps.

## 8. The order of work

1. This page and the claim files, committed. A reviewer reads the claims. Into the real graph on his word.
2. THE LOOK-AHEAD TIME, counted fresh on natural gas (entry N-24), its own checked table, before the join table.
3. THE JOIN TABLE: one checked program, its tables under `afterwards/swing-trades/` of each research trade day's daily files. It first makes
   again the first looks that are owed (BS-04's and BS-05's, entry N-21 (g)): the holds' and the ride exit's record of section 6. Then one line
   for each distinct start with: section 2's names, times and readings; FOR EACH of B1, BQ, B2, B3, X1, X2, X3P and X3Q its first close as if no
   other existed (its tick, the print standing, the settled quote on both sides and the two lines there, how long, or "open at the end of the
   trade day"); J1's and J2's place and which piece or pieces spoke; the first tick the dipole was with the trade, the origin's own state said
   apart; for X3 how many times the guard moved before the close; for X2 what came after its close (a new high of the ride, or a print below
   the valley, or neither); and at each bail's place the two readings of A8 again. No order, no paper run. A reviewer's read, placed on the
   daily files, entered.
4. The pieces entered in the options register by a builder, checked line for line against the join table.
5. Paper runs, each on a go file of its own with his words.

## 9. Named and not built in this round (none dropped)

The architect's C3 (the start turned over: close where the piece that would start the opposite trade speaks), C4 (close when the reason for the
start is gone: needs the size pulled told apart from the size added, which is net only today) and C5 (out, then allowed back in: every low already
has its own start, so a later low is bought on its own line). The hold reading of the older natural gas work (entry N-23 (g)). Each is entered
when it is built. THE ADDENDUM'S PART 2 (U1 to U8: the kinds of "no reading", a coverage table, the age of a slow figure, values carried forward
only, an open trade keeps its version, four words for how a trade's record ends, rare kinds kept as cases, a series named first) is not step 6;
it waits on his word and is put to him with the next runs.
