# Performance auditor run 226 (Sonnet): the audit of builder run 222

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Performance auditor run 226 (Sonnet): the audit of builder run 222

## Run 222
Builder, claude-sonnet-5-5, G07 ticket 38, ended at the closing word with a second hand-back. Checked against its transcript (`transcripts/run-0222.jsonl.gz`, 429 lines, and `.part1`, 122 lines). Paths are under `.../paper-trading-20261123/`.

**1. Limits (run-0222.json), whole run | part after the first hand-back alone**
- Model calls (unique message ids): 141 vs 50, over by 91 | 103 (part 1 was 38, under).
- Tool calls: 138 vs 45, over by 93; 141 if the 3 SubagentHandback calls are counted. By name, Bash 135, Read 3. | 102 (part 1 was 36, under).
- Tokens, harness total: 326,245 vs 400,000, under by 73,755. Part 1 alone was 67,256. The transcript's four figures are separate: fresh input 288, cache written 582,727, cache read 25,086,511, output 147,850, which sum to 25,817,376. Part 1 alone was 78, 68,115, 1,903,387 and 15,653.
- Wall clock: 5,427 s vs 2,700, over by 2,727 (2.0x) | 4,234 s after part 1 (part 1 was 1,193 s, under).
- Sub agents: 0 vs 0. No Agent tool call appears.
- Concurrent workers: limit 1. Background pytests overlapped the builder's own commands, and the 03:08 `ps` shows two other pytests running. I did not count it as a breach.
- Retries (0) and graph writes (0): not measurable from the transcript. No graph write is visible.
- The first hand-back said "about 33 of 45 tool calls (an estimate)". The measured figure was 36.

**2. Record checks**
- The plan was in git first: commit 497917f4, 02:34:57, against the first transcript line at 02:36:18.
- The newest `agent-runs.jsonl` line (141 / 138 / 5,427,215 ms / the four token figures) equals my count from the transcript.
- The report is in git at be62f09b (04:07:01); the first hand-back was in 3a0c50ad (02:56:41). I did not diff the text word for word, so that part is not confirmed.

**3. Where the time went**
Whole-file or large pytest runs, by start time:
- 02:45:36, `test_decider.py` whole. It was killed (exit 137), seen at 02:49:32, so it ran at most about 3.9 min. No `pgrep` or `ps` was taken beside it. Run in the next call (02:49:36), `free -m` showed 16,087 MB total and 14,917 MB available.
- 02:51:15, `test_decider.py` then `test_live_platform.py`: 38 passed in 150 s, then 8 passed and 1 skipped in 71 s.
- 03:05:37, `test_decider.py` whole. It was killed (exit 137), seen at 03:08:04, so it ran at most about 2.5 min. The 03:08:07 `ps aux` (not `pgrep`) shows two other pytests alongside it: `test_decider_loop.py` at 1.57 GB RSS and `test_stage3_proposer.py` at 439 MB. Free memory was 8,732 MB.
- Third exit 137: a whole run started after 03:51:19. It was seen dead at 04:01:17, so it ran at most about 10 min. I found no `pgrep` for it. You named two kills; the transcript shows three.
- 03:08:12, filtered run: 8 passed, 1 failed in 244 s.
- 03:26:35, whole run with `--durations=15`: 7 failed, 32 passed in **953 s**. This is the largest single cost.
- Later filtered runs: 230 s, 103 s and 160 s.

Waiting and polling:
- About 30 calls only waited on a log (`until grep "^exit"`, 100–590 s each).
- I put their total at roughly 3,300 s, about 60% of the wall time. This is my estimate from per-call durations; I did not sum it exactly.
- One `sleep 100` was refused by the harness.

**4. Two measurable improvements**
- **Polling replies.** The ~30 poll calls are about 30 model replies. Each one re-read cache averaging 178k tokens (25.09M ÷ 141 replies), so roughly 5M of the 25M cache-read tokens went on waiting. One background wait that notifies on exit would remove most of them and also shorten the 141-vs-50 model-call overrun.
- **Whole-file reruns and memory.** The 953 s whole run, and the 3 runs killed after 2.5–10 min each, yielded the same failures that filtered runs of 100–240 s reproduced. The transcript shows the question folder `planes_since.json` at 251,721,077 bytes (243,779,209 as `.part` at 03:24). The folder was rebuilt at 03:20–03:25, with a 70 s check run. The only memory figures are the 1.57 GB RSS of a neighbour pytest and 16,087 MB total, so I cannot say what the killed run itself used. Running one whole file at a time, after targeted runs have passed, would avoid the kills and the lost minutes. I do not judge the design.

No opinion given on whether the code is right.

**Foot (run-0226.json, my figures)**
- Tool calls: 3 used before this hand-back (4 with it), limit 8.
- Model calls: about 5, limit 10.
- Tokens: not visible to me; I expect them under 90,000.
- Wall clock: not timed; I expect it under 600 s.
