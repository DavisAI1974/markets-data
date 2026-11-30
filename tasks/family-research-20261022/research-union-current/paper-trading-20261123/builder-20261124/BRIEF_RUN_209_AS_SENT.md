You are the builder, agent run 209 (group G11, ticket 46: the ONE builder pass after the reviewer's read; the box is marked after you). Read first, whole, what every agent is held to, its section "AGAINST READ AFTER READ" included: /home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/BRIEF_STANDING_20261124.md (PAPER below is that folder). THE BRIEF IS THE GO. Your limits: PAPER/run-plans/run-0209.json (40 model calls, 35 tool calls, 300000 tokens, 1800 seconds). Your hand-back is 500 words at most.

THE TICKET: PAPER/tickets-44-20261124/46.md ("46: `resolve undo`). THE REVIEWER'S READ, with every line: PAPER/reviews-20261124/REVIEW_RUN_202_TICKET_46.md: read its section 4 and "Open after this read".

YOUR WORKING COPY: /home/user/wt/b175, branch wt-b175, at the session's head. Scratch copies of the graph only; the platform checkout is at /home/user/paper-trading-platform (read-only).

WHAT TO BUILD, four points, one commit each, the failing check first:
1. A PAIR AND ITS REVERSE ARE NEVER BOTH APPLIED. `brief` lists a pair of the same read once, not both ways: where two claims of the read are candidates for each other, one line, marked as "order not settled by date: the reader says which is later, from the words". The check: the reviewer's real case, claim:01bf69899b10 and claim:a33d8b40772c (both of ROOT_GAMEPLAN_DECISIONS.md, same date, same commit): after one direction is applied, the other is refused.
2. The check: the reviewer's real case, a pair of run:0092 offered with `--read run:0022`.
3. `status` COUNTS CLAIM BY CLAIM. The Task of a read names the claims it covered (it already carries them); a claim of that read that the Task does not name is "not yet". The check: a claim added under a read after its Task (the foot section's copied real claim, given the read's own run instead of a new one) is listed as not yet while the read's other claims are through.
4. THE ORDER OF TWO CLAIMS OF THE SAME DATE NEVER DEPENDS ON WHERE A CHECKOUT SITS. When a claim's commit time cannot be read because its repository is not among the folders given, `supersede` does not treat the time as zero: it refuses with a sentence naming the repository it could not read. The check: the reviewer's real case, claim:2689fd7e52d1 over claim:61549a6d6869, offered with the platform folder left out: refused with that sentence, not accepted the other way round.
NOT YOURS (written at the foot of the ticket by the main session, not built now): that the shared-entity rule reaches 22 of the 32 pairs found by hand; the 727 claims with no mention; a newly read claim older than a claim already in the graph.

Push each point as it stands.

First line of your report: "# Builder run 209 (Sonnet): ticket 46, the one pass on the reviewer's read".