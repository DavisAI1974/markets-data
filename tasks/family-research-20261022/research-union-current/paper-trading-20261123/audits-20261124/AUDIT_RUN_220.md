# Performance auditor run 220 (Sonnet): run 206, its own block

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Performance auditor run 220

Audited: run 206 only. Nothing is averaged or totalled across runs. I wrote no files. My own tool calls: 5 (Grep 1, Bash 2, Read 2), the hand-back apart.

Sources:
- Transcript: PAPER/transcripts/run-0206.jsonl.gz, read with `zcat | jq -s`. Its sidecar run-0206.json gives 90 lines, 729,609 bytes, sha256 63d84055...
- Line: the newest `.run==206` line in PAPER/agent-runs.jsonl, read with `jq -c`.
- Plan: PAPER/run-plans/run-0206.json.
- Report: PAPER/scout-20261124/SCOUT_RUN_206_HIS_EARLIER_ANSWERS.md.

## Run 206

Scout, claude-haiku-5-5, agent id a7012a2396608a40a. It ended by handing back.

### (1) The eight limits against the figures reached

| Limit (plan run-0206.json) | Figure reached |
|---|---|
| max_model_calls 30 | 9 replies in the transcript, grouped by message.id. The line says 9. |
| max_sub_agents 0 | 0. No Agent or Task item exists. The tool_use names are Grep 8, Read 17, SubagentHandback 1. |
| max_concurrent_workers 1 | 1. I found no other worker in the transcript. |
| max_tool_calls 30 | 25, with the hand-back apart (Grep 8, Read 17). The transcript holds 26 tool_use items counting SubagentHandback. |
| max_tokens 150,000 | See the token figures below. |
| max_wall_clock_s 600 | 213.056 s, from 2026-11-24T18:22:07.867Z to 18:25:40.923Z. The line says 213,056 ms. |
| max_retries 0 | Not measured. I did not read the tool results for errors or repeated calls. |
| max_graph_writes 0 | The tools used were only Grep, Read and the hand-back, so no graph-writing tool appears. |

Token figures:
- **Harness total (line):** 213,681. The plan names the harness total as the figure the limit is held against.
- **Transcript's four figures, summed over the 9 replies:** fresh 20, cache written 200,061, cache read 828,969, output 55,413. Together that is 1,084,463.
- **Line's own split:** input_tokens 1,029,050 (20 + 200,061 + 828,969), cache written 200,061, cache read 828,969, output 55,413. These agree with the transcript.
- **Not reproduced:** I found no combination of the four figures that gives 213,681. Fresh plus output is 55,433, and fresh plus cache written plus output is 255,494.

The plan was added in git at cb1ac0d, 2026-11-24T18:19:40+00:00. The transcript's first timestamp is 18:22:07.867Z, so the plan was in git before the run began.

When the running total first passed 150,000, by the four figures summed per reply (fresh, cache written, cache read, output):

| After reply | Running total |
|---|---|
| 1 | 25,774 |
| 2 | 75,364 |
| **3** | **153,232** |
| 4 | 243,067 |
| 5 | 376,632 |
| 6 | 511,301 |
| 7 | 670,769 |
| 8 | 870,782 |
| 9 | 1,084,463 |

- **First passed at reply 3**, at 2026-11-24T18:22:34.552Z, 27 s into the run.
- **By fresh plus output alone** the running total reaches 55,433 and never passes 150,000. The transcript does not show which of these the harness's 213,681 was built from.

### (2) The line against the transcript

- **Fields that agree:** model_replies 9, tool_calls 25, hand_backs 1, sub_agent_calls 0, wall_clock_ms 213,056, started_at and ended_at, all four token fields, tokens_reported 213,681 (the harness figure, which the transcript cannot confirm), budget_tokens 150,000. The transcript holds one SubagentHandback, which the line does not count in tool_calls.
- **Scope wording differs.** The plan says "fifteen things", from "the decisions file from its twentieth session". The line's task says "sixteen topics", from "the nineteenth session on". The report has 16 numbered topics and reads DEC lines 5740 to 7800.
- **Report against transcript:**
  - Report: "Tool calls: 25 of 30 (Grep 8, Read 17). No writes, no runs." Transcript: Grep 8, Read 17, 25 in all, and no tool other than Grep and Read apart from the hand-back.
  - Report: "of 30". The plan's max_tool_calls is 30.
  - The report states no reply count and no token count.
  - The report's own limits section says its PT grep output was capped at 400 lines and that some files were read only through grep lines. I did not check those against the transcript's results.

### (3) Where the spend went

- **Replies:** 9. Reply 8 (output 29,593) had no tool call. Reply 9 (output 13,616) was the hand-back, with 1 tool call. Together they hold 43,209 of the 55,413 output tokens. I did not read their text.
- **Cache-read share:** 828,969 of 1,084,463, which is 76.4% of the four figures and 80.5% of the input side. Per reply (the 1,029,050 input side, 9 replies): 92,108 cache-read tokens on average, rising from 0 at reply 1 to 170,418 at reply 9.
- **Tool calls per reply**, with the hand-back counted in reply 9: 6, 9, 5, 1, 1, 1, 2, 0, 1. Replies 1 to 3 hold 20 of the 25 calls.
- **By kind:** Grep 8, Read 17.
- **Largest tool results**, as characters of result text. The target is cut at 110 characters of input in my pass:

| Tool | Target | Characters |
|---|---|---|
| Read | /root/.claude/projects/-home-user/3e104f60-.../tool-results/toolu_01Fzs8... (a saved overflow file) | 94,930 |
| Read | /root/.claude/projects/-home-user/3e104f60-.../tool-results/toolu_011nss... (a saved overflow file) | 56,521 |
| Read | under /home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-2026..., rest of path cut | 18,004 |
| Grep | pattern "30 minute\|30-minute\|30 min\|deciders\|THE AGENTS ARE\|data layer\|data depth\|after-the-fact..." | 17,867 |
| Read | under .../research-union-current/root-redesign-2026..., rest of path cut | 15,040 |
| Grep | pattern "MANIFEST\|manifest\|only add\|Nothing is replaced\|We don't keep wrong data\|corrects\|1\\.2 million\|16 ..." | 13,927 |

- **Relation to the token crossing:** the two Reads of 94,930 and 56,521 characters sit among the tool results that fed the cache-written and cache-read figures. I did not match each result to its reply.

### Advisor

No item of the transcript is named advisor, neither a `tool_use` nor a `server_tool_use`. The count is 0. The item types over all assistant lines are text 7, thinking 9, tool_use 26, and no server_tool_use.

## Not measured

- Retries and tool errors in the results.
- How the harness's 213,681 is built from the four figures.
- The text of replies 8 and 9, and the word count of the report against the scout's 900-word limit.
