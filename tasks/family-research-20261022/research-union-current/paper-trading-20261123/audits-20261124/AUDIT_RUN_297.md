# Performance auditor run 297

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Performance auditor run 297

## Run 296
Scout, claude-haiku-5-5. It ended by handing back 16 answers. Transcript: `/root/.claude/projects/-home-user/12f2ef02-27d9-5b3b-b967-cc8576ca5dd8/subagents/agent-acb45fee7aedb9a14.jsonl` (22 lines). Plan: `PAPER/run-plans/run-0296.json`. Its line is the newest one for run 296 in `PAPER/agent-runs.jsonl`. It carries `tokens_reported` and a `corrects` field, so it is the corrected one.

### (1) The eight limits against the figures reached
| Limit | Plan | Reached | Source |
|---|---|---|---|
| max_model_calls | 8 | 2 replies, both on claude-haiku-5-5 | `jq -s` over the transcript, grouped by `message.id`, each id counted once |
| max_sub_agents | 0 | 0 | no tool_use of an agent kind, and the line says `sub_agent_calls` 0 |
| max_concurrent_workers | 1 | 1 | single transcript; no sub-agent |
| max_tool_calls | 4 | 2 (hand-back excluded) | 2 Read, plus 1 SubagentHandback |
| max_tokens | 80000 | 49776 (harness total on the line) | the transcript's own figures are below |
| max_wall_clock_s | 600 | 30.186 s | 04:32:36.773Z to 04:33:06.959Z |
| max_retries | 0 | 0 | the transcript holds no repeated call |
| max_graph_writes | 0 | 0 | no write tool was called |

- **Transcript token figures:**
  - fresh input: 4
  - cache written: 42,891
  - cache read: 20,669
  - output: 7,068
  - input side summed: 63,564
  - input plus output: 70,632
- **Harness total versus transcript:** the harness total of 49,776 differs from the transcript's 70,632. The line itself says the transcript figure is "the sum of every model reply's usage record" and the harness figure is its own total. I cannot tell from the record alone which components the harness counts.
- **Plan in git first:** yes. Command: `git log --diff-filter=A` on `run-plans/run-0296.json` gives 830fad12 at 2026-11-29T04:32:01+00:00. That is 35.8 s before the first transcript timestamp, 04:32:36.773Z.

### (2) The line against the transcript
- **Token fields:** these match the transcript exactly: `input_tokens_fresh` 4, `input_tokens_cache_written` 42,891, `input_tokens_cache_read` 20,669, `output_tokens` 7,068. `input_tokens` 63,564 is their sum.
- **Counts:**
  - `model_replies` 2: matches.
  - `tool_calls` 2: matches. The transcript has 2 Read, and the hand-back is not counted.
  - `hand_backs` 1: matches. The transcript holds one SubagentHandback call.
  - `sub_agent_calls` 0: matches.
  - `wall_clock_ms` 30186: matches.
- **Timestamps:** `started_at` and `ended_at` match the transcript's first and last timestamps.
- **The scout's own report:** `scout-20261124/SCOUT_RUN_296_TICKET_32_THE_16_QUESTIONS.md` (5,555 bytes) closes with "Tool calls by name: Read 2 (SHORT_PAGE.md and GRAPH_TEXT.md, both in one block); SubagentHandback 1 (this delivery). Total: 3." That matches the transcript by name: Read 2, SubagentHandback 1. Its total of 3 includes the hand-back; the line's 2 excludes it, as the brief requires.
- **Report on tokens and replies:** the report states no token figure and no reply count (grep for "token", "reply" and "model call" found none), so there is nothing to compare there.

### (3) Where the spend went
- **Replies:** 2.
- **Cache read:**
  - share: 20,669 of 63,564 input-side tokens, 32.5%.
  - per reply: 10,334.5.
  - cache written was 42,891, 67.5% of the input side.
- **Tool calls per reply:** 3 tool_use items over 2 replies, 1.5 per reply. The 2 Reads were bundled, and the hand-back came in the other reply. I did not print which reply held which call.
- **Tool calls by kind:** Read 2, SubagentHandback 1. There was no search, no Bash and no wait.
- **Largest tool result:**
  - `GRAPH_TEXT.md` via Read: 24,436 characters.
  - `SHORT_PAGE.md` via Read: 15,338 characters.
  - hand-back result: 94 characters.
- **Where the output went:** 7,068 output tokens went on the 16 answers, with sources cited, in the hand-back.

**Files opened.** The brief asked for exactly two files and nothing else. Every file path in this run's tool calls is:
1. `/home/user/short-page-32/SHORT_PAGE.md`
2. `/home/user/short-page-32/GRAPH_TEXT.md`

The hand-back call carries no file path. No other path appears in any tool call.

My own tool calls: Bash 3 (plus the SubagentHandback hand-back).
