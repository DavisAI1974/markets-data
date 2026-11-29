# Performance auditor run 218 (Sonnet): run 194, its own block

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Performance auditor run 218

## Run 194

Builder, claude-sonnet-5-5, group G08, tickets 18 and 19. It handed back. The transcript is PAPER/transcripts/run-0194.jsonl.gz (89 lines, 48 assistant lines). The line is the newest for run 194 in PAPER/agent-runs.jsonl. The plan is PAPER/run-plans/run-0194.json.

### (1) The eight limits against the figures reached

| limit | plan | reached |
|---|---|---|
| max_model_calls | 60 | 25 replies (48 assistant lines, 25 distinct message.id) |
| max_sub_agents | 0 | 0 (no Task or Agent tool_use) |
| max_concurrent_workers | 1 | no concurrency seen |
| max_tool_calls | 50 | 26 without the hand-back: 24 Bash and 2 Read. The 27th tool_use is the SubagentHandback. |
| max_tokens | 400,000 | harness total 113,753 |
| max_wall_clock_s | 2400 | 524.207 s (18:10:49.614 to 18:19:33.821 on 2026-11-24) |
| max_retries | 0 | no retry mechanism visible in the transcript |
| max_graph_writes | 0 | no graph write seen in any command I read |

- Transcript token figures, each reply counted once: input_tokens 52, cache_creation 103,733, cache_read 1,973,797, output 24,593.
  - Input 2,077,582 is 52 + 103,733 + 1,973,797. Input plus output is 2,102,175.
  - The harness total of 113,753 is a different figure from any sum I can make of these four. I did not find how the harness derived it.
- Plan in git: it was added in markets-data commit de73c42 at 2026-11-24T18:08:59+00:00. The first transcript timestamp is 18:10:49.614Z, so the plan was in git before the run began.

### (2) The line against the transcript and the report against the transcript

- The line says model_replies 25, tool_calls 26, hand_backs 1, sub_agent_calls 0, wall_clock_ms 524207, tokens_reported 113,753. It also says input_tokens 2,077,582, fresh 52, cache written 103,733, cache read 1,973,797 and output 24,593.
  - Every one of these matches the transcript exactly.
  - started_at and ended_at match the first and last timestamps.
  - The transcript holds one hand-back.
- The line's outcome text says 3 commits (8be5038 for points a to e, f9b1920 for f, ac505d6 for g and h), merge 8715471, test_run_plan 38 clean, test_run_record 27 clean with 15 skipped. The transcript agrees with each.
- The report's counts against the transcript:
  - Tool calls: the report says "about 31, counted from memory, 2 Read and roughly 29 Bash". The transcript has 26 without the hand-back: 2 Read and 24 Bash. The report overstates Bash by about 5. It names no Edit or Write, and the transcript has none.
  - Sub-agents: the report says 0. The transcript has 0.
  - Advisor: the report says it did not call the advisor. The transcript has 0 items named advisor, whether `tool_use` or `server_tool_use`. All 27 tool_use items are Bash, Read or SubagentHandback, and there are no `server_tool_use` items.
  - Counts of the check files:
    - test_run_plan after is 38 passed. The transcript shows 38 passed in call 40 (94.21 s) and again in call 84 (95.28 s).
    - test_run_record after is 27 passed, 15 skipped. The transcript shows this in call 81.
    - The "before" counts (32 passed; 25 passed with 15 skipped) are from call 25. I did not print that output.
  - Push refused once, then fetch and merge: call 46 does the fetch, the merge and the push. The merge commit is 8715471.
  - Commit shape, per `git show --stat`:
    - 8be5038: 2 files (test_run_plan.py, run_plan.py), 149 insertions, 24 deletions.
    - f9b1920: 1 file (test_run_record.py), 32 insertions, 25 deletions.
    - ac505d6: 2 files (test_run_record.py, run_record.py), 52 insertions, 4 deletions.
  - The report says "I changed only the four named files", and the three stats list exactly those four.

### (3) Where the spend went

- Replies: 25, which is more than the standing rule's "stay under 10 replies".
- Cache: cache read is 1,973,797 of 2,077,582 input, which is 95.0%. That is 78,952 per reply on average. The largest single reply read 110,165 and the smallest 7,175.
- Tool calls per reply: 26 over 25, which is 1.04. By kind: 24 Bash, 2 Read, plus the hand-back.
- Largest tool results by characters:
  - Read of /home/user/wt/b194/tools/kgraph/run_plan.py: 22,133.
  - Bash of 18:10:56, a sed of the review of run 187 (REVIEW_RUN_187_TICKETS_18_19.md): 9,576.
  - Bash of 18:16:50, a sed of run_record.py and zcat: 9,391.
  - The first pytest call, which also printed test files: 8,227.
- The longest waits were the two full test_run_plan.py runs, 94.21 s and 95.28 s. That is about 190 s of the 524 s wall clock.
- Commits: 3 commits for 8 points (a to h), where the brief asked for one for each point.
  - 8be5038 holds points a to e. The commit call is at 18:15:43.388Z and the commit is dated 18:15:44.
  - f9b1920 holds point f. The commit call is at 18:16:43.673Z and the commit is dated 18:16:44.
  - ac505d6 holds points g and h. The commit call is at 18:17:29.942Z. The commit is dated 18:19:11, because the 95 s pytest ran first in the same call.
  - The report says the edits in the two files were interleaved, and the transcript shows the same files edited together. The line and the report both state that this was not one commit for each point.
- Whether the checks ran clean in a call before each committing call:
  - 8be5038: yes. Call 40 (18:13:58) ran the full test_run_plan.py, 38 passed. The commit is call 43. In between, the only edits were to nothing; call 40 restored the file after its put-back.
  - f9b1920: not for the whole file. Before call 67, the transcript shows only selected runs:
    - Call 61 ran `-k live_counts` and `-k 5af204d1`, 1 passed each.
    - Call 64 ran `-k 5af204d1` three times with a put-back in the code, 1 failed each, then restored the file.
    - No full run of test_run_record.py was made between call 25 (before any edit) and call 81.
  - ac505d6: the full test_run_record.py ran in call 81 (27 passed, 15 skipped), before the committing call 84.
    - The full test_run_plan.py ran in call 84 itself, 38 passed. The commit follows it with `;` in the same call, so that run was not in an earlier call.
    - The commit is not conditional on the result.
    - run_plan.py was unchanged by g and h.
  - The put-back for the refusal and the plan-model write (point h) was not run, as the report says.
- The 15 skipped checks need an earlier machine's live transcripts. The folder /root/.claude/projects/-home-user/3356516d-d71a-5e13-907d-ff8d8ffcb6d4/subagents is not on this machine.

### Speculation (labelled)
The harness total 113,753 may count only part of the cache-written and output tokens. I did not establish this.

Nothing was written. Advisor items in the transcript: 0.
