# Work 1 (the run in which every piece is offered and an agent chooses): what was put to him on 2026-12-29 UTC, with where each figure comes from

Not a finding and not a plan: figures and a recommendation put to him. Nothing here is built or run. His answers go into the decisions file word for word.

## What stands today (scout run 1117, audited by run 1118; reviewer run 1115, audited by run 1116)
- No decider is set to any model. Every decider run so far is a written program. The only code that calls a model is `paper_platform/agent_launcher.py` (`--model` required, no default); nothing calls it.
- The door for an agent exists (`paper_platform/answers.py` `MailboxDecider.ask`, `tools/decider/serve.py`): a question, a brief and a packet, a decision, an answer; the tape waits and the wait is taken out of the run's clock. No model has ever been behind it. Its packets were built for the 32 rules, not for what the real-time ROOT now makes.
- There is no model API credential on the machine.
- Made at the tick now (Markets `a186b1e`): `stack-lines` 338 columns (317 members), `stack-calls` 65 (51 forms), all ten ways out for every kind of start and call.
- The reviewer's three marks: an agent is handed words or signs, not the figures under them (the standings, the forms and the quotes at the origin excepted); numbers the stored layers laid only by thirds or tenths are in no layer; the push, the last flip at or above, the count turning, C14, C15 and the "HIS" reading are made by the stack trader, not by the real-time ROOT.

## Counts, each trade day its own (2023-10-03 | 2023-10-17; builder run 1113's whole-day runs)
- ticks at which one call or more is made: 5,777 | 5,213 (call rows 7,158 | 6,413); starts 23,501 | 22,180; rows of `stack-lines` 30,659 | 28,593.
- how fast the tape moves after a tick with a call: `how_fast_the_tape_moves_after_a_call.json` beside this file. More than 10 rows of tape within 1 s: 3,813 | 3,478; within 3 s: 4,541 | 4,067; the next tick with a call within 3 s: 2,016 | 1,665.
- one row of `stack-lines` as JSON: about 22,900 characters, 17,770 of them column names; one row of `stack-calls`: about 3,250, 2,818 of them names.

## The cost estimate (AN ESTIMATE: token counts are guessed from character counts; nothing was sent to a model; prices are the list prices in the `claude-api` skill, cached 2026-12-10)
Assumed for one question: a fixed part of about 15,000 tokens (the brief and the meaning of every piece, read from cache after the first question), about 2,500 tokens of that tick's values, about 600 tokens of answer.
| model | list price in / out per million tokens | one question | 5,800 questions (every tick with a call) | 23,500 questions (every start) |
|---|---|---|---|---|
| Haiku 5.5 | $0.10 / $0.50 | about $0.0007 | about $4 | about $16 |
| Sonnet 5.6 | $2 / $10 | about $0.0125 | about $72 | about $294 |
| Opus 5.6 | $4 / $20 | about $0.025 | about $145 | about $588 |
| Fable 5.2 | $8 / $40 | about $0.047 | about $272 | about $1,105 |
Half of each where the questions of a trade day are sent as one batch and nobody waits (possible only if an answer does not depend on how an earlier trade ended).
SECONDS AN ANSWER: not known; no figure is quoted from memory. It is measured by a timed sample before a whole trade day. Asked one after another with the tape waiting, 5,800 questions take 5 hours at 3 s each and 16 hours at 10 s each.

## The recommendation put to him
1. ASKED AT every tick with a call (about 5,200 to 5,800 a trade day), the tape waiting: the agent is handed that call's forms and standings, the lines that begin there with every member, the ways out, and the base stacks that speak there as options, never as answers; it answers take or skip, with which way out, and what it rested on; every answer's seconds are recorded.
2. MODEL: not chosen from a table: first a timed sample of 200 real questions of a build day to Haiku 5.5, Sonnet 5.6 and Opus 5.6 (about $8 by the estimate above) for the seconds and the true token counts, the answers side by side; then his choice. It needs a key from him.
3. TRADE DAY: 2023-10-03 first (the stacks were fitted on 2023-10-02; the 86 stacks' own trades on 2023-10-03 stand beside it), 2023-10-17 after it to see whether it carries; 2023-10-18 stays unseen.
BEFORE IT, HIS: the settlement window; the reviewer's eleven should-mends (the lean: one builder run for all but B-10, its reviewer also reading the three stored programs run 1115 never opened, one audit).

## CORRECTED 2026-12-29 UTC (after his answer; the main session's own fault)
"Asked at every tick with a call" does not offer every piece: a line is handed at its origin, no start of table 0 begins at a tick with a call, and 72 of the 86 base stacks read a start of table 0. THE AGENT IS ASKED WHEREVER A LINE BEGINS: 14,565 questions on 2023-10-03 and 13,345 on 2023-10-17 (`the_ticks_at_which_a_line_begins.json` beside this file), not 5,777 and 5,213 (and those two were counted by received nanosecond: by place they are 5,788 and 5,224). The cost table above, at 14,565 questions and about 4,700 fresh tokens a question (two lines), by the same list prices and the same kind of guess: Haiku 5.5 about $13, Sonnet 5.6 about $250, Opus 5.6 about $500, Fable 5.2 about $950 a trade day; half as one batch. The plan: `the-agents-choose-s51/PLAN_THE_QUESTION_AT_A_LINE_AND_THE_TIMED_SAMPLE_20261229.md`, section 1. Put to him.

## CORRECTED AGAIN 2026-12-29 UTC (reviewer run 1120, (C) 14)
"the stacks were fitted on 2023-10-02" above is WRONG: the 86 stacks are fitted to the three trade days (2023-10-02, 2023-10-03 and 2023-10-17; the README of the stack trader's run on 2023-10-03 says so). On either build day an agent that picks among the base stacks picks among stacks fitted on that same trade day, and the run says so; nothing unfitted exists short of 2023-10-18, which stays unseen until he says. Told him.
