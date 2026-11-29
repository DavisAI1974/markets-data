# Performance auditor run 305

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Performance auditor run 305

Read-only. Every figure below came from `jq` over `/root/.claude/projects/-home-user/12f2ef02-27d9-5b3b-b967-cc8576ca5dd8/subagents/agent-a386935ca1629e160.jsonl` (154 lines), from the newest `"run": 294` line in `agent-runs.jsonl`, or from `git log`. I name no verdict.

## Run 294

Builder, `claude-sonnet-5-5`, ticket 32. It went on by message twice, so the transcript holds 3 `SubagentHandback` calls, at 04:30:31.837Z, 04:35:11.758Z and 04:42:48.076Z. The third part is the 24 lines after the second hand-back (lines 130 to 154, `jq` index 130 onward). It runs from 04:35:11.869Z, which is the second hand-back's result, to 04:42:48.314Z.

### (1) The eight limits

Plan: `run-plans/run-0294.json`. It was added to markets-data at 1e8eab0d, 2026-11-29T04:25:43Z. The transcript's first timestamp is 04:25:56.217Z, so the plan was in git before the first timestamp.

| Limit | Plan | WHOLE run (3 parts) | Third part alone |
|---|---|---|---|
| max_model_calls | 50 | 49 replies (distinct `message.id`) | 8 replies |
| max_tool_calls | 50 | 48 (Bash 47 + `bash` 1; the 3 hand-backs not counted) | 7 (all Bash); the 1 hand-back is not counted |
| max_tokens | 350000 | 106802 (the harness's total on the line, `tokens_reported`) | not separable; the harness gives one total for the run |
| max_wall_clock_s | 3600 | 1012.097 s (04:25:56.217Z to 04:42:48.314Z) | 456.4 s from 04:35:11.869Z. The first 392.7 s of that is a gap with no line, up to the next message at 04:41:44.596Z. From that message to the end is 63.7 s. |
| max_sub_agents | 0 | 0 (`sub_agent_calls` 0; no `Agent` or `Task` tool_use in the transcript) | 0 |
| max_concurrent_workers | 1 | not recorded anywhere; the transcript holds one thread | one thread |
| max_retries | 0 | not recorded as a figure. One push was refused in the third part and settled by fetch, merge and a second push (see (3)). | |
| max_graph_writes | 0 | not recorded as a figure. The transcript's commands are `git`, `pytest`, `sed`, `cp` and python edits in `/home/user/wt/b294`. I did not search the whole transcript for graph writes. | |

Transcript token figures, each reply counted once by `message.id`:

| | Whole run | Third part |
|---|---|---|
| fresh input | 102 | 18 |
| cache written | 188194 | 98522 |
| cache read | 3555207 | 716034 |
| output | 46841 | 6738 |

### (2) The line against the transcript

Newest line for run 294, with its own `corrects` note on the harness total. Every field checks except one that cannot be checked from the transcript:
- `model_replies` 49 matches the transcript (49).
- `tool_calls` 48 matches (Bash 47 + `bash` 1).
- `hand_backs` 3 matches.
- `sub_agent_calls` 0 matches.
- `started_at` and `ended_at` match the first and last timestamps.
- `wall_clock_ms` 1012097 equals the difference of those two timestamps.
- The four token fields match: 102, 188194, 3555207, 46841. `input_tokens` 3743503 equals 102 + 188194 + 3555207.
- `tokens_reported` 106802 is the harness's total. The transcript's own sum (input including cache, plus output) is 3,790,344. The two measure different things, as the line says.
- `outcome` says "test_short_page.py 20 passed by its own count". The last pytest result in the transcript reads `20 passed in 0.27s`.
- `outcome` says "three points pushed, Markets tip fbe40a3". The last call prints `fbe40a38` (the remote) and `fbe40a3` (HEAD).

The transcript holds a hand-back for the third part.

The third hand-back's own count is "Bash 7. SubagentHandback 1 (not counted by the run's line). No other tools." The third part of the transcript has Bash 7 and SubagentHandback 1. It matches by name.

The hand-back's own results also match the pytest results in its calls. These are the cap test (1 failed, 16 passed, then 17 passed), the opening-words test (1 failed, 17 passed, then 18 passed) and the final 20 passed.

### (3) Where the third part's spend went

- **Replies and tools.** 8 replies and 7 Bash calls, so 0.875 tool calls per reply. Six of the 8 replies carry a thinking block; the hand-back reply has no text beyond the hand-back.
- **Cache.** Cache read is 716034 of 814574 input tokens, 87.9%, which is 89504 per reply. For the whole run it is 3555207 of 3743503, 95.0%, which is 72555 per reply.
- **Waiting.** The 392.7 s gap before the third part's first reply has no line of the run's own in it. Active time is 63.7 s. No call waited or polled; the longest pytest result is 0.30 s.
- **Largest tool result.** Call 1 (a python read of `/home/user/short-page-32/SHORT_PAGE.md` plus `sed -n 53,56p /tmp/c.md`), 1274 characters. The others are between 94 and 562 characters.
- **Calls, in order:**
  1. Read the three long sentences from the page.
  2. Append the cap test, then run it with `[:200]` put in and with it taken out.
  3. Commit and push 1. The push was refused, and the same call prints the line of the next edit.
  4. Fetch and merge; push again (a repeat of call 3's push).
  5. Edit test and code for point 2, then run with the code stashed and with it back.
  6. Commit and push 2, edit test and code for point 3, run once.
  7. Three runs (two put-backs, then the real code), then commit and push 3, ls-remote and rev-parse.
- **Commits in the third part.** Three, all non-merge, named by the brief's `git log` (one more merge commit came from the fetch and merge in call 4):

| Commit | Time |
|---|---|
| 3578003 | 04:41:58 |
| 9fd5a8e | 04:42:28 |
| fbe40a3 | 04:42:38 |

**Did the check run in a call before the call that committed, and did the failing run come before the code?**

1. **3578003 (cap seen).**
   - The check ran in call 2, before the committing call 3.
   - The failing run did not come before the code. The code (no cap, `short_page.py:137`) already existed. The failing run is the mutated code (`[:200]` put in by `sed`), then the original restored and run again (17 passed).
   - The check was written in the same call as the first run.
2. **9fd5a8e (opening words).**
   - The check ran in call 5, before the committing call 6.
   - The failing run came after the test was written and before the new code was in place. The stash of `short_page.py` gave 1 failed, 17 passed; the stash pop gave 18 passed. Test and code were written in the same call, so there was no separate earlier call with only the test.
3. **fbe40a3 (uncommitted changes).**
   - Test and code were written in call 5 and run once there (20 passed). That call carries no failing run.
   - The two put-back runs (each 1 failed, 19 passed) and the real run (20 passed) are in call 6, the same call as the commit, run in the script before `git commit`.
   - So for this commit no call before the committing call holds a failing run, and the check's failing run is inside the committing call. The hand-back says the same.

## Not checked

- Whether the whole run's other two parts match their own audits (runs 295 and 300 did those).
- Graph writes and retries as figures; the line and plan hold none.
- The page `/home/user/short-page-32/SHORT_PAGE.md`; the hand-back says it is from before the three commits and I did not read it for this audit.

## My own tool calls (run 305, by name)

Bash 6, SubagentHandback 1 (not counted). No other tools. 7 model replies. The plan allows 12 of each.
