# Performance auditor run 283 (Sonnet): the audit of scout run 282

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Performance auditor run 283 (Sonnet): the audit of scout run 282

## Run 282
Scout, Haiku (claude-haiku-5-5), tickets 32 and 20, locate only. It ended by handing back. Sources: `run-plans/run-0282.json`, the run 282 line in `agent-runs.jsonl`, and `transcripts/run-0282.jsonl.gz`, which I read in full.

1. Limits against measured (all under):
- Model replies: 8 unique message ids against 30. The transcript holds 36 assistant records, but they share 8 ids.
- Tool calls: 27 against 30, and 28 if the SubagentHandback is counted. By name: Read 13, Grep 12, Glob 2, handback 1.
- Tokens: the harness total on the line is 95,038 against 250,000. The transcript's four figures are fresh input 16, cache written 82,046, cache read 380,100 and output 24,464. Input is 462,162 and the sum is 486,626, which is 5.1 times the harness total. The line's own split matches the transcript.
- Wall clock: 105.938 s against 900 s. The first and last transcript stamps (03:54:28.316 and 03:56:14.254) agree with the line's 105,938 ms.
- Sub agents: 0 against 0. Concurrent workers: 1 against 1. Retries: 0 against 0, with no repeated call in the transcript. Graph writes: 0 against 0, since every tool used was Read, Grep or Glob.

2. Record checks:
- The plan was in git before the run. Commit fc0dc00 is stamped 03:54:11 and the first transcript line is 03:54:28.
- The line's counts equal the transcript's: 8 replies, 27 tool calls, the token split, and 0 sub agents.
- The report is not the hand-back byte for byte. The hand-back is 14,361 characters and `scout-20261124/SCOUT_RUN_282_TICKETS_32_20.md` is 14,585. The hand-back sits inside the file, which carries 224 extra characters. I did not locate them. Commit 95532e5 holds the report.

3. Where the spend went. Tool results total 100,940 characters. Calls split 12 Grep to 13 Read, with 2 Glob. The largest results:
- `ROOT_GAMEPLAN_DECISIONS.md`, a range of lines 7090 to 7304: 23,928 characters (23.7%).
- `agent-runs.jsonl`, a range of lines 81 to 103: 18,375 characters.
- One Grep over the whole `/home/user/markets-data` tree for "15 questions|fifteen questions|fresh agent|two tests|…": 11,312 characters.
- `BRIEF_STANDING_20261124.md`, read whole: 10,068 characters.
- `agent-runs.jsonl`, a range of lines 113 to 116: 6,093 characters.
- Also read in ranges: `AGENT_BUILD_CHECKLIST`, `MISSING_PIECES`, `NEXT_SESSION_START` and the plan file. Read whole: `06-the-hybrid-session-start.md`, run-0282.json and the two ticket files.

4. One measurable improvement. The two `agent-runs.jsonl` reads cost 24,468 characters, 24.2% of all results, and each line there is about 800 characters. Reading by line range pulls whole lines. A Grep for the one run number wanted would return only those lines. Because results stay in the context and are re-read on later replies, cutting them also lowers the 380,100 cache-read tokens. I have no per-reply figure for how much it would save.

## Foot: my figures against run-0283.json
- Tool calls: 3 of 8, including this hand-back.
- Model calls: about 4 of 10.
- Tokens: not metered to me, and well under 90,000 by my own count.
- Wall clock: well under 600 s. I have no timer reading.
- Sub agents: 0.
- Files written: none.
