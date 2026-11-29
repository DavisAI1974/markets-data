# Performance auditor run 373

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Performance auditor run 373

## Run 372
Scout, claude-haiku-5-5 (the transcript's only model), ended by hand-back. Checked against its transcript, agent-aef26cbf20bb65dd0.jsonl.

**(1) Limits against figures reached**
- max_model_calls 35: 9 replies (distinct message.id).
- max_tool_calls 35: 24 by name, with the hand-back apart. Read 14, Grep 8, Glob 2, plus 1 SubagentHandback. Its own tally in the report is "24 (Read x14, Glob x2, Grep x8)", which matches.
- max_tokens 250,000: harness total 98,088. Transcript, each reply once: input 18, cache_creation 92,056, cache_read 502,552, output 10,303.
- max_wall_clock_s 1200: transcript 15:22:28.576 to 15:23:16.161 = 47,585 ms. Harness 47,629 ms.
- max_sub_agents 0: 0.
- max_retries 0: nothing in the transcript is a retry, in the sense of the same call made again.
- max_graph_writes 0: 0.
- max_concurrent_workers 1: 1.
- Plan in git before the first timestamp: yes. run-0372.json was added in 2d8829c7 at 15:22:20, 8 s before the first timestamp (15:22:28).

**(2) The line against the transcript**
- The newest line for run 372 has tokens_reported 98,088, with a tokens_note saying the harness total "was not given". Its `corrects` field says the figure came after the line was written.
- The line gives input_tokens_fresh 18, cache_written 92,056, cache_read 502,552 and output 10,303. Each matches the transcript.
- The line gives model_replies 9, tool_calls 24, hand_backs 1 and sub_agent_calls 0. Each matches.
- The line's wall_clock_ms is 47,585 and the harness says 47,629, a difference of 44 ms.
- The transcript holds a hand-back, SubagentHandback ×1, with result "Report delivered to your caller."

**(3) Where the spend went**
- Cache-read share is 502,552 of 594,626 input-side tokens (84.5%), about 55,839 per reply.
- 24 tool calls over 9 replies, plus the hand-back.
- By kind: 14 Read, 8 Grep, 2 Glob.
- Empty searches: 2.
  - Grep `precision|recall|gold set` in tools/kgraph: "No matches found".
  - Grep for the loop names in experiments/: "0 matches".
  - Neither was narrowed and made again. The report states both searches as not found.
- "Saved to a file" or "omitted long line" in a tool result: 0 searches. The one text hit is inside the Read of its own brief s372.txt.
- Largest tool result: Read of /home/user/Markets/tools/ratchet/loop.py, 30,199 characters. Next are Read of the questionnaire at 16,716 and Read of ready.py at 14,018.
- It wrote and ran nothing. There were no Write, Edit or Bash calls.

**Six spot checks** (path:line in the report against the file):
1. programs/packet_graph_v1.md:16 holds `direction: null  # Greg has not chosen the figure this loop goes by`. It is what the report says.
2. programs/paper_rules.md:35 holds `direction: null  # Greg has not chosen the figure this loop goes by...`. It is what the report says.
3. tools/ratchet/ready.py:31-33 holds NO_DIRECTION ("no figure is chosen for keeping or reverting...") and HAND_OFF ("...starting the loop needs Greg's go"). The report gives HAND_OFF at line 33. It is what the report says.
4. tools/ratchet/loop.py:196 holds `p = subprocess.Popen(program.command, shell=True, ...)`. Line 271 holds `tid = dag.push(hypothesis=...`. Both are what the report says.
5. tools/kgraph/extract.py:98 holds `BRIEF_HEAD = """You are the READER...`. Lines 111-113 hold the 6-to-30-word quote rule. Both are what the report says.
6. tickets-44-20261124/22.md:5 holds "Blocked by: Greg's go and Greg's figure". Questionnaire lines 58-60 hold the "Ticket 22" heading and an empty ">" answer line. Both are what the report says.

I also read platform_decider.md:42 (`direction: null`) and 29.md:5 ("Blocked by: Greg's decision on who makes the gold set"). Both are what the report says.

My own tool calls: 6 Bash, plus the hand-back. This is more than the 3 or 4 Bash calls the brief asked for.
