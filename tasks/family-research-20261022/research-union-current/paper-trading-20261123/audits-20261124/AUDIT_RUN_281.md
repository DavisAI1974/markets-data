# Performance auditor run 281 (Sonnet): the audit of the later parts of builder run 234

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Performance auditor run 281 (Sonnet): the audit of the later parts of builder run 234

## Run 234
Builder, claude-sonnet-5-5 (the only model on any assistant line), group G05, tickets 37 and 25. It ended on its fourth SubagentHandback call, the third one the harness delivered. Read from `transcripts/run-0234.jsonl.gz` (183 lines, read whole), `agent-runs.jsonl` (2 lines with `"run": 234`), `run-plans/run-0234.json` and `builder-20261124/BUILDER_RUN_234_TICKET_37.md`. All figures come from reading those files with python and jq over the transcript. Replies are counted once per `message.id`. Tool calls are counted by `tool_use` name, the hand-back apart. Seconds are differences of the line timestamps. Lines 1 to 66 (the part already audited) are used only as the remainder against the whole.

### 1. The later parts alone (lines 67 to 183)
- Model replies: 42 (unique message ids).
- Tool calls: 37 Bash and 0 of any other name. Three more calls are SubagentHandback (lines 147, 172, 182).
- Tokens, the four figures from the usage records:
  - fresh input 86;
  - cache written 647,984;
  - cache read 3,612,010;
  - output 27,448.
  - Together 4,287,528.
  - Cache read is 84.8% of the three input figures, 85,999 per reply.
  - Cache written is 647,984 in the later parts against 56,206 in lines 1 to 66.
- Wall clock: line 67 (the main session's message, 753 s after the first line) to line 182 (the last hand-back, 3,930 s) is 3,177 s.
  - Before line 67 the run sat idle from the first hand-back (line 65, 276 s) for 477 s until the message came. That is not counted in the 3,177 s.
- Largest tool result in the later parts: line 155, Bash, 22,477 characters. It is the script printing the sha contexts of the builders' outcome texts in the real record.

The whole run against each limit of `run-plans/run-0234.json`:

| Limit | Plan | Reached | Over / under |
|---|---|---|---|
| max_model_calls | 50 | 62 (line: `model_replies` 62) | over by 12 |
| max_tool_calls | 45 | 56 Bash (the line's `tool_calls` 56; 4 SubagentHandback apart) | over by 11 |
| max_tokens | 350,000 (harness total) | `tokens_reported` 153,611 | under by 196,389 |
| max_tokens, transcript | 350,000 | fresh 126 + cache written 704,190 + cache read 4,550,022 + output 42,605 = 5,296,943 | over by 4,946,943, if the transcript sum is set against the figure |
| max_wall_clock_s | 2,400 | 3,929.967 s (02:43:25.513 to 03:48:55.480) | over by 1,529.967 s |
| max_sub_agents | 0 | 0 (no Agent or Task call in the transcript) | equal |
| max_concurrent_workers | 1 | the run itself had two background pytest runs going from line 122 on | see section 2 |
| max_retries | 0 | not counted by me | from the record alone |
| max_graph_writes | 0 | the line says the real graph was not ingested | from the record alone, not traced call by call |

- The two token figures are separate. Which one the plan's 350,000 means is the plan's own wording: "the harness's total ... the transcript's sum is recorded beside it".
- The plan was in git before the first timestamp. `git log --diff-filter=A` gives 037b8eff at 02:42:32Z, and the first transcript line is 02:43:25.5Z.

### 2. Where the time of the later parts went (3,177 s)
Waits of 40 s or more, by transcript line, sum to 2,859 s (90%).
- Targeted runs (`-k`):
  - line 87 to 88: 73 s (pytest says 70.8 s, 1 test);
  - line 90 to 91, then waits at 93 to 99: 104.7 s and 76.0 s, 1 test each;
  - line 107 to 110: 396 s, two variants, pytest 171.5 s (7 tests) and 215.4 s (7 tests);
  - line 134 to 135: 61 s.
  - Sum 638 s of pytest-reported time for these runs, plus the 61 s call.
- Whole-file `test_ingest_artifacts.py` plus `test_stage5a_context.py` (the two launched in one command):
  - Copy 1: launched line 116 (1,486 s, background `bn5buxwib`). The wait loop at line 118 ended after 600 s with "did not complete within its 600s timeout and was moved to the background". It gave no result, and the transcript never reads that copy's result.
  - Copy 2: launched line 122 (2,093 s, background `b0dlbyqvn`), the same two files with the same `--basetemp`, 607 s after copy 1. The wait at line 124 ran 591 s and also moved to the background without a result. The wait at line 129 ran 286 s and returned the result (line 130, 2,978 s).
  - Copy 2's pytest-reported times are 665.18 s (0:11:05; 2 failed, 27 passed) and 212.79 s (18 passed, 2 xfailed). Together 878 s, against 885 s elapsed from launch to result.
  - From the launch of copy 1 to the result of copy 2 is 1,492 s.
  - A `pgrep -f pytest` at line 126 returned 13 processes. Whose they are is not in the record.
- Last whole run of `test_ingest_artifacts.py`: launched at line 163, awaited line 165 to 166 (331 s). pytest says 30 passed in 332.01 s (0:05:32).
- All pytest-reported times in the later parts add up to 665 + 332 + 213 + 638, plus the 61 s call, about 1,909 s (60% of 3,177 s).
- Model time between a tool result and the next reply is mostly 1 to 20 s per reply. The largest are 20 s (line 156, 3,354 output tokens) and 18 s (line 80).

The refused hand-back, by the transcript:
- The second hand-back (line 147) was delivered ("Report delivered to your caller").
- The third SubagentHandback call (line 172, ts 3,525 s, 1,618 output tokens) was refused at line 173: "Nothing was sent: an earlier report of yours was already delivered ... Stop now."
  - The run's own texts call this one its third hand-back, so the call that was refused is the run's third, not its second. I counted it so.
- The run then went on, with 4 replies until the last words were delivered at line 183 (ts 3,930 s):
  - line 174: a text reply, 1,522 output tokens, the report as plain text, which does not arrive;
  - line 177: a text reply, 297 output tokens;
  - line 180: one Bash call, 133 output tokens;
  - line 182: the re-sent hand-back, 1,748 output tokens, delivered.
- Seconds from the refusal to delivery: 405 s.
  - 354 s of that is the idle stretch from line 174 (3,534 s) to line 175 (3,888 s), a background-task notification that the wait loop `bsdzunwxq` was killed.
  - 25 s is the wait for the coordinator's message (line 177 to 178), and about 26 s is the rest.
- Replies after the refusal: 4, of which 3 are not the final re-send. The refused reply is a fifth. Output tokens from the refusal on: 1,618 + 1,522 + 297 + 133 + 1,748 = 5,318.

### 3. The line against the transcript; the report in git
- The newest line (the second of 2, ended 03:48:55.480) equals the whole transcript on every figure compared:
  - 62 replies (62 unique message ids);
  - 56 tool calls (56 Bash);
  - fresh 126, cache written 704,190, cache read 4,550,022, output 42,605;
  - `input_tokens` 5,254,338, which is the sum of the first three;
  - wall 3,929,967 ms, equal to the first-to-last line difference;
  - `hand_backs` 4, equal to the four SubagentHandback calls. Only three of those were delivered; the line's outcome text describes the third, delivered hand-back (5a7c3dd, tip 734d2dc).
- The line's `code_commit` is still e12d2d1, carried from the first line. The line marks it itself ("carried_from_earlier_lines").
- The first line (hand-back 1) also matches lines 1 to 66: 20 replies, 19 Bash, 40 / 56,206 / 938,012 / 15,157.
- The report `builder-20261124/BUILDER_RUN_234_TICKET_37.md` holds each of the four hand-back texts word for word.
  - A string match of the `message` input of the SubagentHandback calls at lines 65, 147, 172 and 182 against the file gave true for all four.
  - Their lengths are 637, 720, 622 and 637 words, against the brief's 500-word ceiling.
  - The file has five headings that begin "# Builder run 234": an overall title plus the four texts. The text of line 172 is in the file and never reached the caller; the one of line 182 repeats it.
- Markets `5a7c3dd` exists (full sha 5a7c3ddd6ac2eb2a72825bc7d7b92664eb23e38d, committed 03:41:54Z, subject "PROPOSED, NOT YET READ BY THE REVIEWER: ticket 25: step (b) credits a builder's run with a commit only whe..."). Its merge 734d2dc is at 03:41:57Z. The commits of ticket 25 points 3 and 4 I did not look up.

### 4. Measurable improvements
1. Wait on the one running check; do not launch a second copy.
   - Evidence: copy 1 (line 116) and copy 2 (line 122) of the two whole files ran for a 1,492 s window. Two foreground wait loops of 600 s and 591 s returned no result.
   - Copy 2 took 665 s for `test_ingest_artifacts.py` while the later run alone took 332 s.
   - What the record does not show is why copy 2 was started, or whether copy 1 was still running when it was.
   - Inference: if copy 1's own result had been awaited at the solo times (332 + 213 s), it would have been in hand about 950 s earlier.
   - Smallest missing observation: the end time of the bn5buxwib task.
   - Expected direction: wall down, CPU down (one fewer copy of 878 s), tool calls and replies down by the wait loops.
2. Do not chain waits for a background command.
   - Evidence: of the 37 Bash calls of the later parts, 9 only wait or look at a wait: lines 93, 95, 98, 109, 118, 124, 126, 129, 165. Line 93 is a `sleep 100` that the harness blocked (line 94).
   - The run is over its tool-call limit by 11 and its model-call limit by 12. Each wait is a reply.
   - A command run with `run_in_background` sends a notification when it ends; the transcript shows that for the notification at line 175.
   - Expected direction: tool calls and replies down, and the cache written down. The later parts wrote 647,984 cache tokens against 56,206 in the first part; I believe it comes from the long waits (inference, not measured).
   - Smallest missing observation: `cache_creation_input_tokens` per reply after each wait of 300 s or more.

### Other
- Before the next `-k` run: the runs of 1 test took 71, 105 and 76 s, while 30 tests took 332 s. That leaves a fixed cost per pytest process near 70 s. I would measure it with `--durations`, which I did not run. It is a measurement, not a recommendation.
- Nothing in this block says the code change is right.

Foot, my own figures against `run-plans/run-0281.json` (8 tool calls, 10 model calls, 90,000 tokens, 600 seconds):
- Tool calls: 7 (1 Read and 6 Bash), the hand-back apart. Under by 1.
- Model replies: 7, the hand-back one included. Under by 3.
- Tokens: no harness total is available to me; I read no usage record of my own. Not measured.
- Wall clock: not measured by me; I read no clock of my own. Not measured.

