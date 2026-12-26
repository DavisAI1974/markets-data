# Performance auditor run 1036

This hand-back holds two blocks: the third part of reviewer 1027, and builder 1034. Later runs come by message.

My own conduct, against this session's head:
- **Calls:** 27 tool calls before this hand-back (Read 3, Bash 24).
- **Scratch files:** I unpacked the two kept transcripts and wrote four small scripts under `/tmp/claude-0/s/174445064314/scratchpad/a1036/`.
- **Departures:** my inline python3 did not run under `/home/user/out/bin/peak`, and several of my commands lack `GIT_OPTIONAL_LOCKS=0`.
- **Not used:** no AWS tool.

## Run 1027

This block is the third part only (message 2, the short read of builder 1033's commits `0ce8605..6f16d0d`). Parts one and two have their block in `audits-20261124/AUDIT_RUN_1011.md` and are not audited again.

Reviewer, `claude-opus-5-6`, session_017eY1WPba5KkQqYBb8RvoUL, tickets 50 and 42. The kept `transcripts/run-1027.jsonl.gz` unpacks to sha256 `df74d6da...4f9d`, as `run-1027.json` says (245 lines, 2,213,548 bytes).

### The whole run at its end against its eight limits

| Limit | Plan | Reached |
|---|---|---|
| max_model_calls | 180 | 39 model replies |
| max_sub_agents | 0 | 0 |
| max_concurrent_workers | 1 | 1 |
| max_tool_calls | 180 | 82 (Bash 75, Read 7), plus 3 hand-backs |
| max_tokens (this plan: the harness's total) | 3,500,000 | 196,095 on the newest line |
| max_wall_clock_s | 10,800 | 6,967.3 (02:03:36.893 to 03:59:44.216) |
| max_retries | 0 | no run started again |
| max_graph_writes | 0 | none seen in the third part; auditor 1011 reported none for parts one and two |

- **Transcript sum:** 8,674,500 (input 88, cache written 1,422,725, cache read 7,176,905, output 74,782). That is above the 3,500,000 figure if held on the sum, which this plan does not ask. Auditor 1011 did hold parts one and two on the sum.
- **The harness total is not steady:** the first line for this run records 365,644 and the third 196,095. The record does not say what the total counts.
- **Plan in git before the start:** `54867786`, 02:03:25Z, start 02:03:36.893Z.

### What the third part spent
Counted from message 2 (03:55:22.823) to the last hand-back (03:59:44.216).

| Figure | Value |
|---|---|
| Model replies | 4 |
| Tool calls | 6 Bash, plus 1 hand-back |
| Tokens (transcript sum) | 728,733 (input 10, cache written 193,114, cache read 526,423, output 9,186) |
| Wall clock | 261.4 s |

- **Where the spend went:** the first reply after the message read nothing from cache and wrote 164,136. The other three read 164,136, 174,209 and 188,078 from cache.
- **Calls per reply:** 1, 3, 2 and 1 (the hand-back included).
- **Largest tool result:** 23,378 characters (message, log and the whole diff).
- **Wait:** the script call was made at 03:55:59.551 and returned at 03:59:08.220, in the foreground. The script's own wall was 99.8 s. The record does not show what the rest was (lock wait or the `git archive` before it).

### The line against the transcript
The newest line (line 1679 of `agent-runs.jsonl`) agrees on:
- replies 39, tool calls 82 and hand-backs 3;
- the four token figures;
- wall 6,967,323 ms.

One difference: its `code_commit` is `0ce8605`, the base of the range. The hand-back says "Read to `6f16d0d`".

The hand-back's own count, "6, and this hand-back", matches. All three hand-backs are in the report file word for word. No `later-starts.jsonl` line.

### What the third part did
- **Edited, committed, pushed, fetched, pulled:** none. Its writes are all under `/home/user/out/r1027/`: a `git archive` of `6f16d0d` into `src3`, `run3.sh`, `part3.py` and `part3.txt`. That folder is not on this machine, so this is from the transcript.
- **Trade day 2023-10-18:** nothing opened. No command of the third part names the date, and its script walks 2023-10-02.
- **Heaviest command:** `part3.py`, peak 2,988 MB, wall 99.8 s, exit 0, behind both locks (heavy, then research), under `peak`. The exit code was written to the output file from the command itself.
- **Sleep or loop:** none. It ran no check file.
- **`GIT_OPTIONAL_LOCKS=0`:** 2 of its 6 Bash calls lack the literal (lines 231 and 239; neither runs git).
- **Its figures against its own output:** these agree with what `part3.txt` printed:
  - 1,511 hold calls, 0 differ, 0 packets changed, and the seven close counts;
  - 123 of 123 close, 0 differ;
  - 1,918 parses kept, 0 spoiled; 2,607 distinct texts;
  - 3,828,784 bytes; 117,710 trade-ticks; 0.266 hours.
- **Partial reading:** it says it read some files only in part, including long lines cut at 600 characters.

## Run 1034

Builder, `claude-sonnet-5-6`, session_017eY1WNwGDbgQdZsVc5Ta68, ticket 50. One hand-back. The kept transcript unpacks to sha256 `cd0bed5a...982c` (77 lines, 529,372 bytes), the same as `run-1034.json` and the live file.

### The eight limits (`run-plans/run-1034.json`)

| Limit | Plan | Reached |
|---|---|---|
| max_model_calls | 70 | 19 |
| max_sub_agents | 0 | 0 |
| max_concurrent_workers | 1 | 1; its four background commands ran one after another |
| max_tool_calls | 70 | 18 (Bash 12, Read 4, Write 2), plus 1 hand-back |
| max_tokens (transcript sum) | 8,000,000 | 1,461,392 (input 48, cache written 88,998, cache read 1,351,000, output 21,346); harness total on the line 91,785 |
| max_wall_clock_s | 7,200 | 763.3 (07:48:43.744 to 08:01:26.997) |
| max_retries | 0 | 0 |
| max_graph_writes | 0 | 0 |

- **Plan and brief before the start:** both, with the head, are in markets-data `3bf594d8`, 07:48:29Z. The first message is at 07:48:43.744Z.
- **Earlier timestamps:** the transcript also holds two `queued_command` attachments stamped 07:22:42 and 07:28:26. They are not replies or tool calls of the run.

### The line against the transcript
Line 1683 agrees on replies 19, tool calls 18, the four token figures, wall 763,253 ms and one hand-back. Its `code_commit` is `1648761`. The program ran over the real run at `a7ab5f8`; the program file is the same in both.

The hand-back is in the report file word for word. Its "about 19 tool calls" is 18 plus the hand-back.

### Checks and commits

| Commit | Check run (call, transcript line) | Exit read by | Committed by |
|---|---|---|---|
| `a7ab5f8` (07:53:08) | line 37, background, to `green1.txt` | line 42: `cat`, 7 passed, `EXIT=0` | line 45 |
| `1648761` (08:01:12) | line 65, background, to `green2.txt` (the same command first made the check edit) | line 69: `cat`, 7 passed, `EXIT=0` | line 72 |

- **Order:** each check ended green in an earlier call than its commit, with no change to the files in between. No exit code went through a pipe.
- **Signing:** both were made with `git commit` (the reflog shows `commit:`). Each carries a `gpgsig` SSH header. `%G?` shows `N` for want of an allowed-signers file.
- **Form:** both subjects begin `PROPOSED, NOT YET READ BY THE REVIEWER: ` and end ` [skip ci]`. No emoji, and no model name in the subject. Both have the two attribution lines.
- **Red run:** line 48, its own call: 1 failed, 6 passed, `EXIT=1`. The scratch edit was made in line 45, after the commit in the same command. It was reverted by `git checkout --` at the end of line 48, and the tree was clean at line 53.
- **No second run of a check was chained to the first.**
- **Sleep, `until`, poll:** none. It ended its reply and was woken by the completion notices.

### Scripts, memory, locks
- **`peak`:** every script and inline python3 ran under `/home/user/out/bin/peak`.
- **`GIT_OPTIONAL_LOCKS=0`:** lines 29, 42 and 69 lack the literal (no git in them). In a few other calls it covers only part of the command.

| Command | Wall | Peak |
|---|---|---|
| Check, first green | 178.7 s | 194 MB |
| Check, red | 178.1 s | 196 MB |
| Program over the real run | 94.4 s | 68 MB |
| Check, second green (the heaviest) | 183.0 s | 415 MB |

- **Lock:** none taken. 415 MB is under the 2,000 MB line, and the hand-back states the figure.
- **Free memory:** `free -m` was run once, in line 23 at 07:48:49, not before each background run. The machine has 15 GB.

### Writes, remote, the test day
- **Writes:** only the two new files in `/home/user/wt/b1034`, then `/home/user/out/b1034` and `/home/user/tmp-pytest/b1034`. The harness's own task files aside, a search of markets-data, the platform, `/home/user/wt` and `/home/user/Markets` for files changed during the run shows only those two.
- **The kept run's folder:** its newest file is stamped 07:25:16, before the run.
- **Push, fetch, pull:** none.
- **Trade day 2023-10-18:** nothing of it opened. The check writes a temporary header naming that date, to show the refusal. The program reads `trade_day` and calls `refuse_the_test_day` before it opens `FILES.json` or the hold calls.
- **Reading limit of the brief:** `feed_rows.py` was read at lines 615 to 650 only.

### Its report against what is on disk
- **Counts:** all 58 lines of its counts block equal `EXITS-FROM-HOLDS.json`, in the same order. One line, `rule_CX12_opening (hold) | 0 | 845 0`, lacks its second bar; the figures are right.
- **Outputs:** the two CSVs have the sha256 and line counts the receipt holds (846 and 49,011 lines).
- **Hold calls:** their sha256 in the receipt equals `FILES.json`.

### What it says it could not show, against the transcript
- **The sha256 mismatch path was never triggered:** so.
- **The by-trade comparison was not shown red:** so; the scratch edit touched only the piece table.
- **The tightened name-order assertion was not shown red:** so.
- **Not said:** its hand-back lists other refusals it added (an existing output, rows out of tick order or a changed rule, a piece named twice, a fourth word). None of the seven tests exercises them, and it does not say that.
- **Program order:** the brief said to run the program once on the final tip. It ran at `a7ab5f8` (line 56, 07:56:14), before `1648761` existed. The two differ only in the check file, and the hand-back says this.
- **Departure from the builder's standing instructions:** it did not show the diff and wait; its hand-back says so.

### Where the spend went
- **Cache read:** 1,351,000 of 1,461,392. Per reply it rose from 0 to 88,243.
- **Calls per reply:** 1 to 3.
- **Largest tool result:** 8,492 characters (its brief).
- **Largest reply output:** 10,907 tokens (the reply that wrote the program, by position).
- **Waits:** about 179, 179, 95 and 183 s on its four background commands.

### Still open
The outputs are only in `/home/user/out/b1034/pt02/` on this machine. The line says "not yet placed". Until they are placed, a lost machine means running the pass again.

## WHAT CHANGES HOW WE WORK
- Place PT-02's three outputs from `/home/user/out/b1034/pt02/` this session; they are in no git branch by the run's line.
- A brief that says "once on your final tip" should say whether a commit that changes only a check calls for the program to be run again.
- Plans say which token figure their limit is on; 1027's (harness total) and this session's (transcript sum) differ by a large factor, so a figure is never compared across them.

