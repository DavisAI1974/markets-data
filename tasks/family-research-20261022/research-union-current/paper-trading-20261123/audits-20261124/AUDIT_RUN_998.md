# Performance auditor run 998

**Runs audited in this hand-back:** reviewer 994 (ticket 28), reviewer 996 and reviewer 997 (ticket 45's two readers). Builders 993 and 995 and later runs have no block yet. Each is checked against its kept transcript; none is "from the record alone".

**Kept copies.** For all three, the sha256 and byte count of the unzipped transcript equal those in `run-0NNN.json`.

**One finding holds for all three lines, stated once here and again under each run.**
- `started_at` in each line is `2026-12-25T12:13:37.305Z` and `wall_clock_ms` is measured from it.
- That stamp is not the run's start. It is the first `queued_command` attachment, a message of the main session's conversation carried into the sub-agent's transcript.
- The recorder takes the earliest and latest stamp of every line (`/home/user/Markets/tools/kgraph/run_record.py:113-114` and `:152-153`). Its `missing` check measures by the same rule, so it would not name the difference.
- **Smallest change:** take the start from the first `user` line that carries the brief.
- **What it changes:** `started_at` and `wall_clock_ms` only. Tokens, replies and tool calls are unaffected.
- **Check after a change:** the three kept transcripts should give 307,552, 297,105 and 311,077 ms.
- I did not look at other runs' lines for this.

## Run 994

Reviewer, `claude-opus-5-6`, ticket 28. It ended with one hand-back.

**(1) Limits**

| Limit | Figure | Reached |
|---|---|---|
| max_model_calls | 40 | 8 replies |
| max_sub_agents | 0 | 0 |
| max_concurrent_workers | 1 | 1 |
| max_tool_calls | 40 | 21 (Bash 18, Read 3), plus the hand-back |
| max_tokens | 600,000 | harness total 174,885 |
| max_wall_clock_s | 3,600 | 307.6 s (12:27:12.697 to 12:32:20.249) |
| max_retries | 0 | 0; its report says it gave the `list` command a second time, in the order the program accepts |
| max_graph_writes | 0 | 0 seen |

- **Transcript tokens:** input 18, cache write 165,948, cache read 645,194, output 25,842. Their sum is 837,002; the plan measures `max_tokens` by the harness total.
- **Plan in git:** `b8d37514`, 12:27:05Z, plan and brief together. That is 7.7 s before the brief reached the run (12:27:12.697), and after the transcript's first stamp (12:13:37.305), which is a carried attachment.

**(2) Line against transcript**
- Tokens, the four-way split, replies (8), tool calls (21), hand-backs (1) and model agree.
- **Differs:** `started_at` is 12:13:37.305 against 12:27:12.697, and `wall_clock_ms` is 1,122,944 against 307,552.
- Its report's "Read 3, Bash 18: 21" agrees. It states no token or reply figure.
- The kept report file is the hand-back word for word under added head lines.
- Line's outcome: the 1,021, 588, 771 and 32 figures and "six points for the builder" are in the hand-back.

**Holds of its brief**
- No file of a repository edited. Its scripts and outputs are in the scratch folder `r994/`, where it also removed a `__pycache__`.
- No pytest, commit, push or fetch. `research_home list` was run, as the brief allows. No file of `b993` or `b995` was opened.
- No file of trade day 2023-10-18 was opened. Its report says that printing marked claims showed it lines carrying that trade day's old fourth figure, and that none is repeated.

**(3) Where the spend went**
- Cache read is 645,194 of 811,160 input (79.5%), 80,649 a reply. Tool calls per reply: 2.6.
- Largest tool result shown: Bash, the `e.py` analysis, 25,748 characters.
- **Longest wait:** about 60 s, 12:27:41 to 12:28:40, on the call batch holding `research_home list`.
- **Outputs over the harness's size limit:** three (32.2 KB, 46.9 KB, 44.8 KB). Each showed only a preview.
  - `c.txt` was then read from byte 300 for 24,000 characters after a filter, out of 33,005 bytes. The tail, the listings of left claims, was not shown by any later call I see.
  - `d.txt`: its rows at line 10000 and above were read by two later calls, cut at 165 characters.
  - The third was only searched for two words.
- Its report does not say these were read in part.

## Run 996

Reviewer, `claude-opus-5-6`, ticket 45, reader one (house rules). It ended with one hand-back.

**(1) Limits**

| Limit | Figure | Reached |
|---|---|---|
| max_model_calls | 90 | 12 replies (its report says about 13) |
| max_sub_agents | 0 | 0 |
| max_concurrent_workers | 1 | 1 |
| max_tool_calls | 90 | 46 (all Bash), plus the hand-back |
| max_tokens | 1,000,000 | harness total 310,150 |
| max_wall_clock_s | 5,400 | 297.1 s (12:51:17.317 to 12:56:14.422) |
| max_retries | 0 | 0 seen; one tool result is marked as an error |
| max_graph_writes | 0 | 0 seen |

- **Transcript tokens:** input 24, cache write 293,925, cache read 1,636,815, output 34,745. Their sum is 1,965,509.
- **Plan in git:** `ec55f973`, 12:51:06Z, 11 s before the brief reached the run and after the transcript's first stamp.

**(2) Line against transcript**
- Tokens, replies (12), tool calls (46), hand-backs (1) and model agree.
- **Differs:** `started_at` is 12:13:37.305 against 12:51:17.317, and `wall_clock_ms` is 2,557,117 against 297,105.
- Its "Bash 46" agrees. The line's "twelve points for a builder, six for the main session, five for Greg" matches the hand-back.
- The kept findings file is the hand-back word for word.

**Holds**
- No command opens reader two's findings, either `ticket-45-readers` folder, `b993`, `b995`, a row file or a trial's compressed records.
- No check file run, nothing edited, committed, pushed or fetched.
- It ran `python3 -m tools.kgraph.auditor_called --ticket` for seven tickets. That is a tool, not a check file.
- Nothing of trade day 2023-10-18's files was opened.

**(3) Where the spend went**
- Cache read is 1,636,815 of 1,930,764 input (84.8%), 136,401 a reply. Tool calls per reply: 3.8.
- All calls are Bash. They cover the tickets, `CLAUDE.md`, `AGENTS.md`, the manual, the agent files, the code the tickets name, and earlier scout and reviewer reports.
- Largest tool result shown: Bash, the command 33 read of a saved output, 23,389 characters.
- No waits on long commands. The last reply wrote the hand-back (16,223 output tokens).
- **Outputs over the size limit:** four.
  - `verify.py`, `falsifier_checks.py` with the prompt file, and `row_deciders.py` were read again in ranges.
  - The `auditor_called` output (176 lines, 47,279 bytes) was read in part: matching lines and one range.
- 27 of its commands cut lines with `cut -c`.

## Run 997

Reviewer, `claude-opus-5-6`, ticket 45, reader two (spec). It ended with one hand-back.

**(1) Limits**

| Limit | Figure | Reached |
|---|---|---|
| max_model_calls | 90 | 16 replies |
| max_sub_agents | 0 | 0 |
| max_concurrent_workers | 1 | 1 |
| max_tool_calls | 90 | 43 (Bash 40, Read 3), plus the hand-back |
| max_tokens | 1,000,000 | harness total 298,688 |
| max_wall_clock_s | 5,400 | 311.1 s (12:51:17.332 to 12:56:28.409) |
| max_retries | 0 | 0 seen |
| max_graph_writes | 0 | 0 seen |

- **Transcript tokens:** input 32, cache write 285,230, cache read 2,264,384, output 35,009. Their sum is 2,584,655.
- **Plan in git:** `ec55f973`, 12:51:06Z, 11 s before the brief reached the run and after the transcript's first stamp.

**(2) Line against transcript**
- Tokens, replies (16), tool calls (43), hand-backs (1) and model agree.
- **Differs:** `started_at` is 12:13:37.305 against 12:51:17.332, and `wall_clock_ms` is 2,571,104 against 311,077.
- Its "Read 3, Bash 40; 43" and "about 16 replies" agree.
- The kept findings file is the hand-back word for word.

**Holds**
- No command names reader one's findings, `b993`, `b995` or a daily row file.
- **The earlier readers' folder:** two recursive greps over `*.md` from the paper-trading folder walked `ticket-45-readers-20261129/`. I searched that folder for three of the searched strings (`what was expected`, `44,154`, `117,066`) and none is in it, so those greps printed no line of it.
- **Trial records:** it opened the two folders under `trials-20261129/`.
  - `signals.jsonl.gz` and `events.jsonl.gz` were read through `zcat` (first records and counts).
  - `question.json` was read in memory from `decider-mailbox.tar.gz`.
  - The dates in their headers are trade day 2023-10-02. They are a test trial's records, not the daily files. Its brief says "opens no stored row file or table"; whether these count is the main session's to say.
- No check file run, nothing edited, committed, pushed or fetched. Its one write was a `mkdir` of the scratch folder.
- **Trade day 2023-10-18:** no file of it opened. Its report says one printed range of the decisions file carried that trade day's step counts, and they are not repeated.

**(3) Where the spend went**
- Cache read is 2,264,384 of 2,549,646 input (88.8%), 141,524 a reply. Tool calls per reply: 2.7.
- Reading covered the tickets, the two spec lists (by line), code in Markets and the platform, earlier reports and the graph's records.
- Largest tool result shown: Bash, command 32, 29,932 characters.
- No waits on long commands. The last reply wrote the hand-back (13,456 output tokens).
- **Outputs over the size limit:** two.
  - The first (scout 917's report and other files, 33,613 bytes) was read back with lines cut at 900 characters and a stop at 26,000 characters: 240 of 326 lines.
  - The second (scout 487 and builder 910 sections, 32,029 bytes) was afterwards only searched for words.
- 25 of its commands cut lines with `cut -c`, and 6 used `head -c`.
- Its "scout 917 holds 2 of 8" rests on reads that include these cut ones. Its report does not say they were cut.

### For the main session

- **IMPLEMENTATION PROPOSAL:** the start-time rule in `run_record.py` named above. The lines of 994, 996 and 997 state wall clocks several times the runs' own.
- **Cut reads:** all three runs had outputs too large to show and read some only in part; the common head says no part is left unread. Smallest change: have a brief say to read a saved output to its end with `Read` by parts.
- **Files:** `/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/agent-runs.jsonl`, `.../transcripts/run-0994.jsonl.gz`, `run-0996.jsonl.gz`, `run-0997.jsonl.gz`.

**My own run so far:** 30 tool calls before this hand-back (Bash 28, Read 2). I wrote only to my scratch folder (unzipped transcripts, command and result extracts). I printed the three runs' commands and selected lines, not a transcript whole. No file of `b993`, `b995` or trade day 2023-10-18 was opened, and no AWS tool was called.

