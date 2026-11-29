# Performance auditor run 359

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Performance auditor run 359

## Run 367
(1) Limits against the figures reached. Plan run-plans/run-0367.json, in git as 101f1a23 at 15:17:31, first transcript timestamp 15:17:43.298: before it.
- max_model_calls 40: 32 replies.
- max_tool_calls 40: 32 (Bash 31, of which one lowercase `bash` refused as no such tool), plus 1 SubagentHandback.
- max_tokens 400,000: harness total 81,028. Transcript, four figures separately: fresh input 64, cache written 250,147, cache read 1,650,112, output 23,125.
- max_wall_clock_s 3,600: 2,363.656 s in the transcript; the harness says 2,363,683 ms.
- max_sub_agents 0: 0.
- max_concurrent_workers 1: one agent. The 15:50:08 call ran while the 15:40:05 call was backgrounded.
- max_retries 0: no retries of a call. The four pushes were refused at 15:39:48, then it merged FETCH_HEAD and pushed again once.
- max_graph_writes 0: no command of the transcript writes into a graph.

(2) The line against the transcript. Replies 32, tool_calls 32 and hand_backs 1 agree. The input_tokens figure 1,900,323 equals 64+250,147+1,650,112. The line's tokens_note still says "not given" beside 81,028, and its corrects field supplies the figure. The report's own tally "Bash 21" against the transcript's Bash 31 plus 1 refused lowercase `bash`. The transcript holds the hand-back.

(3) Commits (git show --stat). Each changed only tests/agent_program/test_ingest_artifacts.py. The commit call is 15:39:48; each commit was pushed in that call and all four pushes were refused.
- 21d8ac4, 15:39:49: platform_decider.md author. Check run before the commit: yes (15:28:48, 15:30:21, 15:35:30). Seen failing first: yes, in the 15:18 whole run. Put-backs: the out.add edit tripped it, and the sha[:7] edit tripped it.
- db3bdc9, 15:39:50: hidden-files count. Run before: yes. Seen failing first: yes, in the whole run. Put-back `hidden - 1` tripped it.
- 5e4d290, 15:39:50: same snapshot twice. Run before: yes. Seen failing first: no. It passed in the whole run, which shows 3 failed and 27 passed. Put-back `if False:` tripped it (`311 == 0`).
- 9b02f80, 15:39:50: decider programs, every file has a node. Run before: yes. Seen failing first: yes. Put-back skip_all.py: the first two edits (15:30:21, 15:36:29) did NOT trip it, because the check still read the real graph. After the check was changed it tripped (`AssertionError: skip_all.py`, 15:39:29).
- Every put-back edit to tools/kgraph/ingest_artifacts.py was followed by `git checkout -- $F` in the same call. The status after each call shows only the test file modified.
- Tip 7be4a93 is a merge of FETCH_HEAD, 15:40:00.

Pytest calls, each on test_ingest_artifacts.py:
- 15:18:04: whole file, last line "3 failed, 27 passed in 433.37s".
- 15:28:48: -k 4 names, last line "4 passed, 26 deselected in 81.48s".
- 15:30:21: four -k runs (one per put-back). Last lines: 93.82 s failed, 74.95 s passed, 61.10 s failed, 60.91 s failed.
- 15:35:30: -k author check with sha[:7]. The summary line was cut by `head -6`; the last line seen is the version assertion.
- 15:36:29: -k listed-file check, "1 passed in 57.31s".
- 15:37:36: -k fault run "1 failed in 56.61s", then clean run "4 passed in 53.21s".
- 15:40:05: whole file, "30 passed in 387.90s", on 7be4a93, markets-data a4ce566b.
- Whole-file runs: 2, one at the start and one on the tip. No other check file was run by it. The pgrep lines naming test_verify, test_ingest_decisions and test_decider_v2 are other processes.

Waiting:
- 15:50:08 call: 401 s, a pgrep loop that only waited.
- 15:40:05 call: 1,004 s, of which 388 s was its own pytest. The remaining ~616 s is inferred to be the pgrep loop.
- 15:18:04 call: ~554 s, of which 433 s was pytest and ~121 s the pgrep loop.

Clean-up and writes:
- Status was empty at 15:40:05. The working copy was removed at 15:56:51, with the status check ahead of the remove. /home/user/wt then lists only b368.
- Written: /home/user/wt/b367, /home/user/tmp-pytest/* (deleted), and the worktree entry in /home/user/Markets/.git (removed).
- Nothing was written under /home/user/markets-data, /home/user/rec/markets-data, /home/user/scr/markets-data or /home/user/paper-trading-platform.

## Run 358
(1) Plan e1d37ccc 15:02:41, first timestamp 15:08:27.925: before it. At the stop:
- Replies 5 (limit 40); tool calls 6, all Bash (limit 40).
- Tokens: fresh 10, cache written 37,804, cache read 120,174, output 1,015. No harness total (limit 400,000).
- Wall clock 420.167 s (limit 3,600).
- Sub-agents 0, workers 1, retries 0, graph writes 0 (limits all 0 or 1).

(2) The line (5 replies, 6 calls, 420,167 ms, tokens) agrees with the transcript. There is no hand-back.

(3) The last reply was a Bash call started at 15:10:55 that waited on a `pgrep` loop for another pytest to end. It was stopped at 15:15:28, 272 s into the wait. It wrote or changed no file. It created the worktree /home/user/wt/b358 (since gone; not in the worktree list) and the branch b358 in /home/user/Markets, which still points at 080e5d3. It ran no pytest. Nothing was committed or pushed.

## Run 326
(1) Plan 95ba7447 12:14:55, first timestamp 15:14:56.176: before it. At the stop:
- Replies 4 (limit 12); tool calls 5 Bash (limit 12).
- Tokens: fresh 8, cache written 32,596, cache read 101,996, output 2,618. No harness total (limit 120,000).
- Wall clock 22.925 s (limit 900).
- Sub-agents 0, workers 1, retries 0, graph writes 0.

(2) The line agrees with the transcript. There is no hand-back.

(3) The last reply was a jq call at 15:15:17 over run 325's transcript, looking for forbidden words and the hand-back. Its results came back and Greg stopped it at 15:15:19. The `>` matches in its commands are `2>/dev/null` and an awk comparison. No file was written or changed, no pytest was run, and nothing was committed or pushed.

My own tool calls: Bash 10, SubagentHandback 1.

