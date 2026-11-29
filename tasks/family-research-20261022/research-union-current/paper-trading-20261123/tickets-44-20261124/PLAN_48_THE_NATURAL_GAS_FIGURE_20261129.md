# Plan for ticket 48: the natural gas figure (the main session, 2026-11-29, thirty-first session)

His words: "Don't use crypto number"; "We need to find ng number, not crypto"; and to "once the flow is read at a tick, what
do we watch the price for afterwards? A. The next price step: did it go with the trade or against it. No clock, no fixed
span": "Do A". Located by scout run 388 (audited by run 389). NOTHING HERE IS RUN until he has given his go to the limits
at the foot. This plan is read by the reviewer (run 390) BEFORE a builder starts: it touches `root/calcs` and the tape.

## What is measured

- THE EVENT is one STEP of the best bid or of the best ask, as the existing calculation `quote_runs` follows it
  (`root/calcs/quote_runs.py`): the fact `run started` (the run's first step) and each fact `new furthest price` (a
  further step the same way). The best bid and the best ask are followed apart, never as a midpoint. No minimum size.
- AT THE STEP'S TICK, read: the stored natural gas 20-second line (the exhaustion line) and the stored 60-second line
  (the dipole line), each as it stands at that tick from trades already received. They are the two lines made with
  the crypto FORMULA on natural gas trades (`crypto_ng.tick.reads` and `line`, exactly as they are); no new line is
  made and none is renamed. For each line also its sign as the rules read it: above zero, below zero, at zero, empty.
- THE SIDE of the step: up or down. THE FLOW WITH THE STEP: the line's value, with its sign turned for a step down
  (so above zero means the flow is on the step's side, below zero against it). No number is put in.
- AFTER (his "A"): the next fact of the SAME run: `new furthest price` (the price took another step the same way:
  WITH) or `first step back` (the run ended: AGAINST). No clock and no span: the data says where it ends. A run still
  going at the trade day's last tick has no after: its last step is kept and says so.

## What is written

ONE LINE FOR EACH STEP, nothing left out: the trade day; bid or ask; up or down; the tick the run started at; the step's
number in its run; the step's place on the tape and its received nanosecond; each line's value at the tick with the
moment of the read it comes from; each line's sign; the flow with the step for each line; the after (with, against,
none); the place on the tape of the fact that settled it. BY THE COUNTS ALREADY IN GIT (`strategy-20261123-claude/
EVIDENCE_COUNTS.md`, the tables "how much of a move was left at its first step", each run's steps added up, each trade
day its own): 35,493 lines for the Oct 2 trade day, 37,571 for Oct 3, 38,618 for Oct 17, 36,903 for Oct 18; 148,585 in
112,373 runs. The build proves its own count of lines against the stored `quote_runs` facts of each trade day.
TABLES OF COUNTS, each cell its own, nothing added across trade days, nothing divided, no rate as a headline: for each
trade day, each of bid and ask, each of up and down, each step number, and each of the two lines: how many steps were
followed WITH and how many AGAINST where the flow with the step is below zero, at zero, above zero, empty; and, for
the same cells, every value the flow took, in order, with its two counts beside it, so that where the counts change
along the scale can be SEEN. THE CODE CHOOSES NO FIGURE. A figure, where the tables show one, is read by him; it is
then registered as a claim with its mechanism and falsifiers and challenged by a reviewer before any decider uses it.

## How it is built (the rules that hold, by name)

- A calculation module `root/calcs/flow_at_steps.py`, registered in `root/part2.py` beside the others, run by the
  existing runner (`root/run.py`), its output written the way the others write theirs (`calc-flow_at_steps-<day>-part`
  files, a receipt with each file's sha256) into a markets-data checkout, with a MANIFEST.json entry. Nothing is
  written into Markets.
- ONLY THE FOUR TRADE DAYS, through `tape.rows_for_calculations()`; the module opens no tape and no stored file itself:
  it receives the runs' facts the way `root/calcs/quote_peaks.py` and `turn_peaks.py` receive theirs.
- AT THE TICK, TO THE NANOSECOND: a line's value at a step is the value made from the trades received up to that
  step's own received nanosecond, by `crypto_ng.tick.reads` and `line` exactly as they are (the 20 seconds and the 60
  seconds are those of the stored lines). Nothing is put on a time grid. FOR THE REVIEWER OF THIS PLAN: a step's tick
  is often not a trade; whether the value there is the stored line's last read carried forward, or the line made
  again at the tick (old trades have left the span since the last read), changes the number: say which the stored
  line's own definition gives, with file and line.
- EACH EVENT ITS OWN LINE; nothing averaged, pooled, capped, ranked, sampled or dropped; no winner or loser label; gross
  only (no cost of any kind enters); no made-up data, not even in a check: the module is checked on the real rows.
- THE LEAKAGE GATE FIRST (`odcore/leakage.py`, `assert_no_leakage`): on each trade day, at the first step, the last
  step and every hundredth step between, three shuffles each of everything after the tick; the value read at the
  tick must not move. It is a check at about 1,500 ticks, said as that. If it moves at one tick, the run stops
  there and nothing is kept. The after is NOT part of what a decider would read; it is in its own columns, named so.
- Checks (`tests/root/` beside the others, in the form they use): each seen failing first; the count of lines against
  the stored facts; one real run of each kind (ended at one step; took a second step; still going at the last tick)
  read by hand from the stored rows and compared field by field.

## The limits put to him for the go

One calculation, on the session's machine, from the stored rows of the four trade days. No model call, no tokens. It
makes 148,585 lines and the tables above. The leakage gate runs first. Sixty minutes of wall clock at most; one
process. It writes only into a markets-data checkout (its part files, its receipt, a manifest entry); nothing into
the real graph, nothing to the platform, nothing to the trunk. The builder that writes the module runs it (a new
calculation is checked on the real tape), so the builder starts only on his go.

## Added on his word, 2026-11-29: why the after is "with or against"

Greg: "Because when we do a trade tracking whether it goes with or against us is the most important thing". The after of
every step is written from the side of a trade taken WITH the step: WITH (the price took another step our way) or
AGAINST (the run ended: the next move is against us). It is the first column after the flow on every line, and the
two counts in every cell of every table. A rule that trades against the step reads the same line from the other
side; nothing is recomputed for it.

## Added on his word, 2026-11-29: how much of the ride was left

Greg: "If it's going with us then we ride it as long as we can". So each step's line carries, beside WITH or AGAINST for
the very next move: THE STEPS LEFT (how many more steps the same run took after this one: 0 when it ended here), and
the place on the tape and the received nanosecond of the run's end (its `first step back`), or "still going at the
trade day's last tick". The tables count, in each cell (trade day, bid or ask, up or down, step number, line, the
flow's sign), how many steps had 0 left, 1 left, 2 left and so on, each its own count; no mean of steps left, no
rate. Like the after, the steps left are known only afterwards: they are in their own columns, named so, and are not
part of what a decider would read at the step.

## After the reviewer's read (run 390, `../reviews-20261124/REVIEW_RUN_390_TICKET_48_THE_ONE_READ_OF_THE_PLAN.md`): what is changed

1. THE LINE AT A STEP'S TICK is the last stored read whose trade lies BEFORE the step on the tape, or whose leaving
   moment is at or before the step: the stored line holds its value until its next read, and has a read of its own
   whenever a trade leaves the span (`crypto_ng/tick.py` 77-112; `root/crypto_ng_tick.py` 103), so this IS the line at
   the tick and no new line. Where a trade and a step share a nanosecond, the order is the place on the tape
   (`position_on_tape`), never the nanosecond alone.
2. EACH LINE ALSO CARRIES `gap_now` (the gap between the best bid and the best ask at the step's tick, as `quote_runs`
   has it), so a moment when the book was crossed shows; no step is set aside for it.
3. THE LEAKAGE GATE: `signal_at` MAKES THE LINE AGAIN from the shuffled arrays at each tested tick (a look-up in an
   array made beforehand could never move and would test nothing). It tests the line's value at the tick. It does
   NOT test the search for the read by its time, the after, the steps left or the tables: said here plainly. The
   after and the steps left are held out of a decider's reach by their column names and by the rule, not by code.
4. STEPS LEFT for a run still going at the trade day's last tick: "none (still going)", never 0; such steps are
   counted in their own cell.
5. THE COUNT OF LINES is checked against the run-started facts plus the further-step facts of each trade day, plus
   the steps of the runs still going at its end (the tables in git do not say whether those are in their counts, so
   148,585 is the figure to expect, to be proved by the build and said if it differs, with the difference named).
6. THE SETTLE STRETCH (the reviewer's line beyond the ticket; the rule "exclude the settle window from every
   backtest"): each line carries the stored settlement mark of its step's tick and of its run's end; a step in a
   marked stretch is KEPT and marked, and the tables count the marked steps in their own cells, apart.
7. WHERE THE LINES COME FROM is his word (below): a module in `root/calcs` may not open the stored line files
   (`tests/root/test_tape.py` 120-131), and CLAUDE.md lets nothing of `crypto_ng` be imported by a calculation; its
   one allowance names the paper runner only.

STILL HIS, put to him before the go: (a) may this one calculation call the two line functions `crypto_ng.tick.reads`
and `crypto_ng.tick.line` exactly as they are, as the paper runner may, so the lines at a step are the same formula
and not a reinvention; (b) "the next price step" is read as the next step of the SAME quote (the best bid's run or
the best ask's run), each quote having its own lines: or of either quote; (c) the gate at about 1,486 ticks (about
5,944 makings of the line) or at every step (about 594,340).

## Added on his word, 2026-11-29: what it is for

Greg: "That's what all of our dipole research and everything else is for to figure out how long that run will last after
we make the trade". So the FIRST table of every cell is THE STEPS LEFT against the line's reading at the step: for each
trade day, bid or ask, up or down, step number and line, and for the flow below zero, at zero, above zero and empty,
how many steps had 0 left, 1 left, 2 left and so on (each its own count; a run still going counted apart). With or
against at the very next move is its first column (0 left is AGAINST, 1 or more is WITH). The listing of every value
the flow took comes after it, each value with its counts by steps left. Nothing else changes.
