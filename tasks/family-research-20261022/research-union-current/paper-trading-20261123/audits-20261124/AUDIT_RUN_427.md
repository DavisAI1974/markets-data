# Performance auditor run 427

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Performance auditor run 427

Tool calls of this audit, by name: Read 2, Bash 9 (11 in all, inside the 16 told to Greg). One side effect: my first Bash call wrote two temporary hand-back copies under /home/user/tmp-pytest/ and I deleted them in the next call. Nothing else was written.

## Run 425
Scout, claude-haiku-5-5, agent ae43c6e2366af74cc, transcript read in full. The plan run-plans/run-0425.json came into git at 803470a8 (2026-11-29T19:01:15+00:00). The transcript's first timestamp is 19:15:10, so the plan was in git before the run started.

1. The eight limits against the figures reached:
   - Model calls: limit 35, reached 13 replies.
   - Sub-agents: limit 0, reached 0.
   - Concurrent workers: limit 1, no sign of more.
   - Tool calls: limit 35, reached 35. That is Grep 21, Read 9, Glob 5, not counting the hand-back call.
   - Tokens: limit 300,000. The harness total is 144,501. The transcript's four figures are fresh 26, cache-written 139,129, cache-read 726,770 and output 34,754.
   - Wall clock: limit 1,800 s, reached 155.8 s (19:15:10.312 to 19:17:46.110). The line says 155,798 ms.
   - Retries: limit 0, none seen.
   - Graph writes: limit 0, and the transcript has no write call.

2. The line against the transcript. The newest line for run 425 matches in tool calls (35), replies (13), the four token figures, the model and the harness total. The transcript holds one hand-back.
   - The hand-back's own count note is wrong. Its heading says "Read 10, Grep 15, Glob 6", it then corrects to "Read 9, Grep 16, Glob 5", and the total is 35. The transcript shows Read 9, Grep 21, Glob 5. Grep is stated as 16 and is 21.
   - Word count of the hand-back: 1,242, against 900. It is over by 342.

3. Where the spend went.
   - 13 replies; cache-read is 726,770 of 866k input-side tokens (about 84%), about 55,900 per reply.
   - About 2.7 tool calls per reply (35 over 13). It batched calls.
   - The largest tool result is a Read of a persisted output file, 33,166 characters. Next is a Read of a work-folder file, 27,508 characters.

4. The deleted figure.
   - No tool input of the run contains it, and its hand-back does not contain it. It states "not searched or written".
   - One tool result does contain it. This came from a Grep over graph/nodes for run-0355 and condition-4, which the brief asked for. It is incidental.

5. Three pointers checked against the file:
   - `test_outcome.py:31` is the CLAIMS line pointing at decider_v1. It is correct.
   - `test_rule_ties.py:357` is the COND4 definition. It is correct.
   - `test_stage7f_rule_versions.py:138` and `:140` hold the 60 asserts. They are correct.
   - The PLAN_07_08 commands at lines 28 and 50 are also as the scout quoted.
   - Its open item, 30 or more files against the brief's 28, was left unreconciled, and it said so.

## Run 426
Reviewer, claude-opus-5-5, agent a9f49af1d602d3179, transcript read in full. The plan run-plans/run-0426.json is in the same commit, 803470a8, before the first timestamp (19:36:34).

1. The eight limits against the figures reached:
   - Model calls: limit 30, reached 24 replies.
   - Sub-agents: limit 0, reached 0.
   - Concurrent workers: limit 1, no sign of more.
   - Tool calls: limit 30, reached 25. That is Bash 20 and Read 5, not counting the hand-back call.
   - Tokens: limit 400,000. The harness total is 108,133. The transcript's four figures are fresh 50, cache-written 104,831, cache-read 1,292,478 and output 18,732.
   - Wall clock: limit 2,700 s, reached 337.6 s (19:36:34.887 to 19:42:12.466).
   - Retries: limit 0, none seen.
   - Graph writes: limit 0, and none made.

2. The line against the transcript. The newest line for run 426 matches in tool calls, replies, token figures, model and harness total. The transcript holds one hand-back.
   - Word count of the hand-back: 780, against 500. It is over by 280.

3. Where the spend went.
   - 24 replies; cache-read is 1,292,478 of about 1.40M input-side tokens (about 92%), about 53,800 per reply.
   - About 1.0 tool call per reply.
   - The largest tool result is a Bash `diff tie-1.txt tie-2.txt` over files in /home/user/out, 12,087 characters. Next is a Bash `git grep` of the scratch copy, 10,382 characters.

4. The scratch copy:
   - `git -C /home/user/scr/markets-data status --short` is empty, nothing uncommitted.
   - The log's top three are 29629bb4, fff33f3f and 57bfe6c3. The tip is 29629bb4, as the brief requires.
   - Its Bash commands show no commit, checkout, add or reset. A few redirect output into its own scratchpad under /tmp/claude-0/…/scratchpad, outside the repository.

5. The deleted figure.
   - Its hand-back does not contain it.
   - Its Bash commands carry a regular-expression pattern that matches the figure's form (the `<F>` substitutions at its commands 20 and 27). It used the pattern to confirm what is left in the pinned copies. It did not write the figure as a literal in any tool input.

6. Two counts checked:
   - 21 `content_sha` changes: `git diff 57bfe6c3 fff33f3f -- graph/nodes | grep -c '^+'` gives 25, but that counts 4 `+++` file headers. Without them there are 21 added lines, and all 21 carry content_sha. This matches the reviewer.
   - The 252 places where the figure was replaced: I count 253 `[figure deleted]` strings in the added lines of the whole diff. I count 217 old-figure occurrences in the removed lines, by the single token form I derived. The 253 against its 252 may be a tokenising difference, or it may be one more place. I did not trace it.

## Open for the main session
- Both hand-backs are over their word limits (425 by 342 words, 426 by 280).
- Scout 425's count note is internally inconsistent (Grep 16 stated, 21 in the transcript).
- Neither plan limit was exceeded, and nothing was stopped by a limit.
