# Performance auditor run 1047

Audited: run 1045 and run 1046 (both reviewer, claude-opus-5-6, both ended with one hand-back). PAPER is `/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123`. Both runs were checked against their kept transcripts, `PAPER/transcripts/run-NNNN.jsonl.gz`. For each, the sha256, bytes and line count match `run-NNNN.json` (738,854 bytes and 70 lines; 610,685 bytes and 61 lines). Figures were read by my own scripts under `/home/user/out/a1047`. Nothing is averaged or totalled across the two runs.

## Run 1045

Reviewer, one read of Markets `d02cb62`. Ended with a hand-back.

**Limits (`PAPER/run-plans/run-1045.json`), limit against figure reached**

| Limit | Allowed | Reached |
|---|---|---|
| max_model_calls | 80 | 9 model replies |
| max_sub_agents | 0 | 0 |
| max_concurrent_workers | 1 | 1 |
| max_tool_calls | 80 | 24, the hand-back apart |
| max_tokens | 9,000,000 | 1,045,225 transcript sum |
| max_wall_clock_s | 5,400 | 270.101 |
| max_retries | 0 | one script run made a second time (below) |
| max_graph_writes | 0 | 0, no graph command |

- The token sum is input 18, cache write 171,335, cache read 843,923, output 29,949. The harness total on the line is 177,584.
- Retries: the first spot count (`spot.py`, call 20) drew 19 lows. The run added one line and ran it again as `spot20.py` (call 22). The hand-back says this under its slips, and also says "No sub-agents, retries".

**Plan and brief in git first.** Plan, brief and head are in `97a35d65`, committed 11:47:52 UTC. The transcript's first timestamp is 11:48:03.539.

**The line against the transcript**
- These match: tokens (the four figures), 9 replies, 24 tool calls, 270,101 ms, start and end, one hand-back, 0 sub-agents, agent id.
- The hand-back is in `reviews-20261124/REVIEW_RUN_1045_...md` word for word, under the main session's short header.
- The line's "2,300 figures, 0 differed" matches the hand-back. "41,409 of 41,409" is in `/home/user/out/r1045/ev.out`.
- The hand-back's "25 tool calls of 80, this hand-back among them" matches (24 plus 1).
- Its "about 11 model calls" differs: the transcript has 9.

**Rules**
- No edit, commit, push, fetch or pull. The only tools were Bash and the hand-back.
- Nothing of 2023-10-18 was opened. The date appears only in rule words and program text that came back in results. No command names it.
- No AWS call. No `sleep`, `until` loop or poll. No background command.
- `export GIT_OPTIONAL_LOCKS=0` is the first line of all 24 commands.
- All five script runs (`ev`, `spot`, `tab`, `spot20`, `more`) ran under `peak` with the heavy lock. There were no inline python runs.
- Heaviest own command: 859 MB of the machine's 15 GB, 6 s.
- Writes: `/home/user/out/r1045` and the TMPDIR `/home/user/tmp-pytest/r1045` only, by its commands. A file-time search of Markets, `/home/user/out`, markets-data and the platform over its window found other new files under `main-s44/read` and `architect-options-20261226`. No command of this run writes to either.

**What it read in part, against what it says**
- Every line of `root/swing_lows.py` and of its check appears in some result. "Read whole" holds for both.
- **"I read whole ... the gameplan" does not hold.** Call 6's output was cut to a preview. Call 12 read the saved file from line 24 on. Lines 21, 22 and 23 of `GAMEPLAN_THE_BIGGER_SWINGS_20261226.md` (399, 273 and 242 characters) are in no result of the run. They are the table rows "Direction, natural gas", "The top of a leg, natural gas" and "The dipole's fade, natural gas".
- It says "Three long file prints were cut by the tool". The transcript shows four outputs cut to a preview: calls 3, 5, 6 and 14. The files of calls 3, 5 and 14 were read again. Call 6's was read again only from line 24.
- `mistakes.out` was read once, through `cut -c1-200 | head -80` (call 15). Its lines 8, 9 and 11 are 201 to 206 characters and were never seen whole. The hand-back says it read the output files and does not say this.
- It says `six_cells.txt` was "cut at 140 to 230 characters a line". No line of the file is over 140, so nothing was lost that way. Lines 301 to 509 were not read, as it says.
- "Did not run the check or the mistakes" and "spot count and event count on one trade day" both match the transcript. The ranges of other files it lists match calls 13 and 17.

**Where the spend went**
- 9 replies. Calls per reply: 2, 4, 6, 3, 4, 2, 2, 1, 1.
- Cache read is 80.7% of the sum. Per reply: 0, 35,956, 49,929, 64,662, 106,872, 115,371, 140,014, 161,163, 169,956.
- Output per reply: 274, 605, 647, 768, 6,155, 11,911, 3,040, 302, 6,247. The large ones are the script writing and the hand-back.
- The largest cache write was 42,210 (reply 4).
- Largest result: call 4, `sed -n 401,743p` of `root/swing_lows.py`, 29,798 characters.
- The two files were printed once as previews only (calls 3 and 5) and then again in calls 7 to 11.
- There was no waiting on a sleep or a poll.
- Calls 20 and 21 were two heavy-lock scripts sent in one reply, in the foreground.

## Run 1046

Reviewer, the read of the mend, Markets `d02cb62` to `6896dcc`. Ended with a hand-back.

**Limits (`PAPER/run-plans/run-1046.json`), limit against figure reached**

| Limit | Allowed | Reached |
|---|---|---|
| max_model_calls | 50 | 9 model replies |
| max_sub_agents | 0 | 0 |
| max_concurrent_workers | 1 | 1 |
| max_tool_calls | 50 | 18, the hand-back apart |
| max_tokens | 6,000,000 | 907,219 transcript sum |
| max_wall_clock_s | 3,600 | 167.701 from the first user message |
| max_retries | 0 | **2** |
| max_graph_writes | 0 | 0 |

- The token sum is input 18, cache write 140,284, cache read 748,221, output 18,696. The harness total is 144,461.

**Plan and brief in git first, with one thing to know about the times**
- Plan and brief are in `00ae7fd0`, committed 12:01:40. The first user message is at 12:02:05.304 and the first model reply's call at 12:02:07.
- The transcript's first timestamps are earlier than the commit: 11:58:17.929 and 11:58:56.599. These are two `queued_command` attachments (280 and 43 characters), marked meta. They carry the user's words to the main session about a natural gas look-ahead. Run 1045 has none.
- From the first stamp to the last is 395.076 s. The line's 167,701 ms is counted from the first user message, as its `start_taken_from` says.
- I read these timestamps as the times the words were said, not as the run working. That is an inference.

**The line against the transcript**
- These match: tokens, 9 replies, 18 tool calls, start and end, one hand-back, 0 sub-agents, agent id.
- The hand-back is in `reviews-20261124/REVIEW_RUN_1046_...md` word for word, under the header.
- "491 lines" and "2 lines" match `/home/user/out/r1046/cmp.out`. "445 figures, 0 differ" matches `ten.out`. "0 not alike" matches all 30 cells of `cmp.out`.
- "19 tool calls of 50, this hand-back among them" and "about 9 model calls" match.

**The three things it says of itself**
- **Two script runs made a second time.** The transcript shows exactly that.
  - Call 13 took `root` without `crypto_ng` out of git and the old program failed (rc=1). Call 15 made it again and ran green.
  - Call 14 (the comparison script) failed for want of the files (rc=1). Call 16 ran it again, green.
  - A further cause it does not name: each time the comparison, which needs the old program's output, was sent in the same reply as the run that makes that output (13 with 14, 15 with 16). The second pair worked with the same arrangement.
- **The old tables made again, not asked.**
  - `git archive d02cb62 root crypto_ng | tar -x` into `/home/user/out/r1046/old`, then the program run from there with `--out .../oldout`. The program writes only under `--out`.
  - What is there: `old/`, `oldout/` (two tables and one receipt), `old.log`, `old.err`. The file-time search over its window found no file of this run outside `r1046`. New files under `main-s44/read` are written by no command of this run.
  - Markets was only read from. `/tmp` and `/root` were not searched.
- **One long print cut, read again in two calls.** Call 3's `-U6` diff was cut to a preview. Calls 5 and 6 read the `-U3` diff of `root/swing_lows.py` as `head -c 24000` and `tail -c +24001`, 32,986 of 32,989 characters. The test file's diff (call 4) was not cut.

**Rules**
- No edit, commit, push, fetch or pull. No AWS call. Nothing of 2023-10-18 opened. No `sleep`, `until` or poll. No background command.
- The export line is first in all 18 commands.
- Every script run took the heavy lock under `peak`, the old program's runs included.
- Heaviest: 695 MB of 15 GB. Longest: 6 s.
- It says which commit it read to (`6896dcc`).

**Partial reads against what it says**
- The lines of the program it says it saw (1 to 800 of 811) and of the check match the results, as does what it says it saw only in the diff. No line of 500 to 800 is over its `cut -c1-400`.
- "Receipts: other keys on 2023-10-03 only" and "did not run the check or the mistakes" both match.
- The brief asked for "only the lines around what the diff touches". It read lines 1 to 800 and says so.

**Where the spend went**
- 9 replies. Calls per reply: 1, 3, 5, 3, 2, 2, 1, 1, 1.
- Cache read is 82.5% of the sum. Per reply: 0, 35,708, 46,379, 60,018, 99,045, 115,923, 122,900, 131,604, 136,644.
- Output per reply: 176, 460, 660, 3,781, 3,771, 603, 3,820, 1,250, 4,175.
- Largest result: call 9, 28,041 characters (program lines 500 to 800 with the mistakes and check outputs).
- Calls 7 to 9, the near-whole read of the program, came to 68,684 characters. Call 9 includes the two output files.
- The failed pair (calls 13 and 14) was the spend on retries. Call 13 took 20.7 s from call to result; no sleep or poll was in it.

## The main session between the runs

- **Plans and briefs.** Each was committed before its agent's first user message: 1045 by 11.5 s, 1046 by 24.7 s. For 1046 the two attachment stamps above are earlier than the commit.
- **More than four at once.** These two did not overlap (1045 ended 11:52:33; 1046's first message was 12:02:05). Nothing in the two transcripts or git shows more than four. They cannot show what else ran.
- **Commits after green checks** (file modification times against commit times, all UTC):

| Commit | Committed | Check outputs ended | Each file |
|---|---|---|---|
| `d02cb62` | 11:44:27 | `check-*.out` 11:40:53 to 11:41:51 | 7 passed, `EXIT=0` |
| `6896dcc` | 12:01:00 | `check2-*.out` 11:57:54 to 11:57:57 | 7 passed, `EXIT=0` |
| `561f761` | 12:06:09 | `check3-*.out` 12:05:55 to 12:05:58 | 7 passed, `EXIT=0` |

- The seconds and MB each commit message names match its outputs. `mistakes.out` (11:44:09) and `mistakes3.out` (11:59:03) also ended before the commits that name them.
- The times show a green run came first. They do not show that the checked files were byte for byte the committed ones.
- **`561f761` (words only, by its message; 2 files, 11 lines in, 7 out) was read by no reviewer.** That is not a fault of either run. I did not read its diff or compare the tables made from it.

## This run

- 21 tool calls of 120, the hand-back apart. No sub-agents, no retries, no graph writes, no AWS call.
- Writes under `/home/user/out/a1047` only. Every script ran under `peak` with the heavy lock, and the export line was first in every command.
- I printed no transcript whole. I did read, extracted by script, both runs' command texts, and excerpts of up to 200 characters of their opening messages.
- I cannot give my own token or wall-clock figure.

## What changes how we work

- A command that needs another's output is not sent in the same reply as the command that makes it (1046, calls 13/14 and 15/16).
- A saved over-long output is read from its line 1, and "read whole" is written only after that (1045 began at line 24 and missed gameplan lines 21 to 23).
- Long files are printed in pieces that fit the first time (1045 calls 3 and 5 returned previews only).
- A brief that asks for an old commit's program names every package to take (`root` and `crypto_ng`).
- A brief with `max_retries` 0 says whether running a changed script again counts (1045 and 1046 worded it differently).
- A run's start is taken from its first user message where queued attachments carry earlier stamps.
