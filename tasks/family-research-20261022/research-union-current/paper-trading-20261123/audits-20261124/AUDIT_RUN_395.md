# Performance auditor run 395

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Performance auditor run 395

## Run 394
Scout, claude-haiku-5-5, ticket 48, locating only. Ended by handing back.

(1) Limits (plan run-0394.json) against the figure reached:
- max_model_calls 35: 8 model replies (8 distinct message.id).
- max_sub_agents 0: 0 sub-agents. max_concurrent_workers 1. max_retries 0. max_graph_writes 0 (no write of any kind).
- max_tool_calls 35: 24 true (13 Read, 11 Grep, 0 Glob), plus 1 SubagentHandback not counted. The line says 24. The harness says 24. The run's own tally says 24 (13 Read, 11 Grep, 0 Glob). All three agree.
- max_tokens 250000: the harness total is 118,444. The transcript's four figures are fresh input 16, cache written 104,895, cache read 434,520, output 29,678. Input sums to 539,431 and all four sum to 569,109, so the transcript's sum is above the harness total.
- max_wall_clock_s 1200: 124.830 s (15:50:48.615Z to 15:52:53.445Z). The harness says 124,847 ms.
- The plan was added in git as c326c2e6 at 15:50:32Z, 16 s before the first timestamp. Yes.

(2) The line against the transcript. The newest line is line 613 and it has tokens_reported 118444. Line 612, the older one, has null. All other fields match the transcript: the four token figures, 8 replies, 24 tool calls, wall 124,830 ms, started_at and ended_at, 1 hand-back, 0 sub-agents. No difference. The transcript holds the hand-back (SubagentHandback, the 24th call plus one). The line's "24 tool calls of 35" matches.

(3) Where the spend went.
- Tool calls by kind: Read 13 (the brief, plan, ticket, move_steps.py, in_play.py, KNOWN_AT json, quote_runs.py, research_threads.py three times, ROOT_GAMEPLAN_DECISIONS.md twice). Grep 11. 24 calls over 8 replies is 3 per reply.
- Cache read was 80.6% of input, about 54,315 per reply.
- Empty searches: 1, the Grep of MARKET_DATA_INDEX.md ("No matches found"). It was not made again. The report states that no match was found.
- No result said "saved to a file" or "omitted long line".
- One Grep hit its head_limit of 80. The report says it was truncated. Other Greps were re-aimed at narrower paths and patterns.
- Largest tool result: Grep on research-union-current for `root-rows-|CALC-move_steps|calc-move_steps-facts`, 18,922 characters. Next largest: Grep on `move_steps|CALC-move|calc-move` over *.md, 12,687.
- It wrote and ran nothing. Its tools were Read and Grep only. No .parquet was opened.
- The report is 1,102 words in total, including question 1's list. The brief's cap was 900 words apart from that list.

Six spot checks of its pointers, six files:
1. move_steps.py:25-26. Line 25 is BOOK = [best_bid_size, best_ask_size, best_bid_orders, best_ask_orders, bid_total_size, ask_total_size]. Line 26 is READS = in_play.READS + BOOK. Matches the report.
2. in_play.py:19. READS = [received_time_ns, action, side, size, price, best_bid, best_ask]. Matches.
3. research_threads.py:395 and :401. Line 395 is the "how much of a move was left at its first step" tally. Line 401 is "the {name} line at the first step". Matches.
4. ROOT_GAMEPLAN_DECISIONS.md:2506-2514. It holds the four pods and the stored commits 6037f23, 33b3652, a76923a and 8a6175f. The lines 78,468; 84,596; 82,827; 78,277 are in the text. The day order is by the text's day list, as the report says.
5. LAYERS_OF_ROOT_ROWS_20231002_FOOTERS.txt:12. calc-move_steps-facts, files=1, rows=78468, ncols=32. Matches.
6. NEXT_SESSION_START_20261129AG.md:100. Branches root-rows-20231002/-0003/-0017/-0018 with tips 360fdaa, c8a0b75, 733442a, 1bd670e. Matches.

My own tool calls: 8 Bash. SubagentHandback is not counted. I made 8 replies and had no sub-agents.
