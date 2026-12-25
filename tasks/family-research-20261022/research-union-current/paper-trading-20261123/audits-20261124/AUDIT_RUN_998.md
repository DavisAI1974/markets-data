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

---

PART 2 OF THE AUDITOR'S REPORT (its second hand-back, word for word below; the first line of the hand-back, the same head as this file's first line, is not repeated):

**This part:** scout 999, reviewer 1000, builder 1001. Each is checked against its kept transcript. For all, the sha256 of the unzipped transcript equals the one in `run-NNNN.json`. All three kept report files are the hand-backs word for word under added head lines.

**Start times.** As in part 1, each line's `started_at` is the stamp of a carried attachment. The true start below is the first `user` line that carries the brief.

## Run 999

Scout, `claude-haiku-5-5`, locate mode, ticket 48 (N-20 d and e). Two hand-backs.

**(1) Limits**

| Limit | Figure | Reached |
|---|---|---|
| max_model_calls | 70 | 23 replies |
| max_sub_agents | 0 | 0 |
| max_concurrent_workers | 1 | 1 |
| max_tool_calls | 70 | **77**, over by 7 (Read 58, Grep 17, Glob 2), plus 2 hand-backs |
| max_tokens | 2,000,000 | harness total 153,197 |
| max_wall_clock_s | 3,600 | 387.0 s (13:03:27.504 to 13:09:54.518) |
| max_retries | 0 | 0 seen |
| max_graph_writes | 0 | 0 seen |

- **Transcript tokens:** input 50, cache write 497,240, cache read 3,754,325, output 84,010. Their sum is 4,335,625. The compaction's own model call is not among the 23 replies.
- **Calls past 70:** calls 71 to 75 read `CX11.json` to `CX15.json`. Calls 76 and 77 read the two lines of `research_layers_moves.py`. All of calls 44 to 77 (34) came after the main session's message: 32 rule files and 2 offset reads.
- **Plan in git:** `e706a873` 13:03:07Z and the brief's change `abd1473e` 13:03:19Z, both before the start. The second message's file, `f03f34a5` 13:07:52Z, is 8 s before it reached the run.

**(2) Line against transcript**
- The correcting line agrees on tokens, split, replies (23), tool calls (77) and hand-backs (2).
- **Differs:** `wall_clock_ms` is 902,727 against 387,000. The first line's 745,525 has the same start fault.
- **Its own count at hand-back 1:** "about 50 (Read about 24, Grep about 24, Glob 2)". The transcript shows 43 (Read 24, Grep 17, Glob 2).
- **At hand-back 2:** "Read: 34" agrees.

**The run ran out of context.** A compaction is stamped 13:06:24: 367,621 tokens down to 24,745, taking about 31 s. All 43 calls of part 1 were made before it (the last at 13:05:53). Hand-back 1 was written after it, at 13:07:16, from a 33,123-character summary. The line does not say this.

**Quoted words, matched by script**

Only hand-back 1's quoted fragments for three files were matched, against the versions then current.

| File | At the cited lines | Elsewhere in the file | Not found word for word |
|---|---|---|---|
| The one research file | 79 | 5 | 5 |
| `closing_pieces.py` | 30 | 0 | 3 |
| `closing_options.py` | 4 | 3 | 0 |

- **Not found, research file:** the H-15 entry (lines 353-372), "At the 200 ticks"; N-15 (678-684), one; N-20 (734-746), three. Among the N-20 ones, "(c) the HOLD pieces ..." drops the words "on those starts" with no ellipsis.
- **Not found, `closing_pieces.py`:** lines 295-310, 347-354 and 362-368. The last drops "(ups; the downs alike)" from inside the quote.
- **Hand-back 2:** 147 rule-text fragments match their files. The 5 that did not are faults of my own pattern.
- The brief asked for one line a hit with the whole sentence. Hand-back 1 groups hits by entry with line ranges and gives fragments.

**(3) Where the spend went**
- Cache read is 3,754,325 of 4,251,615 input (88.3%), 163,231 a reply. Tool calls per reply: 3.3.
- **Reading:** the one research file in 8 Reads, and the pages of four over-size Grep outputs read back with Read (68.9 KB, 49.3 KB, 27.1 KB, 135.9 KB). The broad patterns made those outputs, and the context ran out after them.
- Largest tool result shown: Read, call 40, 56,444 characters.
- Grep itself left out some long lines ("Omitted long"). Hand-back 1 names what it lost, and part 2 recovered it.
- **Smallest change:** have a locate brief over this many files cut into two runs, or have hits handed back before the next broad Grep, so quotes are written from text still held.

**The sandbox counts are still in markets-data.** Hand-back 1 copied them from `CL16.json`, and the kept report holds them at lines 257 and 490 (`scout-20261124/SCOUT_RUN_999_...md`). A pattern search also hits older graph claims and reads, the decisions file and the reports of scouts 554 and 559. It does not hit the one research file. I did not read those hits one by one. Builder 1001's task was CL16 only; whether these come out too is for the main session or Greg.

## Run 1000

Reviewer, `claude-opus-5-6`, ticket 28. One hand-back.

**(1) Limits**

| Limit | Figure | Reached |
|---|---|---|
| max_model_calls | 60 | 9 replies |
| max_sub_agents | 0 | 0 |
| max_concurrent_workers | 1 | 1 |
| max_tool_calls | 60 | 18 (all Bash), plus the hand-back |
| max_tokens | 800,000 | **harness total not given**; transcript sum 885,489 |
| max_wall_clock_s | 5,400 | 338.8 s (13:05:23.408 to 13:11:02.216) |
| max_retries | 0 | 0 seen |
| max_graph_writes | 0 | 0 seen |

- **Transcript tokens:** input 18, cache write 130,975, cache read 728,526, output 25,970. The plan measures `max_tokens` by the harness total, so that limit cannot be checked from the record.
- **Plan in git:** `9e2a56e4` 13:05:06Z, 17 s before the start.

**(2) Line against transcript**
- Tokens, split, replies (9), tool calls (18) and hand-backs (1) agree.
- **Differs:** `wall_clock_ms` is 970,425 against 338,808.
- Its "Bash 18, 19 with this hand-back" agrees.

**Holds**
- No check file or pytest run, and no commit, push or fetch.
- It ran the program's `due` from a copy of the code extracted into its scratch folder; it did not call `mark`.
- The brief said to read `/home/user/wt/b995` only by commit id and never its working tree. Its reads there are git reads by id, but one command at 13:08:01 also ran `ls /home/user/wt /home/user/wt/b995/tasty`, a listing of the working tree.
- Trade day 2023-10-18: no file of it opened. Its report says only a path and a branch name carrying the date appear in its printouts.

**(3) Where the spend went**
- Cache read is 728,526 of 859,519 input (84.8%), 80,947 a reply. Tool calls per reply: 2.0.
- It read reviewer 994's and builder 995's reports, the diff, the program and its check file, then its own Python over the graph at `d83c0398` and today.
- Largest tool result shown: 23,163 characters.
- **Outputs over the size limit:** two (33.3 KB and 38.9 KB), neither read back. The diff part was covered by later, narrower commands. The claim records of the first script were printed again for the two bases by the next script.

## Run 1001

Builder, `claude-sonnet-5-6`, ticket 50. One hand-back.

**(1) Limits**

| Limit | Figure | Reached |
|---|---|---|
| max_model_calls | 45 | 11 replies |
| max_sub_agents | 0 | 0 |
| max_concurrent_workers | 1 | 1 |
| max_tool_calls | 45 | 21 (Bash 10, Read 7, Edit 4), plus the hand-back |
| max_tokens | 600,000 | harness total 112,138 |
| max_wall_clock_s | 3,600 | 737.6 s (13:17:22.012 to 13:29:39.581) |
| max_retries | 0 | 0 |
| max_graph_writes | 0 | 0 |

- **Transcript tokens:** input 23, cache write 194,585, cache read 760,117, output 11,460. Their sum is 966,185.
- **Plan in git:** `2eed4f30` 13:17:13Z, 9 s before the start.

**(2) Line against transcript**
- Tokens, split, replies (11), tool calls (21) and hand-backs (1) agree.
- **Differs:** `started_at` is 13:12:29.194 and `wall_clock_ms` 1,030,387, against 737,569.
- Its "21: Bash 10, Read 7, Edit 4" agrees.
- The four files in `/home/user/out/b1001/` hold what the line says: 2 failed; 2 passed; 12 passed at 479 MB; 3 passed.

**Checks and commits**
- The two checks were run failing before the rule file was edited.
- All results were back at 13:29:03, and the commits were made by a later call at 13:29:17. Two commits, `b024ebb` (platform) and `290053c` (Markets), one file each.
- After the run, both working copies' tips moved to later commits (13:30 to 13:33) with no difference in content from the builder's two. Those were not the builder's.
- No push, fetch or pull, and no folder outside its two copies was edited.
- It disclosed two departures: the co-author line names Sonnet 5.6, and `[skip ci]` is on the Markets subject only.

**Waiting on locks, from stamps and file times**

| Wait | From | To | About |
|---|---|---|---|
| `heavy.lock` for the two-check run (the test itself 0.23 s; the earlier run with the same lock took 1 s) | 13:17:48.6 | 13:24:14.3 | 386 s |
| Both locks for the whole file (file written 13:28:04.6, run 15.8 s) | 13:24:20.3 | about 13:27:48 | 208 s |
| `heavy.lock` for the sandbox scan (file written 13:29:00.2, run 3.8 s) | about 13:28:05 | about 13:28:56 | 50 s |

- **That is about 644 s of the 737.6 s.** The last two are estimates from file times.
- The first wait was a foreground call. The next reply read only 7,360 tokens from cache and wrote 94,816 again, so the long wait cost a re-write of the prompt.
- The second was started in the background and then waited for by a blocking `until` loop (13:24:22.8 to 13:29:03.3, 280 s), where the standing brief says not to poll.

**(3) Where the spend went**
- Cache read is 760,117 of 954,725 input (79.6%), 69,102 a reply. Tool calls per reply: 1.9.
- Largest tool result shown: 17,400 characters. No output went over the size limit.
- `red.txt` was read through a filter, as it says.

### For the main session

- **IMPLEMENTATION PROPOSAL, the brief's peak figure:** the brief said the whole check file "peaks over 4 GB" and so took both locks. It measured 479 MB and 15.8 s. A brief for this file can name one lock. How much of the 208 s was owed to the second lock cannot be told from the transcript.
- **IMPLEMENTATION PROPOSAL, lock waits:** have a builder start any locked command in the background and end its reply, not wait in the foreground or in a loop.
- **Unchecked limit:** run 1000's line carries no harness token total.
- **Smallest change for run 999's kind of job:** as under its block.

**My own run:** 24 Bash calls for this part and one more read of the report and brief, 25 in all, before this hand-back. With part 1's 30 and its hand-back that makes 56 of the plan's 200. My quote-matching scripts and extracts are in my scratch folder only.

**What I read in part:** of run 999's kept report, everything, by parts (lines 146 to 244 in the last call). Of the hand-backs of 1000 and of the graph hits for the sandbox counts, selected lines only. No file of trade day 2023-10-18 was opened.

PART 3 OF THE AUDITOR'S REPORT (its third hand-back, word for word below; the first line of the hand-back, the same head as this file's first line, is not repeated; the blocks of runs 1002 and 1003).

**This part:** reviewer 1002 and builder 1003, each checked against its kept transcript. The sha256 of each unzipped transcript equals the one in `run-NNNN.json`, and `run-1003.part1` is a byte prefix of the whole. Both kept report files are the hand-backs word for word under added head lines. Start times are each run's own first `user` line.

## Run 1002

Reviewer, `claude-opus-5-6`, ticket 48 (N-20). One hand-back.

**(1) Limits**

| Limit | Figure | Reached |
|---|---|---|
| max_model_calls | 80 | 20 replies |
| max_sub_agents | 0 | 0 |
| max_concurrent_workers | 1 | 1 |
| max_tool_calls | 80 | 34 (Bash 27, Read 7), plus the hand-back |
| max_tokens | 1,200,000 | harness total 290,518 (from your message) |
| max_wall_clock_s | 7,200 | 3,216.3 s (13:57:36.555 to 14:51:12.849) |
| max_retries | 0 | 0 seen |
| max_graph_writes | 0 | 0 seen |

- **Transcript tokens:** input 40, cache write 1,443,057, cache read 2,673,880, output 46,955. Their sum is 4,163,932.
- **Plan in git:** `5da91206` 13:22:57Z, before the start.

**(2) Line against transcript**
- Tokens, split, replies (20), tool calls (34) and hand-backs (1) agree.
- **Differs:** `started_at` is 13:12:29.194 and `wall_clock_ms` 5,923,655, against 3,216,294.
- **Differs:** the line says the harness total "was not given"; your message gives 290,518.
- **Its report says "35 tool calls (Bash 28, Read 7)".** The transcript shows 34 (Bash 27, Read 7).

**The kernel kill**
- **The note:** it is on the result of one call, 14:39:40 to 14:49:11. That call started `run2.sh` in the background and waited for it. The note names no process.
- **Its own processes:** every `PEAK` line it shows is between 119 and 1,299 MB. One early line has exit 1 at 119 MB, a script fault. I see no sign that one of its runs was the one killed.
- **Other runs' live transcripts, commands and matching lines only:**
  - Run 1004's `headers.py` ended with "Killed" (call 14:43:30 to 14:43:52), inside this window.
  - Run 993 has the same note on a call of 14:40:42 to 14:47:33, whose own output shows a check peaking at 4,367 MB.
- **So:** 1004's process is the likely one killed. The transcripts do not prove that the three notes are the same kill.
- **One heavy thing at a time:** all of 1002's whole-trade-day scripts went through `research.lock`, each under 1.3 GB, within the two-lane rule. Whether the 4,367 MB run held both locks, and what lock `headers.py` held, belong to the blocks of 993 and 1004.

**Holds**
- Its writes are under `/home/user/out/r1002/`. No commit, push or fetch, no pytest, and no mention of trade day 2023-10-18 in its commands.
- It read the builder's program and check file by commit id. It also read `root/tape.py`, `root/calcs/move_steps.py` and `research_combine.py` from the builder's working tree, and ran with that tree on `PYTHONPATH`. The builder's commits change none of `root/`.
- At 14:16 it killed two processes (987 and 25049). By the `ps` lines, both were its own.

**(3) Where the spend went**
- Cache read is 2,673,880 of 4,116,977 input (64.9%), 133,694 a reply. Tool calls per reply: 1.7.
- **Cache re-writes after long waits:** replies 7, 9, 14, 16 and 18 wrote 1,189,800 of the 1,443,057 cache-write tokens. Each followed a call that waited past the cache's life.
- **Waiting calls:**
  - 228 s, 14:00:10: queued for the lock, then failed because `/usr/bin/time` does not exist here.
  - 601 s, 14:05:48: hit the call time limit and went to the background.
  - 574 s, 550 s and 571 s: `sleep` loops on `nohup` scripts it started itself. The standing brief says a long check is not polled.
  - 610 s: a second copy of the last wait, issued beside it.
- Largest tool result shown: 53,802 characters (builder 993's report).
- **Read in part:** the first over-size output (33,024 bytes: the READ-FIRST files and the column list) was read to line 70 of 201. I see no later command printing the rest, and its "Not read" section does not say so. The second over-size output was read whole in two parts.

## Run 1003

Builder, `claude-sonnet-5-6`, ticket 03b. Two hand-backs.

**(1) Limits, against the plan as written for the first task**

| Limit | Figure | First task | Whole run |
|---|---|---|---|
| max_model_calls | 70 | 16 replies | 44 replies |
| max_sub_agents | 0 | 0 | 0 |
| max_concurrent_workers | 1 | 1 | 1 |
| max_tool_calls | 70 | 28 | 63 (Bash 39, Read 23, Grep 1) |
| max_tokens | 900,000 | harness 241,360 | harness 351,190, see below |
| max_wall_clock_s | 5,400 | 586.7 s | 3,464.3 s (13:40:46.762 to 14:38:31.073) |
| max_retries | 0 | 0 | 0 seen |
| max_graph_writes | 0 | 0 | 0 |

- **No limit was passed**, the widening included.
- **The harness total:** your message calls 351,190 the second part's. The line calls it the run's total. I cannot tell from the record whether it includes the 241,360. Either reading is under 900,000.
- **Transcript tokens, whole:** input 92, cache write 1,469,360, cache read 9,159,301, output 69,006. Their sum is 10,697,759.
- **Plan in git:** `ed4ebd94` 13:40:38Z, 8 s before the start. Messages 2 and 3 were committed before each reached the run.

**What the widening cost (after hand-back 1)**

| Figure | Added |
|---|---|
| Replies | 28 |
| Tool calls | 35 |
| Input tokens (of which cache write; cache read) | 8,053,504 (1,240,163; 6,813,283) |
| Output tokens | 45,717 |
| Wall clock, message 2 to hand-back 2 | 2,808.1 s |

**(2) Line against transcript**
- Tokens, split, replies (44), tool calls (63) and hand-backs (2) agree.
- **Differs:** `started_at` is 13:12:29.194 and `wall_clock_ms` 5,161,879, against 3,464,311.
- Its "28 of 70" and "63 of 70" agree.
- The files in `/home/user/out/b1003/` hold the counts it reports: 39 passed 15 skipped; 52 and 15; 71 and 15; `test_run_plan.py` 2 failed with 37 then 43 passed; dry run 264, 2, 106, 540 of 912 runs.

**Checks and commits**
- Five commits, `bd43db6`, `92e75fc`, `68c0202`, `131c2fb`, `cb414ee`. Each check result was back before its commit.
- For point A it cut the check file down to A's checks, ran and committed it, then restored the full file.
- It says it did not rerun `test_run_plan.py` after point D.
- The co-author line departs from the brief and message 2, and it says so.
- Its only run of `correct-start` on the real record was with `--dry-run`. No push or fetch, and no other working copy in its commands.

**(3) Where the spend went**
- Cache read is 9,159,301 of 10,628,753 input (86.2%), 208,166 a reply. Tool calls per reply: 1.4.
- **Cache re-writes after long waits:** replies 22, 33, 37 and 39 wrote 1,146,440 of the 1,469,360 cache-write tokens, each reading only 7,360 from cache.
- **Lock waits:**
  - The first run of the check file took 282 s for a 38 s test.
  - A 553 s call was the new checks queued behind its own `test_run_plan.py` run (559 s), on the same lock.
  - Point D's failing check was started at 14:09:45 and written at 14:35:41. It queued behind its own second `run_plan` run (to 14:18:12), then behind another holder. Ticket 44's page gives 14:35:41Z as the end of the main session's whole-suite lane, so that was very likely the holder.
- It waited by `until ... sleep` loops inside calls of up to 600 s, two of which hit the time limit.
- Largest tool result shown: 39,952 characters.
- **Read in part, as it says:** the dry-run file was not read whole as written; lines 800 to 913 were, and the rest in a shortened form.

### For the main session

- **IMPLEMENTATION PROPOSAL, waits:** in both runs most cache writing came from sitting in a call past the cache's life. Have the brief say to start a locked or long command with the harness's background option and end the reply, with no `sleep` loop and no `nohup`.
- **IMPLEMENTATION PROPOSAL, the lock queue:** while the whole suite holds `heavy.lock`, a builder's small check waits behind it. Do not start a builder that needs that lock while the suite lane is running.
- **IMPLEMENTATION PROPOSAL, briefs:** say that this machine has no `/usr/bin/time` and name `/home/user/out/bin/peak`; run 1002 lost a 228 s wait to it.
- **For run 1002's line:** the harness total (290,518) is missing, and its report's tool count is one high.
- **For run 1002's read:** the unread lines 71 to 201 include the column list behind its label check. If the labels matter for placing the tables, that part is not shown as read by eye.

**My own run:** 17 calls for this part (Bash 16, Read 1), 74 in all with the two earlier hand-backs, of the plan's 200. I read commands and matching lines of the live transcripts of runs 993 and 1004 for the kernel kill only, and printed no transcript whole. No file of trade day 2023-10-18 was opened.

PART 4 OF THE AUDITOR'S REPORT (its fourth hand-back, word for word below; the first line of the hand-back, the same head as this file's first line, is not repeated; the blocks of runs 1004 and 1005).

**This part:** builder 1004 and reviewer 1005, each checked against its kept transcript. The sha256 and byte count of each unzipped transcript equal those in `run-NNNN.json`. Both kept report files are the hand-backs word for word under added head lines. Each plan and brief was in git at `8626ac89`, 14:41:55Z, 9 s before the run started.

## Run 1004

Builder, `claude-sonnet-5-6`, ticket 44. One hand-back.

**(1) Limits**

| Limit | Figure | Reached |
|---|---|---|
| max_model_calls | 220 | 125 replies |
| max_sub_agents | 0 | 0 |
| max_concurrent_workers | 1 | 1 |
| max_tool_calls | 220 | 159 (Bash 121, Read 38), plus the hand-back |
| max_tokens | 3,000,000 | harness 303,567 |
| max_wall_clock_s | 14,400 | 5,121.1 s (14:42:04.240 to 16:07:25.343) |
| max_retries | 0 | 0 seen |
| max_graph_writes | 0 | 0 seen |

- **Transcript tokens:** input 264, cache write 1,411,533, cache read 28,873,352, output 112,424. Their sum is 30,397,573.

**(2) Line against transcript**
- Tokens, split, replies, tool calls, hand-back and harness total agree.
- **The start is mended:** `started_at` 14:42:04.240 is the run's own first message, and `wall_clock_ms` 5,121,103 matches (the harness gave 5,121,111).
- **Its report's own figures:**
  - "About 27.7M" cache reads; the transcript shows 28,873,352.
  - "About 2 h 10 min" of wall clock; the transcript shows 1 h 25 min.
  - 160 tool calls with the hand-back, which agrees.
- **Commits:** `a6fd4ef`, `940576e` (15:05:11), `aa9b969` (16:05:36), `6edd637`, `34b3363` (16:06:08). The check run of each changed test file had ended before its commit. As it says, three check files were not rerun after later program changes, and one `test_run_plan` check still fails.
- The one command it ran without a lock, after your message, printed 14,086 MB available.

**(3) Where the spend went**
- **What made the cache reads:** 125 replies, each re-reading a large context, 230,987 on average. They are spread over the whole run (by quarter of replies: 6.0M, 8.0M, 6.9M, 7.9M).
- The 10 replies that issued a wait loop or `sleep` read 2,420,388 of it. So waiting is a small part of the cache reads.
- **Cache re-writes after long idle:** replies 85, 106 and 112 (after 562 s, 1,199 s and 956 s) wrote 771,655 of the 1,411,533. Its `sleep` calls of 240 to 295 s caused no re-write.
- It polled with those `sleep` calls and `until` loops. The standing brief says a long check is not polled.
- Largest tool result: 70,521 characters.

**The heavy lock**
- It queued 15 checks and scripts on it, each waiting from 4 s to 2,359 s. The queues overlap: at least one of its commands was waiting for 4,873 s of its 5,121 s.
- Its own queued commands ran one at a time under that lock for 4,038 s in all.
- Another holder had the lock for about 890 s while one of its commands waited.
- **What the old rule cost:** the queue behind itself is the larger part. Under the new rule, every check file it ran except `test_ingest_decisions` (2,787 MB) had a peak under 2,000 MB read that morning, so those could have run side by side. I cannot say what the wall clock would then have been.
- **One thing to look at:** `scan_plans.py` held the heavy lock for 998.8 s (15:15:09 to 15:31:48) at a peak of 160 MB. `test_run_plan.py` took 468.5 s the first time and 1,000.8 s the second; I have not found why.

**Read in part, as it says:** the `catalog` and `headers` files, the layers' column tables, two READMEs and the writer programs.

## Run 1005

Reviewer, `claude-opus-5-6`, ticket 03b. One hand-back.

**(1) Limits**

| Limit | Figure | Reached |
|---|---|---|
| max_model_calls | 80 | 17 replies |
| max_sub_agents | 0 | 0 |
| max_concurrent_workers | 1 | 1 |
| max_tool_calls | 80 | 40 (Bash 37, Read 3), plus the hand-back |
| max_tokens | 1,500,000 | harness 208,847 |
| max_wall_clock_s | 5,400 | 5,004.0 s (14:42:04.250 to 16:05:28.280) |
| max_retries | 0 | 0 seen |
| max_graph_writes | 0 | 0 seen |

- **Transcript tokens:** input 34, cache write 904,404, cache read 1,529,585, output 28,353. Their sum is 2,462,376.

**(2) Line against transcript**
- Tokens, split, replies, tool calls, hand-back and harness total agree.
- **The start is mended:** `started_at` 14:42:04.250 is the run's own first message, and `wall_clock_ms` 5,004,030 matches (the harness gave 5,004,046).
- Its own "40 (Bash 37, Read 3)" agrees. Its "about 4,900 s" is near the 5,004 s measured.

**(3) Where the spend went**
- Cache read is 1,529,585 of 2,434,023 input (62.8%), 89,976 a reply.
- **Cache re-writes after long waits:** replies 11, 13, 14 and 15 wrote 732,005 of the 904,404, each reading nothing from cache.
- It waited by `while kill -0` loops of up to 595 s, several of them issued side by side on the same process.

**The heavy lock, measured** (queue start and end are read to about a minute)

| Script | Waited | Ran in |
|---|---|---|
| `start2.py`, first try | about 14:46 to 15:05, about 18 min | it then failed with a `KeyError` |
| `all.sh` | 15:05:15 to about 15:33, about 28 min | under a minute |
| `last.sh` | 15:34:32 to about 16:03:50, about 29 min | under a minute |

- That is about 75 of its 83 minutes. It also queued an `auditor_called` run behind them and killed it unrun at 15:04, its own process.
- **What it waited behind:** largely builder 1004's commands, `scan_plans.py` among them.
- **What the new rule does not yet cover:** its scripts had never had a peak read, so as the rule is written they are not small and would still take the lock. Of what it ran, only the `test_run_record` check had a peak on file (137 MB).

**Holds (both runs):** no push, fetch or pull in either run's commands. The only mentions of 2023-10-18 are `assert day != "2023-10-18"` guards in 1004's scripts.

**Read in part, as it says:** its large output files were compared by script; two builder lists and report 998 were not opened; three programs were read by line ranges.

### For the main session

- **IMPLEMENTATION PROPOSAL, new scripts:** have the briefs say that an agent's own read-only script runs under `/home/user/out/bin/peak` from its first try, and read the peaks of the usual commands once (`run_plan check`, `auditor_called`, `run_record` verbs). Without a peak the new rule does not free a reviewer's run like 1005.
- **IMPLEMENTATION PROPOSAL, long small programs:** a program like `scan_plans.py` (160 MB, over 16 minutes) should not sit on the heavy lock. It has a peak now, so the new rule lets it run beside the others.
- **IMPLEMENTATION PROPOSAL, waiting:** as in part 3, start a long command in the background and end the reply. The re-writes named above are what sitting through it cost in 1005 and, after idle, in 1004.
- **The lock rule is a memory rule only.** I have not checked whether any two of these files write to the same place when run side by side; the separate `--basetemp` condition covers pytest's own files.

**My own run:** 15 calls for this part (all Bash), 90 in all with the three earlier hand-backs, of the plan's 200. I read the two hand-backs by matching lines, and the command listings in cut lines. No file of trade day 2023-10-18 was opened.

PART 5 OF THE AUDITOR'S REPORT (its fifth hand-back, word for word below; the first line of the hand-back, the same head as this file's first line, is not repeated; the blocks of runs 995 and 1006 and of run 1000's second part).

**This part:** builder 995, reviewer 1006 and the second part of reviewer 1000, each checked against its kept transcript. Byte counts and sha256 of the unzipped transcripts equal those in `run-NNNN.json`, and the kept parts are byte prefixes of the wholes. The kept reports of 995 and 1006 are their hand-backs with head lines added. Both plans were in git before the start (`61271ae6`, `569bce13`).

## Run 995

Builder, `claude-sonnet-5-6`, ticket 28. Four hand-backs.

**(1) Limits, against the plan written for the first task**

| Limit | Figure | Reached | Passed by |
|---|---|---|---|
| max_model_calls | 80 | 102 replies | **22** |
| max_sub_agents | 0 | 0 | |
| max_concurrent_workers | 1 | 1 | |
| max_tool_calls | 80 | 102 (Bash 99, Read 2, Grep 1), plus 4 hand-backs | **22** (26 counting hand-backs) |
| max_tokens | 900,000 | harness 333,537 at the last hand-back | see below |
| max_wall_clock_s | 7,200 | 14,271.9 s (12:34:04.773 to 16:31:56.712) | **7,072** |
| max_retries | 0 | 0 seen | |
| max_graph_writes | 0 | 0; `mark` not run on the real graph | |

- **A third limit was passed that the report does not name:** model calls, 102 of 80. It says it cannot read that figure.
- **Tokens:** the four harness figures are 124,824, 248,112, 302,436 and 333,537. If each covers the run to that point, the limit holds. If each is its part's own, they add to 1,008,909 and pass it. The record does not say which.
- **Its wall clock:** it says "from about 12:31, roughly 14,400 s". Its own first message is 12:34:04.

**Waiting**
- **The heavy lock, measured for hand-back 3 and 4's stretch:** `p11-marks` waited about 1,075 s, `p11-context` about 2,140 s, and `p12-red` about 1,120 s before it was killed unrun. That is about 4,335 s of 14,272.
- **The research lock before hand-back 2:** some calls ran up to about 250 s longer than their checks. I cannot separate lock time from editing time there.
- **Between a hand-back and the next message:** 113 s, 67 s and 879 s, 1,059 s in all.
- **After the amended rule:** it stopped its queued command and ran without a lock, each run under 2,000 MB.

**What the widening cost**

| Stretch | Tool calls | Input tokens | Output tokens | Time |
|---|---|---|---|---|
| to hand-back 1 (the first task, with message 1 inside it) | 25 | 1,958,261 | 33,358 | 1,766 s |
| messages 2 and 3, to hand-back 2 | 35 | 7,237,227 | 68,844 | 5,840 s |
| message 4, to hand-back 3 | 31 | 9,452,061 | 30,160 | 5,427 s |
| message 6, stopped by message 7 | 11 | 3,507,447 | 16,218 | 180 s |

Message 1 arrived before hand-back 1, so its cost is not separable from the first task.

**(2) Line against transcript**
- The latest line agrees on tokens and their split, replies (102), tool calls (102), hand-backs (4), start and wall clock.
- Its own "102, and 106 with the four hand-backs" agrees.
- **Checks on the tip:** as it says, only `test_no_figure_cuts…` ran for `59e7561`. The other two check files were not rerun there.

**(3) Where the spend went**
- Cache read is 17,533,287 of 22,154,996 input (79.1%), 171,895 a reply.
- **Cache re-writes:** 18 large ones, 4,331,551 of the 4,621,493 cache-write tokens. They follow calls that sat through long waits.
- It waited by `for … sleep 10` and `until` loops of up to 591 s. The standing brief says a long check is not polled.
- Largest tool result: 25,577 characters.

## Run 1006

Reviewer, `claude-opus-5-6`, ticket 44. One hand-back.

**(1) Limits**

| Limit | Figure | Reached |
|---|---|---|
| max_model_calls | 80 | 24 replies |
| max_sub_agents | 0 | 0 |
| max_concurrent_workers | 1 | 1 agent, with up to nine check files running at once |
| max_tool_calls | 80 | 44 (Bash 40, Read 4), plus the hand-back |
| max_tokens | 1,500,000 | harness 342,977 |
| max_wall_clock_s | 5,400 | 1,341.4 s (16:09:22.578 to 16:31:43.938) |
| max_retries | 0 | 0 seen |
| max_graph_writes | 0 | 0 |

**(2) Line against transcript**
- Tokens (input 5,389,978; output 41,610), replies, tool calls, hand-back, start and wall clock agree.
- Its "about 25 model calls" and "about 25 minutes" are near 24 and 22.

**What ran side by side and what through the lock**
- **No lock, side by side:** `test_run_plan`, `test_known_at`, `test_stage4b_extract`, `test_short_page`, `test_stage4b_resolve`, `test_ingest_artifacts`, `test_stage3_proposer`, `test_thrown_out`. Each was started only with 6,000 MB or more available, with its own basetemp.
- **Heavy lock:** `test_ingest_decisions` (2,787 MB), then `test_no_figure_cuts…` (46 MB; it could have run beside the others).
- **Against the letter of the rule:** its own scripts had never been measured and ran with no lock. `cover.py` (292 MB) and `mutate.py` (438 MB) ran under `peak`; `l2.py`, `moves.py`, `leak2.py`, `spans.py` and `applied.py` ran without it.

**Wall clock beside run 1005**
- 1,341 s against 5,004 s. This is not like for like: the two read different work.
- All ten check files were done by 16:30:14, 20 minutes after the first started.
- **Side by side each file ran slower** than in earlier runs today: `test_run_plan` 1,227 s (468 s and 1,001 s before), `test_ingest_artifacts` 885 s (590 s and 647 s), `test_stage3_proposer` 201 s (69 s), `test_thrown_out` 253 s (82 s). The machine has 4 cores and other runs were working. I have not isolated the cause.

**(3) Where the spend went**
- Cache read is 4,740,578 of 5,389,978 input (88.0%).
- One wait on `test_ingest_artifacts` cost a re-write of 322,192 of the 649,352 cache-write tokens (reply 19, 16:25:08). It used an `until … sleep` loop that the brief ruled out.
- Largest tool result: 51,798 characters. Four results were too large to show at once.

**Read in part, as it says:** the proposal's tables by script; several READMEs cut or unopened; the large programs by ranges.

## Run 1000, its second part

Only what changed (16:15:38.857 to 16:27:34.255).

| Figure | Part 2 | Both parts | Plan |
|---|---|---|---|
| Tool calls, hand-backs apart | 20 | 38 | 60 |
| Replies | 9 | 18 | 60 |
| Input / output tokens | 1,987,307 / 31,059 | 2,846,826 / 57,029 | |
| Harness tokens | 272,526 | | 800,000 |
| Working time | 715.4 s | about 1,054 s | 5,400 s |

- **Line:** `wall_clock_ms` 12,130,847 runs from start to end and includes about 11,076 s idle between the parts. Do not read it against the plan.
- **Its report says "Bash 17 … 37 for both parts".** The transcript shows 20 and 38.
- **Without a lock:** the two check files (marks and context, both read under 2,000 MB earlier) and its own scripts. `part2_e.py` peaked at 2,376 MB unmeasured and unlocked, as it says.
- **Disk:** its `df` lines show 5.2, 4.6, 5.2 and 5.8 GB free, as it says.
- One 0.9 s, 46 MB check waited about 5 minutes on the heavy lock. It had been read as small that day.

## The question on `index.lock`

`git status` takes the index lock when it can, to refresh the index. These run it in the real `/home/user/markets-data`. This is read from the code at `34b3363` and the check files, not observed by running them.

- **Check files:**
  - `test_ingest_artifacts.py`: the most exposed, one `git status` for each listed file, over about 15 minutes.
  - `test_stage5a_context.py`, `test_stage6_swarm.py`, `test_stage4b_det.py`, `test_platform_scope.py`: through `source_node`.
- **Program verbs on the real data:** `research_home` `list` and `mark`, and the graph's load programs.
- **Agents' own commands:** `git -C /home/user/markets-data status` appears in the transcripts of 995, 1000, 1003 and 1005.
- **Not found to do it:** the checks that work on a scratch clone (`stage4b_extract`, `stage4b_resolve`, `stage4c_grounding`, `stage4a`, `read_driver`, `research_home_marks`, `manifest_check`, `short_page`, `run_plan`), and `run_plan check`, `auditor_called` and `run_record`.
- I do not know the time of your failed commit, so I cannot say which command met it.

### For the main session

- **IMPLEMENTATION PROPOSAL, the lock on the index:** put `GIT_OPTIONAL_LOCKS=0` in every brief's check command line and reading commands. Git then skips that refresh in `status`. With it, no check need be kept away from a commit for this reason. Confirm it on one `test_ingest_artifacts` run.
- **IMPLEMENTATION PROPOSAL, side by side:** cap it at about the 4 cores. Nine at once stretched each file, and `test_ingest_artifacts` then decides when the whole set ends.
- **MEASUREMENT NEEDED, unmeasured scripts:** 1000 and 1006 both ran never-measured scripts unlocked. Either the rule says an agent's own read-only script runs under `peak` with 6,000 MB free, or the briefs repeat that it takes the lock.
- **IMPLEMENTATION PROPOSAL, a run sent on many times:** 995's large context was re-written after each long wait. A widened task costs less in a fresh run with a short brief. No figure for the saving has been measured.
- **For the record:** 995 passed its model-call limit too (102 of 80). Run 1000's part-2 report gives its call count 3 low.

**My own run:** 26 calls for this part (Bash 25, Read 1), 117 in all with the four earlier hand-backs, of the plan's 200. I read hand-backs and command listings by matching and cut lines. I read message 1 to 7 of run 995 in cut lines, and brief 1006 to its first 4,500 characters. No file of trade day 2023-10-18 was opened.

PART 6 OF THE AUDITOR'S REPORT (its sixth hand-back, word for word below; the first line of the hand-back, the same head as this file's first line, is not repeated; the block of run 993 and of run 1002's second part).

**This part:** builder 993 and the second part of reviewer 1002, checked against their kept transcripts. Byte counts and sha256 match `run-NNNN.json`, and the first parts are byte prefixes of the wholes.

## Run 993

Builder, `claude-sonnet-5-6`, ticket 48. Two hand-backs. Plan and brief were in git at `b6c6b380`, 12:25:50Z, 9 s before the start.

**(1) Limits**

| Limit | Figure | Reached |
|---|---|---|
| max_model_calls | 220 | 114 replies |
| max_sub_agents | 0 | 0 |
| max_concurrent_workers | 1 | 1 |
| max_tool_calls | 220 | 117 (Bash 102, Read 11, Grep 2, Write 2), plus 2 hand-backs |
| max_tokens | 2,000,000 | harness 322,004 at the last hand-back |
| max_wall_clock_s | 18,000 | 16,787.4 s (12:25:59.914 to 17:05:47.348) |
| max_retries | 0 | 0 seen; one stopped check command was started again |
| max_graph_writes | 0 | 0 seen |

- **Transcript tokens:** input 27,452,442 less than you might read at a glance: the line's figure is 27,252,442 (cache write 5,904,056, cache read 21,348,126), output 213,957. The line agrees with the transcript.
- **Hand-back 1's harness total** is not on the record.

**(2) Line against transcript**
- Tokens, replies, tool calls, hand-backs, start and wall clock agree.
- **Its report:** "117 … this makes 118" counts one hand-back and has Bash 101. The transcript shows 117 tools (Bash 102) and 2 hand-backs.
- **It lists ten whole-check-file peaks.** I find nine finished whole runs on disk and in the transcript (one 4,294 more in its list than I can match).

**(3) Where the wall clock went**
- **Whole check file:** nine finished runs, 3,365 s of running in all, peaks 4,258 to 5,087 MB. About 1,635 s more went on earlier and part-file runs.
- **Waiting on a lock,** about 4,264 s, in these runs:

| Run | Waited |
|---|---|
| check 5 | about 43 s |
| check 6 | about 1,284 s |
| check 7 | about 1,768 s, then stopped at the 30-minute background limit |
| check 8 | about 1,121 s |
| check 9 | about 48 s |

- Checks 10 to 14 did not wait.
- **Check 7:** it was stopped at 15:47:11, the second builder 1004's `test_run_plan` got the lock. So it very likely held the heavy lock for its last two minutes while running. That is an inference; its output file is empty.
- **The kernel's kill at about 14:43** cost this run nothing: check 5 ran to exit 0. That run was 4,367 MB under the research lock alone, against the two-lock rule. From 14:47:44 it took both locks, before your message.
- **The remake** of starts, tables, guard and at-tick, with the reviewer's script on three trade days, took about 380 s (16:58:51 to 17:05:11), with no lock wait. The guess was 20 to 40 minutes.

| Step | Seconds |
|---|---|
| starts | 85.7 |
| tables | 36.7 |
| guard | 101.1 |
| at-tick | 31.7 |
| reviewer's script, each trade day | 40.6, 42.8, 40.8 |

**What widening by message cost**

| Stretch | Replies | Tool calls | Input tokens | Output | Time |
|---|---|---|---|---|---|
| to hand-back 1 | 43 | 57 | 8,688,877 | 125,279 | 5,470 s |
| after it | 71 | 60 | 18,563,565 | 88,678 | 11,240 s |

- Of the 11,240 s, about 4,264 s were lock waits.
- The context ran out at 13:59, just after the second message; it went on from a summary and read its program, check file and `research_cases.py` again.
- Input per reply went from about 202,000 to about 261,000.
- 23 large cache re-writes hold 5,528,185 of the 5,904,056 cache-write tokens.
- What a fresh run would have cost I cannot measure.

**Point 5's full run**
- No full `cells` run was started. It says the code is committed and checked, that it "goes on after your message", that time, memory and size are unmeasured, and that 6.5 GB of disk was free.
- The message with reviewer 1002's points put the fixes first and asked for starts, tables and guard to be made again. It does not name `cells`.
- I find no line that orders it not to run.

## Run 1002, its second part

Only what changed (17:07:02 to 17:09:13).

| Figure | Part 1 | Part 2 | Both | Plan |
|---|---|---|---|---|
| Tool calls, hand-backs apart | 34 | 8 | 42 | 80 |
| Replies | 20 | 4 | 24 | 80 |
| Input tokens | 4,116,977 | 1,254,721 | 5,371,698 | |
| Harness tokens | 290,518 | 335,946 | | 1,200,000 |
| Working time | 3,216 s | 131 s | 3,347 s | 7,200 s |

- **Line:** `wall_clock_ms` 11,497,044 includes about 8,150 s idle between the parts.
- **Side by side:** one foreground call ran the three counts together, no lock: 43.7, 46.6 and 42.9 s at 1,220, 1,289 and 1,119 MB, each with 0 differences. The call took about 62 s. It names this as a departure from "background".

**My own run:** 132 tool calls of 200, the five earlier hand-backs included. **My plan's 14,400 s of wall clock is passed:** 15,077 s from my first message at 13:02:26 to 17:13:43, most of it idle between parts. I read hand-backs and command listings by matching and cut lines. No file of trade day 2023-10-18 was opened.

### For the main session

The three changes for the next session's briefs. Each figure is from one run and is not a promised saving.

1. **Have each usual command's peak read once, before the agents start.** The new lock rule only frees commands with a peak on file. Figure: run 1005 waited on the heavy lock for about 75 of its 83 minutes.
2. **Make `test_research_ends.py` small (under 2,000 MB), and run it whole once a hand-back, not once a commit.** In the meantime use `-k`. Figure: run 993 ran it whole nine times, 3,365 s of running and about 4,264 s queued, out of 16,787 s. One wait hit the 30-minute limit.
3. **Look at why `test_run_plan.py` and `test_ingest_artifacts.py` are slow (MEASUREMENT NEEDED).** They decide when a set of checks ends. Figure: in run 1006, `test_run_plan.py` took 1,227 s of a 1,341 s run; earlier it took 468 s and 1,001 s. `test_ingest_artifacts.py` took 590 to 885 s.

Change 2 moves a standing rule (the whole check file before each commit), so it needs your word or Greg's before a brief says it.
