# Performance auditor run 1044

Audited: reviewer 1040, builder 1041, reviewer 1042, builder 1043. All four were checked against their kept transcripts, and each transcript's sha256 matches its `.json` beside it. Harness token totals are from the record alone. Nothing below is averaged or totalled across runs.

In all four, "start" is the first brief message, as each line says. The transcripts' very first timestamps are earlier because they carry a queued message of the user's to the coordinator.

## Run 1040

Reviewer, claude-opus-5-6, two reads, ended by its second hand-back.

**Plan and brief in git before start:** `c50572dc`, 10:16:22; start 10:16:31. The second message was in `210e5e5d`, 10:28:56; its first line in the transcript is 10:29:11.

| Limit | Set | Reached |
|---|---|---|
| model calls | 60 | 13 replies |
| sub-agents | 0 | 0 |
| concurrent workers | 1 | 1 |
| tool calls | 60 | 24 (22 and 2 hand-backs) |
| tokens | 7,000,000 | 1,669,625 transcript sum: input 28, cache write 330,092, cache read 1,305,994, output 33,511. Harness 184,036 |
| wall clock | 5,400 s | 842.1 s, start to last hand-back, idle between reads included |
| retries | 0 | 0 |
| graph writes | 0 | 0 seen in the commands |

**Each read's own spend**

| | First read (to `9dc8a24`) | Second read (to `6bfe94d`) |
|---|---|---|
| Replies | 9 | 4 |
| Tool calls | 18 (13 Bash, 4 Read, 1 hand-back) | 6 (5 Bash, 1 hand-back) |
| Input / cache write / cache read / output | 18 / 148,221 / 797,516 / 25,644 | 10 / 181,871 / 508,478 / 7,867 |
| Transcript sum | 971,399 | 698,226 |
| Wall clock | 248.0 s (10:16:31 to 10:20:39) | 81.5 s (10:29:11 to 10:30:33) |

**Line against transcript:** tokens, 13 replies, 22 tool calls, 2 hand-backs and 0 sub-agents agree. The figures it reports were found in its tool results:
- 19 lines and 46 differences on the first spot count, then 2,040 agreed and 0 differed.
- 98 of 98 line values, and 100 agreed on the ten new columns.
- The check's 7 passed, 32 s, 608 MB, and the equal sha256.
- Its own counts of 18 and then 6 calls.

**Where the spend went**
- Cache read is 78% of the sum.
- The second read's first reply wrote 154,918 tokens to cache after 513 s idle. My inference is that the cache had lapsed.
- The largest results were 26,230, 25,749, 25,374 and 24,504 characters (calls 10, 9, 4, 20).
- The check held call 15 for 34 s in the foreground.

**Rules**
- Read-only held: no add, commit, checkout, push, fetch or pull. The `Markets` tree is clean now.
- Nothing of 2023-10-18 was opened; the date appears only as text. No AWS tool or command. No sleep, until loop or poll.
- `export GIT_OPTIONAL_LOCKS=0` was the first line of all 18 Bash calls.
- Every script ran under `peak`, except one empty inline `python3` in call 16, which it named itself.
- Writes named in its commands are only under `/home/user/out/r1040` and `/home/user/tmp-pytest/r1040`.
- Heaviest command: 608 MB of the machine's 15 GB (the check, no lock, as the brief's measured figure allows). Its own scripts took the heavy lock.

**What it says of itself, against the transcript**
- Its slips are confirmed: plain pandas on the first spot count, one empty `python3`, more of the receipt printed than needed.
- Not said: two `cat` outputs (39.9 KB and 35.6 KB) were saved to a file. It then read both source files with Read, the check from line 34, with lines 1 to 34 in the preview. So nothing of those two was missed.
- Not said as partial reading: the receipts were read cut (`cut -c1-3000 | head -c 24000`, `tail | head -c 9000`, calls 10 and 11). The decisions file's lines were cut at 900 and 1,500 characters (call 12).

## Run 1041

Builder, claude-sonnet-5-6, ended by hand-back.

**Plan and brief in git before start:** `2fc135e4`, 10:18:53; start 10:19:05.

| Limit | Set | Reached |
|---|---|---|
| model calls | 80 | 24 |
| sub-agents | 0 | 0 |
| concurrent workers | 1 | 1 |
| tool calls | 80 | 30 (29 and hand-back) |
| tokens | 9,000,000 | 2,544,190: input 50, cache write 128,210, cache read 2,385,699, output 30,231. Harness 133,588 |
| wall clock | 7,200 s | 425.2 s |
| retries | 0 | 0 |
| graph writes | 0 | 0 seen |

**Line against transcript:** tokens, 24 replies, 29 tool calls and 1 hand-back agree. The line's figures are in the results: new check 8 passed (11 s, 414 MB), mended first check 9 passed (261 s, 418 MB), program 845 / 49,010 / 777 (6 s, 425 MB). The hand-back says "about 30" calls; the count is 30. Its 58 per-piece lines are identical to the program's printed output. The 25 never-said-close and the empty `one_reading_under_two_names` also agree.

**Where the spend went**
- Cache read is 94% of the sum.
- One reply wrote 16,129 output tokens (the two new files, reply 6).
- The largest results were 13,307, 9,987, 8,434 and 8,408 characters (calls 1, 4, 8, 5).
- The longest wait was 228 s on the 261 s check, with no replies and no polling.

**Per commit**

| Commit | Check call | Exit read from | Commit call | gpgsig |
|---|---|---|---|---|
| `ba0c1ed` | 16 (background, heavy lock) | `EXIT=` line of `green1.txt`, call 20 | 22 | yes |
| `488611e` | 19 (background, no lock) | `EXIT=` line of `green-mends.txt`, call 26 | 27 | yes |

- No check's exit was read through a pipe.
- No edit and check were chained in one command.
- Neither commit's files changed between its green run and its commit.
- Subjects carry the required prefix and `[skip ci]`.
- Output files were read after their completion notices.

**Red shown:** yes. A scratch edit (call 23), then the check (call 24): 1 failed, 7 passed, exit 1, only the quote test. It was restored with `git checkout --` (call 25).

**Writes:** only `/home/user/wt/b1041`, `/home/user/out/b1041` and `/home/user/tmp-pytest/b1041`. Nothing went into the kept run's folder. The `readings-s43` files there are dated 10:41:01, after all four runs had ended.

**Rules**
- `export` was the first line of all 18 Bash calls. No sleep or poll, no AWS, no push, fetch or pull, nothing of 2023-10-18 opened.
- All its scripts ran under `peak`.
- Heaviest command: 440 MB (the red run, heavy lock).

**Departures found in the transcript, none named in its hand-back**
- Call 24, a heavy-lock check, ran in the foreground while the call 19 check was running in the background. The head says both go in the background. The other check file does not import the edited program.
- Call 7 ran `head -3` on the kept table. That printed the between-the-two-fills column for two trades, which the brief says is not read. I saw no figure made from it.
- Call 7 read `root/swing_turns.py` lines 180 to 230. The brief said only `quote_rows`, which is lines 191 to 206.
- The heredoc script in call 29 ran without `TMPDIR`.
- It wrote its files before showing any diff.

**Its "could not show":** only check (a) was seen red, and the program's three stops are untested. The transcript agrees. Its note on the co-author line naming a model is true of both commits.

## Run 1042

Reviewer, claude-opus-5-6, ended by hand-back.

**Plan and brief in git before start:** `210e5e5d`, 10:28:56; start 10:29:12.

| Limit | Set | Reached |
|---|---|---|
| model calls | 60 | 9 |
| sub-agents | 0 | 0 |
| concurrent workers | 1 | 1 |
| tool calls | 60 | 16 (15 and hand-back) |
| tokens | 7,000,000 | 834,353: input 18, cache write 121,655, cache read 688,620, output 24,060. Harness 129,789 |
| wall clock | 5,400 s | 225.2 s |
| retries | 0 | 0 |
| graph writes | 0 | 0 seen |

**Line against transcript:** tokens, 9 replies, 15 calls and 1 hand-back agree. In the results:
- 84 and 30 figures agreed, 0 differed.
- Journaled quotes 743, 547 and 74 agreed.
- 612 and 127 implied openings (739).
- The check's 8 passed.

**Where the spend went**
- Cache read is 83% of the sum.
- The hand-back was the largest output (8,132).
- The largest results were 22,230, 17,801, 16,933 and 15,297 characters (calls 5, 3, 4, 8).

**Rules**
- Read-only held: no edit, commit, push, fetch or pull. The `b1041` tree is clean.
- `export` was first in all 15 Bash calls. No sleep or poll, no AWS, nothing of 2023-10-18 opened.
- All scripts ran under `peak`. Its four own scripts took the heavy lock. The 12 GB check was not run, and the new check was run once.
- Writes are only under `/home/user/out/r1042` and `/home/user/tmp-pytest/r1042`. Its four scripts ran without `TMPDIR` set.
- Heaviest command: 630 MB (`b.py`, heavy lock).

**Its own slips, against the transcript**
- `paper_execution.py` lines 300 to 318 were printed where 307 to 314 were allowed. Confirmed, call 6.
- Lines of review 1035 outside PART ONE: confirmed. The `sed` range printed one such line (the PART TWO heading), and the heading search printed headings.
- The pick with 13 listed and 12 read: confirmed (84 = 12 x 7).

**Read only in part and not said in the hand-back**
- `a.py`'s output (93.7 KB) was saved to a file. Calls 11 and 12 read it cut and condensed, not to its end. One of its 34 example lines is longer than the 520-character cut.
- The receipt it was judging is 110,187 bytes. Call 8 printed its first 9,000 and last 1,500, and later calls searched it. It was not read whole.
- `head -3` on the kept table (call 8) printed the between-the-two-fills column for two trades.

## Run 1043

Builder, claude-sonnet-5-6, ended by hand-back.

**Plan and brief in git before start:** `b4529a10`, 10:35:07; start 10:35:16.

| Limit | Set | Reached |
|---|---|---|
| model calls | 60 | 17 |
| sub-agents | 0 | 0 |
| concurrent workers | 1 | 1 |
| tool calls | 60 | 24 (23 and hand-back) |
| tokens | 7,000,000 | 1,834,551: input 40, cache write 125,248, cache read 1,691,541, output 17,722. Harness 128,603 |
| wall clock | 5,400 s | 132.1 s |
| retries | 0 | 0 |
| graph writes | 0 | 0 seen |

**Line against transcript:** tokens, 17 replies, 23 calls and 1 hand-back agree. The line's figures are in the results: red 2 failed and 7 passed, then 9 passed (11 s, 427 MB); the three tables' sha256 equal; 179 / 179 / 0, CX05 123, CX06 94. The hand-back's 33 per-piece rows equal the program's, and each row's three counts add to its "ever". The numbers 179, 123 and 94 are not in the check file.

**Where the spend went**
- Cache read is 92% of the sum.
- The largest cache write was 55,405, at the reply that took in the reading.
- The four largest results were all Reads: the 1042 review 17,883, the program 16,004, the check 13,850, the 1041 brief 13,307 characters.
- No wait was over 15 s.

**Per commit:** `1f95570` has a `gpgsig`.
- Its green check is call 19 (background), its end read in call 20 from the `PEAK ... rc=0` line with `tail -3`. No `EXIT=` line was written, unlike 1041. It was not read through a pipe.
- The commit is call 21.
- No edit and check were chained. Call 18 chains the edit script and `git diff`.

**Red before green:** yes, as the brief asked.
- Check edits 10:36:01 to 10:36:09.
- Red at 10:36:12 (2 failed, exit 1).
- Program mended at 10:36:40, green run started 10:36:42, commit 10:36:58.
- Points 4 and 7 share one assertion, which failed at `rule_close`. So the red does not show each of the two failing on its own.

**The two things it says of itself**
- **Co-author line:** confirmed. The brief asked for `Claude Fable 5.2`. The run's own attribution reminder in the transcript gave `Claude Sonnet 5.6`, and the commit carries that. The main session's commits on the branch carry Fable 5.2. The head's "no model name in a commit" conflicts with either line.
- **Diff not shown before writing:** confirmed. No assistant text comes before the first edit, and the program was changed by a script (`mend.py`) whose diff was printed after it wrote.

**Writes:** only `/home/user/wt/b1041`, `/home/user/out/b1043` and, by `TMPDIR`, `/home/user/tmp-pytest/b1043`. Nothing went into the kept run's folder. The three tables were compared, not rewritten in the first folder.

**Rules**
- `export` was first in all 11 Bash calls. No sleep or poll, no AWS, no push, fetch or pull, nothing of 2023-10-18 opened.
- All scripts ran under `peak`.
- Heaviest command: 437 MB (the red run, no lock, as measured).

**Departures not named in its hand-back**
- `look.py`, `start.py`, `mend.py` and `out.py` were never measured and took no heavy lock the first time. The head's rule after audit 1036 asks for it. They peaked at 59 MB or less where printed.
- Several of its own commands ran without the brief's `TMPDIR`.
- `look.py` loaded the kept table with all columns. It printed only `closed_by`.
- The red summary was cut at 200 characters (call 17).

## The main session between the runs

This is from the four transcripts and git only.
- Each plan and brief was committed before its agent started: 9 s (1040), 12 s (1041), 16 s (1042) and 9 s (1043) before. Each of those files has a single commit.
- The second message to 1040 was committed 16 s before the agent received it.
- Of these four runs, at most two were active at once (1040's first read with 1041; 1040's second read with 1042). No more than four ran at once.

## WHAT CHANGES HOW WE WORK

- A brief that forbids reading a column should say not to `head` or `cat` that table: print chosen columns by script.
- A brief with a co-author line should use the line the agent's own attribution reminder gives, or say which wins; the head's "no model name" needs the same answer.
- "Show the diff and wait" cannot be done by a run that ends at its hand-back: a brief should say the diff goes in the hand-back.
- Every script's first run takes the heavy lock, small ones too, or the head should name a size below which it need not.
- A check's run writes its own `EXIT=` line, in every builder brief.
- A second read sent after a long wait pays to write the whole conversation to cache again (154,918 tokens here, inferred cause): a new short run or a prompt send is the choice to weigh.

## This audit's own record

- 29 tool calls of 160, this hand-back included. No sub-agent, no AWS tool, no edit, commit or fetch, nothing of 2023-10-18 opened.
- My scripts and scratch files are in `/home/user/out/a1044`. All inline and script `python3` ran under `peak`, at 27 MB or less.
- My slips:
  - My scripts' first runs did not take the heavy lock.
  - I cut a few lines of my own output (`cut -c`, and filters that kept only part of a result). Where a total depended on it (the 127), I counted again whole.
  - I printed command texts, result excerpts and hand-backs out of the transcripts by script, though no transcript whole.
- I could not show writes made from inside the agents' scripts other than by the paths named in their commands. I cannot read my own token sum.
