# Performance auditor run 712

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 2

# Performance auditor run 712

Scope. I audited the 25 reading scouts, runs 586 to 610 (ticket 28), read-only. For each I used its plan in run-plans, its transcript in transcripts (one part each, `run-NNNN.jsonl.gz`), its newest line in agent-runs.jsonl, and its list in /home/user/out/reads3/reader-run-NNNN.json. All paths are under /home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123, except the lists.

Figures come from `python3 -m tools.kgraph.run_record figures --transcript <file>`. The harness total ("harness") is the `tokens_reported` figure in the agent-runs line. The transcript sum is input plus output, with every cache read counted at each reply.

Facts that hold for all 25 runs:
- Every plan has the same limits: model calls 14, sub-agents 0, concurrent workers 1, tool calls 14, tokens 600,000, wall clock 2,400 s, retries 0, graph writes 0.
- Every plan was committed in git as b506ef48 at 2026-11-30T11:01:08+00:00, before any run's first timestamp (earliest 11:02:33Z). So every plan was written before its run started.
- Every run used one agent id and the model claude-haiku-5-5.
- Each run's agent-runs line equals the transcript figures for replies, tool calls and wall clock.
- "tools" in the figures excludes the SubagentHandback call, so each run made one more tool_use than the figure shows.
- Sub-agents were 0 and graph writes were 0 in every run. The only tools used were Read and SubagentHandback, so there was no Bash, Grep, Glob or Write, and nothing was dispatched.
- No tool input in any run names 2023-10-18 or 20231018.
- No run opened a file outside its list, its piece briefs (and their .pieces.json files) and the reading-scouts brief. The exception is run 605, which re-read a file from its own list.
- Retries: none shown. The only repeated tool call in the 25 is run 605's re-read, noted there.
- Every list holds 3 pieces. A "message" below means an assistant text block of the transcript.
- The plans' `max_concurrent_workers_is` says other readers run side by side by the deal. That is not a breach, and I did not count it as one.
- On tokens: the harness total is under the 600,000 limit in all 25 runs. Six transcripts' sums go over 600,000 because each reply's cache reads are counted again. The harness total is the limit's own measure, so I report both figures and call none of the six a breach: runs 586, 587, 588, 589, 590 and 591.

## Run 586
Limits against reached: model calls 6 of 14; tool calls 5 of 14; tokens 227,904 harness of 600,000, transcript sum 604,290 (in 431,187: fresh 12, cache written 171,317, cache read 259,858; out 173,103); wall 577 s of 2,400; sub-agents 0 of 0; retries 0; graph writes 0.
Line against transcript: the line matches. Pieces: 3 listed, 3 JSON messages, one per piece, 532 claims.
Spend to no use: none measured.

## Run 587
Limits against reached: model calls 6 of 14; tool calls 5 of 14; tokens 254,436 harness, transcript sum 877,667 (in 678,731: fresh 14, cache written 249,109, cache read 429,608; out 198,936); wall 679 s of 2,400; sub-agents 0; retries 0; graph writes 0.
Line against transcript: the line matches. Pieces: 3 listed, 3 JSON messages, one per piece, about 478 claims (its hand-back lists 180, 151 and 147).
Spend to no use: none measured.

## Run 588
Limits against reached: model calls 6 of 14; tool calls 5 of 14; tokens 253,992 harness, transcript sum 649,878 (in 452,484: fresh 12, cache written 187,437, cache read 265,035; out 197,394); wall 653 s of 2,400; sub-agents 0; retries 0; graph writes 0.
Line against transcript: the line matches. Pieces: 3 listed, 3 JSON messages, one per piece, 457 claims by its hand-back (131, 175 and 151). Two messages end with the prose "Next brief, read now.", so they are not JSON only.
Spend to no use: none measured.

## Run 589
Limits against reached: model calls 6 of 14; tool calls 5 of 14; tokens 246,063 harness, transcript sum 619,393 (in 429,317: fresh 12, cache written 171,969, cache read 257,336; out 190,076); wall 636 s of 2,400; sub-agents 0; retries 0; graph writes 0.
Line against transcript: the line matches. Pieces: 3 listed, 3 JSON messages, one per piece, 496 claims.
Spend to no use: none measured.

## Run 590
Limits against reached: model calls 6 of 14; tool calls 5 of 14; tokens 236,022 harness, transcript sum 600,126 (in 421,751: fresh 12, cache written 178,348, cache read 243,391; out 178,375); wall 598 s of 2,400; sub-agents 0; retries 0; graph writes 0.
Line against transcript: the line matches. Pieces: 3 listed, but only 2 JSON messages. The first message (101,851 characters) holds two pieces and ends with prose ("Piece 2 is done. Next I am reading the third piece's brief."). That departs from one piece a message. By its hand-back the claims are 170, 152 and 133. The hand-back also says it did not open its limits file, which is correct: no plan file was opened.
Spend to no use: none measured.

## Run 591
Limits against reached: model calls 6 of 14; tool calls 5 of 14; tokens 241,223 harness, transcript sum 601,724 (in 417,857: fresh 12, cache written 167,712, cache read 250,133; out 183,867); wall 610 s of 2,400; sub-agents 0; retries 0; graph writes 0.
Line against transcript: the line matches. Pieces: 3 listed, 3 JSON messages, one per piece, 509 claims. A fourth message is a 44-character prelude ("Three pieces. Reading the first brief whole.").
Spend to no use: the 44-character prelude only; no cost figure was measured.

## Run 592
Limits against reached: model calls 5 of 14; tool calls 5 of 14; tokens 222,116 harness, transcript sum 555,108 (in 389,892: fresh 10, cache written 163,741, cache read 226,141; out 165,216); wall 556 s of 2,400; sub-agents 0; retries 0; graph writes 0.
Line against transcript: the line matches. Pieces: 3 listed, 3 JSON messages, one per piece, 512 claims (181, 168, 157 by the hand-back). The JSON is inside code fences, not bare.
Spend to no use: none measured.

## Run 593
Limits against reached: model calls 6 of 14; tool calls 5 of 14; tokens 214,291 harness, transcript sum 573,074 (in 416,617: fresh 12, cache written 153,289, cache read 263,316; out 156,457); wall 506 s of 2,400; sub-agents 0; retries 0; graph writes 0.
Line against transcript: the line matches. Pieces: 3 listed, 3 JSON messages, one per piece, 434 claims.
Spend to no use: none measured.

## Run 594
Limits against reached: model calls 5 of 14; tool calls 5 of 14; tokens 202,085 harness, transcript sum 513,239 (in 368,095: fresh 10, cache written 154,364, cache read 213,721; out 145,144); wall 484 s of 2,400; sub-agents 0; retries 0; graph writes 0.
Line against transcript: the line matches. Pieces: 3 listed, 3 JSON messages, one per piece, 496 claims.
Spend to no use: none measured.

## Run 595
Limits against reached: model calls 6 of 14; tool calls 5 of 14; tokens 96,361 harness, transcript sum 371,522 (in 316,595: fresh 12, cache written 88,419, cache read 228,164; out 54,927); wall 195 s of 2,400; sub-agents 0; retries 0; graph writes 0.
Line against transcript: the line matches. Pieces: 3 listed, 3 JSON messages, one per piece, with 102, 0 and 2 claims by its hand-back. The first and second messages end with prose ("Next piece brief, read now."), and the second is 446 characters with 0 claims.
Spend to no use: none measured.

## Run 596
Limits against reached: model calls 5 of 14; tool calls 5 of 14; tokens 58,011 harness, transcript sum 208,616 (in 188,902: fresh 10, cache written 48,773, cache read 140,119; out 19,714); wall 78 s of 2,400; sub-agents 0; retries 0; graph writes 0.
Line against transcript: the line matches. Pieces: 3 listed, 3 JSON messages, one per piece, 16 claims.
Spend to no use: none measured.

## Run 597
Limits against reached: model calls 5 of 14; tool calls 5 of 14; tokens 49,927 harness, transcript sum 194,756 (in 182,944: fresh 10, cache written 42,274, cache read 140,660; out 11,812); wall 48 s of 2,400; sub-agents 0; retries 0; graph writes 0.
Line against transcript: the line matches. Pieces: 3 listed, but only 2 messages. The first (2,833 characters) holds pieces 1 and 2, each with a "Piece N JSON" prose heading and a code fence. That departs from one piece a message and from JSON only. By its hand-back the claims are 3, 3 and 2.
Spend to no use: none measured.

## Run 598
Limits against reached: model calls 5 of 14; tool calls 5 of 14; tokens 65,422 harness, transcript sum 220,262 (in 193,845: fresh 10, cache written 53,791, cache read 140,044; out 26,417); wall 105 s of 2,400; sub-agents 0; retries 0; graph writes 0.
Line against transcript: the line matches. Pieces: 3 listed, 2 messages (the first holds pieces 1 and 2), with prose headings and code fences. That departs from one piece a message and from JSON only.
Spend to no use: none measured.

## Run 599
Limits against reached: model calls 6 of 14; tool calls 5 of 14; tokens 58,285 harness, transcript sum 240,646 (in 220,864: fresh 12, cache written 47,707, cache read 173,145; out 19,782); wall 80 s of 2,400; sub-agents 0; retries 0; graph writes 0.
Line against transcript: the line matches. Pieces: 3 listed, 3 JSON messages, one per piece, 14 claims.
Spend to no use: none measured.

## Run 600
Limits against reached: model calls 6 of 14; tool calls 5 of 14; tokens 52,564 harness, transcript sum 251,827 (in 237,753: fresh 14, cache written 47,792, cache read 189,947; out 14,074); wall 59 s of 2,400; sub-agents 0; retries 0; graph writes 0.
Line against transcript: the line matches. Pieces: 3 listed, 3 JSON messages, one per piece, 12 claims.
Spend to no use: none measured.

## Run 601
Limits against reached: model calls 5 of 14; tool calls 5 of 14; tokens 46,792 harness, transcript sum 187,875 (in 180,149: fresh 10, cache written 39,315, cache read 140,824; out 7,726); wall 34 s of 2,400; sub-agents 0; retries 0; graph writes 0.
Line against transcript: the line matches. Pieces: 3 listed, 3 JSON messages, one per piece, 6 claims, in code fences.
Spend to no use: none measured.

## Run 602
Limits against reached: model calls 6 of 14; tool calls 5 of 14; tokens 49,716 harness, transcript sum 251,972 (in 242,245: fresh 14, cache written 44,906, cache read 197,325; out 9,727); wall 42 s of 2,400; sub-agents 0; retries 0; graph writes 0.
Line against transcript: the line matches. Pieces: 3 listed, 3 messages, one per piece. Each is a fenced bare piece object (`{"piece": ...}`) without the `{"pieces": [...]}` wrapper that runs 586 to 601 use. A reader that expects the wrapper will not parse them, which I confirmed with a parser that expects it. The claim counts there are 3, 0 and 1 by marker count.
Spend to no use: none measured.

## Run 603
Limits against reached: model calls 5 of 14; tool calls 5 of 14; tokens 53,451 harness, transcript sum 204,897 (in 190,654: fresh 10, cache written 42,948, cache read 147,696; out 14,243); wall 60 s of 2,400; sub-agents 0; retries 0; graph writes 0.
Line against transcript: the line matches. Pieces: 3 listed, but only 1 message, holding all three pieces (2,886 characters, 6 claims). That departs from one piece a message.
Spend to no use: none measured.

## Run 604
Limits against reached: model calls 6 of 14; tool calls 5 of 14; tokens 48,287 harness, transcript sum 222,811 (in 213,758: fresh 12, cache written 39,354, cache read 174,392; out 9,053); wall 38 s of 2,400; sub-agents 0; retries 0; graph writes 0.
Line against transcript: the line matches. Pieces: 3 listed, 3 JSON messages, one per piece, 5 claims.
Spend to no use: none measured.

## Run 605
Limits against reached: model calls 7 of 14; tool calls 6 of 14 (7 with the hand-back); tokens 73,416 harness, transcript sum 377,968 (in 349,134: fresh 16, cache written 68,652, cache read 280,466; out 28,834); wall 113 s of 2,400; sub-agents 0; retries 0; graph writes 0.
Line against transcript: the line matches. Pieces: 3 listed, but only 1 message, holding all three pieces in a code fence (16 claims). Its hand-back says it read all three briefs before writing, so one piece a message was not kept.
Opened beyond the list: it read piece 1's brief twice (once whole, once at offset 33). That is the one repeated Read call in the 25 runs and it is the sixth call. The repeat's own cost was not measured separately.
Spend to no use: the one duplicate Read call, by count; cost not isolated.

## Run 606
Limits against reached: model calls 5 of 14; tool calls 5 of 14; tokens 72,090 harness, transcript sum 216,831 (in 185,917: fresh 10, cache written 42,732, cache read 143,175; out 30,914); wall 120 s of 2,400; sub-agents 0; retries 0; graph writes 0.
Line against transcript: the line matches. Pieces: 3 listed, 3 JSON messages, one per piece, 19 claims.
Spend to no use: none measured.

## Run 607
Limits against reached: model calls 5 of 14; tool calls 5 of 14; tokens 60,573 harness, transcript sum 207,576 (in 187,382: fresh 10, cache written 42,805, cache read 144,567; out 20,194); wall 78 s of 2,400; sub-agents 0; retries 0; graph writes 0.
Line against transcript: the line matches. Pieces: 3 listed, but only 2 messages (the second holds two pieces). That departs from one piece a message. Claims number 3 or 4 by marker count.
Spend to no use: none measured.

## Run 608
Limits against reached: model calls 5 of 14; tool calls 5 of 14; tokens 53,031 harness, transcript sum 206,664 (in 192,618: fresh 10, cache written 46,230, cache read 146,378; out 14,046); wall 55 s of 2,400; sub-agents 0; retries 0; graph writes 0.
Line against transcript: the line matches. Pieces: 3 listed, 3 JSON messages, one per piece, 12 claims.
Spend to no use: none measured.

## Run 609
Limits against reached: model calls 5 of 14; tool calls 5 of 14; tokens 116,658 harness, transcript sum 258,309 (in 186,199: fresh 10, cache written 45,378, cache read 140,811; out 72,110); wall 260 s of 2,400; sub-agents 0; retries 0; graph writes 0.
Line against transcript: the line matches. Pieces: 3 listed, but only 1 message (28,892 characters), which holds all three pieces after prose ("Run 609 is done. Three pieces read: the first has 1 claim, the second 3 and the third 79."). That departs from one piece a message and from JSON only. By its hand-back the claims are 1, 3 and 79.
Spend to no use: none measured. It has the largest output of the short runs (72,110 tokens against 7,726 to 30,914 for runs 596 to 608 and 610), with 83 claims in the JSON.

## Run 610
Limits against reached: model calls 5 of 14; tool calls 5 of 14; tokens 62,579 harness, transcript sum 223,055 (in 199,839: fresh 10, cache written 49,643, cache read 150,186; out 23,216); wall 91 s of 2,400; sub-agents 0; retries 0; graph writes 0.
Line against transcript: the line matches. Pieces: 3 listed, 3 JSON messages, one per piece, 21 claims.
Spend to no use: none measured.

Summary across the 25 (each count taken per run, none averaged):
- No run reached a limit by the harness's own token measure.
- No run dispatched anything, wrote to the graph, or named trade day 2023-10-18 in a tool input.
- Runs that departed from "one piece a message, JSON only" are 588, 590, 591, 595, 597, 598, 602, 603, 605, 607 and 609, as each section says. Run 602's bare piece objects without the wrapper are the shape most likely to need a fix before the take.

My own tool calls, by name: Read (the brief), Read (my plan), Bash (list the transcripts, the reads3 directory and the run_record help), Bash (run_record figures, the plan, the agent-runs line and the transcript's first lines for run 586), Bash (transcript structure of run 586 and its list), Bash (the 25-run table), Bash (JSON and message counts), Bash (message inspection for the odd runs), Bash (piece counts per message), then SubagentHandback. That is 2 Read, 7 Bash and the SubagentHandback, which is 10 against my limit of 30.

## Hand-back 2 of 2

## Run 712, added sections (sent on by message)

How read: the kept file run-NNNN.jsonl.gz holds all parts together. Each part file (run-NNNN.partN.jsonl.gz) is the earlier cut, so a later part's own figures are the difference between the two. The "later part" lines below are those differences. The sum is the final file, which equals the newest agent-runs line (tokens by the harness total, input and output as in the transcript). Plan limits for all seven are unchanged: model calls 14, tool calls 14, tokens 600,000, wall 2,400 s, sub-agents 0, retries 0, graph writes 0. For all seven runs: no tool input in any part names 2023-10-18 or 20231018, and no tool other than Read and SubagentHandback was used (no dispatch, no graph write, no sub-agent). Every extra Read is on a file of the run's own list.

## Run 590
Parts: part1 (replies 6, tools 5 Read, in 421,751, out 178,375, wall 598 s) and the later part (replies +2, tools +1 Read of ROOT_GAMEPLAN_DECISIONS.a5a99f-L3500-3660.txt again, in +481,052, out +20,767).
Sum of all parts against the plan: model calls 8 of 14; tool calls 6 of 14; harness tokens 265,165 of 600,000 (transcript in 902,803, out 199,142); wall 866 s of 2,400 (the later part ended 11:18:21Z); retries 0.
What the later part wrote: one message of 49,268 characters, the piece L3500-3660 (152 quote entries).
Spent to no use: the repeated Read of that brief, one tool call. The first write of that piece (45,896 characters, 137 quote entries) was the one the take could not read; the later write replaces it.

## Run 595
Parts: part1 (replies 6, tools 5 Read, in 316,595, out 54,927, wall 195 s) and the later part (replies +2, tools +1 Read of L5764-5845 again, in +198,318, out +13,921).
Sum against the plan: model calls 8 of 14; tool calls 6 of 14; harness tokens 115,281 of 600,000 (transcript in 514,913, out 68,848); wall 557 s of 2,400; retries 0.
What the later part wrote: one message of 33,201 characters, the piece L5764-5845 (102 quote entries).
Spent to no use: one repeated Read of that brief. The earlier write of the same piece was 34,996 characters (102 entries).

## Run 597
Parts: part1 (replies 5, tools 5 Read, in 182,944, out 11,812, wall 48 s) and the later part (replies +1, tools +0, in +50,228, out +943).
Sum against the plan: model calls 6 of 14; tool calls 5 of 14; harness tokens 51,171 of 600,000 (transcript in 233,172, out 12,755); wall 491 s of 2,400 (the later part ended 11:17:24Z; the wall is mostly the wait for the message); retries 0.
What the later part wrote: one message of 1,326 characters, the piece L5936-5945 (3 quote entries), with no re-read of its brief.
Spent to no use: none measured beyond the rewrite itself (943 output tokens).

## Run 598
Parts: part1 (replies 5, tools 5 Read, in 193,845, out 26,417, wall 105 s) and the later part (replies +1, tools +0, in +65,723, out +2,134).
Sum against the plan: model calls 6 of 14; tool calls 5 of 14; harness tokens 67,857 of 600,000 (transcript in 259,568, out 28,551); wall 488 s of 2,400; retries 0.
What the later part wrote: one message of 4,345 characters, the piece L5981-6006 (15 quote entries), with no re-read.
Spent to no use: none measured beyond the rewrite itself (2,134 output tokens).

## Run 602
Parts: part1 (replies 6, tools 5 Read, in 242,245, out 9,727, wall 42 s); part2 (replies 8, in 343,509, out 11,596, wall 436 s); final (replies 9, in 395,677, out 11,995, wall 793 s). Later parts alone: part2 adds replies +2, tools +0, in +101,264, out +1,869; the final adds replies +1, tools +0, in +52,168, out +399.
Sum against the plan: model calls 9 of 14; tool calls 5 of 14 (SubagentHandback not counted; 3 hand-backs in all); harness tokens 52,567 of 600,000; wall 793 s of 2,400 (ended 11:23:26Z); retries 0.
What the later parts wrote: part2, two messages: 1,323 characters (piece L6218-6253, 3 entries) and 963 characters (pieces L6256-6272 and L6290-6295, 1 entry). The final part, one message of 769 characters (piece L6290-6295, 1 entry). The later messages carry the `{"pieces":[...]}` wrapper that the first three lacked.
Spent to no use: part2's 963-character message holds a piece that the final part wrote again (L6290-6295); no cost figure of it alone was measured. No extra Read in any part.

## Run 607
Parts: part1 (replies 5, tools 5 Read, in 187,382, out 20,194, wall 78 s) and the later part (replies +1, tools +0, in +60,874, out +2,221).
Sum against the plan: model calls 6 of 14; tool calls 5 of 14; harness tokens 63,095 of 600,000 (transcript in 248,256, out 22,415); wall 387 s of 2,400; retries 0.
What the later part wrote: one message of 4,486 characters, the piece L6782-6829 (13 quote entries), with no re-read.
Spent to no use: none measured beyond the rewrite itself (2,221 output tokens).

## Run 609
Parts: part1 (replies 5, tools 5 Read, in 186,199, out 72,110, wall 260 s); part2 (replies 8, tools 7, in 549,465, out 86,347, wall 424 s); final (replies 9, tools 7, in 690,308, out 96,358, wall 772 s). Later parts alone: part2 adds replies +3, tools +2 Read (L7042-7052 and L7140-7287 again), in +363,266, out +14,237; the final adds replies +1, tools +0, in +140,843, out +10,011.
Sum against the plan: model calls 9 of 14; tool calls 7 of 14 (3 hand-backs in all); harness tokens 150,854 of 600,000; wall 772 s of 2,400 (ended 11:23:53Z); retries 0.
What the later parts wrote: part2, two messages: 1,182 characters (piece L7042-7052, 3 entries) and 26,613 characters (L7042-7052 and L7140-7287 together, 82 entries). The final part, one message of 25,429 characters (piece L7140-7287, 79 entries).
Spent to no use: part2's 26,613-character message repeats L7042-7052, already written in its 1,182-character message, and L7140-7287 is then written a second time in the final part (25,429 characters, 79 entries). Two repeated Reads in part2. By measure that is about 14,237 output tokens in part2 and 10,011 in the final part, of which the repeated share was not isolated.

My own tool calls by name for this added part: Bash (list the part files and read the newest agent-runs lines), Bash (figures of each part and file), Bash (the pieces named in the later messages), then SubagentHandback. That is 3 Bash and 1 SubagentHandback for this part, and with the first report 14 of my 30 tool calls (2 Read, 10 Bash, 2 SubagentHandback).
