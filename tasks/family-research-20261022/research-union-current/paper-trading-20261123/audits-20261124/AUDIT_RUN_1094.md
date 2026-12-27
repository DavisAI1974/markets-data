# Performance auditor run 1094

Audited: scout runs 1084, 1085, 1086, 1087, 1088, 1089 (all claude-haiku-5-5, each ended with one hand-back), each checked against its transcript. Inspection commands only.

Common to the six blocks, checked run by run:
- The plans were committed at markets-data `dc1957f9` (2026-12-27T05:16:16+00:00).
- Every kept transcript matches the sha256 in its `.json` and is byte-equal to the session's own `agent-<id>.jsonl`.
- Short paths below: `PAPER` = `/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123`; `parts` = `/home/user/markets-data/tasks/family-research-20261022/research-union-current/the-real-time-calculations-s50/history-windows`.
- "Held" under (h) means the quoted segments stand in the window's text with runs of spaces made one. The script also accepted a segment when its quoted spans were all found and made up more than 60% of it.
- A "YES" under (i) is by this brief's wording (who or what calculates in real time, ROOT's job or role, a second ROOT). That wording is wider than the scout brief's (b), which asks about ROOT taking over a job, or its role in real time against its role in the build.

## Run 1084

(a) Limits (plan run-1084.json), each against the transcript:
- max_model_calls 60: 7.
- max_sub_agents 0: 0.
- max_concurrent_workers 1: 1.
- max_tool_calls 60: 8.
- max_tokens 3,000,000: 561,869 (input 14, cache write 125,821, cache read 398,959, output 37,075).
- max_wall_clock_s 2,400: 137.9 from the first user message (05:16:29.955Z to 05:18:47.875Z). The transcript's earliest stamp is 04:58:52.855Z (queued attachments), which gives 1,195.0.
- max_retries 0: 0.
- max_graph_writes 0: 0 (no writing tool called).

The plan was committed 13.955 s before the first user message and after the queued attachments' stamps. The line's figures (replies, calls, token split, sum, wall clock) are the transcript's.

(b) Read 7, SubagentHandback 1. No other tool.

(c) The brief, the head, `parts/part-01.md` and `part-02.md`. None is a closed path.

(d) The report was written once (1 reply holds the first line). The kept file below its added head equals the hand-back, apart from one final newline.

(e) Byte-equal: yes.

(f) part-01 (479 lines) and part-02 (471) were returned whole. One extra Read asked for part-01's last line again. Largest result: 47,110 characters (part-02, first 250).

(g) Own windows 313 (W0001-W0313). Under (B) 87, under (C) 226. Both: none. Neither: none. Outside: none. The per-part figures it states (66/91, 21/135) match.

8 (B) entries give a line number that is not the window head's: W0210, W0211, W0213, W0214, W0215, W0216, W0217, W0218. The file names agree. W0210 says 148 where the head says 151. W0211 says 2344, W0213 5764, W0217 7196 and W0218 9170; those numbers stand inside the window's own text.

(h) 9 sampled, 9 held (1 of them a "same words as" entry). Not held: none.

(i) Sample of (C):
- W0004 | YES | "The calculation that everything else is built on, called ROOT, throws data away before anyone looks at it." (ACTION_PLAN_20261116.md:29; about ROOT's role in the build, not real time)
- W0044 | no
- W0073 | no
- W0101 | no
- W0126 | no
- W0142 | no
- W0157 | no
- W0181 | no
- W0199 | no
- W0223 | no
- W0238 | no
- W0253 | no
- W0268 | no
- W0283 | no
- W0298 | no
- W0313 | no

W0157 and W0181 name what a `root/` program is ("ROOT part 2 ..."). I read them as program labels.

(j) Gaps, its words: "None of the lines of part-01.md or part-02.md was left unread." It adds that W0027-W0028, W0163-W0164 and W0217-W0218 "were judged on their wording ... a reader may place differently".

Spend: 7 replies, cache read 71% of the sum, 8 calls (about 1 a reply). The last reply (the hand-back) wrote 26,580 output tokens.

## Run 1085

(a) Limits (plan run-1085.json):
- max_model_calls 60: 9.
- max_sub_agents 0: 0.
- max_concurrent_workers 1: 1.
- max_tool_calls 60: 9.
- max_tokens 3,000,000: 774,299 (input 18, cache write 118,909, cache read 573,011, output 82,361).
- max_wall_clock_s 2,400: 291.6.
- max_retries 0: 0.
- max_graph_writes 0: 0.

The plan was in git before the first stamp (05:19:45.190Z). The line's figures are the transcript's.

The line says "The hand-back in the main session's record equals the transcript's: False". The cause: the report was 51.1KB, and the harness delivered a 2KB preview with the whole text saved to a `tool-results` file. I found no tool call of the main session that opens that file. The kept file in git does hold the whole report (below).

(b) Read 8, SubagentHandback 1.

(c) The brief, the head, `parts/part-03.md`, `part-04.md`, `part-05.md`. No closed path.

(d) Written once. The kept file equals the hand-back, apart from one final newline.

(e) Byte-equal: yes.

(f) part-03 (597 lines), part-04 (15) and part-05 (330) were returned whole. Largest result: 30,066 characters.

(g) Own 313 (W0314-W0626). (B) 173, (C) 140. Both: none. Neither: none. Outside: none. W0480's pointer carries an added note about a wrapped line; the file and line agree.

(h) 18 sampled, 18 held. The script marked W0400 and W0447 as not held because the scout wrote "[cut by the window at start]" after a closing quote. With that label taken off, both stand in their windows (checked). Not held: none.

(i) Sample of (C):
- W0314 | no
- W0329 | no
- W0344 | no
- W0364 | no
- W0433 | no
- W0503 | no
- W0525 | no
- W0552 | no
- W0582 | no
- W0607 | no

(j) Gaps, its words: "None. Every line of part-03 (lines 1-597), part-04 (lines 1-16) and part-05 (lines 1-331) was read."

Spend: 9 replies, cache read 74% of the sum, 9 calls (1 a reply). The last reply wrote 58,954 output tokens.

## Run 1086

(a) Limits (plan run-1086.json):
- max_model_calls 60: 4.
- max_sub_agents 0: 0.
- max_concurrent_workers 1: 1.
- max_tool_calls 60: 6.
- max_tokens 3,000,000: 315,008 (input 8, cache write 116,550, cache read 160,537, output 37,913).
- max_wall_clock_s 2,400: 154.8.
- max_retries 0: 0.
- max_graph_writes 0: 0.

The plan was in git before the first stamp (05:20:38.713Z). The line's figures are the transcript's.

(b) Read 5, SubagentHandback 1.

(c) The brief, the head, `parts/part-06.md`, `part-07.md`. No closed path was opened as a file.

The two part files themselves hold text of closed trade days. 19 of this run's windows name 2023-10-18 or 2023-10-16, all of them `graph/nodes/CalcOutput.jsonl` lines (receipts: file names, sizes, row counts, hashes). The scout read them inside its parts, as its brief told it to read every line. The extract skipped closed days by file name, not by content.

(d) Written once. The kept file equals the hand-back, apart from one final newline.

(e) Byte-equal: yes.

(f) part-06 (188 lines) and part-07 (219) were returned whole. Largest result: 70,604 characters (part-07).

(g) Own 134 (W0627-W0760). (B) 47, (C) 87. Both: none. Neither: none. Outside: none.

(h) 5 sampled, 5 held.

(i) Sample of (C):
- W0628 | no
- W0644 | no
- W0659 | no
- W0674 | no
- W0689 | no
- W0704 | no

W0704 is a receipt line of trade day 2023-10-18. My sample script printed it whole, so file names, hashes and counts of that day were shown to me. No price or row of the day was in it and nothing of the day's files was opened.

(j) Gaps, its words: "None. ... Within windows W0691 to W0706 and W0753 to W0754 the text names trade day 2023-10-18". My count also finds a closed day named in W0675, W0677 and W0680, outside those ranges.

Spend: 4 replies, cache read 51% of the sum, 6 calls (1.5 a reply). The last reply wrote 32,938 output tokens.

## Run 1087

(a) Limits (plan run-1087.json):
- max_model_calls 60: 7.
- max_sub_agents 0: 0.
- max_concurrent_workers 1: 1.
- max_tool_calls 60: 7.
- max_tokens 3,000,000: 613,436 (input 14, cache write 133,169, cache read 417,828, output 62,425).
- max_wall_clock_s 2,400: 224.3.
- max_retries 0: 0.
- max_graph_writes 0: 0.

The plan was in git before the first stamp (05:20:49.026Z). The line's figures are the transcript's.

(b) Read 6, SubagentHandback 1.

(c) The brief, the head, `parts/part-08.md`, `part-09.md`. No closed path. 1 of its windows names a closed day.

(d) Written once. The kept file equals the hand-back, apart from one final newline.

(e) Byte-equal: yes.

(f) part-08 (231 lines) and part-09 (240) were returned whole. Two extra one-line Reads at the files' ends. Largest result: 70,764 characters.

(g) Own 157 (W0761-W0917). (B) 138, (C) 19. Both: none. Neither: none. Outside: none. The per-part figures it states (67/10, 71/9) match.

(h) 14 sampled, 14 held (1 "same words as").

(i) Sample of (C):
- W0770 | no
- W0892 | no

(j) Gaps, its words: "None. Every line of part-08.md (1 to 231, end confirmed at 232) and part-09.md (1 to 240, end confirmed at 241) was read."

Spend: 7 replies, cache read 68% of the sum, 7 calls (1 a reply). The last reply wrote 37,611 output tokens.

## Run 1088

(a) Limits (plan run-1088.json):
- max_model_calls 60: 9.
- max_sub_agents 0: 0.
- max_concurrent_workers 1: 1.
- max_tool_calls 60: 10.
- max_tokens 3,000,000: 811,538 (input 18, cache write 112,661, cache read 620,503, output 78,356).
- max_wall_clock_s 2,400: 262.5.
- max_retries 0: 0.
- max_graph_writes 0: 0.

The plan was in git before the first stamp (05:22:25.017Z). The line's figures are the transcript's.

The line says the hand-back in the main session's record does not equal the transcript's. The cause: the report was 75.9KB, delivered as a 2KB preview with the whole text saved to a `tool-results` file. I found no tool call of the main session that opens that file. The kept file holds the whole report.

(b) Read 9, SubagentHandback 1.

(c) The brief, the head, `parts/part-10.md`, `part-11.md`. No closed path. 1 of its windows names a closed day.

(d) Written once. The kept file equals the hand-back, apart from one final newline.

(e) Byte-equal: yes.

(f) part-10 (723 lines) and part-11 (441) were returned whole. One Read was sent past the end of part-10 (offset 725) and returned a warning only. Largest result: 34,515 characters.

(g) Own 387 (W0918-W1304). (B) 304, (C) 83. Both: none. Neither: none. Outside: none. A stray line "W1171 is C (see (C))." stands inside (B), and W1171 is listed under (C) only.

(h) 31 sampled, 31 held.

(i) Sample of (C):
- W0918 | no
- W0984 | no
- W1106 | no (borderline: "whether a row shows every forecast run as it arrives")
- W1142 | YES | "ROOT's for_calculations() passes only the four built trade days, and root/tape.py reads only Databento order-by-order files." (graph/reads/run-0594-...L5586-5763.json:1898; about what ROOT reads, a borderline case)
- W1236 | no
- W1257 | no

(j) Gaps: the hand-back has NO (E) section, though its brief asks for one. It ends at (D).

Spend: 9 replies, cache read 76% of the sum, 10 calls. The last reply wrote 59,485 output tokens.

## Run 1089

(a) Limits (plan run-1089.json):
- max_model_calls 60: 9.
- max_sub_agents 0: 0.
- max_concurrent_workers 1: 1.
- max_tool_calls 60: 11.
- max_tokens 3,000,000: 757,430 (input 18, cache write 115,556, cache read 599,002, output 42,854).
- max_wall_clock_s 2,400: 170.5.
- max_retries 0: 0.
- max_graph_writes 0: 0.

The plan was in git before the first stamp (05:23:56.657Z). The line's figures are the transcript's.

(b) Read 10, SubagentHandback 1.

(c) The brief, the head, `parts/part-12.md`, `part-13.md`. No closed path. No window of its parts names a closed day.

(d) Written once. The kept file equals the hand-back, apart from one final newline.

(e) Byte-equal: yes.

(f) part-12 (643 lines) and part-13 (422) were returned whole. One Read was sent past the end of part-12 (offset 750), and two short re-reads of file ends followed. Largest result: 42,367 characters.

(g) Own 353 (W1305-W1657). (B) 36, (C) 317. Both: none. Neither: none. Outside: none. All 36 under (B) are in part-12; all 140 windows of part-13 are under (C).

(h) 4 sampled, 4 held (1 "same words as").

(i) Sample of (C):
- W1305 | no
- W1326 | no
- W1349 | no
- W1380 | no
- W1397 | no
- W1412 | no
- W1427 | no
- W1442 | no
- W1460 | no
- W1475 | no
- W1491 | no
- W1506 | no
- W1521 | no
- W1536 | no
- W1551 | no
- W1566 | no
- W1581 | no
- W1596 | no
- W1611 | no
- W1626 | no
- W1641 | no
- W1656 | no

(j) Gaps, its words: "None. Every line of part-12.md (lines 1-644) and part-13.md (lines 1-423) was read." It adds that W1316 ends in a wrapped line "ra" with no words of (a), (b) or (c).

Spend: 9 replies, cache read 79% of the sum, 11 calls. Reply 8 wrote 16,633 output tokens with two Reads, and the last reply 16,383.

## Beyond the brief: a second look at (C)

I also searched every (C) window of each run for stronger phrases (real time, second or live ROOT, at the tick, as it arrives, goes or going live). I read a snippet of about 340 characters around the first hit in each, leaving out windows that name a closed day. This is not a whole read of those windows.

Hits per run: 1084 has 22, 1085 12, 1086 5, 1087 8, 1088 27, 1089 9. In the snippets read, none says who or what makes a calculation live. The hits are render "real timestamps", the phone page, recording "as it arrives", data collectors and page deploys.

Borderline, for the main session to read:
- W0187 (the guard applies to "a real-time run").
- W0195 (temperatures "each as it arrives"; "rt markets").
- W1106 to W1108 (a row showing every forecast run as it arrives).

"The complete history" stands on the extract. Its `parts/INDEX.json` lists files it skipped: 746 not text by ending, 494 under Markets `tasks/` or `artifacts/`, 2,030 closed, packed or the session's own, and 68 named for a closed day or this session's run. I did not audit the extract script.

## What changes how we work

1. When a report is too large to be delivered inline, the main session reads the saved file by parts or works from the kept transcript by script, and the run's line says which and names the size as the cause.
2. An extract made for agents skips or masks lines that name a closed trade day by their content, not only files named for one.
3. A scout takes each entry's file and line from the window's head line only.
4. A brief that asks for a gaps section says it is written even when the answer is "none".
5. The scout's brief and its auditor's brief give the "about it" test in the same words, mainly whether ROOT's role in the build counts.
6. A brief that gives part files also gives each one's line count, so no Read is sent past the end.

## My own figures

17 tool calls before this hand-back, counted from my calls (1 Read, 16 Bash). Nothing was written into any repository. My folder `/home/user/out/a1094` is deleted, and nothing of mine is left on the machine.

My scripts also read the main session's transcript to check delivery, and printed short excerpts of it (a few hundred characters each), not the transcript.
