# The bigger swings, step 6, part 2: the options, said exactly (forty-fifth session, 2026-12-26)

WHAT THIS PAGE IS. The design of step 6, part 2, as it was put to Greg and as he took it ("Take recommendations and you have my go"), with every
start, bail, hold and way out said exactly enough to be built. IT IS WRITTEN AND COMMITTED BEFORE ANY JOINED RESULT EXISTS: no table that joins a
way out to a start has been made, on any trade day, when this page is committed. The claim files beside it (`claim-files/`) name this page, at its
commit, as the thing they are about. Nothing here is a result. Results stay in `ALL_RESEARCH_IN_ONE_PLACE.md` only.

HOW IT IS READ (his words, 2026-12-26): there is no right or wrong, only why and how; a count says what stood and what came; a piece may explain
one case only; nothing is dropped or ranked; everything is there to select from and the deciders pick; anything that goes further is better.
EVERY OPTION BELOW IS AN OPTION, each with its counts as its record, never a gate. PROVISIONAL AND GROSS: no fee, fill, slippage or other cost
is in any figure, and no fill is assumed. Each trade day and each way its own. No fixed count of ticks, trades or seconds is a start, a hold or
an exit (the 20 and the 60 seconds of the two lines are the lines' own formulas).

WHAT HAS ALREADY BEEN SEEN, SAID ONCE FOR ALL OF IT. The starts and the two plain bails were counted on all three research trade days by entry
BS-06 (how far price went before a bail), bail 2 and bail 3 by BS-05, the ride by BS-04, and the architect looked at all three trade days before
anything was registered. So for the three research trade days these options were not registered before they were seen. WHAT HAS NOT BEEN SEEN BY
ANYONE when this page is committed: what a trade made, in steps, once a way out when right is joined to a bail. That is the new thing.

Everything is said for a BUY AT A LOW. A SELL AT A HIGH is the same trade turned over: for it low, below, above, higher, bid, buyers mean high,
above, below, lower, ask, sellers.

## 1. The two readings of price

- THE PRINTS: the trade prints of the tape.
- THE SETTLED QUOTE: the best bid and the best ask on the last row of an exchange event (the book after the whole event). The row of a trade shows
  the book before its event's trades took from it, so no reading at the quote is made inside an event.
- THE OWN-SIDE QUOTE is the side a trade would be closed at by taking (the bid for a buy); THE OTHER-SIDE QUOTE the side it would be opened at by
  taking (the ask for a buy). Which side a trade is opened or closed at is not said: both are on every line.
- A TRADE'S ORIGIN is the settled moment of its start: the last row of the start print's own exchange event. A trade begins at its origin. Every
  way out is read from the origin on, never before it.

## 2. The starts (four; each says "up" at a low and "down" at a high; none over another)

- S1, AT THE LOW. A LOW is a first print at a price below the print before it. The start is the low's own print. Its bail level is the low's
  price. His word: "We don't need to leave room for the bail. We want to get in as low or high as possible." It stays, and the other three are
  laid beside it. WHERE A LATER PRINT OF THE SAME EXCHANGE EVENT IS BELOW THE LOW the low broke inside its own event: no decider could act between
  the start and the break; the low keeps its line, written "no start: broke inside its own event".
- S2, ABOVE. The first print above the low, before the low broke. Its bail level is the low's price.
- S3, HIGHER (a higher low). After a print above the low, price dipped below its highest print so far, the dip's lowest print stayed above the low,
  and price then printed above that highest print. The start is that print. TWO BAIL LEVELS, each its own trade: under the first low; under the
  higher low (the dip's lowest print).
- S4, BACK (back over after a break). The low broke, and price printed back at or above the low. The start is that print. Its bail level is the
  deepest print of the stay below the low.
- A start that waits is not given by every low. A low that never gave a start keeps its line with that said.
- WHAT STOOD AT THE START rides on every line as a reading, never a gate: the level at the end of the low's own event (still standing, level gone,
  no own-side level at the print, broke inside the event), the size at the low's price before and after, the size at the best quote on each side,
  the seconds and the steps of the way in, the side of the 20-second line and of the 60-second dipole, the seconds left in the trade day, and
  through step 3's line of the same print every column the known-at table places at the tick.

## 3. The bails (four; each is carried the trade's own bail level; a dip that stays at or above the level is never a bail)

- B1, THE PRINT BAIL: the first print after the start below the level.
- BQ, THE QUOTE BAIL: the first event's end, from the origin on, where the own-side quote stands below the level. An event's end with no own-side
  quote is no reading. Where the own-side quote already stands below the level at the origin, the quote bail is the origin itself and the trade
  has no life at the quote: it is written as that, not left out.
- B2, THE LEVEL BREAKS AND THE SELLERS ARE BACK (his bail 2): the first place on the tape where the print standing is below the level while the
  20-second line is below zero and the 60-second dipole is not above zero (below, at zero or empty), read at every print and at every moment
  trades leave a line's span. By his rule this one closes.
- B3, A SECOND LOWER LOW (his bail 3): after B1, a print above the lowest print so far (a bounce of any size), then a print below that lowest
  print. By his rule the backstop.

## 4. The ways out when right, and the holds

- X1, THE EXIT STATE (entry X-04; already an entry of the options register, `line_against_the_trade_once_the_dipole_is_with (exit)`): at a tick
  after the origin, the 20-second line is against the trade (below zero for a buy) and the 60-second dipole is with it (above zero).
- X2, THE RIDE EXIT (entry BS-04): THE VALLEY of a trade is the lowest print it stands on (the low for S1, S2 and S3; the deepest print of the stay
  below for S4). At a print below the highest print since the start (a way back): both lines are against the trade and price has come back MORE
  THAN HALF of the way up (the print is nearer the valley than the highest print: highest minus print is greater than print minus valley). It
  cannot speak before there has been a way up.
- X3, THE GUARD MOVES UP (the architect's option C1; price alone). The guard begins at the trade's bail level. Each time price dips below its highest
  print so far and then prints above that highest print, the dip's lowest print becomes the guard where it is above the guard. A print below the
  guard closes (the print form); an event's end where the own-side quote stands below the guard closes (the quote form). Both forms are written.
- H1, A HOLD: at a print above the highest print since the start (a new high of the ride) made while both lines are still against the trade: stay.
- H2, A HOLD: at a print below the highest print so far (a way back), while the 20-second line is with the trade and price has come back half or
  less of the way up from the valley: stay.
- A hold piece says stay or nothing; it closes nothing. What each hold said at each way out's close is on the line.
- EVERY OTHER EXIT ALREADY IN THE OPTIONS REGISTER (the hump of the line has ended, the hold state has ended, the rules' own closes and the rest)
  stays there and is read at every tick of every trade in a paper run, as it is today. None is dropped by this page.

## 5. One way out

EVERY WAY OUT IS READ AT EVERY TICK OF EVERY TRADE, AND THE FIRST PLACE IT SAYS CLOSE IS WRITTEN ON THE TRADE'S OWN LINE. So "the bail and the
exit when right as one way out" is whichever of the two speaks first, and every pairing is read from the same line: none has to be chosen
beforehand and none is dropped. A trade still open when the trade day ends is written "open at the end", never as a close.

TWO JOINED WAYS OUT ARE NAMED, each an option:
- J1, HIS RULE OR THE EXIT STATE: bail 2 closes with bail 3 behind it, and once the dipole has come over to the trade the exit state closes.
  CORRECTED WHILE THIS PAGE WAS WRITTEN (the design as put to him said this one needs a memory of its own; it does not): bail 2 needs the dipole
  NOT with the trade and the exit state needs the dipole WITH it, so the two can never speak at one tick, and J1 is exactly whichever of bail 2,
  bail 3 and the exit state speaks first. It is read from the trade's line like any pairing; it keeps its own name and its own claim.
- X3, the guard that moves up, which carries its own memory (the guard's level).

## 6. What a record counts, and what a run sends

- A RECORD COUNTS DISTINCT STARTS: one start for a print, a side and a bail level, with the lows it stands for named on its line (how many, and
  the first). One print is the start of up to 34 lows for S3 and S4; a run sends ONE, not 34. For S1 and S2 a start and a low are the same thing.
- THE COUNT BY LOWS STAYS BESIDE IT, on the research tables (one line a low), so every record folds either way and nothing is lost.
- AT ONE PRINT TWO STARTS CAN SPEAK FOR OPPOSITE SIDES (an up-print is a new high, a sell for S1, and can be the first print above a low, a buy
  for S2). Both stand. Laid with no order, both are laid; in a run that sends orders the picking decides, and the picking is his.

## 7. Which figure a result is read by (his open question 1, answered by "Take recommendations")

THE SETTLED QUOTE, from the trade's origin to the end of the closing place's own exchange event: the own-side quote's change and the other-side
quote's change, EACH ITS OWN, in whole price steps, the trade's way counted up. THE PRINT-TO-PRINT FIGURE (from the start's print to the closing
print) stands beside it on every line. An order's two fills stay the paper venue's record and enter no research figure.

## 8. The order of work

1. This page and the claim files, committed. A reviewer reads the claims. Into the real graph on his word.
2. THE LOOK-AHEAD TIME, counted fresh on natural gas (entry N-24), its own checked table, before the join table.
3. THE JOIN TABLE: one checked program. It first makes again the first looks that are owed (BS-04's and BS-05's, entry N-21 (g)), then lays
   every way out of this page beside every distinct start. No order, no paper run. A reviewer's read, placed on the daily files, entered.
4. The pieces entered in the options register by a builder, checked line for line against the join table.
5. Paper runs, each on a go file of its own with his words.

## 9. Named and not built in this round (none dropped)

The architect's C3 (the start turned over: close where the piece that would start the opposite trade speaks), C4 (close when the reason for the
start is gone: needs the size pulled told apart from the size added, which is net only today) and C5 (out, then allowed back in: every low already
has its own start, so a later low is bought on its own line). The hold reading of the older natural gas work (entry N-23 (g)). Each is entered
when it is built.
