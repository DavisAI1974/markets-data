# A page for the architect: two design questions, and what stands under them (2026-12-26, forty-third session)

You are asked to look over two plans and say what is missed and what could be better. GIVE OPTIONS WITH THEIR REASONS, NOT ONE ANSWER:
in this project nothing is ranked or dropped, every piece is an option the deciding agents pick from, and paper trades decide. What you
say is entered as options, never as a verdict. The standing limits: the natural gas futures tape; three research trade days
(2023-10-02, 2023-10-03, 2023-10-17; a fourth, 2023-10-18, is kept unseen as the test); every reading is made at the tick, timed to the
nanosecond; NO FIXED COUNT of ticks, trades or seconds may be a start, a hold or an exit (the data says where); GROSS ONLY (no fee,
fill, slippage or cost in any research figure); each trade day and each way its own, nothing averaged; nothing known only afterwards
may be handed to a decider; "the dipole" is the stored 60-second flow line and "the exhaustion" the stored 20-second one (bought minus
sold over bought plus sold) and no new line is made under those names.

## What is built (the bigger swings, steps 1 to 5; each checked on the real tape, read by a reviewer, placed and entered)

1. PRICE'S OWN SWINGS, no fixed size: every low, how far price rose before it traded below that low.
2. Where the two flow lines stood at every turn, and what came every time a line came over.
3. One line for every CANDIDATE for a turn (every first print at a new price; every time a line came over to the buyers' side), with
   703 columns of what stood at its tick, beside how far price then went. About 16,000 to 18,000 candidates a trade day.
4. THE RIDE: every print at a new price through each swing's whole life, on the way up and on the way back.
5. THE WAY OUT WHEN WRONG, on every candidate, three bails written side by side as three options: BAIL 1 the low breaks; BAIL 2 the low
   breaks while the 20-second line is on the sellers' side and the dipole has not come over (the owner's rule: this one closes); BAIL 3
   a second lower low after a bounce (the backstop).

WHAT STEP 5 SHOWS, on all three trade days and both ways (counts of candidates; many share one low, so lines are not separate trades):
- ALMOST EVERY LOW IS BROKEN at some time before the trade day ends (about 96 to 99 in 100), often long after price had gone the
  trade's way 10 or 20 steps. So a bail alone does not describe a trade: the way out when right and the bail are one piece.
- AT A NEW PRICE THE LOW IS THE ENTRY: bail 1 closes one step against on nearly every candidate. Bail 2 fires at the break's own print
  on 54 to 70 in 100 and later on nearly all the rest; where it waited it mostly closed at bail 1's price or lower. Bail 3 never closes
  less than 2 steps against.
- AFTER THE FIRST STAY BELOW THE LOW, price went on 5 steps or more past the entry on roughly 3 candidates in 10. On those, bail 2 had
  already fired on most (for 2023-10-02 up: 1,218 of 1,394) and bail 3 on the smaller part (347 of 1,394).
- NOTHING LAID YET TELLS THE BREAK THAT GOES ON FROM THE ONE THAT DOES NOT: not the side of the two lines at the break (between a
  quarter and four tenths went on in every state), not how deep or how long the stay below the low was (a one-step break lasting under
  a second is the commonest in both groups).
From steps 3 and 4: whether price comes away from a candidate at all leans with the size at the best quote under it and with a fast
way in; how far it then goes, nothing laid yet speaks to. A new high made while both lines are still against the ride is seldom the
peak; on the way back a new high is still to come more often where the 20-second line is still with the ride.

## Question 1: step 6, a start piece and an exit piece for paper trades

THE PLAN AS WRITTEN: from steps 3 to 5 make a start piece (a state of the lines and of the book at a candidate, known at the tick) and
an exit piece (the reading of the ride, turned over, with the bails beside it), register each claim with its mechanism BEFORE any
paper result is seen, offer both to the deciders beside the pieces that exist, and test them in paper trades.
What would you change, and what do we miss? In particular:
(a) The two lines do not sort the breaks. What should be laid on the candidates and the breaks next, and in what form so it is known
    at the tick: the size resting at the low and deeper and whether it was pulled or taken; the MBO messages of the break (the size of
    the breaking print, how many orders it took, what was added behind it); the tape's speed; the 703 columns step 3 already carries?
(b) At a new price the low and the entry are one price, so every one-step dip is a bail. Should a start wait for something after the
    low (a line coming over, a higher low) so a bail has room, and how is that said without a fixed count of ticks or seconds?
(c) How should the bail and the exit when right be joined as ONE way out, given that almost every low breaks later in the trade day?
(d) Thousands of candidates share a few thousand lows. How should a piece's record be counted so one market moment is not read as
    many trades?

## Question 2: a whole trade day does not fit in one paper run as built

THE FIGURES. The one paper run made so far covered ONE HALF HOUR: 2,271 rows of the tape, 217 starts, 845 filled trades; 34 minutes of
wall clock, 3,361 MB of memory; its journal of hold calls is 12 GB unpacked, because every exit piece (58 names) says its reading at
every tick of every open trade. A trade day has about 820,000 to 880,000 rows: about 360 times that half hour. Scaled by rows alone
that is some 200 hours and several thousand GB of journal, on a machine with 16 GB of memory and 4 cores. (The half hour was a quiet
evening stretch; the busy hours hold more starts a row.)
WHAT MUST CHANGE so a whole trade day can be run, without dropping any piece's saying and without cutting the record? The options we
see, none chosen:
(a) journal a piece's saying only when it changes (the first close, and each change after it), the unchanged ticks recoverable;
(b) keep the per-tick readings as columns (one row a tick and a trade, one column a piece) instead of lines of text;
(c) run the trade day in stretches that hand the open trades and the book forward, each stretch its own files;
(d) read a piece once a tick for all the trades that share the tick and the side (845 trades came from 217 starts and 777 distinct
    moments), and lay the result on each trade;
(e) lay fewer managers' trades beside every start (today three), which would drop options: not wanted unless nothing else serves.
What do we miss, what would you measure first, and which of these can be shown to lose nothing?
