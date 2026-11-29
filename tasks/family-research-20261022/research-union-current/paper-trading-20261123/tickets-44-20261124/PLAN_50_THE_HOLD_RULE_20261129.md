# Plan for ticket 50: the decider's stay-or-close call in place of the 20% give-back (2026-11-29, thirty-fourth session)

A PLAN. NOTHING IS BUILT, NOTHING IS REGISTERED, NOTHING IS RUN. Written by the main session from what is stored and from
the kept reports of scouts 436 and 437. Read once by reviewer 439, then put to Greg. A run only on his go, told first.
Everything a trial of it shows is PROVISIONAL and GROSS.

## 1. What he said (scout 437's pointers into the decisions file)

- 2026-11-24 (line 6826): "a paper trade is held until it gives back 20% of its highest open profit, and that stands as
  the exit and the hold rule until research finds a better one." LEFT OPEN BY HIS WORDS that day (line 6833): what
  happens to a trade that never shows a profit; whether a rule may open again while it holds.
- 2026-11-29 (lines 9168 to 9200): "when we do a trade tracking whether it goes with or against us is the most
  important thing"; "If it's going with us then we ride it as long as we can"; "That's what all of our dipole research
  and everything else is for to figure out how long that run will last after we make the trade"; "We should be looking
  at all of the data depth that we have to make decisions."
- 2026-11-29, after the test: "we aren't using the full logic then. It feels like we have a problem of selling too
  quickly when things are in our favor"; "Yes for hold rule"; "Let's stick with the same 30 minutes and really refine
  things without tuning."
- A CORRECTION TO TICKET 50'S OWN FILE, found by scout 437: closing a held trade by a decider's answer being switched off
  was the main session's choice of 2026-11-24 (decisions file lines 7093 and 7170), not a decision of his.

## 2. What is stored shows (looked at before this plan; `item48-20261129/HALF_HOUR_20231002_1830_1900.md`)

- The give-back rule closed 192 trades at 14 instants. ALL 14 fall, to the nanosecond, on a tick where a run or a trade
  leg stepped: the rule let go on a step, with no regard to anything else in play.
- At 13 of the 14 instants the price later went those trades' way past the quote they were closed at (at 9 by 3 ticks
  or more).
- The 342 trades it never closed (never in profit) all stood below zero at the stop, 1 to 16 ticks.
- So the missing call has two halves: letting go of a trade still going our way, and never letting go of one that is not.
- NOT LOOKED AT, on purpose, and not to be looked at before the claim is registered: the value of the dipole line or
  the exhaustion line at any close instant or at any tick of an open trade of run `9c738b13...`; what any form of the
  rule below would have done on the half hour. The rule's form is fixed from its mechanism first; the half hour is
  where it is then tried, once.

## 3. The rule proposed (form H1: the main session's lean)

AT EVERY TICK OF AN OPEN TRADE, FROM THE TICK AFTER ITS OPENING FILL, THE DECIDER SAYS STAY OR CLOSE.

CLOSE when BOTH of these stand at the tick:
- T, THE TIMING: the price the trade would be closed at has stepped against it at this tick. For a long that is a step
  DOWN of the run of the best bid; for a short a step UP of the run of the best offer. It is read from the stored
  move-steps layer as the feeder hands it at the tick (the step line known at this tick: its move, its direction, its
  step number). The exit side is the platform's own (`paper_execution.py:299`: a long is closed at the best bid, a short
  at the best offer).
- F, THE FILTER: the 60-second dipole line at the tick stands on the other side of zero from the trade (below zero for
  a long, above zero for a short). Zero or no value is NOT against. It is the stored column `dipole_60s` of the trade
  day's sheet as the known-at table hands it at the tick: the same reading as the second decider's condition 7 at an
  opening (`decider_v2.py:222-227`, `dip * sgn < 0`).

STAY in every other case, each with its reason said: no step against at this tick; a step against while the dipole is on
the trade's side or at zero ("a step back, the leader has not changed"); the dipole against with no step against at
this tick ("the leader has changed, the price has not stepped against").

WHY THIS FORM (the mechanism, from the standing research in Markets `CLAUDE.md`, "Dipole research"): "markets are
follow-the-leader (a trend = a flow) until the leader exhausts -> new leader, usually opposite; the edge is detecting
the changeover"; "DIPOLE = the FILTER (which turns are real) + fine-resolution PRICE-REVERSAL = the TIMING". The give-back
rule used the timing alone (a step back) and no filter. H1 adds the filter the research names and takes the figure away.
It also answers the trade never in profit: such a trade is closed the same way, when the price steps against it while
the leader is on the other side; and it is HELD while the flow is still on its side though the price is against it (the
research's divergence read: flow opposing the price is the case where the price most often comes back).

NO FIGURE IS IN IT. The only comparisons are with zero (which side of zero the 60-second line is on) and "a step against
at this tick, yes or no". The 60 seconds is the dipole line's own span. No cut-off on the flow line. Nothing was chosen
by how it scores on the half hour.

WHAT IT READS, each known at the tick: the trade's side and the contracts it holds (the venue's own position); the
step line of the tick (stored layer of the move steps); `dipole_60s` at the tick. WHAT IT NEVER READS: how many steps are
left, `steps_in_all`, `given_back`, anything the known-at table keeps afterwards; the trade's open profit or its highest
(they are on the page and in the record, and are not a ground: a call that reads the profit is the give-back again).

ALL THE DATA DEPTH, LAID BESIDE EVERY CALL AND NOT A GROUND IN THIS REVISION: at each call the record keeps the tick's whole
row and every layer the feeder hands (as `ticks.jsonl.gz` does today), and names beside the call: the 20-second
exhaustion line and the second decider's two readings of it (against the trade; the leader weakening), the first level
of the book against the trade or not, the trade's open profit and its highest. Afterwards each call is laid against
the steps left and against what the price did next, cell by cell, so the next revision is learned from the layers and
not guessed.

## 4. Forms NOT chosen, each with its reason from the mechanism (none was tried on the half hour to choose)

- H2, ASK THE OPENING QUESTION AGAIN at every tick (close when the second decider would now skip this side on any of its
  four grounds). Not chosen: two of the four grounds are entry grounds the research itself calls no ending: the 20-second
  line's crossing ("NOT the discrete crossing, which is a coin flip") and the first level of the book, which changes at
  almost every tick. The opening question is "is this a moment to get in"; the hold question is "has the run ended".
- H3, CLOSE AT THE FIRST STEP AGAINST, no filter. Not chosen: it is the give-back rule's behaviour at this tick size
  (all 14 of its close instants were step ticks).
- H4, A GROUND FROM THE EXHAUSTION LINE'S SIZE (how far it has fallen toward zero). Not chosen: any such ground needs a
  figure, and none stands ("no cut-off on the flow line is used or sought").

## 5. The claim to be registered (its words; registered with `tools.kgraph.defend register`, scratch copy first)

CLAIM: "On the natural gas tape at the tick, a step of the exit-side quote against an open trade ends the run the trade
rides when the 60-second dipole line stands on the other side of zero from the trade at that tick; the same step while
the dipole line is on the trade's side or at zero is a step back and the run goes on."
MECHANISM: section 3's two sentences of the standing research (the leader's flow is the trend; a turn is real when the
leader has changed; the price step gives the time). INFERENCES, each named as one: that the 60-second line's side of zero
is "who leads" on natural gas at the tick; that a stored step of the exit-side run is the "price reversal" the research
means; that what the research found on crypto arcs carries to natural gas (it gave the formulas only; no crypto figure
is used).
FALSIFIERS, each an exact observation on the half hour, from the trial's own files, laid trade by trade against run
`9c738b13...` (the same openings), each trade its own line, read per cell (rule, side) and never as one pooled rate:
- F1, A CLOSE THAT WAS NO END: for each CLOSE call, the first change of the exit-side quote after the close
  (`after_first_change`, the sheet's own afterwards column). The claim says AGAINST the closed trade. A close whose first
  change is WITH the trade contradicts it for that trade. In a cell where the closes followed by WITH are as many as or
  more than those followed by AGAINST, the claim does not hold on that cell.
- F2, A STAY THAT WAS AN END: for each STAY made on a step against (the dipole not against), the next change of the
  exit-side quote. The claim says back the trade's way. A next change that is a further step against contradicts it
  for that call; the same per-cell count as F1.
- F3, THE DIPOLE ADDS NOTHING (the competing explanation): at this tick size any step back is mostly followed by a step
  the other way whatever the flow, so anything that waits longer than the give-back looks better. WHAT TELLS THEM APART:
  the next change after a step against, laid for the two groups the rule itself makes (dipole against: the closes;
  dipole not against: the stays), in each cell. If the next change is laid out the same in both groups, the filter
  sorted nothing and the claim's own part is not shown.
- F4, A DRIFT OF THE HALF HOUR, not the rule (the standing warning: directional lifts were trend artifacts): longs and
  shorts are laid apart. If what the rule does for longs is undone for shorts (or the other way round) the same way the
  half hour's own price went, the result is the half hour's drift.
- F5, THE STEPS LEFT, afterwards only: each CLOSE and each STAY-on-a-step laid against `after.steps_left` of the step line
  on its tick (ticket 48's table, the half hour's 248 lines). A close on a step whose own run had steps left, or a stay
  where it had none, is counted against the claim's reading of that step.
WHAT WOULD NOT COUNT FOR IT: a better total over the half hour. No total is a ground; a total is the half hour's own.

## 6. What stands in for the give-back rule in a run of this ticket, and how a close by answer is switched on

As the code stands (scout 436's pointers, each opened by the main session):
- The give-back is on whenever the execution plan carries `exit.give_back_fraction` (`paper_execution.py:194-206`,
  `exit_on_give_back` 285-316). While it is on, a rule's own close signal stays a research signal and sends no order
  (`instructions`, 318-326). WITHOUT it, a rule's own close signal sends an order again.
- A close by answer is refused for every plan: `session.py:192` `CLOSE_NOT_BUILT`, returned by `_answer_refusal`
  (1062-1063); `_apply_answer` (1073-1077) knows rule_off and rule_on only.
- The run program already writes a row a tick for each open trade (`row_deciders.py:353-373`, Markets `17fd4d5`).

THE BUILD (builder 440, on his word; the failing check first; the platform's part in its own working copy):
1. THE PLATFORM: a third kind of exit in the plan, `exit.decider_call` (a new plan file beside the give-back one, the
   same instrument, sizes and manager rules, byte for byte but for its exit). Under it: the give-back is not armed; a
   rule's own close signal stays a research signal and sends no order, exactly as under the give-back (so ONE thing
   changes between the two runs: who closes); a close answer for a trade that holds a contract is APPLIED: one order
   that crosses for the contracts held, the same order shape the give-back sends (`paper_execution.py:315`), its journal
   row carrying `exit_policy: "decider call"` and the answer's reasons. For every other plan a close answer is refused
   as today. The end of the stretch still closes what is open (the run's own stop, not trade data).
2. MARKETS: the hold call as its own program beside the second decider (`tools/decider/programs/hold_v1.py` with
   `hold_v1.md`: the rule of section 3 and nothing else; take-or-skip stays `decider_v2.py`, untouched). The run program
   asks it at every tick of the stretch for each trade that holds a contract, from the tick after its opening fill,
   hands it only what the feeder hands at the tick, applies a CLOSE through the platform's answer path, and writes the
   call (stay or close, its reason, the columns read, the laid-beside columns of section 3) on the open-trade row and
   in the every-tick file. A timer signal between rows has no row: no call is made there (counted).
3. AFTERWARDS (never handed to a decider): the sheet of every trade as last time, with for each call the next change of
   the exit-side quote, and the laying against run `9c738b13...` and against the half hour's 248 step lines.
4. THE PAGE: the mended page code (`5334617`) and this build's are deployed to `ng-paper-test` when the run is prepared;
   its token and view password set anew by the main session and the password told to him. A trade's card shows the
   decider's hold call at its close ("decider call: close", with its reason) and the open figure as it does now.
5. CHECKS, only of what is new or changed, real stored rows only, at most the first 50 rows of the stretch, nothing
   kept as a result: the plan parser (the new exit; every existing plan parses as before); a close answer applied
   under `decider_call` and refused under every other plan (`test_answers.py`'s existing check stays as it is); the
   hold call's answer for a tick is the same when the rows after that tick are cut off (it reads nothing later: the
   leakage check, on real rows); no column the known-at table keeps afterwards reaches the call
   (`test_feed_rows.py`'s check, extended to the call's question). The gate of `odcore/leakage.py` is run before the
   trial's outcome is read, as before any backtest.

WHAT THE TRIAL WILL BE (put to him for his go when the build is in, not now): ONE run of `tools.decider.paper_from_rows`
on the stored rows of trade day 2023-10-02, the same stretch (18:30 to 19:00 Eastern, 2,271 ticks), the same 32 rules,
the second decider as it stands at every opening, the new plan in place of the give-back plan; a line for every trade
it opens (534 last time; the number can differ, because which trades are open changes which openings the same-run
ground lets through: said before the run with the count the build's check gives). The machine alone. Nothing held
back is read.

## 7. Left to him by this plan (each with the main session's lean)

1. THE FORM: H1 as written (lean), or another of section 4, or his own.
2. A RULE'S OWN CLOSE SIGNAL in the trial: stays a research signal, no order (lean: so only one thing changes), or
   closes the trade as well.
3. A TRADE THE CALL NEVER CLOSES is held to the end of the stretch and counted as such (lean, for this first trial); no
   loss stop is added (a stop needs a figure).
4. "WITH OR AGAINST" FOR A HELD TRADE: read on the side the trade is closed at (a long the best bid, a short the best
   offer) (lean). For an answer at an opening builder 423's reading stands until he says.
5. THE SAME RULE OPENING AGAIN WHILE ITS TRADE IS HELD: unchanged from last time (lean), so the openings stay comparable.

## 8. The order of work after his word on the plan

The claim registered on a scratch copy, the check files that read it, then the real write, committed at once. Builder
440 on the build (limits in git: 150 tool calls, 1,500,000 tokens, 300 minutes). ONE reviewer run that challenges the
registered claim and reads the builder's diff (its plan and its auditor's are written then). Auditors on every run.
The main session's own run of the changed check files on the tip. THEN THE GO FOR THE ONE RUN IS PUT TO HIM.
