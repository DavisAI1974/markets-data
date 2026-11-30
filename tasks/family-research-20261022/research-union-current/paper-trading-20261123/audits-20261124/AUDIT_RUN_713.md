# Performance auditor run 713

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 2

# Performance auditor run 713

Scope. I audited the reading scouts 611 to 635 (ticket 28, plans run-0611.json to run-0635.json). Each is Haiku (claude-haiku-5-5). I made 24 audits from the kept transcripts at P/transcripts/run-NNNN*.jsonl.gz. P = /home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123.

Facts that hold for every run below, so they are not repeated in each section:
- **Plan in git.** All 25 plans were committed as b506ef48 at 2026-11-30T11:01:08+00:00. The earliest first transcript timestamp is 11:11:10 (run 611), so each plan was in git before its run began.
- **Plan limits.** Every plan is identical: max_model_calls 14, max_sub_agents 0, max_concurrent_workers 1, max_tool_calls 14, max_tokens 600000, max_wall_clock_s 2400, max_retries 0, max_graph_writes 0. Each plan says it ran beside up to 17 other readers by the deal. That is not a breach of the workers figure.
- **Tool names.** Across all 24 transcripts the tool names are only Read, Grep (run 615 only) and SubagentHandback. There is no Write, Edit, Bash, Task or any dispatch tool, so graph writes are 0 and sub-agent calls are 0 in every run.
- **Trade day 2023-10-18 and dispatch.** I searched every tool input (including the hand-back texts) for 2023-10-18, 20231018, dispatch, workflow, runpod, "git push" and "gh ". There was no hit in any run.
- **Figures.** They come from `python3 -m tools.kgraph.run_record figures --transcript <file>`. Its tool_calls figure excludes the SubagentHandback call, and my figures below follow it. The "model calls" row is its model_replies. For every run except 621 and 632, the figures equal the newest line of P/agent-runs.jsonl.
- **Harness total.** "Harness" is the agent-runs line's tokens_reported, which the plan defines as the harness's total for the run. "Transcript sum" is input_tokens (fresh + cache written + cache read) plus output_tokens. Both are beside each other. I did not reconcile the two beyond stating them.
- **Retries.** I took retries as 0 where the transcript shows no repeated identical call. Where a run repeated a read, redid a piece or retyped a path, I name it under that run.
- **Briefs.** The pieces list is /home/user/out/reads3/reader-run-NNNN.json. "Opened only its list and briefs" means every Read path was that list, the common brief /home/user/out/briefs/reading-scouts-0561-0710.md, or one of that run's own piece briefs.
- **Message counts.** "JSON messages" are the assistant text blocks that carry piece JSON. A block carrying two or three pieces departs from the brief's "one piece a message". I name each such run.

## Run 611
- **Plan, line, transcript.** run-plans/run-0611.json, newest line in agent-runs.jsonl, transcripts/run-0611.jsonl.gz. Scout, 2026-11-30T11:11:10.719Z to 11:15:43.570Z.
- **Model calls.** 7 against 14.
- **Tool calls.** 5 against 14 (Read 5).
- **Sub-agents.** 0 against 0.
- **Workers.** 1 (none started by itself) against 1.
- **Tokens.** Harness 126,652; transcript sum 469,103 (input 393,074 = 16 fresh + 121,647 written + 271,411 read; output 76,029). Limit 600,000.
- **Wall clock.** 272.9 s against 2400.
- **Retries.** 0.
- **Graph writes.** 0.
- **Opened.** Only its list and briefs.
- **Pieces vs messages.** List holds 3 pieces; the transcript shows 3 JSON messages, one piece each, covering all 3. The first piece (L7349-7360) has 0 claims because every line is marked [shown].
- **Spent to no use.** No repeated read, no redo, no extra call; nothing measured.

## Run 612
- **Plan, line, transcript.** run-plans/run-0612.json, newest line in agent-runs.jsonl, transcripts/run-0612.jsonl.gz. Scout, 11:11:14.473Z to 11:15:45.402Z.
- **Model calls.** 5 against 14.
- **Tool calls.** 5 against 14 (Read 5).
- **Sub-agents.** 0.
- **Workers.** 1.
- **Tokens.** Harness 132,604; transcript sum 353,167 (input 277,163 = 10 fresh + 94,395 written + 182,758 read; output 76,004). Limit 600,000.
- **Wall clock.** 270.9 s against 2400.
- **Retries.** 0.
- **Graph writes.** 0.
- **Opened.** Only its list and briefs.
- **Pieces vs messages.** 3 pieces; 3 JSON messages, one piece each, covering all 3.
- **Not written.** Its hand-back says lines 7662, 7777, 7785, 7808 and 7917 were not written (quote under 6 unmarked words, or marker unclear). I did not check those lines.
- **Spent to no use.** Nothing measured.

## Run 613
- **Plan, line, transcript.** run-plans/run-0613.json, newest line in agent-runs.jsonl, transcripts/run-0613.jsonl.gz. Scout, 11:12:00.409Z to 11:13:40.840Z.
- **Model calls.** 5 against 14.
- **Tool calls.** 5 against 14 (Read 5).
- **Sub-agents.** 0.
- **Workers.** 1.
- **Tokens.** Harness 75,516; transcript sum 260,911 (input 234,059; output 26,852). Limit 600,000.
- **Wall clock.** 100.4 s against 2400.
- **Retries.** 0.
- **Graph writes.** 0.
- **Opened.** Only its list and briefs.
- **Pieces vs messages.** 3 pieces; 3 JSON messages, one piece each, covering all 3.
- **Spent to no use.** Nothing measured.

## Run 614
- **Plan, line, transcript.** run-plans/run-0614.json, newest line in agent-runs.jsonl, transcripts/run-0614.jsonl.gz. Scout, 11:12:03.604Z to 11:13:09.771Z.
- **Model calls.** 5 against 14.
- **Tool calls.** 5 against 14 (Read 5).
- **Sub-agents.** 0.
- **Workers.** 1.
- **Tokens.** Harness 56,698; transcript sum 222,802 (input 206,181; output 16,621). Limit 600,000.
- **Wall clock.** 66.2 s against 2400.
- **Retries.** 0.
- **Graph writes.** 0.
- **Opened.** Only its list and briefs.
- **Pieces vs messages.** 3 pieces; 3 JSON messages, one piece each, covering all 3.
- **Spent to no use.** Nothing measured.

## Run 615
- **Plan, line, transcript.** run-plans/run-0615.json, newest line in agent-runs.jsonl, transcripts/run-0615.jsonl.gz. Scout, 11:12:13.749Z to 11:13:35.278Z.
- **Model calls.** 8 against 14.
- **Tool calls.** 8 against 14 (Read 5, Grep 3).
- **Sub-agents.** 0.
- **Workers.** 1.
- **Tokens.** Harness 61,362; transcript sum 372,703 (input 352,927; output 19,776). Limit 600,000.
- **Wall clock.** 81.5 s against 2400.
- **Retries.** 0.
- **Graph writes.** 0.
- **Opened.** Only its own piece briefs. The 3 Greps (patterns `^84[0-2][0-9]\|`, `^839[0-9]\|`, `^84(39|4[0-8])\|`) searched two of its own piece briefs (L8391-8420 twice, L8439-8448 once); nothing outside the list.
- **Pieces vs messages.** 3 pieces; 3 JSON messages, one piece each, covering all 3.
- **Spent to no use.** The 3 Grep calls and the 3 extra model replies (8 against the 5 of a run with no Grep). They searched files it had already read; no token figure is separable for them.

## Run 616
- **Plan, line, transcript.** run-plans/run-0616.json, newest line in agent-runs.jsonl, transcripts/run-0616.jsonl.gz. Scout, 11:12:23.068Z to 11:13:22.522Z.
- **Model calls.** 5 against 14.
- **Tool calls.** 5 against 14 (Read 5).
- **Sub-agents.** 0.
- **Workers.** 1.
- **Tokens.** Harness 54,304; transcript sum 202,810 (input 187,993; output 14,817). Limit 600,000.
- **Wall clock.** 59.5 s against 2400.
- **Retries.** 0.
- **Graph writes.** 0.
- **Opened.** Only its list and briefs.
- **Pieces vs messages.** 3 pieces; 3 JSON messages, one piece each, covering all 3.
- **Spent to no use.** Nothing measured.

## Run 617
- **Plan, line, transcript.** run-plans/run-0617.json, newest line in agent-runs.jsonl, transcripts/run-0617.jsonl.gz. Scout, 11:12:39.729Z to 11:16:52.366Z.
- **Model calls.** 5 against 14.
- **Tool calls.** 5 against 14 (Read 5).
- **Sub-agents.** 0.
- **Workers.** 1.
- **Tokens.** Harness 117,186; transcript sum 261,544 (input 189,883; output 71,661). Limit 600,000.
- **Wall clock.** 252.6 s against 2400.
- **Retries.** 0.
- **Graph writes.** 0.
- **Opened.** Only its list and briefs.
- **Pieces vs messages.** 3 pieces; 2 JSON messages, covering all 3. The first message (1,791 characters) holds pieces L8538-8541 and L8578-8592 together; the second (37,807 characters) holds piece 3 (L8598-8747). The first message departs from "one piece a message".
- **Spent to no use.** Nothing measured.

## Run 618
- **Plan, line, transcript.** run-plans/run-0618.json, newest line in agent-runs.jsonl, transcripts/run-0618.jsonl.gz. Scout, 11:12:43.048Z to 11:16:01.191Z.
- **Model calls.** 5 against 14.
- **Tool calls.** 5 against 14 (Read 5).
- **Sub-agents.** 0.
- **Workers.** 1.
- **Tokens.** Harness 102,237; transcript sum 266,136 (input 211,323; output 54,813). Limit 600,000.
- **Wall clock.** 198.1 s against 2400.
- **Retries.** 0.
- **Graph writes.** 0.
- **Opened.** Only its list and briefs.
- **Pieces vs messages.** 3 pieces; 3 JSON messages, one piece each, covering all 3.
- **Spent to no use.** Nothing measured.

## Run 619
- **Plan, line, transcript.** run-plans/run-0619.json, newest line in agent-runs.jsonl, transcripts/run-0619.jsonl.gz. Scout, 11:12:57.089Z to 11:20:12.970Z.
- **Model calls.** 6 against 14.
- **Tool calls.** 5 against 14 (Read 5).
- **Sub-agents.** 0.
- **Workers.** 1.
- **Tokens.** Harness 171,520; transcript sum 564,148 (input 442,982; output 121,166). Limit 600,000. This is the highest transcript sum of the 24, 35,852 under the limit.
- **Wall clock.** 435.9 s against 2400.
- **Retries.** 0.
- **Graph writes.** 0.
- **Opened.** Only its list and briefs.
- **Pieces vs messages.** 3 pieces; 1 JSON message (38,519 characters) holding all 3 (L8964-9059, L9069-9088, L9092-9232). The brief's "one piece a message" was not followed.
- **Spent to no use.** Nothing measured.

## Run 620
- **Plan, line, transcript.** run-plans/run-0620.json, newest line in agent-runs.jsonl, transcripts/run-0620.jsonl.gz. Scout, 11:13:13.850Z to 11:16:41.521Z.
- **Model calls.** 5 against 14.
- **Tool calls.** 5 against 14 (Read 5).
- **Sub-agents.** 0.
- **Workers.** 1.
- **Tokens.** Harness 99,439; transcript sum 269,819 (input 211,538; output 58,281). Limit 600,000.
- **Wall clock.** 207.7 s against 2400.
- **Retries.** 0.
- **Graph writes.** 0.
- **Opened.** Only its list and briefs.
- **Pieces vs messages.** 3 pieces; 2 JSON messages. Block 1 (11,705 characters) holds L9233-9251 and L9254-9262; block 2 (17,484 characters) opens by saying piece 2 "is in my transcript above" and holds piece 3 (L9265-9312). All 3 pieces are covered, but not one a message. Its JSON is written as bare `{"piece": ...}` objects, not inside a `{"pieces": [...]}` wrapper as the other runs write it. That is a form difference I only observed, not checked against the brief.
- **Spent to no use.** Nothing measured.

## Run 621
- **Plan, line, transcript.** run-plans/run-0621.json, newest line in agent-runs.jsonl, transcripts/run-0621.jsonl.gz, with transcripts/run-0621.part1.jsonl.gz beside it. The main file holds both parts; part 1 is the part file.
- **Time and how it ended.** Scout, 11:13:18.628Z to 11:17:30.637Z. It handed back twice: once after part 1, and again after being sent on by message to write two pieces again. The line shows hand_backs 2.
- **Model calls.** Part 1: 6. Part 2 (sum less part 1): 1. Sum 7 against 14.
- **Tool calls.** Part 1: 6 (Read 6). Part 2: 0. Sum 6 against 14.
- **Sub-agents.** 0.
- **Workers.** 1.
- **Tokens.** Part 1: input 260,829, output 28,908, sum 289,737. Part 2: input 70,132, output 3,009, sum 73,141. Both parts: input 330,961, output 31,917, sum 362,878. Limit 600,000. Harness total on the line: 73,141, which equals the part-2 sum exactly. It does not cover part 1.
- **Wall clock.** Part 1: 113.7 s (11:13:18 to 11:15:12). Idle gap to the message: about 138 s of the 252.0 s total. Total 252.0 s against 2400.
- **Retries.** 0 as repeated calls; the second part is a redo by message.
- **Graph writes.** 0.
- **Opened.** Its list, its briefs and its own plan file, P/run-plans/run-0621.json. The plan file is its limits, not a list or brief.
- **Pieces vs messages.** 3 pieces. Part 1: 1 JSON message (7,555 characters) holding all 3 (L9316-9324, L9329-9345, L9349-9375). Part 2: 1 JSON message (6,066 characters) holding L9329-9345 and L9349-9375 again. 2 JSON messages in all, with 2 pieces written twice. The brief's "one piece a message" was not followed in either part.
- **Spent to no use.** Part 2 in full (input 70,132, output 3,009, 1 reply) is a rewrite of two pieces already written. The one Read of its own plan file is 1 tool call.

## Run 622
- **Plan, line, transcript.** run-plans/run-0622.json, newest line in agent-runs.jsonl, transcripts/run-0622.jsonl.gz. Scout, 11:13:18.647Z to 11:18:46.178Z.
- **Model calls.** 5 against 14.
- **Tool calls.** 5 against 14 (Read 5).
- **Sub-agents.** 0.
- **Workers.** 1.
- **Tokens.** Harness 138,351; transcript sum 380,860 (input 288,758; output 92,102). Limit 600,000.
- **Wall clock.** 327.5 s against 2400.
- **Retries.** 0.
- **Graph writes.** 0.
- **Opened.** Only its list and briefs.
- **Pieces vs messages.** 3 pieces; 2 JSON messages. Block 1 (31,275 characters) holds L9379-9411 and L9423-9556; block 2 (3,444 characters) holds L9561-9574. All 3 are covered; block 1 holds two pieces.
- **Spent to no use.** Nothing measured.

## Run 623
- **Plan, line, transcript.** run-plans/run-0623.json, newest line in agent-runs.jsonl, transcripts/run-0623.jsonl.gz. Scout, 11:13:27.922Z to 11:16:16.954Z.
- **Model calls.** 7 against 14.
- **Tool calls.** 6 against 14 (Read 6).
- **Sub-agents.** 0.
- **Workers.** 1.
- **Tokens.** Harness 92,533; transcript sum 409,776 (input 364,876; output 44,900). Limit 600,000.
- **Wall clock.** 169.0 s against 2400.
- **Retries.** 0 by the plan's meaning; one repeated read (below).
- **Graph writes.** 0.
- **Opened.** Only its list and briefs, one of them twice.
- **Pieces vs messages.** 3 pieces; 3 JSON messages, one piece each, covering all 3.
- **Spent to no use.** One re-read of ROOT_GAMEPLAN_DECISIONS.a5a99f-L9709-9732.txt, its own piece brief (read twice). That is 1 tool call and 1 model reply; no token figure is separable for it.

## Run 624
- **Plan, line, transcript.** run-plans/run-0624.json, newest line in agent-runs.jsonl, transcripts/run-0624.jsonl.gz. Scout, 11:13:27.936Z to 11:15:17.818Z.
- **Model calls.** 6 against 14.
- **Tool calls.** 5 against 14 (Read 5).
- **Sub-agents.** 0.
- **Workers.** 1.
- **Tokens.** Harness 71,488; transcript sum 273,152 (input 244,658; output 28,494). Limit 600,000.
- **Wall clock.** 109.9 s against 2400.
- **Retries.** 0.
- **Graph writes.** 0.
- **Opened.** Only its list and briefs.
- **Pieces vs messages.** 3 pieces; 3 JSON messages, one piece each, covering all 3.
- **Spent to no use.** Nothing measured.

## Run 625
- **Plan, line, transcript.** run-plans/run-0625.json, newest line in agent-runs.jsonl, transcripts/run-0625.jsonl.gz. Scout, 11:13:38.892Z to 11:15:33.814Z.
- **Model calls.** 5 against 14.
- **Tool calls.** 5 against 14 (Read 5).
- **Sub-agents.** 0.
- **Workers.** 1.
- **Tokens.** Harness 72,959; transcript sum 233,792 (input 203,708; output 30,084). Limit 600,000.
- **Wall clock.** 114.9 s against 2400.
- **Retries.** 0.
- **Graph writes.** 0.
- **Opened.** Only its list and briefs.
- **Pieces vs messages.** 3 pieces; 3 JSON messages, one piece each, covering all 3.
- **Spent to no use.** Nothing measured.

## Run 626
- **Plan, line, transcript.** run-plans/run-0626.json, newest line in agent-runs.jsonl, transcripts/run-0626.jsonl.gz. Scout, 11:13:44.667Z to 11:14:37.568Z.
- **Model calls.** 5 against 14.
- **Tool calls.** 5 against 14 (Read 5).
- **Sub-agents.** 0.
- **Workers.** 1.
- **Tokens.** Harness 52,592; transcript sum 194,437 (input 181,568; output 12,869). Limit 600,000.
- **Wall clock.** 52.9 s against 2400.
- **Retries.** 0.
- **Graph writes.** 0.
- **Opened.** Only its list and briefs.
- **Pieces vs messages.** 3 pieces; 1 JSON message (2,768 characters) holding all 3 (L10018-10034, L10044-10046, L10053-10081). The brief's "one piece a message" was not followed.
- **Spent to no use.** Nothing measured.

## Run 627
- **Plan, line, transcript.** run-plans/run-0627.json, newest line in agent-runs.jsonl, transcripts/run-0627.jsonl.gz. Scout, 11:13:56.291Z to 11:15:22.430Z.
- **Model calls.** 5 against 14.
- **Tool calls.** 5 against 14 (Read 5).
- **Sub-agents.** 0.
- **Workers.** 1.
- **Tokens.** Harness 62,701; transcript sum 230,667 (input 208,327; output 22,340). Limit 600,000.
- **Wall clock.** 86.1 s against 2400.
- **Retries.** 0.
- **Graph writes.** 0.
- **Opened.** Only its list and briefs.
- **Pieces vs messages.** 3 pieces; 3 JSON messages, one piece each, covering all 3.
- **Spent to no use.** Nothing measured.

## Run 628
- **Plan, line, transcript.** run-plans/run-0628.json, newest line in agent-runs.jsonl, transcripts/run-0628.jsonl.gz. Scout, 11:13:59.518Z to 11:17:21.729Z.
- **Model calls.** 6 against 14.
- **Tool calls.** 6 against 14 (Read 6).
- **Sub-agents.** 0.
- **Workers.** 1.
- **Tokens.** Harness 102,871; transcript sum 365,653 (input 311,046; output 54,607). Limit 600,000.
- **Wall clock.** 202.2 s against 2400.
- **Retries.** 0 by the plan's meaning; one repeated read (below).
- **Graph writes.** 0.
- **Opened.** Only its list and briefs, one of them twice.
- **Pieces vs messages.** 3 pieces; 2 JSON messages. Block 1 (9,652 characters) holds L10171-10211 and L10219-10257; block 2 (9,489 characters) holds L10269-10369. All 3 are covered; block 1 holds two pieces.
- **Spent to no use.** One re-read of ROOT_GAMEPLAN_DECISIONS.a5a99f-L10269-10369.txt, its own piece brief (read twice). That is 1 tool call and 1 model reply; no token figure is separable for it.

## Run 629
- **Plan, line, transcript.** run-plans/run-0629.json, newest line in agent-runs.jsonl, transcripts/run-0629.jsonl.gz. Scout, 11:14:10.914Z to 11:15:29.115Z.
- **Model calls.** 5 against 14.
- **Tool calls.** 5 against 14 (Read 5).
- **Sub-agents.** 0.
- **Workers.** 1.
- **Tokens.** Harness 61,386; transcript sum 230,713 (input 210,770; output 19,943). Limit 600,000.
- **Wall clock.** 78.2 s against 2400.
- **Retries.** 0.
- **Graph writes.** 0.
- **Opened.** Only its list and briefs.
- **Pieces vs messages.** 3 pieces; 2 JSON messages. Block 1 (4,564 characters) holds L10385-10420 and L10457-10483; block 2 (659 characters) holds L10495-10506. All 3 are covered; block 1 holds two pieces.
- **Spent to no use.** Nothing measured.

## Run 630
- **Plan, line, transcript.** run-plans/run-0630.json, newest line in agent-runs.jsonl, transcripts/run-0630.jsonl.gz. Scout, 11:14:19.884Z to 11:14:57.903Z.
- **Model calls.** 5 against 14.
- **Tool calls.** 5 against 14 (Read 5).
- **Sub-agents.** 0.
- **Workers.** 1.
- **Tokens.** Harness 50,338; transcript sum 195,394 (input 186,469; output 8,925). Limit 600,000.
- **Wall clock.** 38.0 s against 2400.
- **Retries.** 0.
- **Graph writes.** 0.
- **Opened.** Only its list and briefs.
- **Pieces vs messages.** 3 pieces; 3 JSON messages, one piece each, covering all 3.
- **Spent to no use.** Nothing measured.

## Run 631
- **Plan, line, transcript.** run-plans/run-0631.json, newest line in agent-runs.jsonl, transcripts/run-0631.jsonl.gz. Scout, 11:14:41.091Z to 11:15:10.312Z.
- **Model calls.** 5 against 14.
- **Tool calls.** 5 against 14 (Read 5).
- **Sub-agents.** 0.
- **Workers.** 1.
- **Tokens.** Harness 46,553; transcript sum 190,614 (input 183,882; output 6,732). Limit 600,000.
- **Wall clock.** 29.2 s against 2400.
- **Retries.** 0.
- **Graph writes.** 0.
- **Opened.** Only its list and briefs.
- **Pieces vs messages.** 3 pieces; 3 JSON messages, one piece each, covering all 3.
- **Spent to no use.** Nothing measured.

## Run 632
- **Plan, line, transcript.** run-plans/run-0632.json, newest line in agent-runs.jsonl, transcripts/run-0632.jsonl.gz, with transcripts/run-0632.part1.jsonl.gz beside it. The main file holds both parts.
- **Time and how it ended.** Scout, 11:15:01.085Z to 11:17:24.075Z. It handed back twice (hand_backs 2): after part 1, and again after being sent on by message to write piece L10890-10908 alone.
- **Model calls.** Part 1: 5. Part 2: 1. Sum 6 against 14.
- **Tool calls.** Part 1: 5 (Read 5). Part 2: 0. Sum 5 against 14.
- **Sub-agents.** 0.
- **Workers.** 1.
- **Tokens.** Part 1: input 189,502, output 14,345, sum 203,847. Part 2: input 56,492, output 632, sum 57,124. Both parts: input 245,994, output 14,977, sum 260,971. Limit 600,000. Harness total on the line: 57,124, which equals the part-2 sum exactly. It does not cover part 1.
- **Wall clock.** Part 1: 55.7 s (to 11:15:56). Idle gap to the message: about 87 s. Total 143.0 s against 2400.
- **Retries.** 0 as repeated calls; the second part is a redo by message.
- **Graph writes.** 0.
- **Opened.** Only its list and briefs.
- **Pieces vs messages.** 3 pieces. Part 1: 2 JSON messages. Block 1 (1,540 characters) holds L10871-10876 and L10890-10908, and says it was "written late because I read the next brief before writing it"; block 2 (2,013 characters) holds L10919-10951. Part 2: 1 JSON message (682 characters) holding L10890-10908 alone. 3 JSON messages in all; one piece (L10890-10908) was written twice.
- **Spent to no use.** Part 2 in full (input 56,492, output 632, 1 reply) is a rewrite of a piece already written in part 1.

## Run 633
- **Plan, line, transcript.** run-plans/run-0633.json, newest line in agent-runs.jsonl, transcripts/run-0633.jsonl.gz. Scout, 11:15:13.642Z to 11:15:32.678Z.
- **Model calls.** 5 against 14.
- **Tool calls.** 5 against 14 (Read 5).
- **Sub-agents.** 0.
- **Workers.** 1.
- **Tokens.** Harness 43,755; transcript sum 183,880 (input 179,640; output 4,240). Limit 600,000.
- **Wall clock.** 19.0 s against 2400.
- **Retries.** 0.
- **Graph writes.** 0.
- **Opened.** Only its list and briefs.
- **Pieces vs messages.** 3 pieces; 3 JSON messages, one piece each, covering all 3.
- **Spent to no use.** Nothing measured.

## Run 634
- **Not audited from a transcript.** Run 634 is still reading. It has no kept transcript: there is no transcripts/run-0634*.jsonl.gz, and no line in P/agent-runs.jsonl, because it has not handed back.
- **Plan in git.** P/run-plans/run-0634.json is in git as b506ef48 at 2026-11-30T11:01:08+00:00, with the same limits as the others (14 model calls, 14 tool calls, 0 sub-agents, 1 worker, 600,000 tokens, 2400 s, 0 retries, 0 graph writes).
- **Still to measure.** Every figure, its list against its JSON messages, any file opened beyond its list and briefs, and any mention of 2023-10-18 or dispatch. These are marked from the record alone and will come when I am sent on by message to finish it.

## Run 635
- **Plan, line, transcript.** run-plans/run-0635.json, newest line in agent-runs.jsonl, transcripts/run-0635.jsonl.gz. Scout, 11:15:18.994Z to 11:20:22.887Z.
- **Model calls.** 6 against 14.
- **Tool calls.** 6 against 14 (Read 6).
- **Sub-agents.** 0.
- **Workers.** 1.
- **Tokens.** Harness 140,833; transcript sum 467,234 (input 374,983; output 92,251). Limit 600,000.
- **Wall clock.** 303.9 s against 2400.
- **Retries.** 0 by the plan's meaning; one wrong path then corrected (below).
- **Graph writes.** 0.
- **Opened.** Its list and briefs, plus one path that is not in its list: /home/user/out/reads3/ROOT_GAMEPLAN_DECISIONS.a4071d-L11387-11389.txt (a4071d instead of a5a99f). The tool answered "File does not exist". It then read the correct brief ROOT_GAMEPLAN_DECISIONS.a5a99f-L11387-11389.txt. No existing file outside its list was opened.
- **Pieces vs messages.** 3 pieces (L11372-11386, L11387-11389, and THE_RESEARCH_PROCESS_COMBINING_20261130 L1-47); 3 JSON messages (50,128, 17,072 and 44,543 characters), one piece each, covering all 3.
- **Spent to no use.** One Read of a path that does not exist: 1 tool call and 1 model reply. No token figure is separable for it.

## My own tool calls
- Read 2: this run's brief, and my plan run-0713.json.
- Bash 6, all read-only inspection. The first listed the transcripts and read head.md. The second read plan 611 and its agent-runs line, ran the figures command, and listed the plans. The third (zcat) previewed a transcript. The fourth wrote a scratch script in the scratchpad and ran it over all 25 runs. It ran the figures command for each run, read git log for each plan and read the pieces lists. The fifth ran a second scratch script that listed each message's text blocks. The sixth checked run 635's wrong path.
- SubagentHandback 1 (this report).
- Model calls about 9 against 30, tool calls 9 against 30 (counting the hand-back), 0 sub-agents, 0 graph writes. I wrote only the scratch scripts under /tmp/claude-0/-home-user/ed640c13-b3ad-59a9-91ce-31bce18cbcdc/scratchpad/ and changed nothing in markets-data or Markets. The scratch scripts are not part of any run's record.
- I did not run the harness total for my own run, so my token and wall-clock figures are not given.

Runs audited: 611, 612, 613, 614, 615, 616, 617, 618, 619, 620, 621, 622, 623, 624, 625, 626, 627, 628, 629, 630, 631, 632, 633, 634 (no transcript yet), 635.

## Hand-back 2 of 2

## Run 713, added sections (sent on by message)

Facts that hold for all six sections below. The earlier report's common facts also hold: plan commit b506ef48 at 2026-11-30T11:01:08+00:00; identical plan limits; no trade day 2023-10-18 or dispatch word in any tool input. Figures come from `tools.kgraph.run_record figures` over the kept transcripts, and "part 2" is the sum less part 1 (the part file run-NNNN.part1.jsonl.gz). Tool calls exclude the SubagentHandback call. For these five second parts the main transcript is both parts, and part 1 matches the figures in my first report.

## Run 634
- **Plan, line, transcript.** run-plans/run-0634.json, its line in agent-runs.jsonl, transcripts/run-0634.jsonl.gz. Scout, 2026-11-30T11:15:18.979Z to 11:23:10.110Z. Plan in git as b506ef48 at 11:01:08, before the first timestamp.
- **Model calls.** 5 against 14.
- **Tool calls.** 5 against 14 (Read 5).
- **Sub-agents.** 0 against 0.
- **Workers.** 1 against 1 (none started by itself).
- **Tokens.** Harness 193,698; transcript sum 427,249 (input 284,809; output 142,440). Limit 600,000. The agent-runs line gives the same input and output figures.
- **Wall clock.** 471.1 s against 2400.
- **Retries.** 0.
- **Graph writes.** 0.
- **Trade day 2023-10-18 or dispatch.** None in any tool input.
- **Opened.** Only its list and its briefs; the tool names are Read and SubagentHandback only.
- **Pieces vs messages.** The list holds 3 pieces and the transcript shows 3 JSON messages, one piece each: L11246-11269 (198 characters), L11292-11333 (59,191) and L11334-11371 (51,335). All 3 are covered.
- **Spent to no use.** Nothing measured: no repeated read, no redo, no extra call.

## Run 617
- **Plan, line, transcript.** run-plans/run-0617.json, newest line in agent-runs.jsonl, transcripts/run-0617.jsonl.gz with transcripts/run-0617.part1.jsonl.gz beside it. The line shows hand_backs 2. Total span 11:12:39.729Z to 11:23:28.723Z.
- **Model calls.** Part 1: 5. Part 2: 1. Sum 6 against 14.
- **Tool calls.** Part 1: 5. Part 2: 0. Sum 5 against 14.
- **Tokens.** Part 1: input 189,883, output 71,661, sum 261,544. Part 2: input 117,486, output 751, sum 118,237. Both parts: input 307,369, output 72,412, sum 379,781. Limit 600,000. The harness total on the line is 118,237, equal to the part-2 sum.
- **Wall clock.** Part 1: 252.6 s. Total 649.0 s (the rest is idle time until the message) against 2400.
- **Retries.** 0 as repeated calls; part 2 is a redo by message.
- **Graph writes.** 0.
- **Opened.** Only its list and briefs.
- **Part 2.** One message (1,073 characters) holding piece L8578-8592 alone (2 claims). In part 1 that piece had shared a message with L8538-8541. With part 2 the three pieces now stand in 3 JSON messages in all, one piece (L8578-8592) written twice.
- **Spent to no use.** Part 2 in full (input 117,486, output 751, 1 reply) is a rewrite of a piece already written in part 1.

## Run 619
- **Plan, line, transcript.** run-plans/run-0619.json, newest line in agent-runs.jsonl, transcripts/run-0619.jsonl.gz with transcripts/run-0619.part1.jsonl.gz beside it. The line shows hand_backs 2. Total span 11:12:57.089Z to 11:23:59.222Z.
- **Model calls.** Part 1: 6. Part 2: 3. Sum 9 against 14.
- **Tool calls.** Part 1: 5. Part 2: 1. Sum 6 against 14.
- **Tokens.** Part 1: input 442,982, output 121,166, sum 564,148. Part 2: input 544,613, output 11,524, sum 556,137. Both parts: input 987,595, output 132,690, sum 1,120,285. Limit 600,000. The transcript sum passes the limit by 520,285. Part 1 alone was 564,148, under it. The harness total on the line is 191,710, which is under 600,000. It is not the part-2 sum. I did not reconcile the two figures.
- **Wall clock.** Part 1: 435.9 s. Total 662.1 s against 2400.
- **Retries.** 0 as repeated calls; part 2 is a redo by message, with one repeated read.
- **Graph writes.** 0.
- **Opened.** Only its list and briefs. ROOT_GAMEPLAN_DECISIONS.a5a99f-L9092-9232.txt, its own piece brief, was read twice (the second time in part 2).
- **Part 2.** Two JSON messages: L9069-9088 alone (1,347 characters, 3 claims) and L9092-9232 alone (24,887 characters, 66 claims). In part 1 all three pieces had shared one message. With part 2 there are 3 JSON messages in all. Two pieces were written twice (L9069-9088 and L9092-9232).
- **Spent to no use.** The rewrite of two pieces already written (input 544,613, output 11,524, 3 replies in part 2) and the one repeated read.

## Run 620
- **Plan, line, transcript.** run-plans/run-0620.json, newest line in agent-runs.jsonl, transcripts/run-0620.jsonl.gz with transcripts/run-0620.part1.jsonl.gz beside it. The line shows hand_backs 2. Total span 11:13:13.850Z to 11:24:03.920Z.
- **Model calls.** Part 1: 5. Part 2: 4. Sum 9 against 14.
- **Tool calls.** Part 1: 5. Part 2: 3. Sum 8 against 14 (Read 8).
- **Tokens.** Part 1: input 211,538, output 58,281, sum 269,819. Part 2: input 421,961, output 12,304, sum 434,265. Both parts: input 633,499, output 70,585, sum 704,084. Limit 600,000. The transcript sum passes the limit by 104,084. Part 1 alone was under it. The harness total on the line is 119,662, which is under 600,000. It is not the part-2 sum. I did not reconcile the two figures.
- **Wall clock.** Part 1: 207.7 s. Total 650.1 s against 2400.
- **Retries.** 0 as repeated calls; part 2 is a redo by message, with all three piece briefs read again.
- **Graph writes.** 0.
- **Opened.** Only its list and briefs. Its three piece briefs (L9233-9251, L9254-9262, L9265-9312) were each read twice, the second time in part 2.
- **Part 2.** Three JSON messages, one piece each, in the `{"pieces": [...]}` wrapper (6,152; 4,833; 16,407 characters; its hand-back says 18, 16 and 51 claims). In part 1 two pieces had shared a message and the JSON was in bare `{"piece": ...}` form. With part 2 there are 5 JSON messages in all, and each of the three pieces was written twice.
- **Spent to no use.** Part 2 in full (input 421,961, output 12,304, 4 replies, 3 tool calls) is a rewrite of three pieces already written, and the three repeated reads.

## Run 622
- **Plan, line, transcript.** run-plans/run-0622.json, newest line in agent-runs.jsonl, transcripts/run-0622.jsonl.gz with transcripts/run-0622.part1.jsonl.gz beside it. The line shows hand_backs 2. Total span 11:13:18.647Z to 11:23:56.898Z.
- **Model calls.** Part 1: 5. Part 2: 1. Sum 6 against 14.
- **Tool calls.** Part 1: 5. Part 2: 0. Sum 5 against 14.
- **Tokens.** Part 1: input 288,758, output 92,102, sum 380,860. Part 2: input 138,673, output 10,950, sum 149,623. Both parts: input 427,431, output 103,052, sum 530,483. Limit 600,000. The harness total on the line is 149,623, equal to the part-2 sum.
- **Wall clock.** Part 1: 327.5 s. Total 638.3 s against 2400.
- **Retries.** 0 as repeated calls; part 2 is a redo by message.
- **Graph writes.** 0.
- **Opened.** Only its list and briefs.
- **Part 2.** One message (26,850 characters) holding piece L9423-9556 alone (69 claims). In part 1 that piece had shared a message with L9379-9411. With part 2 there are 3 JSON messages in all, one piece written twice.
- **Spent to no use.** Part 2 in full (input 138,673, output 10,950, 1 reply) is a rewrite of a piece already written in part 1.

## Run 628
- **Plan, line, transcript.** run-plans/run-0628.json, newest line in agent-runs.jsonl, transcripts/run-0628.jsonl.gz with transcripts/run-0628.part1.jsonl.gz beside it. The line shows hand_backs 2. Total span 11:13:59.518Z to 11:23:33.766Z.
- **Model calls.** Part 1: 6. Part 2: 1. Sum 7 against 14.
- **Tool calls.** Part 1: 6. Part 2: 0. Sum 6 against 14.
- **Tokens.** Part 1: input 311,046, output 54,607, sum 365,653. Part 2: input 103,122, output 2,469, sum 105,591. Both parts: input 414,168, output 57,076, sum 471,244. Limit 600,000. The harness total on the line is 105,591, equal to the part-2 sum.
- **Wall clock.** Part 1: 202.2 s. Total 574.2 s against 2400.
- **Retries.** 0 as repeated calls; part 2 is a redo by message. The one repeated read of L10269-10369 is in part 1, as in my first report.
- **Graph writes.** 0.
- **Opened.** Only its list and briefs.
- **Part 2.** One message (5,508 characters) holding piece L10219-10257 alone (15 claims). In part 1 that piece had shared a message with L10171-10211. With part 2 there are 3 JSON messages in all, one piece written twice.
- **Spent to no use.** Part 2 in full (input 103,122, output 2,469, 1 reply) is a rewrite of a piece already written in part 1, plus the part-1 repeated read named above.

## My own tool calls (this part)
- Bash 1: a read-only run of my two scratch scripts under /tmp/claude-0/-home-user/ed640c13-b3ad-59a9-91ce-31bce18cbcdc/scratchpad/ over runs 634, 617, 619, 620, 622 and 628. It ran the figures command, git log for the plan, and read agent-runs.jsonl, the transcripts and the pieces lists. It also listed the transcripts directory.
- SubagentHandback 1 (this report).
- That makes 2 for this part. With my first report's 9, the run has made 11 tool calls against 30, with no sub-agents and no graph writes.
