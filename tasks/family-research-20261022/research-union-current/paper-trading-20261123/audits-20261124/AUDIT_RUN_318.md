# Performance auditor run 318

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Performance auditor run 318

## Run 317
Scout, claude-haiku-5-5, ticket 39. It ended by handing back. The transcript is `/root/.claude/projects/-home-user/38bf5851-8c58-5f97-a025-1fb659dd18eb/subagents/agent-a01eb8efd28b3338e.jsonl`.

### (1) The eight limits of `run-plans/run-0317.json` against the figures reached

| Limit | Plan | Reached |
|---|---|---|
| max_model_calls | 14 | 6 replies (6 distinct `message.id`, all claude-haiku-5-5) |
| max_sub_agents | 0 | 0 (no Task or agent tool_use in the transcript) |
| max_concurrent_workers | 1 | not countable from the transcript; 0 sub-agents |
| max_tool_calls | 14 | 31 (Glob 7, Read 10, Grep 14), 17 over. `SubagentHandback` is the 32nd `tool_use` and is not counted. |
| max_tokens | 150,000 | harness total 115,638 (on the line). Transcript, each reply counted once: fresh input 14, cache written 111,273, cache read 303,428, output 18,715. Those four sum to 433,430. |
| max_wall_clock_s | 900 | 73.192 s (12:00:58.379Z to 12:02:11.571Z) |
| max_retries | 0 | not countable from the transcript |
| max_graph_writes | 0 | no tool in the transcript writes (only Glob, Read, Grep) |

The plan commit is `53fb5e65`, dated 2026-11-29T11:57:56+00:00. The transcript's first timestamp is 12:00:58.379Z, so the plan was in git 3 min 2 s before the run started. The plan file also states `written_before_the_run_started: true`.

Commands: `jq` over the transcript; `git log --diff-filter=A` on the plan file; `cat run-plans/run-0317.json`.

### (2) The line against the transcript

The newest line for run 317 in `agent-runs.jsonl` carries a correction note ("corrects: ... its harness token total, which came after the line was written").

| Field | Line | Transcript |
|---|---|---|
| tokens_reported | 115,638 | Matches the harness total given to me. It is not in the transcript. |
| input_tokens_fresh | 14 | 14 |
| input_tokens_cache_written | 111,273 | 111,273 |
| input_tokens_cache_read | 303,428 | 303,428 |
| input_tokens (sum of those three) | 414,715 | 414,715 |
| output_tokens | 18,715 | 18,715 |
| model_replies | 6 | 6 |
| tool_calls | 31 | 31 (hand-back excluded) |
| sub_agent_calls | 0 | 0 |
| wall_clock_ms | 73,192 | 73,192 |
| started_at / ended_at | 12:00:58.379Z / 12:02:11.571Z | same |
| hand_backs | 1 | 1 |

There are no differences. The transcript holds a hand-back: a `SubagentHandback` call, answered with "Report delivered to your caller."

The run's own report (`scout-20261124/SCOUT_RUN_317_TICKET_39_SECOND_DECIDER.md`) against the transcript:

| Count | Report | Transcript |
|---|---|---|
| Glob | 7 | 7 |
| Read | 10 | 10 |
| Grep | 14 | 14 |
| Total | 31 | 31 |
| Plan limit | 14 | 14 (exceeded by 17) |
| Sub-agents | none | 0 |
| Graph writes | none | 0 |

- **Glob split.** The report says 6 in the first batch and 1 for the claims folder. The transcript shows 6 in reply 1 and 1 in reply 3.
- **Read split.** The report says 7 brief and ticket files, plus `decider_v1.py`, `decider_v1.md` and `signal_packet.py` at offset 1405. The transcript shows 7 in reply 2, 2 in reply 3 and 1 in reply 4.
- **Paper platform grep.** The report says one grep of paper-trading-platform was saved to a file and not read, so its count is unknown. The transcript shows two paper-platform greps with a saved-output notice: "Output too large (58KB)" and "Output too large (26.4KB)". The 58 KB one targets `/home/user/paper-trading-platform/paper_platform` and begins `flow_lines|state:|book|lines|question\.json`. The 26.4 KB one targets a markets-data path I did not view in full. Separately, the `decider_v1` grep of `/home/user/paper-trading-platform` returned "No matches found".
- **Limit note.** The report says the harness token total was not visible to it. This agrees with the line's `tokens_note`.

Commands: `grep '"run": 317' agent-runs.jsonl | tail -1 | jq`; `jq -s` grouped by `.message.id`; `jq` counting `tool_use` by name; `grep` on the kept report.

### (3) Where the spend went

- **Replies.** There are 6, listed as (reply, tool calls in it, what the reply held):

  | Reply | Tool calls | Contents |
  |---|---|---|
  | 1 | 6 | Glob ×6 |
  | 2 | 7 | Read ×7 |
  | 3 | 14 | Read ×2, Grep ×11, Glob ×1 |
  | 4 | 4 | Grep ×3, Read ×1 |
  | 5 | 0 | text only |
  | 6 | 1 | the hand-back |

  Tool calls per reply: 6, 7, 14, 4, 0, and 0 counted (hand-back). The 31 counted calls sit in four replies.
- **Cache.** Cache read is 303,428. As a share of the three input figures (414,715) it is 73.2%. As a share of all four figures (433,430) it is 70.0%. Cache read per reply is 50,571 across 6 replies. Cache written is 111,273, which is 25.7% of the four-figure sum. Output is 18,715, which is 4.3% of that sum.
- **By kind.** Glob 7, Read 10, Grep 14.
- **Largest tool result.** Read of `tickets-44-20261124/38.md`, 16,424 characters. The next is Read of `BRIEF_STANDING_20261124.md`, 15,511 characters. The largest Grep result inline is 10,068 characters, from `/home/user/Markets/tools/ratchet`.
- **Errors, misses and empty results.** One call returned an error: Glob `**/*` on `.../claims-20261124/decider_v1` returned "Directory does not exist" (196 characters). Three returned nothing:
  - Glob `**/decider*` in the PAPER folder: "No files found".
  - Glob `**/*decider*` in `/home/user/paper-trading-platform/paper_platform`: "No files found".
  - Grep `decider_v1` in `/home/user/paper-trading-platform`: "No matches found".
- **Saved-output results.** Two Greps on paper_platform returned a saved-output notice with a 2,203 or 2,226 character stub. The run's report says it did not read the saved files.

Commands: `jq` over `tool_result` items (length, `is_error`) joined to `tool_use` by id.

### My own tool calls

Bash 3. Read 0. Glob 0. Grep 0. The `SubagentHandback` call is not counted. The true count is 3, against a plan limit of 12 tool calls and 12 model calls.
