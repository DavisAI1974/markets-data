# Performance auditor run 251 (Sonnet): run 250, its own block

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Performance auditor run 251

Audited in this report: run 250 only. I read the transcript, the plan, the run's line in agent-runs.jsonl and the scout report. Nothing was written. I made 7 inspection calls (Grep 1, Read 2, Bash 4) against a plan of 8, plus this hand-back.

Paths:
- PAPER = /home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123
- Transcript = /root/.claude/projects/-home-user/817e7d07-c01c-591f-88d1-fe3dfacc7632/subagents/agent-aa55b20901faac494.jsonl (77 lines)

## Run 250
Scout, claude-haiku-5-5, group G12, ticket 43. It ended by a hand-back, not by a stop.

**(1) The eight limits against the figures reached**

| Limit | Plan | Reached |
|---|---|---|
| max_model_calls | 20 | 7 replies (7 distinct message.id) |
| max_tool_calls | 25 | 23, with the hand-back apart (Grep 11, Read 12, SubagentHandback 1) |
| max_tokens | 150,000 | harness total 83,287 |
| max_wall_clock_s | 600 | 56.993 s (03:04:33.670Z to 03:05:30.663Z) |
| max_sub_agents | 0 | 0 (no sub-agent call in the transcript) |
| max_concurrent_workers | 1 | 1 |
| max_retries | 0 | Not counted separately. No Task or Agent call appears. |
| max_graph_writes | 0 | 0. It had only Read and Grep, and none of its calls write. |

- **Transcript token figures** (each reply counted once by `message.id`, last usage of each):
  - Fresh input: 16.
  - Cache written: 79,785.
  - Cache read: 315,899.
  - Output: 14,105.
  - The four sum to 409,805. The harness 83,287 is a different measure, as the plan's `max_tokens_is` says. I did not reconcile the two.
- **Plan in git:** run-plans/run-0250.json was added in markets-data commit 78f421ae at 03:03:59Z. The transcript's first timestamp is 03:04:33Z, so the plan was in git 34 s before the run started.
- **Limits passed:** none.

**(2) The line against the transcript, and the report against the transcript**

- **The newest line for run 250 in PAPER/agent-runs.jsonl:**
  - Replies 7, tool_calls 23, hand_backs 1, sub_agent_calls 0 and tokens_reported 83,287.
  - The token split is fresh 16, cache written 79,785, cache read 315,899, output 14,105, with input_tokens 395,700.
  - wall_clock_ms is 56,993, and started_at and ended_at are 03:04:33.670Z and 03:05:30.663Z.
  - All of these equal the transcript. I found no difference.
- **Hand-back in the transcript:** yes, one `SubagentHandback`, not counted in the line's 23.
- **Report SCOUT_RUN_250_TICKET_43.md, "Tool calls (23 total): Grep 11, Read 12, Glob 0":** the transcript has Grep 11, Read 12, Glob 0. All three agree.
- **Advisor:** no item of the transcript is a `tool_use` or `server_tool_use` named advisor. There are 0 such items. Every transcript line carries a metadata field `advisorModel` ("claude-opus-5-5"). That is a harness field, not a call, and I counted it as nothing.

**(3) Where the spend went**

- **Replies and cache:**

| Reply | Cache written | Cache read | Output | Tool calls |
|---|---|---|---|---|
| 1 | 21,153 | 0 | 999 | 6 |
| 2 | 7,393 | 21,153 | 841 | 5 |
| 3 | 26,152 | 28,546 | 980 | 3 |
| 4 | 9,549 | 54,698 | 1,629 | 8 |
| 5 | 8,929 | 64,247 | 502 | 1 |
| 6 | 903 | 73,176 | 5,656 | 0 |
| 7 | 5,706 | 74,079 | 3,498 | 1 (the hand-back) |

  - Cache-read share of input (315,899 of 395,700) is 79.8%.
  - Cache read per reply is 45,128 (315,899 over 7).
  - Tool calls per reply are 23 over 7, or 3.3. Over the 6 replies that called tools it is 3.8.
- **Wall time:** reply 6 (03:05:06) wrote the whole report as text with 5,656 output tokens. Reply 7 (03:05:21) sent it again in the hand-back with 3,498 output tokens. About 9,150 of the 14,105 output tokens, and about 15 s of the 57 s, went on writing the report twice.
- **Reads by line range:**
  - All 12 Reads carried a limit. The largest limit was 70 (run.py, offset 219). The others were 14 to 68, so none was near the 150 cap.
  - The Greg-Grep calls had no `head_limit`.
- **Largest tool result:** Grep, target /home/user/wt/p238/paper_platform, pattern `start\.json|run_id|publish|subprocess|Popen|def |paper-runs|receipt\.json`, 11,316 characters.
  - Next is Grep on /home/user/Markets/tests/agent_program/test_live_platform.py at 5,761.
  - Then Grep on /home/user/Markets/tools/kgraph at 5,421.
  - The largest Read result is run.py at 4,949.
  - The brief it was given is 2,870 characters.
- **Tool calls left at hand-back:** it handed back with 2 of its 25 tool calls left (23 used).
  - The plan note says limits are not a stop, so it could have gone on.
  - The report leaves these open: the default folder of the experiment record ("default exp_dir NOT FOUND in lines read"), the folder start.json is written in ("Folder path NOT FOUND in lines read"), and the Session construction in run.py and trial.py ("NOT read").
  - Reply 6 did not give the open items as a reason for stopping.
  - The report's "Code that starts the follower: NOT FOUND" is a fourth item, a search with no hit across the paths listed in the report.
- **Its last tool-calling reply** (reply 5, msg_011ChWUhopG..., 03:04:53.986Z) carried no text and one Grep. The pattern was `self\.run\s*=|run\s*=\s*|run_id\s*=|def run_start_ns|run_id` over /home/user/wt/p238/paper_platform. It was limited to session.py, journal_publication.py, run.py, run_live.py and trial.py, with `head_limit` 30. Its result was 918 characters. Nothing in the transcript shows a search for `Session(` or `exp_dir` after that.
- **Reading, not a verdict:** the run kept to Read, Grep and Glob only, 3 of its 20 allowed replies went to nothing but the report, and it used 23 of 25 tool calls.

Nothing in this run was changed or restarted by me. The 7 calls above were all read-only.
