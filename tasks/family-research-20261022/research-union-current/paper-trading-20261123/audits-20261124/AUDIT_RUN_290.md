# Performance auditor run 290

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Performance auditor run 290

Read-only audit of reviewer run 286 (ticket 38, G07). Every figure below came from jq, grep or git over the files named.

## Run 286
Agent: reviewer. Model: claude-opus-5-5 (every reply). How it ended: handed back. The transcript holds one `SubagentHandback` call, and the line has hand_backs 1.

Transcript: /root/.claude/projects/-home-user/12f2ef02-27d9-5b3b-b967-cc8576ca5dd8/subagents/agent-a775f6b141cdb8d12.jsonl. Plan: PAPER/run-plans/run-0286.json. Line: the newest `"run": 286` line in PAPER/agent-runs.jsonl. Report: PAPER/reviews-20261124/REVIEW_RUN_286_TICKET_38_THE_ONE_READ.md.

### (1) The eight limits against the figures reached
| Limit | Plan | Reached |
|---|---|---|
| max_model_calls | 50 | 34 replies (jq, grouped by message.id) |
| max_sub_agents | 0 | 0 (no Task call; the line says sub_agent_calls 0) |
| max_concurrent_workers | 1 | 1 (the only background call is the one pytest script, call 28 of 34) |
| max_tool_calls | 50 | 33, hand-back apart: Bash 28, Read 5 |
| max_tokens | 450000 | harness total 171056 (from the line). Transcript: fresh 72, cache-written 166,770, cache-read 3,482,191, output 24,579. |
| max_wall_clock_s | 3600 | 372.572 s (first timestamp 04:24:35.855Z, last 04:30:48.427Z) |
| max_retries | 0 | none seen: no repeated identical call. This was not tested beyond that. |
| max_graph_writes | 0 | 0 (no kgraph command in its 33 tool calls; I read only the first 230 characters of each command) |

- Tokens: the transcript's four figures sum to 3,673,612. The harness total of 171056 is a different count, so the two are not comparable.
- Plan in git: run-0286.json was added at c2a24c8f, 2026-11-29T04:18:57+00:00. That is before the first transcript timestamp of 04:24:35Z.

### (2) The line against the transcript
- The line matches the transcript on these:
  - model_replies 34
  - tool_calls 33
  - input_tokens_fresh 72
  - input_tokens_cache_written 166770
  - input_tokens_cache_read 3482191
  - output_tokens 24579
  - input_tokens 3649033 (this is fresh + written + read, not output)
  - wall_clock_ms 372572
  - started_at and ended_at
  - sub_agent_calls 0
  - hand_backs 1
- The line's outcome text matches the report (the two failing checks, four findings, five builder points).
- The report states its own count as "Tool calls: Bash 29, Read 5 (hand-back apart)" (report line 48). That is 34. The transcript holds Bash 28, Read 5, which is 33. The report is one Bash too high, and the line's 33 is right.

### (3) Where the spend went
- Replies: 34. Cache-read share of input: 3,482,191 / 3,649,033 = 95.4 percent. Cache-read per reply: about 102,400.
- Tool calls per reply: 33 over 34 replies, so under 1. Of the 34 replies, 33 carry a tool_use block, the last being the hand-back.
- By kind: Bash 28, Read 5. Nearly all of the 28 Bash calls are `sed`/`cat`/`grep` reads of code in /home/user/wt/mk-check, the worktree of the code under review.
- Largest tool result: 39,484 characters, a Read of /root/.claude/projects/-home-user/12f2ef02-27d9-5b3b-b967-cc8576ca5dd8/tool-results/b01rrfyps.txt (call 7). Next: 31,558 (Read of tool-results/bh22s407n.txt, call 4), then 21,793 (Read of `signal_packet.py`, call 23).
- The put-back:
  - Calls 17 and 18 edited `signal_packet.py` in /home/user/wt/r286. Call 17 ran a test in the foreground for 16.1 s. Call 18 ran for 3.3 s.
  - Call 26 ran `git checkout -- .` and started a second put-back (a test edit); that second put-back is not shown in the call's first 230 characters.
  - Calls 27 and 28 ran the put-back script. The put-back result shows `tools/kgraph/signal_packet.py | 2 +-`, then "1 failed, 2 passed, 47 deselected in 12.22s" and DONE.
  - The report says it removed the same-nanosecond tie-break at `signal_packet.py:735` and the check `test_a_tick_of_the_signals_own_nanosecond...` failed.
- Was the put-back reverted? Yes.
  - The last put-back script (call 27, `r286.sh`) ends with `git checkout -- .`. Its output shows DONE.
  - Call 33 then runs `git status --short; git log --oneline -1` in /home/user/wt/r286. The status printed nothing. The log line is `64b07f5 Merge branch 'ccr-90468471-cjaqem' ...`.
  - The report says the same: `git status --short` of /home/user/wt/r286 is empty.
- Calls that only waited for a check:
  - Call 28 started `r286.sh` in the background (timeout 2,400,000 ms) and returned at once. That start is not a wait.
  - Between 04:28:56 (the reply's text) and 04:30:03 (the wake-up message) the run was idle for about 67 s. That is the one real wait, and it was done by ending the reply, not by polling.
  - Call 32 was `sleep 1` plus a `cat`/`grep` of the output files. It took 1.1 s and printed nothing.
  - About 68 s of the 372.6 s wall clock (about 18 percent) went on waiting for the check. Neither the 16 s nor the 3.3 s foreground test call is counted as waiting, because each ran a put-back.
  - There was no polling loop. The standing rule (start once and wait, never poll) was followed.
- The check was run on a memory-safe footing: call 20 ran `free -g` and `pgrep -af pytest` before the heavy file, and it showed 14 GB available.
- Long thinking gaps (about 10 to 20 s) account for most of the rest of the wall clock.

## Speculation (labelled)
The 67 s idle gap is wake-up latency after the background check. The cause is not shown in the transcript.

## Own tool calls (run 290, hand-back apart)
Bash 5, Read 0, Grep 0, Glob 0. Total 5.
