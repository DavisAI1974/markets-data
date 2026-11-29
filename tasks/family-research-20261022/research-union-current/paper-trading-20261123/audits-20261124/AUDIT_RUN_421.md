# Performance auditor run 421

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Performance auditor run 421

Audit of scout runs 419 and 420. SUB = /root/.claude/projects/-home-user/9952404b-b333-5150-bd81-af2f82d7bd4c/subagents. I read both transcripts with jq and printed no transcript text. I wrote no file in the repositories. I saved scratch copies of the hand-backs under the session scratchpad only. The limits below are each run's own plan file. They are not the 16 / 200,000 / 20 minutes in the brief, which are my own.

## Run 419
Scout, claude-haiku-5-5, agent a23006f545d743595. It ended by handing back three times, as one run, sent on twice by message.

(1) The eight limits, plan against figure reached:
- Model calls: limit 40. The transcript has 25 distinct replies.
- Sub-agents: limit 0. The line and the transcript both show 0.
- Concurrent workers: limit 1. One thread, no Agent calls.
- Tool calls: limit 40. The transcript has 55, which is 15 over. The 55 are Read 32, Grep 13 and Glob 10. The 3 SubagentHandback calls are not counted.
- Tokens: limit 350,000. The harness total is 270,133, under the limit. Its three hand-back totals were 178,654, 251,503 and 270,133.
  - Transcript, four figures: fresh input 54, cache written 266,929, cache read 3,432,572, output 38,054. The first three sum to 3,699,555, which is the line's input_tokens.
  - I could not reconcile the harness total with the transcript sum.
- Wall clock: limit 1,800 s. The transcript runs 19:15:10.306Z to 19:20:07.550Z, which is 297.244 s and matches the line's 297,244 ms.
- Retries: limit 0. None seen. The two later parts were messages from the coordinator, not retries.
- Graph writes: limit 0. The scout had no write tool, and the transcript shows none.
- Plan in git before the first timestamp: yes. Commit 803470a8, 2026-11-29T19:01:15Z, adds run-0419.json and run-0420.json. The first timestamp is 19:15:10Z.

(2) The line against the transcript:
- The newest line (tokens_reported 270,133) matches the transcript on replies 25, tool calls 55, hand-backs 3, sub-agent calls 0, wall clock and the four token figures.
- The transcript holds three hand-backs.
- The hand-backs' own counts differ from the transcript:
  - Part 1 says "30 of 40". The transcript has 33 calls before it.
  - Part 2 says 16. The transcript has 16.
  - Part 3 says 5. The transcript has 6.
  - The hand-backs state 51 in all. The transcript has 55.
- Kept report: /home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/scout-20261124/SCOUT_RUN_419_TICKETS_40_41_05_THE_INVENTORY_FOR_THE_30_MINUTE_TEST.md.
  - I compared it with the three hand-backs, ignoring blank lines. The only difference in the text is in item N4 of part 3. The deleted number is replaced by "[figure deleted]", and that is the only word-level difference.
  - What the file adds is a 4-line header and three "Hand-back N of 3" headings, which are not in the transcript.
  - Commit 0274ec5f also changed two lines of ROOT_GAMEPLAN_DECISIONS.md, outside the report. Its message says this was where the number stood without its sign.
- Word counts against the 900 cap. By `wc -w` the three parts are about 1,320, 1,351 and 679 words. Parts 1 and 2 are over 900. The brief let it shorten lines but not exceed the cap.
- Opened beyond the brief:
  - No file outside the named places had its contents read.
  - It never read BRIEF_STANDING_20261124.md, which HEAD.md names as read-first.
  - It ran Glob `**/*` over whole folders (paper-trading-20261123, tickets-44-20261124, strategy-20261123-claude, ng-blind) and Glob over all of markets-data for file names.
  - It read its own overflow files under tool-results.
  - Three early paths with a "WORK/" prefix did not exist, and it said so in its hand-back.
  - It wrote and ran nothing.
- It opened no .parquet or .png file. Its only matches for those words are in its own hand-back text. It did list their names through Glob.
- Three pointers checked against the files:
  - monitor.html:24 is `<section id="chart" ... <h2 id="chart-title">Price</h2>`. It holds the price chart as stated.
  - ROOT_GAMEPLAN_DECISIONS.md:6752 is Greg's request for a price graph and P/L for each trade, dated 2026-11-24. It holds.
  - decider_v2.md:1 is "# decider_v2: what it skips and what it takes". It holds.
  - One I could not confirm: root/research_columns.py:104 is `for k in range(n):`. The hand-back cites 104-174 for the research columns, and I did not read that range.

(3) Where the spend went:
- Replies: 25. Cache-read share of input is 92.8%. Cache read per reply averages 137,303, with the largest 262,322.
- Tool calls per reply: about 2.2. By kind, Read 32, Grep 13 and Glob 10.
- Largest tool result: 47,477 characters, a Read of ROOT_GAMEPLAN_DECISIONS.md. A saved tool-result file Read is next at 45,510.
- The cost is the length of the decisions file read in slices and the growing context re-read on each reply.

## Run 420
Scout, claude-haiku-5-5, agent a36d82c7aee7d9010. Handed back once.

(1) The eight limits, plan against figure reached:
- Model calls: limit 40. The transcript has 12 distinct replies.
- Sub-agents: limit 0. The line and the transcript both show 0.
- Concurrent workers: limit 1. One thread.
- Tool calls: limit 40. The transcript has 38. They are Read 18, Grep 18, Glob 1 and Bash 1. The Bash call was refused with "No such tool available: Bash".
- Tokens: limit 300,000. The harness total is 134,888, under the limit.
  - Transcript, four figures: fresh input 24, cache written 129,921, cache read 644,073, output 14,172. The first three sum to 774,018, which is the line's input_tokens.
  - I could not reconcile the harness total with the transcript sum.
- Wall clock: limit 1,800 s. The transcript runs 19:15:10.310Z to 19:16:14.211Z, which is 63.9 s and matches the line.
- Retries: limit 0. None seen.
- Graph writes: limit 0. None; the scout had no write tool.
- Plan in git before the first timestamp: yes, the same commit 803470a8.

(2) The line against the transcript:
- Two lines exist for this run. The first has tokens_reported null. The newest has 134,888. Replies 12, tool calls 38, hand-backs 1 and the token figures match the transcript.
- The transcript holds one hand-back.
- The hand-back's own count is wrong. It says "Read 9, Grep 22, Glob 1, Bash 1 ... total 36 of 40". The transcript has Read 18, Grep 18, Glob 1 and Bash 1, total 38.
- Word count against the 900 cap: about 1,255 by `wc -w`. It is over.
- Opened beyond the brief:
  - Nothing outside what the brief and HEAD.md name.
  - It read BRIEF_STANDING, the plan, its own plan file and feed_rows.py.
  - It also grepped Markets/root and platform files named by the brief.
  - It wrote nothing and ran nothing. The one Bash attempt, a read-only git log, ls and grep, was refused by the harness.
- Three pointers checked against the files:
  - feed.py:44 is `def apply(self, fields, *, source_sha256, index, local_ns, snapshot=False)` in MboTape. It holds.
  - session.py:315 is `self.stream = self.feed.messages()`. It holds.
  - session.py:394 is `if not self._ask_decider(signal, e):`, inside the 391-395 block the hand-back cites. It holds.
  - trial.py:334 is `for stored in session.feed.week:`. It holds.

(3) Where the spend went:
- Replies: 12. Cache-read share of input is 83.2%. Cache read per reply averages 53,673.
- Tool calls per reply: about 3.2, with several calls per reply. By kind, Read 18, Grep 18, Glob 1 and Bash 1.
- Largest tool result: 27,508 characters, a Read of BRIEF_STANDING_20261124.md. Next is 16,220, a Read of the PLAN_40 file.

Nothing was averaged or totalled across the two runs. Both were checked against their transcripts. I audited runs 419 and 420.
