# Performance auditor run 429

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Performance auditor run 429

Tool calls of this audit, by name: Read 2, Bash 9, Grep 0, Glob 0 (counted from my own calls; SubagentHandback not counted).

## Run 428
Builder, claude-sonnet-5-5 (the only model in its replies). Ticket 49. Three hand-backs, three commits. Checked against its transcript (SUB/agent-a0653354a6bc156f4.jsonl), not from the record alone.

**(1) The eight limits (plan run-plans/run-0428.json)**
- max_model_calls 40: 28 replies (43 assistant lines, 28 distinct message ids).
- max_sub_agents 0: 0.
- max_concurrent_workers 1: one worker, with background pytest runs one at a time.
- max_tool_calls 40: 26 (Bash 24, Read 2). The 3 SubagentHandback calls are not counted.
- max_tokens 350,000: harness total 62,549 (48,605, then 53,074, then 62,549). Transcript: fresh input 58, cache written 236,668, cache read 1,114,866, output 13,264.
- max_wall_clock_s 3600: 2,608 s (19:15:10.474Z to 19:58:38.211Z).
- max_retries 0: no model-level retry seen. One git push was rejected and merged then pushed, for dbf16e7. Its other pushes (eb3352e, e76eae5) went through.
- max_graph_writes 0: no write to the markets-data graph. Its checks read a scratch copy, /home/user/scr/md-428.
- The plan was added to git at markets-data 7f6bab33 on 2026-11-29T19:11:49Z. The first transcript timestamp is 19:15:10Z, so the plan was in git first.

**(2) The line against the transcript**
- Replies 28, tool calls 26, hand-backs 3, sub-agents 0, started and ended times, wall 2,607,737 ms, and the four token figures all match.
- The harness total of 62,549 matches. The line's input of 1,351,592 is fresh plus cache written plus cache read, which matches.
- Its own reports' counts agree with the transcript: 3 passed; whole file 29 passed and 1 failed; run-plan check 1 failed before and 2 passed after; 26 tool uses.

**(3) Where the spend went**
- Cache-read share of input is 82.5%, about 39,800 per reply.
- The largest tool result is 7,419 characters, from a Bash call. Tool calls per reply: about 0.93, nearly all Bash.
- Waiting: four calls hold a wait loop or a background wait, plus the test run inside them. Their spans are 452 s, about 603 s, 273 s and 363 s, about 1,690 s of the 2,608 s wall (about 65%).
- A further 472 s went on the probe run at 19:18:40 to 19:26:32. The work was mostly waiting for test runs and for another agent's pytest to finish.
- Commits: 3.

**Your extra checks**
- **Files touched.**
  - eb3352e touches only tests/agent_program/test_ingest_artifacts.py.
  - dbf16e7 touches only that same file.
  - e76eae5 touches only tests/agent_program/test_run_plan.py.
  - Each is one check file and nothing else.
- **Assertions.**
  - eb3352e changes four asserts to the new record: run:0087 became run:0407; the "outcome text of a builder ... not from a field" start became "field:"; the edge list gained the 9173ca4 commit and run:0407; the printed-line check became a check on run 88's loop_decider.py line plus a check that decider_v1.py is absent from the text.
  - One assertion was added in each of three checks (the `[field]` basis, a `not in text`, and the run 88 line).
  - None was deleted or loosened.
  - dbf16e7 changes comments only.
  - e76eae5 adds a check and one skip branch, and keeps the `assert "unchanged since it was added" in out` for every plan except 403.
- **Run 403 in e76eae5.** Every other plan is still held to "unchanged since it was added". Run 403's plan is held to exactly one differing key, "task", with exactly one mark and a pattern match against the plan as added. The deleted figure is not written anywhere in that diff: no.
- **Deleted figure in the other commits.** The eb3352e subject and comments used "[figure deleted]" where the ticket number belonged. dbf16e7 corrected the four comments to "ticket 49". The eb3352e commit subject still carries the bracketed words, because history is not rewritten.
- **Checks before the committing call.**
  - eb3352e: the three changed checks ran clean (3 passed, 74 s) in the same call as the edit, before the call that committed.
  - dbf16e7: 3 passed (61 s) before the commit.
  - e76eae5: 1 failed, then 2 passed, before the commit.
- **Whole file once on the commit.**
  - test_ingest_artifacts.py ran whole once, in a background run started after the eb3352e commit on its clean worktree: 1 failed and 29 passed. The failure is the check comparing the data folder name, under the scratch copy's name md-428.
  - An earlier whole-file probe run before the edit showed 4 failed and 27 passed. That figure is not equal to 30 tests, and I did not resolve it.
  - Comment-only dbf16e7 was not rerun whole. The -k run covers it.
  - test_run_plan.py was never run whole on e76eae5, only with -k (37 deselected). The standing brief says to run a whole file once on the committed tip.
  - Whether the working copy was edited during the whole run: the whole run began at 19:27:56 and the next edit was 19:36:15, after it finished.
- **Probe file.** The probe was /home/user/tmp-pytest/428p/probe_test.py, outside the repo, and was removed. `git log 3e21540..origin/ccr-3809c430-7fecp0 -- 'tests/agent_program/zz_probe*'` is empty. It was not committed.
- **Working copy and scratch folder.** All of its worktrees (b428, b428b to b428e) and the folder /home/user/tmp-pytest/428 are gone. Present now: /home/user/wt/b430 and /home/user/tmp-pytest/430, which are another run's. /home/user/scr/md-428 still exists. It is the main session's fixed copy, not the builder's.

No file was changed by me.
