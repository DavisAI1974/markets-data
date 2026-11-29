# Performance auditor run 227 (Sonnet): the audit of builder run 223

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Performance auditor run 227 (Sonnet): the audit of builder run 223

## Run 223

Builder, claude-sonnet-5-5, ticket 04 (group G03). It ended by handing back. Paths are under `/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/` (PAPER). Every figure below came from `cat run-plans/run-0223.json`, the `"run": 223` line in `agent-runs.jsonl`, or `zcat transcripts/run-0223.jsonl.gz | jq`. The transcript has 113 lines. The `run-0223.json` beside it gives 414,299 bytes and a sha256. I did not recompute the sha256.

### 1. The eight limits against what was measured

| Limit | Plan | Reached | Over or under |
|---|---|---|---|
| max_model_calls | 50 | 35 replies (line `model_replies` 35) | 15 under |
| max_tool_calls | 40 | 36 (line `tool_calls` 36). The transcript holds 35 Bash and 1 Monitor, plus 1 SubagentHandback not counted. | 4 under |
| max_tokens | 350,000 | Harness total `tokens_reported` 61,172. | 288,828 under |
| max_wall_clock_s | 3000 | 3,886.588 s (`wall_clock_ms` 3886588). The first transcript line is 02:36:19.757Z and the hand-back is 03:41:04.426Z, 3,884.7 s. | 886.6 s over (29.6 %) |
| max_sub_agents | 0 | 0 (`sub_agent_calls` 0). The transcript has no Task or Agent call. | at limit |
| max_concurrent_workers | 1 | See below. | |
| max_retries | 0 | See below. | |
| max_graph_writes | 0 | I read all 35 Bash commands. They write only into the working copy `/home/user/wt/b223` and `/home/user/tmp-pytest`. I did not read the real graph. | none seen |

**Transcript token figures (four separate numbers).** Fresh input 70. Cache written 289,902. Cache read 1,315,276. Output 10,923. The line's `input_tokens` is 1,605,248 and matches the first three summed. The harness's 61,172 and the transcript's roughly 1.6 million are on different bases. The plan says the harness total is the one to compare. I cannot reconcile the two from the files I read.

**Concurrent workers.** The plan says 1. The run started three pytest files together in one call (outcome, stage3_ratchet, decider_afterwards; `for n in ...; do pytest ... & done; wait`, call `vciSMr`). It later started two together (stage3_proposer, decider_loop; `jh3Unk`). At 02:56 a `pgrep` showed other builders' pytest processes too: `suite-test_decider_loop`, `b246-lp`, and a wait loop on `b222.log`.

**Retries.** The plan says 0. The same file was run again several times:
- test_defend.py ran 4 times: 42.27 s, 76.31 s, 86.48 s, 73.10 s.
- test_stage3_proposer.py ran 4 times (section 3).

**Tool calls, report against transcript.** The run's report line 39 says "about 22". The harness count is 36 and so is the transcript's (35 Bash and 1 Monitor), 14 more than the report says. The report is not wrong about being under 40.

**Plan in git before the run.** `git log --format=%cI --diff-filter=A -1 -- run-plans/run-0223.json` gives 2026-11-29T02:34:57+00:00. The transcript's first line is 02:36:19.757Z. The plan was in git 82 s before the first line. The line's `started_at` is 02:36:18.023.

**Report in git.** Commit b7f0bce (03:41:46Z, after the run's end at 03:41:04Z) holds `builder-20261124/BUILDER_RUN_223_TICKET_04_FAILING_CHECKS.md`. It says "Everything below this line is the agent's own report, word for word". I did not compare it with the hand-back text, because the hand-back result in the transcript only says "Report delivered". So word for word is UNVERIFIED by me. The file is 631 words including its header, and the standing brief caps a builder hand-back at 500.

**Line against transcript.** The counts agree: replies 35, tool calls 36, 1 hand-back. Start and end times agree. The commit `ea885fb` is on the line and `git show --stat` shows only `tests/agent_program/test_defend.py`, 17 insertions and 17 deletions, one commit. The line and the report say the same: 79 passed in test_defend.py. The line's other counts also match the transcript: test_outcome 20 passed, test_stage3_ratchet 20 passed, test_decider_loop 17 passed 3 skipped, test_stage3_proposer 1 failed 20 passed.

**Checks before the commit.** The commit call (02:41:33, `oTFtf1`) comes after the 79-passed run (`nubvcM`, 73.10 s). So the checks ran in an earlier call. The push was the next call. The other five files were run after the push.

### 2. Where the spend went

- Cache read was 1,315,276 of 1,605,248 input tokens, 81.9 %, or about 37,580 per reply.
- Tool calls per reply: 36 over 35 replies, all Bash except one Monitor.
- Largest tool result seen in my listing: 5,559 characters (the brief read, `gGMC3e`). No result is large. The spend is waiting, not reading.

### 3. Where the time went (3,887 s)

From call start to result, per check file:

| File | Seconds | Note |
|---|---|---|
| test_defend.py | 42.27, 76.31, 86.48, 73.10 (278 s of pytest in 4 runs) | Run 1: 63 failed. The run then made a symlink to `/home/user/paper-trading-platform` and run 2 gave 11 failed. Run 3: the sed changed nothing, 11 failed, and the kernel killed a process for lack of memory during it. Run 4 (python rewrite): 79 passed. |
| test_outcome.py | 638.95 | Run in parallel with two other files and other builders' checks. The brief says defend with outcome is about 5 minutes. |
| test_stage3_ratchet.py | 78.13 | |
| test_decider_afterwards.py | not timed | All 10 skipped. |
| test_decider_loop.py | 167.59 | |
| test_stage3_proposer.py | 1,193.19 in the last run | The three earlier runs gave no count (below). |

**Waiting.** The call `vciSMr` (push plus three parallel files) ran 02:41:38 to 02:51:39, 600 s, and was moved to the background at its own 600 s limit. The proposer part ran 02:51:53 to 03:40:48, 2,935 s, which is 75.5 % of the 3,887 s. That is the largest single cost.

The proposer runs in order:
1. **02:51:53, `timeout 540`.** It was cut by its own timeout at about 03:00:53. The output was `F............` with no count. Cost: 540 s.
2. **03:01:01, background.** The wait call `DDVRwg` ended at 03:11:02 on its own 10-minute limit. The output was still `F............` with no count. Cost: at least 601 s.
3. **03:11:05, background, `-v`.** `rm -rf` of its basetemp was in the command. It was followed by a wait that ended at 03:21:12 "timed out after 10m" (`sgsoxM`). The record does not show how this run ended, and the transcript has no result for it.
4. **The final run.** It reported "1 failed, 20 passed in 1193.19s" at 03:40:48. Counting back, it began about 03:20:55 (my inference, the start is not in the transcript). The failure is `AgentRun run:0179: missing model`.

Runs 1 and 2 gave no count and cost at least 1,141 s, which is 29 % of the wall clock. Four wait-only calls of 580 to 600 s each (`DDVRwg`, `sgsoxM`, `PE9aGT`, `jY5fUF`) account for about 2,370 s of idle polling.

### 4. Measurable improvements for a run of this kind

1. **Run test_stage3_proposer.py once, with a limit above its own 1,193 s.**
   - The `timeout 540` and the 600 s background limit were each below the file's run time of 1,193 s. Together they cost at least 1,141 s with no count.
   - The same call also ran test_decider_loop.py, which took 167.59 s on its own. A limit of about 1,500 s for the proposer file, started once, would have ended it about 03:12 instead of 03:41. That is an inference; my estimate is about 29 minutes saved, which would have kept the run under 3,000 s.
   - Better still, start the slow file in the background at the beginning of the run, since it does not depend on the edit.
2. **Do not start three files at once beside other builders' checks.**
   - A kernel kill for lack of memory happened during defend run 3 (86.48 s). The plan allows 1 worker, and three files were started together.
   - test_outcome.py took 638.95 s in that company. The brief gives about 5 minutes for it with defend.
   - Check `pgrep -c pytest` before starting a heavy file, and run the slow files one at a time.
3. **Look at the diff before running the checks again.** The sed at 02:40:13 changed nothing and the run still had 11 failed (86.48 s). `git diff --stat` before the run would have shown no change. A second small cost: run 1 (42.27 s, 63 failed) came from the missing checkout link `/home/user/wt/paper-trading-platform`, which the brief does not name for a working copy.

### Speculation (labelled)
The 63-failed first run suggests the plan or brief should say that a working copy needs the sibling checkout link. I did not check how other builders handled it.

### Foot: my own figures against run-0227.json
- **Tool calls:** this block was made with 4 tool calls before the hand-back (1 Read, 3 Bash), limit 8. Under by 4.
- **Model calls:** 5 replies including this one, limit 10. Under by 5.
- **Tokens:** I cannot see my own harness total. I estimate well under the limit of 90,000. Not measured.
- **Wall clock:** not clocked. The tool calls each took seconds. I estimate it was under the 600 s limit. Not measured.
- **Sub-agents:** 0. **Graph writes:** 0. **Files written:** none (read-only inspection).
- This report audits run 223 only.
