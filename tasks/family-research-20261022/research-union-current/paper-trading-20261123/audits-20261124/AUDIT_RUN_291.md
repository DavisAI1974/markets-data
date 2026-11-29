# Performance auditor run 291

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Performance auditor run 291

Scope: the first part of builder run 287 (ticket 04), from its first transcript line to its first `SubagentHandback`. That is transcript line 121 of 133, 2026-11-29 04:20:37Z to 05:06:07Z. I read a head-cut copy of the transcript in my scratchpad. Nothing was printed from it and nothing was run.

## Run 287
Builder, claude-sonnet-5-5. It handed back once.

### (1) The eight limits against the figures reached
Source for each figure: `jq` over the head-cut transcript and `run-plans/run-0287.json`.

| Limit | Written | Reached |
|---|---|---|
| max_model_calls | 60 | 38 model replies (38 distinct `message.id`) |
| max_sub_agents | 0 | 0 |
| max_concurrent_workers | 1 | 1 worker. Its own long check ran as a background command, and so did a waiter on that command's output file. |
| max_tool_calls | 60 | 37, hand-back apart. By name: Bash 36, `bash` (lower case) 1, SubagentHandback 1. |
| max_tokens | 450,000 (harness total) | Harness total 92,721, from the line. |
| max_wall_clock_s | 5,400 | 2,730 s (04:20:37.592 to 05:06:07.292 in the transcript; the line says 2,729,891 ms) |
| max_retries | 0 | No retry shown. The same `-k` selection of three tests was run twice (calls 12 and 22), with an edit between them. Call 19 was a `sleep 100` that the harness blocked. |
| max_graph_writes | 0 | I checked the commands for graph writes only by reading their heads. None were seen. This is not a full check. |

Transcript token figures (per reply, last usage of each `message.id`):
- fresh input: 76
- cache written: 179,476
- cache read: 2,485,136
- output: 21,636

Plan in git: `run-0287.json` was added in markets-data commit `c2a24c8f` at 04:18:57Z, before the first transcript timestamp of 04:20:37Z. The same `git log` for `run-0291.json` returned only that one commit, so I could not date my own plan separately.

### (2) The line against the transcript
Line used: the newest `"run": 287` line in `agent-runs.jsonl`.

Agreements:
- tool_calls 37, model_replies 38 and hand_backs 1 all match.
- The four token figures match to the unit.
- Wall clock matches to the second.
- The transcript holds one `SubagentHandback`, at 05:06:07Z.
- The line's outcome of 20, 88 and 30 passed matches the end of the long-check file `bcqshgpjm.output`: 20 passed in 581.77 s, 88 passed in 72.86 s, 30 passed in 695.79 s.
- The three commits on the line match `git show --stat`:
  - `b465e17`, 04:22:47Z, 2 files
  - `11dfcbe`, 04:39:01Z, 3 files
  - `c602730`, 04:39:21Z, 1 file

Differences:
- The line lists tickets 04, 02 and 03. The plan lists only 04.
- The line's `agent_id` is a5ece903622c9f493 and matches the transcript's file name.

The report's own tally against the transcript:

| Count | Report | Transcript |
|---|---|---|
| Total tool calls | "About 33 in all" | 37 |
| Bash | 26 | 36 Bash plus 1 `bash` = 37 |
| Edit, Read, Write, Grep, Glob | 0 | 0 |

The report calls its figure "my own tally, not a transcript count". It is 4 low in total and 11 low for Bash.

### (3) Where the spend went
**Replies and cache.**
- 38 replies and 37 tool calls, so one tool call per reply.
- Cache read is 93.3% of all input (2,485,136 of 2,664,688).
- Cache read per reply is about 65,400.
- Fresh input is 76 in all.

**Largest tool result.** Call 1 (Bash): `cat` of the brief, the plan and the ticket file, 24,104 characters. The next is 10,395 characters (Bash, `sed` of `test_outcome.py`).

**Wall clock, 2,730 s.** I took the call timestamps from the transcript.
- The 04:39:34 to 05:05:51 gap (1,577 s) has no call. The run waited for its background check file `bcqshgpjm.output`. This is 58% of the wall clock.
- Calls that only waited, about 43 s:
  - call 20, an `until` loop for the first background pytest to end, about 42 s
  - call 19, a `sleep 100` blocked by the harness at once
  - call 36, `sleep 1; echo waiting`
  - call 35, a background `until` waiter on the check file, which returned at once
- Together with the gap, waiting-only time is about 1,620 s, or 59%.
- Calls that ran a check in the foreground:
  - call 7, 13 s
  - call 8, 64 s
  - call 12, 120 s, ran into the foreground limit and went to the background
  - call 22, 264 s, 3 passed
  - call 27, 307 s
  - call 29, 73 s, 2 passed
  - call 31, 12 s
- That is about 853 s. Adding the waiting-only time gives about 2,470 s (91%) on checks and waiting, with the rest on edits and reads.

**Long check files: started once or polled?**
- `bcqshgpjm` (the three whole files, run one at a time):
  - Started once, in the background, in call 33, with a timeout of 7,200,000 ms.
  - It was not polled. The one later read is the `cat` in call 37, after the gap.
  - A second background waiter, `bo8ukgd27` (call 35), was killed by `pkill` in call 37.
- `be36xpuu4` (the `-k` selection of three tests from call 12):
  - Started by call 12 and moved to the background at the 120 s limit.
  - It was read three times: a `tail` in call 17, the blocked `sleep 100` in call 19, and an `until` wait in call 20.
  - That is a short poll of a check the run did not start in the background on purpose.

**Checks before the committing call.**

| Commit | Committing call | Checks in earlier calls |
|---|---|---|
| `b465e17` | call 9 | `-k` selections in calls 7 and 8 |
| `11dfcbe` | call 30 | `-k` selections in calls 22, 27 and 29 |
| `c602730` | call 32 | call 31: the new check passed (1 passed, 5.76 s). With the one-line put-back applied the check failed as intended, and the line was then reverted with `git checkout`. |

- For `b465e17` and `11dfcbe` the earlier checks were `-k` selections, not whole files.
- The whole files ran only after the commits, in background call 33.
- Commits 2 and 3 were pushed together in call 32. Commit 1 was pushed in call 10.
- The run made 3 commits.
- The final `git status -sb` and merge-base check in calls 33 and 34 show the tip on the remote.

**Last reply.** The last reply before the hand-back was call 37: it read `bcqshgpjm.output` and ran `pkill` on `bo8ukgd27`.

## Speculation (labelled)
- Calls 12 and 22 ran the same three-test `-k` selection about 2.5 minutes apart, at 120 s and 264 s. Starting the first one in the background on purpose could have saved the poll calls 17, 19 and 20. This is a guess.
- The report's "About 33" came from a count kept by hand. It does not match the transcript.

## My own tool calls
Bash 5, Read 0, Grep 0, Glob 0, hand-back apart (SubagentHandback 1).
