# Gameplan: the bigger swings (talked through with Greg, 2026-12-26, at the end of the forty-first session)

A plan, not a result. Nothing here has been counted. It says where the older findings are so the next session does not search for them again.

## What Greg said

- "Ideally we would like to enter a trade at the bottom of the dip or top of the peak. For buy side, we Ideally would like to buy it at the
  bottom of a valley and then ride it to the top of the peak and then sell before it flips and goes back down. Opposite for shorting it."
- "And yes we want the bigger swings."
- "We found in crypto that dipole is very good at knowing when the flip is going to happen. And also we have a small look ahead ability from
  dipole. You will have to look back in older handoffs but it has been proven in ng."

## What the older handoffs say (looked up once, 2026-12-26; not to be searched for again)

None of this is on our rebuilt data, so by the standing rule each is counted afresh before anything rests on it. No crypto figure is copied.

| What | Where | What it says | What limits it |
|---|---|---|---|
| The flip, crypto | branch `archive/crypto`, `SESSION_HANDOFF_2026-06-22_S36.md` and `_S36b.md` | Flow against the price, and the dipole fading toward balance, went with a reversal more often than not. Greg's valley and peak idea was tried there. The dipole was good at WHICH turns are real (the filter); the price turning back was what fired AT the turn (the timing) | Crypto. Flow imbalance alone fired in the middle of a swing, not at its turn |
| The look-ahead of about one second, crypto | same branch, `S77_REVIEW_FOR_CHATGPT.md`, `research/shape_s71/early_signal.py`, `lookahead_sweep.py` | The resting ORDER BOOK leaned about one second before price moved | It was the book, not the dipole |
| Direction, natural gas | Markets `SESSION_HANDOFF_2026-07-14_S92.md`; `research/kalshi/NG_BEHAVIOR_KNOWLEDGE.md` section B | Flow over the 300 SECONDS before a leg called its side: strong flow right 34 of 34 on 3 days not used to find it | The 300 seconds overlap the push that starts the leg, so it says which way AS the leg is born, not before. Same notes: exhaustion read as noise at the turn |
| The top of a leg, natural gas | same file, section B, "far-side liquidity recruitment" | Legs that held had new resting orders arriving ahead of price; legs that reversed ate through what was there | Measured to a top known only afterwards; never made as a live reading |
| The dipole's fade, natural gas | Markets `SESSION_HANDOFF_2026-07-13_S90.md`, "NEXT-SESSION RESEARCH IDEA" | A faint lean the right way when the dipole faded | One day, put on a one-second grid; Greg said then the real test is at the tick |
| The "look-ahead" of the dipole, natural gas | Markets `agent-pass/reanalysis/claude/DIRECTION_MEMORY.md`, point 3 and the failures list | A one-sided 20-second window is known the moment it fills, about 50 seconds before the old detector reported it | A head start on a slow detector, not a sight of the price to come. The price ride first claimed from it was withdrawn there as a timing mistake |

DO NOT OPEN `agent-pass/reanalysis/claude/REPORT.md`, `REPORT_v1_superseded.md`, `PAPER_STRATEGIES.md`, `OPEN_QUESTIONS.md`: their counts stand
beside those of trade day 2023-10-18, the test. The scan of 2026-12-26 printed some of those lines; none is used or copied here.

## THE NATURAL GAS LOOK-AHEAD WAS CALCULATED (found after Greg said so: "We calculated the ng look ahead at some point")

The first scan missed it: it sits on August 2026 branches of Markets that never came to the trunk. READ THIS BEFORE THE TABLE ABOVE, which it corrects:
the natural gas work did go further than the table says.

WHERE: branches `chatgpt/ng-exhaustion-runway-clock-20260817` (the clock), `chatgpt/ng-exhaustion-aftermath-20260817` (what comes next) and
`chatgpt/ng-exhaustion-entry-timing-revival-20260818` (before the event; it holds the documents of the other two as well). Read one file at a time with
`gh api`; no branch is fetched whole.

1. HOW MUCH OF THE MOVE IS LEFT: THE STRONGEST RESULT. `research/FRANKIE_NG_EXHAUSTION_REVEAL_BLIND_FINDINGS_FROZEN_20260817.md`; the program and its
   check are `research/NG_EXHAUSTION_RUNWAY_CLOCK_V0_20260817.md` and the files it names. The 20-second line over the 60 seconds after a flip falls
   into two kinds, PERSISTENT and FAST COLLAPSE. Persistent went with a longer price leg on all four days not used to find it, at all four leg sizes.
   Middle leg on those days, persistent | fast collapse: legs cut at 3 ticks 706 | 344 seconds; 5 ticks 1,898 | 992.5; 8 ticks 3,455 | 1,576; 13 ticks
   7,474 | 3,786. 1,616 events. IT IS ABOUT THE BIGGER SWINGS: the legs were cut at 2, 3, 5, 8 and 13 ticks. It says how LONG, not which way.
2. HOW EARLY THE NEXT EXHAUSTION COULD BE CALLED. `research/NG_EXHAUSTION_D1_D5_CHAIN_BIRTH_PRIOR_AVAILABILITY_20260819.md`: of 20,562 next events, the
   earlier event's information was complete before the next began in 13,372 (one second after it was confirmed), with 43 seconds to spare in the middle
   case. THAT IS TIME AVAILABLE, NOT SKILL; the document says so itself. On skill, `.../NG_EXHAUSTION_D1_D5_PREDICTABILITY_ALL_AGENT_FINDINGS_20260819.md` gives
   the first link callable BEFORE it began and none for the second and third. The day after, `NG_EXHAUSTION_V4_INTERPRETATION_CORRECTION_20260820.md` says the
   later (V3) rates and timings are not to be leaned on, and that timing is to be found by watching continuously, not from fixed seconds. V4 was
   planned; no result of it was found.
3. WHICH WAY THE NEXT ONE GOES. `research/NG_EXHAUSTION_AFTERMATH_VALIDATION_CONCLUSION_20260817.md`: the 80 to 90 percent cells were withdrawn there, because
   most of those next events had already begun. A real but modest lean stayed: after a collapse, the more the late flow was on the old side, the more
   often the next was on that side (lowest to highest fifth 46 to 63 percent on the events held back). The tape right after an exhaustion ends is
   mostly chop, and "exhaustion ended" alone is not a direction.

WHAT LIMITS ALL THREE: 2025 and 2026 data, not our rebuilt trade days; read once a second; flips picked by that work's own detector; legs cut at fixed
ticks; the kind is known only 60 seconds after the flip; middle values quoted. By the standing rules it is counted afresh, at the tick, each trade its own.

WHAT IT CHANGES IN THE PLAN: step 2 does not start from nothing. It starts from result 1, made again on our lines: at a flip of the 20-second line, does
the way the line behaves afterwards say how much of the swing is left, and at what tick is that first plain (the data says, not 60 seconds)? For the
ride (step 4) it is the first piece to try. The look-ahead before the turn itself is still the open half.

## What our own file already holds (rebuilt data, three research trade days)

- For: H-03 and S-08, the dipole AGAINST the trade at its start goes with the longer trades. X-04, the exit state, reads like a peak: the dipole
  has come over to the trade and the 20-second line turns back.
- Against, or not yet: D-05, the dipole's side at a start does not say direction. D-06, on five pictures looked at by eye the two lines turned
  after the price, never before. S-05, nothing yet warns before a first step. X-04 is only a modest lean against the quote's next change.
- WHY THIS IS STILL OPEN: those counts are over all moves, and S-01 says most moves end at one step. THE BIGGER SWINGS HAVE NOT BEEN LOOKED AT ON
  THEIR OWN. The S92 direction read also used 300 seconds of flow where ours uses 60.
- From the short run (PT-01): the exit state never speaks when the dipole never comes over to the trade, so a wrong valley needs its own way out.

## THE EXHAUSTION LINE BESIDE THE TRADE: SHORT, MIDDLE AND LONG, UP AND DOWN (Greg, 2026-12-26)

His words: "And when we lay the exhaustion render next to a trade leg we can see how the trade functions. We have done this repeatedly. Look back a few
weeks ago at our research into the short, med and long duration trades for up and down direction".

THIS IS THE RIGHT WAY IN, AND IT IS ALREADY DONE ON OUR OWN REBUILT DATA (2026-11-30, the thirty-sixth session): entries H-01 to H-09 and H-16 of the one
research file; his words and each count at `ROOT_GAMEPLAN_DECISIONS.md`, search "THE EXHAUSTION ARCS READ". PICTURES: `afterwards/exhaustion-shapes/` of each
research trade day's daily files (295, 300 and 300, one a trade; its `README.md` lays them out by group) and the table of EVERY trade's arc beside them.

What a trade that lasts looks like (a down trade is the same turned over; each statement holds on all three trade days):
1. AT ITS START the line and the dipole are still on the OTHER side: an up trade starts while the sellers have had it. Both against the trade, ups, shortest |
   middle | longest third by seconds: 82 | 103 | 121; 73 | 102 | 146; 58 | 75 | 119. Both already WITH it goes to the shortest: 142 | 121 | 88; 158 | 117 | 83;
   156 | 126 | 78 (H-03).
2. THEN THE LINE CROSSES ZERO AND HUMPS ON THE TRADE'S SIDE. The longest third outlasts the hump it began in, the shortest does not: ups of the longest,
   ended inside it / later, 12 / 272; 25 / 277; 19 / 248; of the shortest 204 / 80; 201 / 101; 189 / 78 (H-05).
3. WHILE IT RIDES the line is with the trade and the dipole is still against: the hold state (H-07).
4. AT ITS END the line comes back through zero with the dipole now on the trade's side: the exit state (X-04).
That is the valley, the ride and the peak as he described them. Early movement of the line sharpens it (H-04); with the tape's speed the count goes to about
seven in ten between the short and the long end (H-08, H-16; what "speed" measures is corrected in H-17).

WHAT IS MISSING, AND IS THE NEXT PIECE OF WORK:
- THE PRICE IS NOT ON THOSE PICTURES, and "long" there is long in TIME, not far in price. The 25 longest of each direction last about one to two and a half minutes.
- The trades are the STORED PROGRAM'S, started and ended by its own rule on turns of the same line, so part of the shape is that rule seen from inside.
- Its starts are not valleys: counted in price at the quote, price went on against them more often than with them (S-18 (a), (b)).
- The shortest end is trades of a few thousandths of a second, ended by the next fill: their pictures are nearly all lead-in. "Short" for a swing is to be taken elsewhere.
SO: THE SAME GROUPS, ON PRICE'S OWN SWINGS. Up and down, short, middle and long, from valley to peak and peak to valley, with price above and the 20-second and
60-second lines below on one clock, one picture a swing, each swing its own. Then look, then count what is seen on every swing.

## The plan (START, DIRECTION and EXIT in one piece: a peak is a valley turned over)

1. LIST THE SWINGS WITH NO FIXED SIZE. For every low, how far price rose before it traded below that low, and how long that took; the same for
   every high turned over. Small swings sit inside big ones and all are kept with their own size. The bigger ones are then taken from the
   extremes, as Greg did with the trades (up and down, each apart). This list is known only afterwards: it is for research, never handed to a decider.
1b. DRAW THEM BESIDE THE LINE, IN HIS GROUPS (the section above): up and down; short, middle, long; price above, the two lines below, one clock. LOOK FIRST,
   then count on every swing what the pictures show. Both stand beside how far each swing went, not only how long it took.
2. DOES THE DIPOLE TURN BEFORE THE PRICE? At each bigger turn: the tick where the dipole (60 seconds) and the exhaustion line (20 seconds) first
   turned, before or after the price's own turn, and by how much. BESIDE IT, every other time the lines did the same and no turn came. This is the
   direct test of the look-ahead. Each trade day its own, each turn its own.
3. THE REAL VALLEY AGAINST THE FALSE ONE. Every new low made on a way down is a candidate. What stood at the tick at the lows that turned that
   did not stand at the lows that kept falling: the lines, how long and how one-sided the selling had been, selling that no longer moves the price,
   the larger size at the best quote (D-01), a level eaten or pulled (S-03), resting orders arriving or leaving ahead of price.
4. THE RIDE. Inside a bigger swing the small dips back are not the end. What tells a dip inside the ride from the peak: the reading of step 3, turned over.
5. THE WAY OUT WHEN WRONG: see "Where we bail" below.
6. ONLY THEN a start piece and an exit piece for paper trades, their claims registered before any result is seen.

Results are read at the quote, gross. A trade day will hold few bigger swings, so counts will be small on three trade days.

## Where we bail (Greg, 2026-12-26)

His words: "Let's figure out a cutoff where we bail on the trade. Thus is paper trading so it doesn't hurt us to be wrong. We have to watch out for getting
out too early if it just dips a little before going up."

DECIDED (Greg, 2026-12-26: "Go with your recommendations on all three"): BAIL 2 CLOSES THE TRADE, BAIL 3 IS THE BACKSTOP, all three are written down on
every trade. Nothing is counted yet (said for a buy; a short is the same turned over). No fixed number of ticks or seconds:
- A dip that stays ABOVE the low we bought is never a bail.
- BAIL 1, the low breaks: price trades below the low. The tightest; the one most likely to be shaken out by a small dip.
- BAIL 2, the low breaks AND the sellers are back: price below the low while the 20-second line is on the sellers' side and the dipole has not come over. A
  poke under the low with the selling fading is held. THIS ONE CLOSES.
- BAIL 3, a second lower low: price broke the low, bounced, and broke the new low too. THE BACKSTOP, for when the lines never speak (in the short
  run 82 of the rules' own buys were never closed by the exit state; some stood as far as 9 price steps against at its end).
- All three are written down on every trade, so each trade shows what each would have done. After a bail, the next valley may be bought.
THE COUNT THAT SETTLES IT: for every swing of step 1, how far price dipped after the entry before it went on, and what the lines did in that dip; beside it
the same for the lows that failed. That shows which bail keeps the good trades and which throws them away.

## Answered by him (2026-12-26)

- Getting in a little after the bottom: "It's totally fine to get in a little after."
- Flow over 300 seconds beside the 60-second dipole: "You can try for #2." It is named for what it is, not called the dipole.
- "Go with your recommendations on all three": (1) bail 2 closes, bail 3 behind it; (2) short, middle and long are grouped by HOW FAR PRICE MOVED, the time
  shown beside it; (3) THIS COMES FIRST in the forty-second session, ahead of the exits reading of the short run.

## What the go covers

The main session's reading, his to correct: steps 1 to 5 may be made in the forty-second session, because they read stored files of the three research trade
days and place no orders. NOT COVERED: any paper run (each needs a go file with his words), and anything of trade day 2023-10-18.
