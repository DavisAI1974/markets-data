# Performance auditor run 275 (Sonnet): the consolidation readers, runs 256 to 265, each its own block

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Performance auditor run 275

Sources. Transcripts: SUB/agent-<id>.jsonl, with SUB = /root/.claude/projects/-home-user/817e7d07-c01c-591f-88d1-fe3dfacc7632/subagents. Lines: the newest line for each run in PAPER/agent-runs.jsonl. Plans: PAPER/run-plans/run-0256.json to run-0265.json. Reports: PAPER/builder-20261124/consolidation-readers-20261129/READER_RUN_NNN.md. Outputs: /home/user/tmp-pytest/consol-run/out/. Everything below is from `jq`, `wc -l`, `awk`, `find` and `ls` only.

Facts that hold for all ten runs:
- All ten plans are in one commit, `b63b106d`, dated 2026-11-29T03:27:29Z. The first transcript timestamps are 03:28:01.58 to 03:28:01.85, so every plan was in git about 32 s before its run began.
- Every plan has the same limits: max_model_calls 20, max_tool_calls 16, max_tokens 180,000, max_wall_clock_s 1,500, max_sub_agents 0, max_concurrent_workers 1, max_retries 0, max_graph_writes 0.
- Every run's model is claude-sonnet-5-5.
- No item in any transcript is named advisor. There is no `server_tool_use` item in any of the ten; every item is a `tool_use`. Advisor count: 0 in each run.
- Sub-agents: 0 in each run. Graph writes: none seen. No transcript item names a graph write.
- Each transcript holds one `SubagentHandback` call, which the run's line does not count.
- Each run's line matches its transcript on:
  - the four token figures and the model replies;
  - tool_calls (the transcript's tool_use count minus the hand-back);
  - wall_clock_ms (last timestamp minus first);
  - hand_backs 1 and sub_agent_calls 0.
- Retries: every run had one failed Read of its brief file (a 378-character error) before the reads that worked. Run 256 had two. This is against max_retries 0. I did not open the error text.
- Read coverage was measured from the line numbers in each successful Read result. Only Reads with a result of 3,000 characters or more and no error were counted. No result carried a truncation marker. All results were 5,293 characters or more, except run 256's 0022-p4of4 result (16,807).
- "Last line read" is one more than `wc -l` in every case. I take that to mean the file's last line has no trailing newline.
- Nothing is averaged or totalled across runs.
- The out folder holds 26 output files from the 19 readers. Runs 266 to 274 are not audited here.
- Files in markets-data newer than the plans: `TICKET_RUNS.json` in tickets-44-20261124 and `ROOT_GAMEPLAN_DECISIONS.md`. No reader Bash or Write command names either path, so they are not these runs' writes. The writer is not identified.
- Seconds per pair is wall clock divided by the pairs in the run's ASSIGNMENT.json entry.

## Run 256
Agent aa6130487f6340fc9. Files: brief-0024-p2of3 (2,938 lines) and brief-0022-p4of4 (179 lines). 508 pairs given.
(1) Limits against figures reached:

| Limit | Plan | Reached |
|---|---|---|
| Model calls | 20 | 11 |
| Tool calls | 16 | 11 (12 transcript tool_use items including the hand-back) |
| Tokens | 180,000 | harness 177,649 (under) |
| Wall clock | 1,500 s | 34.4 s |
| Sub-agents | 0 | 0 |
| Retries | 0 | 2 failed Reads (see above) |
| Graph writes | 0 | none seen |

- Transcript tokens: fresh 22, cache write 169,453, cache read 820,764, output 3,432.
- Plan in git before the first timestamp: yes.
(2) The line matches the transcript. It states 508 pairs, 0 returned for each file. It says "0 pairs returned" for both files, and the report says the same. The report states no tool count.
- Transcript Read calls: 10. They are one Read of reader-256.txt, 2 errors and 7 results of 3,000 characters or more.
- Coverage of the brief files:
  - brief-0022-p4of4: lines 1-180 in one Read. Not read: none.
  - brief-0024-p2of3: lines 1-300, 300-839, 839-1378, 1378-1917, 1918-2457 and 2458-2939. Not read: none, with 1-line overlaps.
- The report claims "Both brief files are read to the last line". The transcript agrees.
- Output pair counts: pairs-0024-p2.json has 0 and pairs-0022-p4.json has 0. This matches the report (0 and 0).
- Writes: one Bash call created the two files in `/home/user/tmp-pytest/consol-run/out` and ran an inline `python3 -I -c` check. Nothing outside out was written.
(3) Spend:
- Cache-read share of input is 82.9%, and cache read per reply is 74,614.
- Tool calls per reply: 11 over 11 replies, plus the hand-back. By kind: Read 10, Bash 1.
- Largest tool result: Read of brief-0024-p2of3.txt, 56,287 characters.
- Checks and write were in the same Bash call. There were no commits.
Harness 177,649 is under 180,000. Time: 34.4 s over 508 pairs is 0.068 s per pair.

## Run 257
Agent a6704d4221350d18e. File: brief-0018-p1of2 (2,687 lines). 530 pairs given.
(1) Limits against figures reached:

| Limit | Plan | Reached |
|---|---|---|
| Model calls | 20 | 8 |
| Tool calls | 16 | 7 |
| Tokens | 180,000 | harness 173,301 (under) |
| Wall clock | 1,500 s | 46.0 s |
| Sub-agents | 0 | 0 |
| Retries | 0 | 1 failed Read |
| Graph writes | 0 | none seen |

- Transcript tokens: fresh 16, cache write 165,282, cache read 556,267, output 4,830.
- Plan in git before the first timestamp: yes.
(2) The line matches the transcript. It states 530 pairs and 3 returned, and the report says 3. The report states no tool count.
- Transcript Reads: 6. They are one reader file, 1 error and 4 results of 3,000 characters or more.
- Coverage of brief-0018-p1of2: lines 1-700, 701-1400, 1401-2100 and 2101-2688. Not read: none.
- The report claims "I read all 530 pairs in the one brief file, to the last line". The transcript agrees.
- Output pair count: pairs-0018-p1.json has 3. This matches the report.
- Writes: a Bash call wrote `/tmp/claude-0/-home-user/817e7d07-c01c-591f-88d1-fe3dfacc7632/scratchpad/mk.py`, a main-session scratchpad file shared with run 260, which used the same file name `mk.py` and was running at the same time. It then wrote the out file. Nothing else was written outside out.
(3) Spend:
- Cache-read share is 77.1%, and cache read per reply is 69,533.
- Tool calls per reply: 7 over 8 replies. By kind: Read 6, Bash 1.
- Largest tool result: Read of brief-0018-p1of2.txt, 77,954 characters.
- Check and write were in one Bash call. No commits.
Harness 173,301 is under 180,000. Time: 46.0 s over 530 pairs is 0.087 s per pair.

## Run 258
Agent a882d5c391e756adc. File: brief-0024-p1of3 (2,961 lines). 534 pairs given.
(1) Limits against figures reached:

| Limit | Plan | Reached |
|---|---|---|
| Model calls | 20 | 10 |
| Tool calls | 16 | 9 |
| Tokens | 180,000 | harness 176,442 (under) |
| Wall clock | 1,500 s | 39.1 s |
| Sub-agents | 0 | 0 |
| Retries | 0 | 1 failed Read |
| Graph writes | 0 | none seen |

- Transcript tokens: fresh 20, cache write 168,271, cache read 889,627, output 3,608.
- Plan in git before the first timestamp: yes.
(2) The line matches the transcript. It states 534 pairs and 0 returned. The report states 0, and that it read every line "in 5 reads". The transcript has 5 successful brief Reads plus 1 error.
- Transcript Reads: 7 (one reader file, 1 error, 5 good).
- Coverage of brief-0024-p1of3: lines 1-700, 701-1400, 1401-2100, 2101-2800 and 2801-2962. Not read: none.
- Output pair count: pairs-0024-p1.json has 0. This matches the report.
- Writes: a Write tool call to out/pairs-0024-p1.json, and a Bash check that only read. Nothing outside out.
(3) Spend:
- Cache-read share is 84.1%, and cache read per reply is 88,962.
- Tool calls per reply: 9 over 10 replies. By kind: Read 7, Write 1, Bash 1.
- Largest tool result: Read of brief-0024-p1of3.txt, 72,389 characters.
- The Bash check ran after the Write, in a separate call. No commits.
Harness 176,442 is under 180,000. Time: 39.1 s over 534 pairs is 0.073 s per pair.

## Run 259
Agent a3037e38ebded59c1. File: brief-0023-p1of2 (2,990 lines). 590 pairs given.
(1) Limits against figures reached:

| Limit | Plan | Reached |
|---|---|---|
| Model calls | 20 | 9 |
| Tool calls | 16 | 8 |
| Tokens | 180,000 | harness 173,762 (under) |
| Wall clock | 1,500 s | 51.6 s |
| Sub-agents | 0 | 0 |
| Retries | 0 | 1 failed Read |
| Graph writes | 0 | none seen |

- Transcript tokens: fresh 18, cache write 165,776, cache read 701,539, output 5,966.
- Plan in git before the first timestamp: yes.
(2) The line matches the transcript. It states 590 pairs and 2 returned. The report states 590 held (100 + 397 + 93) and 2 returned. The report states no tool count and no "read every line" sentence in the part I read (its first 1,800 characters).
- Transcript Reads: 7 (one reader file, 1 error, 5 good).
- Coverage of brief-0023-p1of2: lines 1-700, 701-1400, 1401-2100, 2101-2800 and 2801-2991. Not read: none.
- Output pair count: pairs-0023-p1.json has 2. This matches the report.
- Writes: one Bash heredoc to out/pairs-0023-p1.json and a check that only read. Nothing outside out.
(3) Spend:
- Cache-read share is 80.9%, and cache read per reply is 77,948.
- Tool calls per reply: 8 over 9 replies. By kind: Read 7, Bash 1.
- Largest tool result: Read of brief-0023-p1of2.txt, 70,154 characters.
- Check and write were in the same Bash call. No commits.
Harness 173,762 is under 180,000. Time: 51.6 s over 590 pairs is 0.087 s per pair.

## Run 260
Agent a368960d6201125d7. File: brief-0074-p1of2 (3,127 lines). 602 pairs given.
(1) Limits against figures reached:

| Limit | Plan | Reached |
|---|---|---|
| Model calls | 20 | 9 |
| Tool calls | 16 | 8 |
| Tokens | 180,000 | harness 177,433 (under) |
| Wall clock | 1,500 s | 90.8 s |
| Sub-agents | 0 | 0 |
| Retries | 0 | 1 failed Read |
| Graph writes | 0 | none seen |

- Transcript tokens: fresh 18, cache write 169,185, cache read 695,178, output 10,591.
- Plan in git before the first timestamp: yes.
(2) The line matches the transcript. It states 602 pairs and 11 returned, and the report says 11. The report says "five Read calls". The transcript has 5 successful brief Reads, plus 1 error and 1 reader-file Read, which makes 7 Read calls in all.
- Coverage of brief-0074-p1of2: lines 1-700, 701-1400, 1401-2100, 2101-2800 and 2801-3128. Not read: none.
- Output pair count: pairs-0074-p1.json has 11. This matches the report.
- Writes: a Bash call wrote `/tmp/claude-0/-home-user/817e7d07-c01c-591f-88d1-fe3dfacc7632/scratchpad/mk.py`, which is run 257's file name in the same shared scratchpad. It then wrote the out file. Nothing else was written outside out.
(3) Spend:
- Cache-read share is 80.4%, and cache read per reply is 77,242.
- Tool calls per reply: 8 over 9 replies. By kind: Read 7, Bash 1.
- Largest tool result: Read of brief-0074-p1of2.txt, 73,042 characters.
- Check and write were in the same Bash call. No commits.
Harness 177,433 is under 180,000. Time: 90.8 s over 602 pairs is 0.151 s per pair.

## Run 261
Agent ab2f53302366d75a3. File: brief-0022-p3of4 (2,924 lines). 501 pairs given.
(1) Limits against figures reached:

| Limit | Plan | Reached |
|---|---|---|
| Model calls | 20 | 9 |
| Tool calls | 16 | 8 |
| Tokens | 180,000 | harness 172,000 (under) |
| Wall clock | 1,500 s | 85.3 s |
| Sub-agents | 0 | 0 |
| Retries | 0 | 1 failed Read |
| Graph writes | 0 | none seen |

- Transcript tokens: fresh 18, cache write 163,774, cache read 696,061, output 10,372.
- Plan in git before the first timestamp: yes.
(2) The line matches the transcript. It states 501 pairs and 11 returned, and the report lists 11. The report says "read whole in 4 Read calls". The transcript has 5 successful brief Reads (1-700, 701-1400, 1401-2100, 2101-2800, 2801-2925), plus 1 error. The stated count of 4 differs from the 5.
- Coverage of brief-0022-p3of4: lines 1-2925. Not read: none.
- Output pair count: pairs-0022-p3.json has 11. This matches the report.
- Writes: a Bash call wrote `/tmp/claude-0/-home-user/817e7d07-c01c-591f-88d1-fe3dfacc7632/scratchpad/mk261.py` (its own file), then the out file. Nothing else outside out.
(3) Spend:
- Cache-read share is 81.0%, and cache read per reply is 77,340.
- Tool calls per reply: 8 over 9 replies. By kind: Read 7, Bash 1.
- Largest tool result: Read of brief-0022-p3of4.txt, 73,398 characters.
- Check and write were in the same Bash call. No commits.
Harness 172,000 is under 180,000. Time: 85.3 s over 501 pairs is 0.170 s per pair.

## Run 262
Agent a312b168abeddedf5. File: brief-0021-p1of2 (2,917 lines). 576 pairs given.
(1) Limits against figures reached:

| Limit | Plan | Reached |
|---|---|---|
| Model calls | 20 | 9 |
| Tool calls | 16 | 8 |
| Tokens | 180,000 | harness 178,492 (under) |
| Wall clock | 1,500 s | 73.5 s |
| Sub-agents | 0 | 0 |
| Retries | 0 | 1 failed Read |
| Graph writes | 0 | none seen |

- Transcript tokens: fresh 18, cache write 170,336, cache read 721,610, output 8,527.
- Plan in git before the first timestamp: yes.
(2) The line matches the transcript. It states 576 pairs and 6 returned, and the report says 6. The report says "I read every line of the brief". It states no tool count.
- Transcript Reads: 7 (one reader file, 1 error, 5 good).
- Coverage of brief-0021-p1of2: lines 1-700, 701-1400, 1401-2100, 2101-2800 and 2801-2918. Not read: none.
- Output pair count: pairs-0021-p1.json has 6. This matches the report.
- Writes: one Bash heredoc to the out file and a check that only read. Nothing outside out.
(3) Spend:
- Cache-read share is 80.9%, and cache read per reply is 80,178.
- Tool calls per reply: 8 over 9 replies. By kind: Read 7, Bash 1.
- Largest tool result: Read of brief-0021-p1of2.txt, 72,341 characters.
- Check and write were in the same Bash call. No commits.
Harness 178,492 is under 180,000. Time: 73.5 s over 576 pairs is 0.128 s per pair.

## Run 263
Agent ad73f5b46b3f66318. File: brief-0022-p2of4 (2,852 lines). 563 pairs given.
(1) Limits against figures reached:

| Limit | Plan | Reached |
|---|---|---|
| Model calls | 20 | 9 |
| Tool calls | 16 | 8 |
| Tokens | 180,000 | harness 172,922 (under) |
| Wall clock | 1,500 s | 44.5 s |
| Sub-agents | 0 | 0 |
| Retries | 0 | 1 failed Read |
| Graph writes | 0 | none seen |

- Transcript tokens: fresh 18, cache write 164,832, cache read 709,639, output 4,578.
- Plan in git before the first timestamp: yes.
(2) The line matches the transcript. It states 563 pairs and 0 returned, and the report says 0. The report says "I read all of them, to the last line". It states no tool count.
- Transcript Reads: 7 (one reader file, 1 error, 5 good).
- Coverage of brief-0022-p2of4: lines 1-700, 701-1400, 1401-2100, 2101-2800 and 2801-2853. Not read: none.
- Output pair count: pairs-0022-p2.json has 0. This matches the report.
- Writes: one Bash call wrote `{"pairs": []}` to the out file and ran an inline `python3 -I -c` check. Nothing outside out.
(3) Spend:
- Cache-read share is 81.1%, and cache read per reply is 78,848.
- Tool calls per reply: 8 over 9 replies. By kind: Read 7, Bash 1.
- Largest tool result: Read of brief-0022-p2of4.txt, 75,527 characters.
- Check and write were in the same Bash call. No commits.
Harness 172,922 is under 180,000. Time: 44.5 s over 563 pairs is 0.079 s per pair.

## Run 264
Agent a9c9c6956f7ed2f6a. File: brief-0073-p2of3 (3,134 lines). 562 pairs given.
(1) Limits against figures reached:

| Limit | Plan | Reached |
|---|---|---|
| Model calls | 20 | 10 |
| Tool calls | 16 | 9 |
| Tokens | 180,000 | harness 173,678 (under) |
| Wall clock | 1,500 s | 107.2 s |
| Sub-agents | 0 | 0 |
| Retries | 0 | 1 failed Read |
| Graph writes | 0 | none seen |

- Transcript tokens: fresh 20, cache write 165,478, cache read 776,276, output 12,434.
- Plan in git before the first timestamp: yes.
(2) The line matches the transcript. It states 562 pairs and 5 returned, and the report says 5. The report says "I read all 3,134 lines", which matches `wc -l`. It states no tool count.
- Transcript Reads: 7 (one reader file, 1 error, 5 good).
- Coverage of brief-0073-p2of3: lines 1-700, 700-1399, 1400-2099, 2100-2799 and 2800-3135. Not read: none, with 1-line overlaps.
- Output pair count: pairs-0073-p2.json has 5. This matches the report.
- Writes: Bash 1 was a read-only `wc -l` and `grep -c`. Bash 2 was a heredoc to the out file plus a check. Nothing outside out.
(3) Spend:
- Cache-read share is 82.4%, and cache read per reply is 77,627.
- Tool calls per reply: 9 over 10 replies. By kind: Read 7, Bash 2.
- Largest tool result: Read of brief-0073-p2of3.txt, 74,256 characters.
- Check and write were in the same Bash call. No commits.
Harness 173,678 is under 180,000. Time: 107.2 s over 562 pairs is 0.191 s per pair.

## Run 265
Agent a52d41294d5171a10. File: brief-0022-p1of4 (2,792 lines). 551 pairs given.
(1) Limits against figures reached:

| Limit | Plan | Reached |
|---|---|---|
| Model calls | 20 | 8 |
| Tool calls | 16 | 7 |
| Tokens | 180,000 | harness 181,006 (over by 1,006) |
| Wall clock | 1,500 s | 82.0 s |
| Sub-agents | 0 | 0 |
| Retries | 0 | 1 failed Read |
| Graph writes | 0 | none seen |

- Transcript tokens: fresh 16, cache write 172,769, cache read 565,100, output 10,066.
- Plan in git before the first timestamp: yes.
(2) The line matches the transcript. It states 551 pairs and 8 returned, and the report lists 8. The report says "I read every line of the file". It states no tool count.
- Transcript Reads: 6 (one reader file, 1 error, 4 good).
- Coverage of brief-0022-p1of4: lines 1-700, 701-1400, 1401-2100 and 2101-2793. Not read: none.
- Output pair count: pairs-0022-p1.json has 8. This matches the report.
- Writes: a Bash call wrote `/tmp/claude-0/-home-user/817e7d07-c01c-591f-88d1-fe3dfacc7632/scratchpad/mk265.py` (its own file), then the out file. Nothing else outside out.
(3) Spend:
- Cache-read share is 76.6%, and cache read per reply is 70,637.
- Tool calls per reply: 7 over 8 replies. By kind: Read 6, Bash 1.
- Largest tool result: Read of brief-0022-p1of4.txt, 74,941 characters.
- Check and write were in the same Bash call. No commits.
Harness 181,006 passes the plan's 180,000 by 1,006. This is the only run of the ten over it. Time: 82.0 s over 551 pairs is 0.149 s per pair.

Harness totals against the 180,000 plan: 256: 177,649 (under); 257: 173,301 (under); 258: 176,442 (under); 259: 173,762 (under); 260: 177,433 (under); 261: 172,000 (under); 262: 178,492 (under); 263: 172,922 (under); 264: 173,678 (under); 265: 181,006 (over by 1,006).

Summary of the line-coverage check: all ten runs' successful Reads covered every line of every brief file given to them (eleven files in all, since 256 had two). No lines are unread. Differences between a report and its transcript: run 261 says 4 Read calls where the transcript has 5 good ones, and run 260 says "five Read calls" where the transcript has 7 Read calls in all (5 good brief Reads, 1 error, 1 reader file). Run 258's "5 reads" matches its 5 good Reads. The pair counts in all ten reports match the output files, and every output file passes `jq '.pairs|length'`. Seconds per pair given to files range from 0.068 (run 256) to 0.191 (run 264).
