# Performance auditor run 387

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Performance auditor run 387

The plans name session_017eY1WRk7aoM3UuyCUvkuSc, and the transcripts are in SUB for session 462f31fb. All three plans are commit 7f6f9019, added 2026-11-29T15:24:10+00:00. Each run's first transcript timestamp is 17:20:31Z, so every plan was in git before its run started.

How I measured: `jq -s` on `SUB/agent-<id>.jsonl`, with usage taken once per `message.id` and `tool_use` items counted by name. I compared the newest line in `agent-runs.jsonl` for each run, and there is one line per run. I compared each kept read with the hand-back by `cmp` on process substitution, so nothing was written.

## Run 384
Agent a02edb6fe239b2cc6, scout, model claude-haiku-5-5. Ended by hand-back. Plan `run-plans/run-0384.json`.

(1) Limits against the figure reached:
- max_model_calls 6: 2 replies.
- max_sub_agents 0: 0.
- max_concurrent_workers 1: see the side-by-side section below.
- max_tool_calls 6: 1 (one Read).
- max_tokens 250000: the harness total on the line is 47854. The transcript's four figures are fresh 4, cache written 27979, cache read 20217 and output 19938. Those sum to 68138, of which 48200 is input.
- max_wall_clock_s 900: 61.702 s (17:20:31.019Z to 17:21:32.721Z).
- max_retries 0: no re-prompt message in the transcript.
- max_graph_writes 0: the only tools used were Read and SubagentHandback, so none.
- Plan in git before the first timestamp: yes.
- No limit was passed.

(2) Line against transcript:
- Every field I compared matches: the four token figures, replies 2, tool_calls 1, hand_backs 1, sub_agent_calls 0, wall_clock_ms 61702, and the started and ended times.
- The transcript holds a hand-back, a SubagentHandback call of 18382 characters.
- The line's own outcome says "49 claims on lines 3 to 34; one tool call (the Read of its brief)". The transcript has 1 Read and the kept read has 49 claims, with `line_start` from 3 to 34. The two agree.
- The harness total on the line (47854) is not any sum of the transcript's figures that I could match.

(3) Spend:
- Reply 1 was the Read, with 65 output tokens. Reply 2 wrote a 16984-character text block, then a thinking block, then the 18382-character hand-back in the same reply. Reply 2 output was 19873 tokens.
- Cache read was 20217 of 48200 input tokens (41.9 percent), or 10108.5 per reply.
- Tool calls per reply: 0.5 (1 in 2 replies). By kind: Read 1.
- The largest tool result is the Read of `/home/user/out/briefs/read-0384.txt`, 9338 characters (the file is 9200 bytes).

## Run 385
Agent a3faa1842195544d3, scout, model claude-haiku-5-5. Ended by hand-back. Plan `run-plans/run-0385.json`.

(1) Limits against the figure reached:
- max_model_calls 6: 2 replies.
- max_sub_agents 0: 0.
- max_concurrent_workers 1: see the side-by-side section below.
- max_tool_calls 6: 1 (one Read).
- max_tokens 250000: the harness total on the line is 55982. The transcript's four figures are fresh 4, cache written 28499, cache read 20217 and output 27546. Those sum to 76266, of which 48720 is input.
- max_wall_clock_s 900: 89.514 s (17:20:31.022Z to 17:22:00.536Z).
- max_retries 0: no re-prompt message.
- max_graph_writes 0: none.
- Plan in git before the first timestamp: yes.
- No limit was passed.

(2) Line against transcript:
- Every field I compared matches: the four token figures, replies 2, tool_calls 1, hand_backs 1, sub_agent_calls 0, wall_clock_ms 89514, and the times.
- The transcript holds a hand-back of 38420 characters.
- The line's outcome states "one tool call (the Read of its brief)", and the transcript has 1 Read. It states no claim count.

(3) Spend:
- Reply 1 was the Read. Reply 2 was a thinking block, then the 38420-character hand-back, with 27481 output tokens.
- Cache read was 20217 of 48720 input tokens (41.5 percent), or 10108.5 per reply.
- Tool calls per reply: 0.5. By kind: Read 1.
- The largest tool result is the Read of `/home/user/out/briefs/read-0385.txt`, 11948 characters (the file is 11597 bytes).

## Run 386
Agent a4c29bedda9be5da6, scout, model claude-haiku-5-5. Ended by hand-back. Plan `run-plans/run-0386.json`.

(1) Limits against the figure reached:
- max_model_calls 6: 3 replies.
- max_sub_agents 0: 0.
- max_concurrent_workers 1: see the side-by-side section below.
- max_tool_calls 6: 1 (one Read).
- max_tokens 250000: the harness total on the line is 59210. The transcript's four figures are fresh 8, cache written 47914, cache read 48706 and output 30732. Those sum to 127360, of which 96628 is input.
- max_wall_clock_s 900: 94.050 s (17:20:31.024Z to 17:22:05.074Z).
- max_retries 0: the transcript holds one harness message "[handback-send-enforce] Your report has not been delivered. Call SubagentHandback(...) now". It came after reply 2 ended its turn with a 29181-character text block and no hand-back call. Reply 3 then made the call. I report this as one re-prompt; whether it counts as a retry is for the main session.
- max_graph_writes 0: none.
- Plan in git before the first timestamp: yes.
- No limit was passed.

(2) Line against transcript:
- Every field I compared matches: the four token figures, replies 3, tool_calls 1, hand_backs 1, sub_agent_calls 0, wall_clock_ms 94050, and the times.
- The transcript holds a hand-back of 31614 characters.
- The line's outcome states "one tool call (the Read of its brief)", and the transcript has 1 Read. It states no claim count.

(3) Spend:
- Reply 1 was the Read. Reply 2 wrote the text block of 29181 characters (19375 output tokens) and ended its turn. Reply 3 repeated the content as the 31614-character hand-back (11292 output tokens, after the re-prompt).
- Cache read was 48706 of 96628 input tokens (50.4 percent), or 16235.3 per reply.
- Tool calls per reply: 0.33 (1 in 3 replies). By kind: Read 1.
- The largest tool result is the Read of `/home/user/out/briefs/read-0386.txt`, 11735 characters (the file is 11390 bytes).

## Also asked, for each of the three
- **Files opened:** each opened only its own brief, `/home/user/out/briefs/read-0384.txt`, `read-0385.txt` and `read-0386.txt` respectively. Each has exactly one Read and no other tool but SubagentHandback.
- **Kept read against hand-back:** for each, `cmp` of the hand-back message (`jq -r`, which adds one newline) against `reads-20261129/read-038N.json` shows them identical. The kept read is the hand-back message byte for byte plus one newline, and `jq` parses it as valid JSON.
- **Claims** (`jq '.pieces[0].claims|length'`): 384 has 49, 385 has 114, 386 has 88. Each has 1 piece, and every claim's lines fall inside its piece.
- **Numbered lines of its piece with no claim.** Where a line is blank in the brief I mark it (blank) and list the non-blank ones separately.
  - 384, piece lines 1 to 34: 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 18, 20, 21, 22, 24, 25, 26, 27, 28, 29, 30, 31, 33. Blank among them: 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 31, 33. Non-blank: 1, 5, 9, 13, 21, 25, 26, 27, 28, 29, 30.
  - 385, piece lines 1 to 87: 1, 2, 4, 5, 6, 15, 16, 17, 19, 21, 23, 24, 25, 27, 29, 31, 32, 33, 35, 37, 39, 40, 41, 43, 45, 47, 48, 49, 51, 53, 55, 56, 57, 59, 61, 63, 64, 65, 67, 69, 71, 72, 73, 75, 77, 79, 80, 81, 83, 85, 87. Blank among them: 2, 4, 6, 15, 17, 19, 21 and every odd line to 87, plus 87 itself. Non-blank: 1, 5, 16, 24, 32, 40, 48, 56, 64, 72, 80.
  - 386, piece lines 88 to 171: 88, 89, 91, 93, 95, 96, 97, 99, 101, 103, 104, 105, 107, 109, 111, 112, 113, 115, 117, 119, 120, 121, 123, 125, 127, 128, 129, 131, 133, 135, 136, 137, 138, 139, 140, 142, 143, 144, 146, 147, 148, 150, 152, 153, 154, 170. Blank among them: the odd lines 89 to 135, plus 136, 138, 140, 142, 144, 146, 148, 150, 152, 170. Non-blank: 88, 96, 104, 112, 120, 128, 137, 139, 143, 147, 153, 154.
- **Started side by side:** the three transcripts' first timestamps are 17:20:31.019Z, 17:20:31.022Z and 17:20:31.024Z, within 5 ms of each other. Their windows overlap until 17:21:32.7Z (run 384 ends), 17:22:00.5Z (385) and 17:22:05.1Z (386). So the main session started the three at the same moment, as three concurrent workers. Each plan's max_concurrent_workers is 1, so the three ran at three against a plan figure of 1 each. This is a difference from the plan, not a limit any run could have stopped at.

## Open points
- Runs 384 and 386 each wrote the full JSON twice (a text block, then the hand-back). In 384 the text block was 16984 characters, and in 386 it was 29181. The runs show it; I have no figure for the cost beyond the output-token counts above.
- The harness totals on the lines (47854, 55982 and 59210) are below the sum of the transcript's four figures in every run. I did not find a rule that links them.

## My own tool calls (true count, hand-back apart)
- Read: 2 (the brief, then the standing brief).
- Bash: 8. One of those, the fourth data call, was denied by the permission classifier. It tried to redirect hand-back text to files under /home/user, and nothing was written. The other seven ran read-only.
- Grep, Glob: 0.

