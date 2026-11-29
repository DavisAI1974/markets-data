# Performance auditor run 284 (Sonnet): the audit of the later parts of builder run 221

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Performance auditor run 284 (Sonnet): the audit of the later parts of builder run 221

I audit builder run 221 only. Auditor run 285 took the later parts of runs 223 and 244, so they are not here. Source: kept transcript `transcripts/run-0221.jsonl.gz` (163 lines), `agent-runs.jsonl`, `run-plans/run-0221.json`.

## Run 221
Builder, claude-sonnet-5-5, group G08. It ended after three hand-backs. The plan was in git at 497917f4 (02:34:57), before the first timestamp of 02:36:17.

**1. Later lines alone** (transcript lines 94 to 163, after part1, which ends 02:50:53; part2 ends at line 201's hand-back 2, 03:00:30):
- Model replies (unique message ids): 22.
- Tool calls: Bash 20. Two `SubagentHandback` calls are not counted.
- Wall clock: 02:50:53 to 03:58:45 is 4,072 s. That includes two waits for the main session that were not the run's work: 519 s (02:50:53 to 02:59:32) and 2,892 s (03:00:30 to 03:48:42). Removing them leaves about 661 s of work.
- Tokens: fresh 48, cache written 191,922, cache read 2,150,744, output 19,757.

**Whole run against the plan:**
- Model calls: 51 against 50, over by 1.
- Tool calls: 50 against 45, over by 5. The 50 is 49 Bash and 1 Monitor.
- Tokens: harness total 128,245 against 350,000, under by 221,755. The transcript's four figures are fresh 106, cache written 260,179, cache read 3,630,125, output 36,241.
- Wall clock: 4,947 s against 2,400 s, over by 2,547 s. Of that, 3,411 s was waiting for the main session.
- Sub-agents 0 against 0, workers 1 against 1, retries and graph writes 0 against 0 (the record shows no retry and no graph write).

**2. Where the later time went.**
- Three calls only waited, polling `pgrep` until a test file finished: 115 s, 100 s and 111 s, 326 s in all (03:51:32, 03:54:04, 03:56:34). They were waiting on test_run_plan, test_run_record and test_stage4a.
- The largest single call was one Bash call at 03:49:02, which took 121 s. I did not read what ran in it.
- The 521 s and 2,892 s waits above are the largest gaps, but they were not the run's own cost.
- Token spend: cache read dominates, at 2.15 M tokens over 22 replies. That is about 98k per reply, because the whole context is re-read on each reply.

**3. Record against transcript.**
- The newest line has 51 replies and 50 tool calls. The transcript gives 51 replies and 49 Bash plus 1 Monitor, which is 50, so those two counts match.
- Its four token figures match: 106, 260,179, 3,630,125 and 36,241.
- Its wall clock of 4,947,125 ms matches 02:36:17.992 to 03:58:45.117.
- Hand-backs 3 matches.
- The report in git (01e04950, 03:59:11) holds each of the three hand-back messages word for word, checked as exact substring matches of 5,922, 3,099 and 3,464 characters.

**4. One measurable improvement.** The three `pgrep` polling calls took 326 s and 3 tool calls. The builder could run each check once in the background, write its output to a file, and read the file once when it ends. Run that way, the three polls would be 1 call. That would put the run at 48 tool calls, 3 over the plan instead of 5. The 326 s is the figure it rests on.

**Foot, my figures against run-0284.json (14 tool calls, 14 model calls, 140,000 tokens, 900 s):**
- Tool calls: 5 used, under 14 by 9. This is a count in my own head and not from my transcript.
- Model calls: about 5, under 14.
- Tokens and wall clock: not measured by me. I cannot read my own transcript from inside the run.
- Files written into repositories: none.
