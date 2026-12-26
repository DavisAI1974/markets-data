# Performance auditor run 1053

READ: the brief, the head, run-1053.json, the two named sections of the standing brief; for runs 1048 to 1052 their plans, lines and meta files, and every tool command of the five transcripts (by script, none printed raw). Of the tool results and hand-backs I read the pieces my scripts chose (searches and named sections), not every one whole. markets-data at `25481a9e`.

Sources of the figures below: `/home/user/out/a1053/read.py`, `check.py`, `cut.py`, `notes.py`, `stop.py` and `word.py` on the transcripts, plus git, `stat`, `ls` and `uptime`.

All five transcripts match their meta files (bytes and sha256). The four hand-backs of 1048, 1049, 1051 and 1052 stand byte for byte in their review files at HEAD.

The line's `tool_calls` counts the hand-back, and each line says so. The standing brief says a line does not count it.

## Run 1048
Reviewer, claude-opus-5-6. Ended with one hand-back.

| Limit | Max | Reached |
|---|---|---|
| model calls | 60 | 7 |
| sub-agents | 0 | 0 |
| concurrent workers | 1 | 1 |
| tool calls | 60 | 23 (Bash 21, Read 1, hand-back 1) |
| tokens (transcript sum) | 6,000,000 | 763,895 (fresh input 14, cache write 198,484, cache read 535,181, output 30,216); harness total on the line 208,017 |
| wall clock | 3,600 s | 273.2 s |
| retries | 0 | 0 |
| graph writes | 0 | 0 seen |

- **Plan and brief before start:** yes. `f4395ad3` at 12:51:17, brief amended `17a8808b` at 12:51:24, start 12:51:30.
- **Line against transcript:** tokens, replies, calls and wall clock agree. Its hand-back says 23 calls, and the transcript has 23.
- **Claims count:** it read thirteen claims (33 quotes), as its plan says. The brief of this audit says "fourteen claims" for 1048; the fourteenth came with the mend.
- **Checks on conduct:**
  - No edit, commit, push, fetch or pull; nothing of 2023-10-18; no AWS tool or outside service; no `sleep`, loop or poll.
  - `export` was the first line of every command. No background command.
  - Its one script ran under `peak` and the heavy lock. Peak 22 MB of the machine's 15 to 16 GB.
  - It wrote only under `out/r1048` and `tmp-pytest/r1048` (left empty).
- **Partial reads:** two results over the tool's size came back as 2 KB previews (40.3 KB of claims, 30.2 KB of `swing_lows.py`). Both were printed again in pieces, and the hand-back says so. It lists what it saw in part.
- **Spend:** 7 replies; cache read 70.1 per cent of the sum, 76,454 per reply; calls per reply 1, 1, 2, 2, 4, 4, 9. Largest result 27,238 characters (`swing_rides.py` with two decider pieces). The largest cache write was 74,770 (12:51:53, the programs).

## Run 1049
Reviewer, claude-opus-5-6. Ended with one hand-back.

| Limit | Max | Reached |
|---|---|---|
| model calls | 50 | 7 |
| sub-agents | 0 | 0 |
| concurrent workers | 1 | 1 |
| tool calls | 50 | 22 (Bash 21, hand-back 1) |
| tokens | 6,000,000 | 781,177 (14 / 175,375 / 579,346 / 26,442); harness 181,435 |
| wall clock | 3,600 s | 236.3 s |
| retries | 0 | 0 |
| graph writes | 0 | 0 seen |

- **Plan and brief before start:** yes. `513a614f` at 13:07:05, start 13:07:11.
- **Line against transcript:** agrees. Its own count of 22 agrees.
- **Checks on conduct:**
  - No repository write or network action; nothing of 2023-10-18; no AWS tool or outside service; no `sleep` or poll; no background command.
  - `export` first every time.
  - `quotes.py` ran under lock and `peak`, 22 MB. It wrote only under its own folders.
- **What it says it could not show and its slips:** consistent with the commands. The two empty results are the two second pieces of files shorter than the first cut.
- **Partial reads:** listed, including `active.py` and `active2.py` cut at 600 and 700 characters.
- **Spend:** 7 replies; cache read 74.2 per cent, 82,763 per reply; calls per reply 1, 1, 1, 2, 5, 5, 7. Largest result 24,880 characters (the research file, lines 1241 to 1387). The largest cache write was 61,517 (13:10:12).

## Run 1050
Reviewer, claude-opus-5-6. Cut off; no hand-back.

| Limit | Max | Reached at the stop |
|---|---|---|
| model calls | 90 | 5 |
| sub-agents | 0 | 0 |
| concurrent workers | 1 | 1 |
| tool calls | 90 | 13 (all Bash) |
| tokens | 12,000,000 | 446,814 (10 / 120,501 / 310,042 / 16,261); harness 120,578, from the line only |
| wall clock | 5,400 s | 137.1 s to its last reply |
| retries | 0 | 0 |
| graph writes | 0 | 0 seen |

- **Plan and brief before start:** yes. `0b38d2ce` at 13:36:48, start 13:37:03.
- **What it had done:**
  - Read the brief, head, limits, program and check file.
  - Wrote `mutate.py`, `facts.py` and `receipt.py` and started all three in the background (13:38:46, 13:39:08, 13:39:17).
  - Its last reply, at 13:39:20, was text saying it continues when they report. No completion notice came.
- **At the restart** (`uptime -s` 13:41:43):
  - `mutate.py` had run four entries (unchanged plus three changes) and started the fifth; its last file is from 13:41:21.
  - `facts.txt` and `receipt.txt` are empty; those two were still waiting for the lock.
  - `ps` now shows none of its processes.
- **Files outside `out/r1050`:** `/home/user/tmp-pytest/r1050` still holds 25 MB (`m00` and `m04`, including parquet copies of the look-ahead tables of 2023-10-02). It is pytest's scratch folder, allowed as scratch but not deleted. I found no other file of its own.
- **Line:** tokens, calls, replies and "no hand-back" agree with the transcript. It says truly how the run ended. The restart itself rests on the machine's boot time and file times, not on the transcript. The record file's wording agrees with `mutate.txt`.
- **Checks on conduct:**
  - No repository write or network action; no AWS tool or outside service; no `sleep` or poll; no output file read early.
  - The only 2023-10-18 text in a command is a search pattern over the source of `price_swings.py`; no data of that day was opened.
  - `export` first every time.
- **A script without `peak` or lock:** call 9 ran an inline `python3 - <<'E'` with neither. Its three script files each took lock and `peak`.
- **Peak memory:** not measured. No `PEAK` line of its own had been written.
- **Spend:** 5 replies; cache read 69.4 per cent, 62,008 per reply; calls per reply 2, 2, 4, 5. Largest result 26,477 characters (`look_ahead.py`, lines 1 to 330). All of it was spent again by 1051.

## Run 1051
Reviewer, claude-opus-5-6. Ended with one hand-back.

| Limit | Max | Reached |
|---|---|---|
| model calls | 110 | 28 |
| sub-agents | 0 | 0 |
| concurrent workers | 1 | 1 |
| tool calls | 110 | 36 (Bash 29, Read 6, hand-back 1) |
| tokens | 12,000,000 | 4,398,667 (66 / 178,954 / 4,190,717 / 28,930); harness 192,562 |
| wall clock | 5,400 s | 1,586.5 s |
| retries | 0 | 0 (`receipt.py` failed, was changed and run again, which the plan does not count) |
| graph writes | 0 | 0 seen |

- **Plan and brief before start:** yes. `543e2299` at 13:42:48, start 13:43:26.
- **One run, one hand-back:** yes. One transcript and one `SubagentHandback` call. It paused eight times with text only while its background commands ran, and was woken by their notices.
- **Line against transcript:** agrees.
  - Its own count of 36 agrees.
  - "Twenty changes, fourteen caught, six not" agrees with `mutA` to `mutE`. Not caught: m05, m06, m12, m13, m14, m19.
  - "37,872 counts a trade day, none differing" agrees with `recount.txt`.
- **Early reads, as it says:**
  - Call at 14:07:50 read `why.txt` before its notice was shown; the file already ended.
  - Call at 14:07:54 looked at `recount.txt` and `kwalk.txt` before they ended; they were empty.
- **Lock and `peak`:**
  - As it says, `r3.py` (call 19) and the inline receipt comparison (call 21) ran under `peak` without the lock.
  - It does not say that call 10 ran an inline `python3 - <<'E'` (it edited `mutate.py` and wrote `facts.py`) with neither `peak` nor lock.
- **Something it described differently:** it says its first print of a receipt "was cut at line 95". The transcript also shows `receipt.py` ending `rc=1` with a traceback on that first run, then edited at call 15.
- **Checks on conduct:**
  - No repository write or network action; nothing of 2023-10-18; no AWS tool or outside service; no `sleep` or `until`.
  - One `ps | grep -c` look at call 35, not a loop.
  - `export` first every time.
- **Files:** under `out/r1051` and `tmp-pytest/r1051` only, as far as the commands show. 25 MB stays in `tmp-pytest/r1051/m00` (not deleted, and not said). Its imports of `root` from Markets ran without `PYTHONDONTWRITEBYTECODE`; whether that wrote `__pycache__` in Markets I cannot show.
- **Peak memory:** 2,332 MB, against about 15 GB.
- **Partial reads:** listed (lines of `tick.py`, `book.py`, `leg_renders.py`, `tape.py`; receipts by script).
- **Spend:**
  - 28 replies; cache read 95.3 per cent, 149,668 per reply.
  - 20 replies held calls: twelve with 1, then 2, 2, 2, 2, 3, 3, 4, 6.
  - Largest result 60,764 characters (`look_ahead.py` read whole), then the check file at 40,668.
  - Largest cache write 55,364 (13:44:30).
  - Most of the wall clock, from about 13:45 to 14:09, was waiting on the change batches and recounts in turn under the one lock.

## Run 1052
Reviewer, claude-opus-5-6. Ended with one hand-back.

| Limit | Max | Reached |
|---|---|---|
| model calls | 110 | 28 |
| sub-agents | 0 | 0 |
| concurrent workers | 1 | 1 |
| tool calls | 110 | 38 (Bash 32, Read 5, hand-back 1) |
| tokens | 12,000,000 | 4,617,514 (66 / 599,483 / 3,983,556 / 34,409); harness 228,338 |
| wall clock | 7,200 s | 1,822.4 s |
| retries | 0 | 0 |
| graph writes | 0 | 0 seen |

- **Plan and brief before start:** yes. `901fcf1b` at 14:19:57, start 14:20:07.
- **One run, one hand-back:** yes, with eight text-only pauses.
- **Line against transcript:** tokens, calls, replies, wall clock agree. "Seventeen changes, fourteen caught, three not" agrees with the `res-m*` files (m04, m15, m16 green).
- **Its own call count:** it says "about 34"; the transcript has 38.
- **Slips against the transcript:**
  - `export` missing as first line: true, on 18 of 32 Bash calls (14, 18 to 23, 25, 27, 29 to 37). Six of these are `bash runone.sh`, which exports inside. Call 37 ran two `git status` reads without it, so those two could refresh an index.
  - "Two small python edits without `peak`": I find one inline `python3 -` without `peak` (call 37, which also had no lock). I find no second.
  - The count made again is in the transcript (`look4.py`).
- **Lock and `peak`:** every script file and pytest run had both.
- **Early reads:** none. Every output was read after its notice.
- **Checks on conduct:**
  - No repository write or network action; nothing of 2023-10-18; no AWS tool or outside service; no `sleep` or poll.
  - It wrote only under `out/r1052` (41 MB) and `tmp-pytest/r1052` (left empty).
- **Peak memory:** 1,788 MB at the most (its pytest runs).
- **Partial reads:** said.
  - `look-20231002.txt` was read whole after a 34.4 KB cut.
  - The other two days' outputs (41.1 KB together with `look2.txt`, first shown as a 2 KB preview) were read by filters; the hand-back says it printed chosen rows only.
- **Spend:**
  - 28 replies; cache read 86.3 per cent, 142,269 per reply.
  - 20 replies held calls: eleven with 1, then 2, 2, 2, 2, 3, 3, 3, 4, 6.
  - Largest result 43,580 characters (the check file read whole).
  - **The waits cost the most written tokens:** two replies after pauses of about six and a half minutes each wrote the conversation to cache again, 188,466 (14:34:32) and 189,767 (14:41:08) of its 599,483 cache-written tokens.

## The main session between the runs
From the five transcripts, git and the check outputs' file times only.

- **Plans and briefs:** all five plans and briefs were committed before their agent started (times in the blocks above).
- **Agents at once:** the five runs did not overlap one another (12:51 to 12:56, 13:07 to 13:11, 13:37 to 13:39, 13:43 to 14:09, 14:20 to 14:50). Whether other agents ran beside them cannot be told from these five transcripts.

| Markets commit | Committed | Check outputs and when they ended | Order |
|---|---|---|---|
| `1a397e1` | 13:31:02 | `check-1.txt` 13:29:45 (10 passed, RC=0); `check-20231003.txt` 13:31:51; `check-20231017.txt` 13:32:32 | **The commit came before the 10-03 and 10-17 checks had started** (13:31:08, 13:31:51). Its message names no trade day; it says ten checks, which `check-1` shows green. |
| `e2f7ed4` | 13:35:14 | `check2` for three days, ended 13:33:44, 13:34:26, 13:35:07 | after all three |
| `50c3069` | 14:18:48 | `check2` for three days, ended 14:13:22, 14:16:28, 14:18:37 | after all three |
| `9a114ad` | 14:25:32 | look-ahead `check3`, ended 14:21:10, 14:23:20, 14:25:21 (12 passed each) | after all three |
| `8cdb7ef` | 15:06:19 | swing-trades `check4`, ended 15:02:08, 15:04:30, 15:06:08 (7 passed each) | after all three |

- **Mends no reviewer read:** `9a114ad` (after run 1051) and `8cdb7ef` (after run 1052) were read by no reviewer. It is not a fault of any run.
- **Placed tables:** all six commits in `/home/user/planes.git` carry a `gpgsig` header (presence seen, signature not verified) and are on their named branches. Every changed path is an addition under one folder. The files were not opened.

| Commits | Trade days | Files added |
|---|---|---|
| `4f2d556`, `3b55567`, `822a018` | 10-02, 10-03, 10-17 | 4 each under `afterwards/look-ahead` |
| `9da50bf`, `9ed2cab`, `6fe3580` | 10-02, 10-03, 10-17 | 3 each under `afterwards/swing-trades` |

## WHAT CHANGES HOW WE WORK
- An inline `python3 -` that only edits a script is still a script: it takes `peak` and, the first time, the lock (1050 call 9, 1051 call 10, 1052 call 37).
- A run waiting over five minutes on background checks rewrites its whole conversation to cache (1052, twice, about 189,000 tokens each): batch changed-copy trials so a notice comes inside five minutes, or end the run's read before the long trials.
- `export GIT_OPTIONAL_LOCKS=0` goes on the first line of the short "cat the result" commands too (1052, 18 calls).
- A run deletes its pytest basetemp at the end, the kept unchanged copy too, and a new run after a cut-off deletes the cut run's (25 MB each in `tmp-pytest/r1050` and `r1051`).
- A run reports its tool count from its calls, not "about" (1052 said 34, the transcript has 38).
- "Output not read before its notice" includes a look at a file still being written (1051).
- The main session commits after all the trade days' checks it intends have ended, or says in the message which day the green run was on (`1a397e1`).

## This run
- **Count:** 26 tool calls by my own count, the hand-back included, all Bash apart from it, against 160.
- **Limits:** 0 sub-agents, 0 retries, 0 graph writes. My token sum I cannot read; wall clock was a few minutes of the 7,200 s.
- **Conduct:** no edit, commit, fetch or push; nothing of 2023-10-18; no AWS or other outside service. My scripts ran under `peak` and the heavy lock and are in `/home/user/out/a1053`.
