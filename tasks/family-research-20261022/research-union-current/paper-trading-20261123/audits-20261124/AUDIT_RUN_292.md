# Performance auditor run 292

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Performance auditor run 292

## Run 288

Agent: scout. Model: claude-haiku-5-5. All 25 assistant lines in the transcript carry that model.

Transcript: `/root/.claude/projects/-home-user/12f2ef02-27d9-5b3b-b967-cc8576ca5dd8/subagents/agent-afa51a444061e18b0.jsonl`

How it ended: it handed back. The transcript holds one `SubagentHandback` call.

### (1) The eight limits, from `run-plans/run-0288.json`, against the figure reached

| Limit | Plan | Reached | Source |
|---|---|---|---|
| max_model_calls | 20 | 7 replies | jq over the transcript, grouped by `message.id`, which also gives the line's `model_replies` of 7 |
| max_sub_agents | 0 | 0 | the line's `sub_agent_calls` is 0, and no `Task` tool_use appears in the transcript |
| max_concurrent_workers | 1 | not measured | the plan names one worker; the transcript is a single thread and I did not check for overlap |
| max_tool_calls | 20 | 17 (Read 7, Grep 10) | tool_use items counted by name, with the one `SubagentHandback` set apart; it matches the line's `tool_calls` of 17 |
| max_tokens | 150000 | harness total 87,448 | the line's `tokens_reported` |
| max_wall_clock_s | 900 | 128.6 s | first timestamp 04:20:37.497Z, last 04:22:46.118Z, which matches the line's `wall_clock_ms` of 128621 |
| max_retries | 0 | not measured | I did not look for repeated identical calls |
| max_graph_writes | 0 | no write tool in the transcript | the only tool names are Read, Grep and SubagentHandback |

- **Transcript tokens, counting each reply once:** fresh input 14; cache written 73,901; cache read 311,068; output 31,293.
- **Sum of the four figures:** 416,276. That is 2.8 times the harness total of 87,448, and I did not reconcile the two.
- **Plan in git before the first timestamp:** yes. `git log --diff-filter=A` gives `c2a24c8f 2026-11-29T04:18:57+00:00` for `run-plans/run-0288.json`. The first transcript timestamp is 04:20:37Z, 100 s later.

### (2) The line against the transcript

The newest `"run": 288` line in `agent-runs.jsonl` was compared field by field with the transcript.

| Field | Line | Transcript |
|---|---|---|
| input_tokens_fresh | 14 | 14 |
| input_tokens_cache_written | 73,901 | 73,901 |
| input_tokens_cache_read | 311,068 | 311,068 |
| output_tokens | 31,293 | 31,293 |
| input_tokens | 384,983 | 14 + 73,901 + 311,068 = 384,983 |
| model_replies | 7 | 7 |
| tool_calls | 17 | 17 |
| hand_backs | 1 | 1 |
| sub_agent_calls | 0 | 0 |
| wall_clock_ms | 128621 | 128621 |
| started_at / ended_at | 04:20:37.497Z / 04:22:46.118Z | the same |
| model | claude-haiku-5-5 | the same |

I found no difference. The line's `tokens_reported` (87,448) is the harness figure and cannot be checked from the transcript.

The line's `outcome` says "16 topics named by the record against 15 (the sixteenth only in run 98's list)". I did not check that count against the topic list in the report; the report's own item numbers run at least to 15, as seen in the lines I read.

The report is `scout-20261124/SCOUT_RUN_288_TICKET_32_TOPICS.md` (6,414 characters). Its last line reads "Tool calls by name: Read 7, Grep 10, SubagentHandback 0 (hand-back not counted). Total 17 of 20." The transcript gives Read 7, Grep 10 and 17 in total, so the report's count matches it by name. The report states no reply count, token figure or wall clock, so there is nothing further to compare.

### (3) Where the spend went

- **Replies:** 7, including the one that made the hand-back.
- **Cache read:** 311,068 of the 384,983 input tokens, which is 80.8 percent. That is 44,438 per reply.
- **Cache written:** 73,901, which is 19.2 percent of input.
- **Output:** 31,293, which is 4,470 per reply.
- **Tool calls per reply, in order:** the six non-final replies carried 6 Read; 2 Grep; 1 Grep; 3 Grep; 1 Read; 4 Grep; the last reply was the hand-back. That is 17 calls over 6 working replies, 2.8 per working reply, or 2.4 per reply over all 7.
- **By kind:** Read 7 and Grep 10. The first reply opened with 6 Reads in one batch.
- **Largest tool result:** 24,581 characters, from a Read of `/root/.claude/projects/-home-user/12f2ef02-27d9-5b3b-b967-cc8576ca5dd8/tool-results/toolu_01WtRyVk6UUdEH5Sj8ertWiF.txt`. That file is a saved copy of an earlier large result. Next are a Read of `BRIEF_STANDING_20261124.md` at 13,185 characters and a Grep for `(?i)phone page|shallow|run 47|...` at 9,102 characters.
- **Waits:** the transcript holds no sleep or polling call. Wall clock was 128.6 s of the 900 s plan.
- **Stopped run:** not applicable; the run handed back. It is not a builder, so there are no check or commit counts.

### Speculation (labelled)

Both the report and the plan say the DEC and PAPER searches were capped at 80 and 150 lines. The report says absence of a rule is not proven for the PAPER-wide sweep. That is a coverage gap, not a spend finding.

I did not read the transcript's reasoning text, so I have no view on whether the 16-against-15 topic count is right.

## Tool calls of this run (292)

Bash 3, SubagentHandback 1 (not counted in the total). Total 3 of 12.
