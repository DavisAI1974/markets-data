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

## What our own file already holds (rebuilt data, three research trade days)

- For: H-03 and S-08, the dipole AGAINST the trade at its start goes with the longer trades. X-04, the exit state, reads like a peak: the dipole
  has come over to the trade and the 20-second line turns back.
- Against, or not yet: D-05, the dipole's side at a start does not say direction. D-06, on five pictures looked at by eye the two lines turned
  after the price, never before. S-05, nothing yet warns before a first step. X-04 is only a modest lean against the quote's next change.
- WHY THIS IS STILL OPEN: those counts are over all moves, and S-01 says most moves end at one step. THE BIGGER SWINGS HAVE NOT BEEN LOOKED AT ON
  THEIR OWN. The S92 direction read also used 300 seconds of flow where ours uses 60.
- From the short run (PT-01): the exit state never speaks when the dipole never comes over to the trade, so a wrong valley needs its own way out.

## The plan (START, DIRECTION and EXIT in one piece: a peak is a valley turned over)

1. LIST THE SWINGS WITH NO FIXED SIZE. For every low, how far price rose before it traded below that low, and how long that took; the same for
   every high turned over. Small swings sit inside big ones and all are kept with their own size. The bigger ones are then taken from the
   extremes, as Greg did with the trades (up and down, each apart). This list is known only afterwards: it is for research, never handed to a decider.
2. DOES THE DIPOLE TURN BEFORE THE PRICE? At each bigger turn: the tick where the dipole (60 seconds) and the exhaustion line (20 seconds) first
   turned, before or after the price's own turn, and by how much. BESIDE IT, every other time the lines did the same and no turn came. This is the
   direct test of the look-ahead. Each trade day its own, each turn its own.
3. THE REAL VALLEY AGAINST THE FALSE ONE. Every new low made on a way down is a candidate. What stood at the tick at the lows that turned that
   did not stand at the lows that kept falling: the lines, how long and how one-sided the selling had been, selling that no longer moves the price,
   the larger size at the best quote (D-01), a level eaten or pulled (S-03), resting orders arriving or leaving ahead of price.
4. THE RIDE. Inside a bigger swing the small dips back are not the end. What tells a dip inside the ride from the peak: the reading of step 3, turned over.
5. THE WAY OUT WHEN WRONG. Proposed, his to say: price trading below the low that was bought (above the high that was sold). No fixed number of ticks.
6. ONLY THEN a start piece and an exit piece for paper trades, their claims registered before any result is seen.

Results are read at the quote, gross. A trade day will hold few bigger swings, so counts will be small on three trade days.

## Open, his to say

1. Is getting in a little after the bottom, and out a little after the top, all right?
2. May flow over 300 seconds be tried beside the 60-second dipole for the bigger swings? It would be named for what it is, not called the dipole.
3. Does this come first in the next session, ahead of the exits reading of the short run?
4. Steps 1 to 3 read stored files only and place no orders; they still need his go.
