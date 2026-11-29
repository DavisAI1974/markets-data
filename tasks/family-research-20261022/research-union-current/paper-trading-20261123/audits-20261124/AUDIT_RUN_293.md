# Performance auditor run 293

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Performance auditor run 293

## Run 289

Agent builder, model claude-sonnet-5-5, agent id a7f9e9c1ba05cf34c, session_017eY1WQL3CYTxcUTcHPohq9, ticket 44. It ended by handing back after one commit. I checked it against its transcript, `SUB/agent-a7f9e9c1ba05cf34c.jsonl`.

### (1) The eight limits against the figures reached

| Limit | Plan | Reached |
|---|---|---|
| max_model_calls | 30 | 6 replies (jq, `.message.id` grouped, last usage of each) |
| max_sub_agents | 0 | 0 (`sub_agent_calls` 0 on the line, no Task or Agent tool_use in the transcript) |
| max_concurrent_workers | 1 | no concurrent worker seen. This is from the record alone, not a measurement. |
| max_tool_calls | 30 | 7, with the hand-back apart (Bash 5, Read 2) |
| max_tokens | 200000 | harness total 39584 on the line |
| max_wall_clock_s | 1800 | 88.8 s: first timestamp 04:20:37.596, last 04:22:06.424 |
| max_retries | 0 | no repeated call seen: the 7 tool calls are all different |
| max_graph_writes | 0 | none seen. The only writes were to its own worktree `/home/user/wt/b289`, and a test file was committed. |

The transcript's four token figures, summed over the 6 replies with each message id counted once:
- input_tokens: 12
- cache_creation_input_tokens: 38593
- cache_read_input_tokens: 168509
- output_tokens: 2519

The line's `input_tokens` of 207114 equals 12 + 38593 + 168509. If the 200000 token limit were read against that sum, it would be exceeded. The plan defines the limit as the harness total, which is 39584, and that is well under it. I could not reproduce 39584 from the four figures.

The plan is in git as commit c2a24c8f, dated 2026-11-29T04:18:57+00:00. That is before the transcript's first timestamp of 04:20:37.

### (2) The line against the transcript, and the report against the transcript

The line is the newest `"run": 289` line in `agent-runs.jsonl`.

Matching the transcript:
- `model_replies` 6.
- `tool_calls` 7.
- The three input figures: fresh 12, cache written 38593, cache read 168509.
- `output_tokens` 2519.
- `wall_clock_ms` 88828, which is 04:20:37.596 to 04:22:06.424.
- `started_at` and `ended_at`.
- `sub_agent_calls` 0.
- `hand_backs` 1: there is one `SubagentHandback` tool call, and the line does not count it.

Differences: none between the line and the transcript.

The run's report, `builder-20261124/BUILDER_RUN_289_TICKET_44_SWARM_CHECK.md`, says "Read 2, Bash 4 ... That is 6". The transcript has Read 2 and Bash 5, which is 7. The report is one Bash call short. The line's 7 is right.

The report states 19 passed and 3 skipped, with the command given. The transcript's pytest call (LQdRmG) ran the whole file, but its result text is 816 characters and I did not print it, so the 19 and 3 are from the report alone. The run's own line says "19 passed, 3 skipped by its own count".

### (3) Where the spend went

- **Replies:** 6. Each reply produced one tool call or two. The jq grouping by `message.id` shows 3 tool_use items in the first reply (2 Read and 1 Bash). The later replies hold 1, 1, 1, 1 (Bash) and the hand-back, in the order below.
- **Cache-read share:** 168509 of the 207114 input tokens, which is 81.4 percent. That is 28085 per reply on average. The per-reply cache read rose 0, 23443, 32814, 36601, 37434, 38217.
- **Tool calls per reply:** 7 over 6 replies is 1.17. That is 1.33 with the hand-back counted (8 over 6).
- **By kind:** Bash 5, Read 2.
- **Largest tool result:**
  - Read of `BRIEF_STANDING_20261124.md`: 13185 characters. This is the largest.
  - The next Bash result, a worktree add plus a grep that read the test, was 7910 characters.
- **Order of checks and commit:** the full-file pytest ran in call LQdRmG. A narrower run, `-k holds_its_budget`, ran in the earlier call ru7F9x. The commit is a later call, LFd6Wm. So the check ran in a call before the one that committed.
- **Commits:** 1, Markets 6efadcd. It changes `tests/agent_program/test_stage6_swarm.py` with 3 insertions and 1 deletion. Its message begins "PROPOSED, NOT YET READ BY THE REVIEWER".
- **Timing:** the gaps between replies were 04:20:38 to 04:20:41, then 04:21:02, 04:21:11, 04:21:55 and 04:22:06. The long gap of about 44 s is the full-file pytest (the report says it took 39.6 s).
- **Reads of the brief and plan:** the first reply read the brief (13185 characters) and the run plan (1079 characters). It also grepped the ticket file (236 characters). These were its three first calls in one reply, and there was no search for what the brief gives by file and line.

Speculation: the 4 to 5 percent of wall clock outside the pytest wait and the file reads is too small to name. The report's miscount of Bash calls looks like a miscount rather than a missing call.

Counts of my own tool calls (the hand-back apart): Bash 3, Read 0, Grep 0, Glob 0, Write 0, Edit 0. Total 3, under my plan's 12.
