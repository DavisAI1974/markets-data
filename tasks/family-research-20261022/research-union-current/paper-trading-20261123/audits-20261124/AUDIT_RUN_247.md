# Performance auditor run 247 (Sonnet): the audit of builder run 246

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Performance auditor run 247 (Sonnet): the audit of builder run 246

## Run 246
Builder, Sonnet, ticket 14 (Markets side). Read from the transcript (275 lines, 1,060,954 bytes), run-0246.json, the line in agent-runs.jsonl, and git in markets-data. Inspection only.

**1. Limits against what was measured**
- Model calls: plan 60, transcript 96 distinct replies. Over by 36.
- Tool calls: plan 55. The transcript holds 97 tool_use blocks: Bash 94, Read 1, Monitor 1, SubagentHandback 1. Without the hand-back that is 96, over by 41. The report's "about 105" was 9 too high. Nearly all work went through Bash, not Read.
- Tokens: plan 450,000. The harness total on the line is 157,608, under by 292,392. The transcript's four figures are fresh 196, cache written 148,771, cache read 10,422,967 and output 48,886, which sum to 10,620,820. I could not reproduce 157,608 from any sum of them (fresh plus cache-written plus output is 197,853).
- Wall clock: plan 3,000 s. Measured 3,442.688 s (02:59:32.746 to 03:56:55.434), over by 442.7 s (14.8%).
- Sub agents 0 (plan 0), met. Retries and graph writes: no figure recorded in the line, so unchecked. Workers: one chain at a time.

**2. Record checks**
- Plan: commit dcf0bca8 at 02:58:11Z, "the limits of runs 246 and 247 before they start". That is 81 s before the first transcript line (02:59:32Z), so the plan was in git first.
- The line's counts equal the transcript: 96 replies, 96 tool calls, the four token figures, and wall_clock_ms 3442688.
- The report in git (commit 77a663bc, 03:57:25) is not the bare hand-back. It has a six-line header added above it (title, a "word for word" notice, "Hand-back 1 of 1"). Below the header, the body matches the transcript's hand-back text. The line for 246 gives its code commit as 14e0191, which matches the last Markets commit.

**3. Where the time went**
Whole-file check runs, taken from pytest's own "in Ns" lines:
- test_decider_loop.py, 22 passed: 303.75 s (about 03:03 to 03:08).
- test_decider_loop.py, final 23 passed: 817.46 s. This is the largest single cost, 23.7% of wall.
- test_stage5a_context.py, 18 passed and 2 xfailed: 195.84 s.
- test_decider_afterwards.py, 13 passed: 5.12 s and 5.91 s.
- test_stage3_proposer.py: no timing captured. By subtraction, the chain's 1,020 s window minus the other three files leaves about 1 s.
- Partial runs of test_decider_loop.py: six selected tests took 474.71 s. An earlier subset started 03:10:23 and was killed at 03:22:46 with no result, about 743 s lost. The 22-test run took 304 s, yet the 6-test subset took 475 s. I did not find the cause.

Polling: 27 calls only waited or polled, with no work in them. They account for about 2,520 s, 73% of wall. Another 4 calls mixed an edit with a wait of 90 to 120 s.

Concurrency: the final four files ran in one serial chain (afterwards, stage5a, stage3, loop). I found no two check files running at once. One check never ran at all: the report says test_decider_loop.py was not rerun whole after points 5 to 7.

**4. Measurable improvements**
- Polling: 27 calls and about 2,520 s were spent on `until ! pgrep` loops capped near 118 s. Each call carries a growing cached context, so each one re-reads about 110,000 tokens on average. The 10.4M cache-read tokens come from the 96 calls. A single Monitor, or a background run that re-invokes the agent on exit, would replace those 27 calls with 1 or 2. The Monitor was started once at 03:04 and then abandoned for timeout loops. That would likely have kept tool calls near 70 and may have saved model replies.
- The 817 s whole-file loop run: it takes 2.7 times the 304 s of the earlier 22-test run, with 1 more test. If the cause is data re-reads or contention, it is the biggest saving. The smallest missing observation is the per-test durations (pytest `--durations`) for that file on the same inputs.

**Foot: my own figures against run-0247.json (8 tool calls, 10 model calls, 90,000 tokens, 600 s)**
I made 5 tool calls including this hand-back, under 8. Model calls are about 6, under 10. I have no token total, so I cannot report against 90,000. Wall clock is unmeasured; I expect it under 600 s. No sub agents. Nothing was written in any repository.
