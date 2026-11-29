# Performance auditor run 237 (Sonnet): run 236, its own block

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Performance auditor run 237

Audited by this run: run 236 only. Commands: one Bash call for the brief sections, the plan and the file listing. One Bash call for the jq pass over the transcript, with `git log` on the plan and a grep of agent-runs.jsonl. One Bash call for the hand-back tail and the Grep/Glob inputs. That is 3 of my 8 tool calls.

## Run 236

Scout, claude-haiku-5-5 (the plan's model), G07, ticket 38. Transcript: /root/.claude/projects/-home-user/817e7d07-c01c-591f-88d1-fe3dfacc7632/subagents/agent-aff407210ab54e844.jsonl, 85 lines. Plan: /home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/run-plans/run-0236.json.

**(1) The eight limits against the figure reached**

| Limit | Plan | Reached |
|---|---|---|
| max_model_calls | 30 | 5 replies (distinct `message.id`) |
| max_sub_agents | 0 | 0 (no tool_use named Agent or Task) |
| max_concurrent_workers | 1 | not measured, no sub-agents |
| max_tool_calls | 30 | 30, hand-back apart (Read 24, Grep 5, Glob 1; `SubagentHandback` 1 more, not counted) |
| max_tokens | 250,000 | harness 96,073; transcript sum 306,626 (see below) |
| max_wall_clock_s | 900 | transcript 02:43:25.739Z to 02:45:07.866Z = 102.1 s; harness 102.4 s |
| max_retries | 0 | not measured from the transcript |
| max_graph_writes | 0 | no write tool used (Read, Grep, Glob only) |

- **Transcript token figures, last usage per `message.id`:**
  - input_tokens 10
  - cache_creation 81,031
  - cache_read 202,444
  - output 23,141
  - sum 306,626
- **Harness total:** 96,073, which is under 250,000. I could not reproduce the harness figure from any combination of the four transcript figures: cache_creation plus output is 104,172, and input plus cache_creation plus output is 104,182.
- **Running total by the transcript's figures, after each reply:** 22,625, 74,528, 136,640, 210,553, 306,626. It passed 250,000 at reply 5, which is the hand-back reply (the one with only the `SubagentHandback` call). After reply 4 it stood at 210,553, under the limit.
- **Plan in git before the first timestamp:** yes. Plan added in 037b8ef at 2026-11-29T02:42:32+00:00; the first transcript timestamp is 02:43:25Z, 53 s later.
- **Tool calls per reply (the `jq` group by `message.id`):** 4, 9, 12, 5, then 1 (the hand-back). The 30 counted calls therefore sat in four replies.

**(2) The line against the transcript**

- **No line for run 236:** PAPER/agent-runs.jsonl holds no line for run 236 yet (grep count 0), as you said. I audited the plan against the transcript.
- **Hand-back:** the transcript holds one, a `SubagentHandback` call in reply 5.
- **Tool counts by name:** the report states "Tool calls by name (30 before this hand-back): Read 24, Grep 5, Glob 1. This SubagentHandback call is a 31st tool call". The transcript gives Read 24, Grep 5, Glob 1, `SubagentHandback` 1. They match.
- **The standing brief:** the report states it did not read the content of BRIEF_STANDING_20261124.md ("Grep found only its headings, lines 7 and 38"). The transcript agrees. There is no Read of the brief, among the 24 Read targets. One Grep, with pattern `^#+ .*(Every agent|AGAINST READ AFTER READ)` in content mode on the brief, matches the heading lines of the "Every agent" and "AGAINST READ AFTER READ" sections, which sit at lines 7 and 38 in the file I listed. That Grep returned only those two heading lines.
- **Advisor:** no item of the transcript is named advisor. Count 0, whether `tool_use` or `server_tool_use`. A case-insensitive name match for "advisor" over all assistant content also gives 0.

**(3) Where the spend went**

- **Replies:** 5, all claude-haiku-5-5. Output per reply averaged 4,628 tokens (23,141 / 5).
- **Cache read:** 202,444 is 66.0% of the 306,626 sum. Per reply: 0, 21,745, 49,087, 59,600, 72,012, an average of 40,489. Cache read grew each reply because the nine, twelve and five reads and greps of replies 2 to 4 were re-read as context on the next reply. Reply 5 (the hand-back) read 72,012 cached tokens and carried the report text.
- **Tool calls:** 30 over the four tool-calling replies, 7.5 each. Reply 1 made 4 calls, reply 2 made 9, reply 3 made 12 and reply 4 made 5.
- **By kind:** Read 24, Grep 5, Glob 1.
- **Reads against the 150-line ceiling in the brief:**
  - 23 of the 24 Reads carried a `limit`. The one without is the first Read, of the plan file run-0236.json.
  - The largest limit used was 80 (lives.py, offset 1). The next were 67 (research_threads.py, offset 295), 65 (research_threads.py, offset 219), 60 (README.md) and 56 (dipole_renders.py).
  - No Read passed 150 lines.
  - No whole large file was read.
- **Largest tool results (characters):**
  - Read of lives.py with limit 80: 6,286, the largest.
  - Read of research_threads.py with limit 67: 5,047.
  - Read of research_threads.py with limit 65: 4,774.
  - Read of dipole_renders.py with limit 56: 4,449.
  - So the largest single result was 6,286 characters. The run's token weight came from 31 tool results accumulating in cache across five replies, not from one large read.
- **Last reply:** the hand-back, 1 call, the report (12 numbered items plus the count line). The run was not stopped at a limit.

**Measured against not measured:** The harness total (96,073) and the transcript sum (306,626) differ and I did not reconcile them. The transcript sum is over the plan's 250,000 only if you count cache-read tokens. Retries were not measured. Nothing was written and nothing was run beyond inspection commands.
