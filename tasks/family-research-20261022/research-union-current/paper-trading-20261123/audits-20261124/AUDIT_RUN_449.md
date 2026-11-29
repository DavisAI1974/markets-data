# Performance auditor run 449

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Performance auditor run 449

Both runs were audited against their transcripts. Sources: the transcripts under /root/.claude/projects/-home-user/15294eac-f6bf-53fb-acff-b23737f586f0/subagents/, the newest line for each run in /home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/agent-runs.jsonl, and the plans in run-plans/. I ran inspection commands only and wrote nothing. Both transcripts hold their hand-back.

## Run 447
Reviewer, claude-opus-5-5 (agent a28a4f2dac1f6e0f9). It ended by handing back.

1. Limits against the figures reached:
- Model calls: 12 replies against 50.
- Sub-agents: 0 against 0.
- Concurrent workers: 1 against 1 (no sub-agents).
- Tool calls: 24 against 50 (Read 16, Bash 8; the SubagentHandback is not counted).
- Tokens: the harness total on the line is 95,201 against 500,000. The transcript's four figures are 24 fresh, 91,934 cache-written, 759,172 cache-read and 12,118 output.
  - The transcript's sum is 863,248, which is over 500,000 by 363,248. Cache-read is the whole of it. The plan says its limit is the harness's total, which stays under.
- Wall clock: 123,658 ms on the line, 123,676 ms by the harness, against 3,600 s. The transcript runs 23:41:07.550 to 23:43:11.208.
- Retries: none seen, against 0.
- Graph writes: none seen, against 0.
- The plan was added to git at f9d60864, 2026-11-29T23:40:58Z, before the first timestamp 23:41:07Z.

2. The line against the transcript:
- Tool calls (24), replies (12), the four token figures, wall clock, sub-agents (0) and hand-backs (1) all match.
- The hand-back states "24 tool calls of 50" and "Read 16, Bash 8, Grep 0, Glob 0". Both match.
- The line's outcome lists "08 and 09" as MARKED DONE, NOT SHOWN. The hand-back carries that phrase on 2 lines.

3. Where the spend went:
- Cache-read share is 89.2% of input. That is about 63,300 per reply.
- There were 2.0 tool calls per reply.
- The largest result is 31,666 characters, a Read of BRIEF_STANDING_20261124.md. The next is 16,047, a Read of tools/README_AGENT_PROGRAM.md.
- Other reads: head, brief, plan, the ticket files, AGENTS.md, builder.md, scout.md and decider_v2.py.
- Bash was git show, stat and cat-file checks, plus greps.

Held-back and forbidden items:
- It did not open the other reader's hand-back or any first reader's file. No command or path names ticket-45-readers or reviews-2026.
- It ran no check file. There is no pytest, python3, sed -i or redirect-to-file in its commands.
- It opened no stored row file or table: no planes, parquet or gz path was read.
- It edited and wrote nothing.
- Deleted figure: no signed or unsigned decimal sits beside the words of the flow read in its hand-back. Answer: no. Its Bash commands mask decimals with sed.

Ticket blocks and length:
- All six tickets (07, 08, 09, 12, 39, 49) have a block, so none is left without one.
- The hand-back is 1,068 words in all, of which the six blocks are 841. Against 900 for the six blocks, that is under. It also has a "Speculation (labelled)" section.
- Against the standing 500-word head limit, the whole is over by 568 words. The brief's own 900 limit applies to the blocks.

## Run 448
Reviewer, claude-opus-5-5 (agent a926f48f8e77e8983). It ended by handing back.

1. Limits against the figures reached:
- Model calls: 5 replies against 50.
- Sub-agents: 0 against 0.
- Concurrent workers: 1 against 1 (no sub-agents).
- Tool calls: 13 against 50 (Read 11, Bash 2).
- Tokens: the harness total is 71,828 against 500,000. The transcript's four figures are 10 fresh, 68,806 cache-written, 182,627 cache-read and 6,596 output. The sum is 258,039, which is under 500,000.
- Wall clock: 65,907 ms on the line, 65,937 ms by the harness, against 3,600 s. The transcript runs 23:41:07.565 to 23:42:13.472.
- Retries: none seen, against 0.
- Graph writes: none seen, against 0.
- The plan was added to git at f9d60864, 2026-11-29T23:40:58Z, before the first timestamp.

2. The line against the transcript:
- Everything matches: 13 tool calls, 5 replies, the token figures, wall clock, 0 sub-agents and 1 hand-back.
- The hand-back states "Read 11, Bash 2" and "13 of 50". Both match.
- The line's outcome lists 08, 09 and 39 as MARKED DONE, NOT SHOWN, and says 07 and 12 rest on counts it did not run. The hand-back carries the phrase on 3 lines.
- Run 448's own outcome text says the commit ids were checked "(38 in Markets, 10 in markets-data)". That is taken from the hand-back and not counted again here.

3. Where the spend went:
- Cache-read share is 72.6% of input. That is about 36,500 per reply.
- There were 2.6 tool calls per reply.
- The largest result is 31,666 characters, a Read of BRIEF_STANDING_20261124.md. The next is 10,012, one Bash call, a git show --stat batch.
- It read only the briefs, the plan, the standing brief and the seven ticket files. The other Bash call was a batch of cat-file and show-stat checks.

Held-back and forbidden items:
- It did not open the other reader's hand-back or any first reader's file.
- It ran no check file, edited nothing and wrote nothing. No pytest, python3, redirect or tee appears in its commands.
- It opened no stored row file or table.
- Deleted figure: no signed or unsigned decimal sits beside the words of the flow read in its hand-back. Answer: no.

Ticket blocks and length:
- All six tickets (07, 08, 09, 12, 39, 49) have a block, so none is left without one.
- The hand-back is 964 words in all, of which the six blocks are 726, under 900. Against the standing 500-word head limit, the whole is over by 464 words.

No sub-agents ran in either run. Neither run's hand-back is a conclusion of mine on its findings; I audited spend and conduct only.
