# Reviewer run 439 (Opus): ticket 50, the one read of the plan for the hold rule

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Reviewer run 439 (Opus): ticket 50, the one read of the plan for the hold rule

Plan read at markets-data 7fa36183 (P = PLAN_50_THE_HOLD_RULE_20261129.md). Code read at Markets 289c6ce and platform 5334617. 17fd4d5 is an ancestor of 289c6ce, and the plan's row_deciders.py:353-373 matches.

## 1. The done-line (50.md:11)
- The done-line says "read from ticket 48's table per cell and per trade". P:30-33 and P:54-60 fix the form from CLAUDE.md's mechanism and say on purpose that it is not read from the table. His later words ("refine, do not tune") and the done-line's wording point different ways, and only he can settle which one holds.
- The done-line says "the same openings". P:160-162 says the openings can differ, because the same-run ground depends on which trades are open. The plan does not say how a trade with no counterpart in run 9c738b13 is laid against it.
- P:162 says the trade count will be given "with the count the build's check gives". P:150 caps the checks at 50 rows, so no check gives the count for 2,271 ticks. CLAUDE.md requires the count before a run.

## 2. Things read off the half hour; held-back data
- P:24-29 and HALF_HOUR:47, 58-61 are outcomes of the half hour ("13 of 14 went our way"; all 14 closes fell on step ticks). They motivate both adding a filter and the H3 rejection (P:84-85). HALF_HOUR:19-21 (155 of the 248 step lines were the last step of their move) was also seen before the claim was written, and it bears directly on F3.
- F5 (P:116-118) and HALF_HOUR:19 use `after.steps_left`. For a step line near 19:00 that value counts steps after 19:00, which is held-back data. F1's `after_first_change` has the same boundary question. Neither is bounded in the plan.

## 3. Standing rules
- F1 (P:103-104) and F2 decide a cell by a majority count ("as many as or more than"). That is a per-cell hit rate, and the even split is a threshold the plan chose. One instant carries 121 trades (HALF_HOUR:42, 18:43:22.277), so a per-trade count in that cell is largely one event.
- F (P:45-48) reads the side of zero of the 60-second line. CLAUDE.md "Dipole research" calls the discrete crossing a coin flip. P:81-82 uses that sentence to reject H2, yet H1 uses a sign read on the 60-second line itself.
- T (P:40-43) reads "the step line known at this tick" from the stored move-steps layer. NOT LOCATED: the known-at placing of that layer's columns in feed_rows.py (move id, direction, step number). I stop on that trace.

## 4. The claim
- F5 looks inverted. T's step is the step against the trade. If that step's own move has steps left, the price went on against the trade and the close was the claim's case. P:117 counts that close against the claim.
- The claim says "ends the run" (P:91-93). F1 and F2 test only the next quote change.
- Grounding check (`grounding text` on P:91-93): `{"decision":"revise","reason":"no claim in the graph carries the sentence's numbers together with its words","required_evidence":["a source line that states 60 together, about: step, exit-side, quote, against, open, trade, ends, rides"]}`. This is expected, because the claim is not registered yet.

## 5. What stands in for the give-back; switching on close by answer
- The pointers match the code: paper_execution.py:194-206, 285-316 and 321; session.py:192 and 1062-1063.
- paper_execution.py:197-201 refuses any `exit` key except give_back_fraction. paper_execution.py:321 keeps a rule's own close as a research signal only when `give_back is not None`. Both must change for `decider_call`; the plan does not name 321.
- README.md:81: an answer is taken at the start of the NEXT step. The give-back crosses at the message's own book (paper_execution.py:290-291). So a close answer fills one tick later than the give-back would. That is a second difference besides "who closes" (P:135).

## Beyond the ticket
- row_deciders.py:306-309 already writes `kind="stay"`. The new STAY call would share that word.

## Open after this read
- For the main session: F5's direction; the bound on the after-columns at 19:00; how trades with no counterpart are laid; where the trade count comes from; the line-321 change; the one-tick timing of a close answer; the feed_rows known-at trace.
- For Greg: whether a per-cell majority is a ground; whether a side-of-zero read counts as a cut-off on the flow line; which wording holds, the done-line's "read from ticket 48's table" or his "refine, do not tune".
- What code cannot hold: whether the 60-second line's side of zero is "who leads".

Tool calls: Read 5, Bash 7 = 12 (plan 30). The hand-back is not counted.

Files: /home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/tickets-44-20261124/PLAN_50_THE_HOLD_RULE_20261129.md, /home/user/paper-trading-platform/paper_platform/paper_execution.py, /home/user/paper-trading-platform/paper_platform/session.py, /home/user/paper-trading-platform/paper_platform/README.md, /home/user/Markets/tools/decider/row_deciders.py
