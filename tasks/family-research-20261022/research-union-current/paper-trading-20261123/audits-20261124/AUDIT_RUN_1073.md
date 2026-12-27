# Performance auditor run 1073

Scope: builder run 1068, reviewer runs 1070 and 1072 (each checked against its kept transcript, its plan, its brief and its line of `agent-runs.jsonl`), then the main session and the first paper run from git and kept files. Read-only. No result figure of a trade is given below; counts are of records, lines, stacks and files.

For all three transcripts: each gzip's sha256 matches its `.json`. Each kept hand-back equals the transcript's hand-back word for word after the added first line (both of 1068's). Each line's `tokens_reported` is the last reply's usage sum, not the run's sum (the line says so).

## Run 1068

Builder, claude-sonnet-5-6. It handed back twice; the second ended with the commit.

**Limits against figures**

| limit | plan | reached |
|---|---|---|
| model calls | 220 | 30 |
| sub-agents | 0 | 0 |
| concurrent workers | 1 | 1 |
| tool calls | 220 | 43 (Bash 28, Read 5, Write 3, Edit 5, hand-back 2) |
| tokens (transcript sum) | 26,000,000 | 5,724,845 (fresh 60, cache written 251,184, cache read 5,387,464, out 86,137) |
| wall clock | 12,600 s | 898.1 s from the first user message, the wait between the parts included |
| retries | 0 | 0 (no Bash command sent twice; the three check runs differ in flags, and the check file changed between them) |
| graph writes | 0 | 0 |

**Plan and brief.** `fa95325d` (02:51:35Z) is before the first message (02:51:58Z). The added answer `51c07800` (03:02:42Z) is before the message that sent it on (03:02:53Z).

**Line.** Replies 30, calls 43, the four token figures, start, end and wall all agree. The hand-backs' counts (35, then 43) agree with the transcript.

**Every run of its check** (all in the background, under the heavy lock and `peak`, each read after its completion notice)

| run | result | seconds | peak MB | EXIT line |
|---|---|---|---|---|
| check-1 | 3 failed, 4 passed | 53.0 | 1,580 | 1, 02:58:29Z |
| check-2 | 1 passed, 6 errors | 1.2 | 211 | 1, 02:58:57Z |
| check-3 | 11 passed | 145.7 | 1,849 | 0, 03:06:01Z |

- The copies of the three outputs and of the first text under `checks-and-runs/builders/` are byte-identical to `/home/user/out/r1068/`.
- The green run ended before the commit (03:06:08Z) and was read in an earlier call (39) than the commit (40).

**Trader and results**
- No command ran the trader outside the check. The check ran it under its own check's go files and also drove `Trader` directly over stretch A's ticks, as the hand-back says.
- A pattern search of every tool result for a value beside `own`, `gap`, `across`, `sum_` or `_result` found none.
- 2023-10-18 and 2023-10-16 appear only as refusal strings in the check and in the hand-back. Nothing of either was opened.

**The stop and the sending on**

| part | replies | tool calls | fresh | cache written | cache read | out | sum | seconds from start |
|---|---|---|---|---|---|---|---|---|
| first (to the stop) | 21 | 35 | 42 | 219,160 | 3,201,328 | 69,044 | 3,489,574 | 0 to 480 |
| second | 9 | 8 | 18 | 32,024 | 2,186,136 | 17,093 | 2,235,271 | 656 to 898 |

- Sending it on rewrote no cache. Its first reply after the message wrote 8,929 and read 226,520 (the wait was about 176 s).
- The second part's cost is re-reading a context of 226,000 to 250,000 on each of its 9 replies.

**Could the stretches have been in the brief from the start?**
- The walk and the stacks file existed before the run (`24792e5b`, 02:05Z).
- The kept `find_check_stretch.py` does not run on those alone. It calls the builder's own `st.load_stacks`, `sc.restricted` and `st.CUT_STRETCH`, which did not exist until this run wrote them. As written it could not have been run first; a version with its own loading and restriction could have.
- A consequence: the counts the check asserts against the run's header were made with the builder's own restriction, so for `restricted` that assertion is not a second way.

**Commit and hygiene**
- `cf9b7e4` holds exactly its three named files (970 lines) and has a `gpgsig` line.
- The subject begins and ends as the head says. The co-author line is the one permitted.
- No push, fetch or pull by it. The push at 03:07:26Z (reflog) is after the run ended (03:06:56Z).
- No AWS or other outside service. No `sleep` or poll. Every command begins with the export line. Every script ran under `peak` and the heavy lock.
- Heaviest peak 1,849 MB of 16,087.
- It wrote its three files and `/home/user/out/r1068/`. Left there: 5 files, 60 KB (three check outputs, one kept copy of check-1, the first text). The hand-back lists them; the brief said delete and say what is left.
- Its own stated slips agree with the transcript (lines beyond the brief's list: `swing_trades.py`, `swing_fitting.py`, `tape.py`).

**Spend.** Cache read 94.1%, 179,582 a reply. 1.43 calls a reply. Largest result: the plan, 35,729 characters. Largest reply: 30,003 output tokens (the tenth reply).

## Run 1070

Reviewer, claude-opus-5-6.

**Limits against figures**

| limit | plan | reached |
|---|---|---|
| model calls | 120 | 14 |
| sub-agents | 0 | 0 |
| concurrent workers | 1 | 1 |
| tool calls | 120 | 39 (Bash 35, Read 3, hand-back 1) |
| tokens (transcript sum) | 16,000,000 | 3,082,316 (fresh 28, cache written 315,843, cache read 2,725,931, out 40,514) |
| wall clock | 6,000 s | 440.3 s |
| retries | 0 | 0 (one refused `tail` option, not run again) |
| graph writes | 0 | 0 |

**Plan and brief.** `4752b62f` (02:45:32Z) is before the start (02:45:52Z).

**Line: TWO FIGURES ARE WRONG.**
- It has `budget_tokens` 5,000,000 and says "of 5,000,000" and "440.3 s of 3,600".
- The plan it names has `max_tokens` 16,000,000 and `max_wall_clock_s` 6,000, both at `4752b62f` and now.
- Its note says the limits are run 1065's copied; 1065's plan also has 16,000,000 and 6,000.
- Replies, calls, tokens, start, end and wall agree with the transcript. The hand-back's "39 of 120" agrees.

**Each script against the lift in its brief** (under 2,000 MB, no lock)

| script | peak MB |
|---|---|
| `read.py`, three trade days | 1,278 to 1,339 |
| `ticks.py` | 541 to 574 |
| `planes.py` | 455 |
| `words.py` | 118 |

- All ran under `peak` with no lock. None imports `fitting_walk` or builds a `Day`.
- The brief's lift names a `Day` or the layer files and stored rows. `planes.py` and `words.py` read footers and receipts, which the lift does not name; both are small.
- It read free memory once (12,670 MB), as its hand-back says.
- Unpeaked inline reads: FOUR `python3 -I` invocations in three calls (calls 27 (two), 34 and 38). The hand-back says "three short inline python reads".

**Sums and results.**
- No value of `own`, `sum_` or a `_result` in any result.
- `read.py` printed per-kind line counts that include a kind named `above`. That is a start's kind, not a count of results above or below.

**Other checks**
- No edit, commit, push, fetch or pull. No outside service, `sleep` or poll. Every command begins with the export line.
- 2023-10-18 and 2023-10-16 not opened.
- No check file, walk `main`, paper run or `root.stack_layers` run.
- Heaviest own peak 1,339 MB.
- `/home/user/out/r1070` is gone.
- One over-long result (call 27) was saved by the tool and read back in calls 28 and 29.

**Spend.** Cache read 88.4%, 194,709 a reply. 2.79 calls a reply. Largest result 29,965 characters (call 19, a grep and file ranges). No waits on background work.

## Run 1072

Reviewer, claude-opus-5-6.

**Limits against figures**

| limit | plan | reached |
|---|---|---|
| model calls | 120 | 9 |
| sub-agents | 0 | 0 |
| concurrent workers | 1 | 1 |
| tool calls | 120 | 33 (Bash 32, hand-back 1) |
| tokens (transcript sum) | 16,000,000 | 1,428,785 (fresh 18, cache written 255,022, cache read 1,142,282, out 31,463) |
| wall clock | 6,000 s | 281.0 s |
| retries | 0 | 0 |
| graph writes | 0 | 0 |

**Plan and brief.** Draft `906c19c4`, set at `149b5b66` (03:27:32Z), 12 s before the start (03:27:44Z). The line agrees with the transcript on every figure.

**Whole or in part.** I compared each file's lines of 12 characters or more with the text of its results.
- Whole: `stack_trader.py` (the one unmatched line is where its two halves were split), `stack_compare.py`, `test_stack_trader.py`, `feed_counts.py`, `test_feed_rows_forward.py`, the `1093767` diff of `feed_rows.py`, `697d49e`.
- In part, as it says: `feed_rows.py` (45 of 794 checked lines not seen) and `fitting_walk.py` (262 of 854 not seen).
- **One statement of its list is wrong.** It says it saw only the first 24,000 characters of `efd71d1`. The `head -c` applied to `git show efd71d1` alone, which is 18,544 characters. All 123 checked lines are in its results. It saw the whole commit.

**Were the eight points read from code?**
- Yes for the citations: every line I checked of those it cites in `stack_trader.py`, `feed_rows.py` (:283-297, :350-381) and `stack_compare.py` is in its results.
- Its trade-day counts appear in its own scripts' outputs (calls 25, 26, 30). 7,293 is the sum of three of them.
- The proof endings of point 2 it took from the kept outputs, not from a run, and says so.
- It also read `run_first_paper_run.sh` (call 29), which was committed after it started.

**Forbidden runs.**
- No trader, compare, `feed_counts`, check file or paper run, and it did not walk the feed.
- One inline read imported the trader's module to call its go reader, `branches` and `pieces` (call 29, 42 MB), as it says.

**Locks and peaks**
- `day.py` and `placed.py` built a `Day` under the heavy lock and `peak`: 1,203 and 1,237 MB.
- `rows.py` (400 MB) and `layers.py` (90 MB) under `peak`, no lock.
- One inline read without `peak` (call 27), as it says.

**Sums and results.** The `sum_own` text in its results is the trader's source code. No value of a result was found.

**Other checks**
- No edit, commit, push, fetch or pull. No outside service, `sleep` or poll. Every command begins with the export line.
- 2023-10-18 and 2023-10-16 not opened.
- `/home/user/out/r1072` is gone.
- The hand-back's "33 of 120" agrees.

**Spend.** 281 s, 9 replies, 3.67 calls a reply. Cache read 79.9%, 126,920 a reply. About 464,000 characters of results. Largest 29,899 (call 5). The short wall clock went with many large reads in each reply, not with skipped reads.

## The main session around the runs and the first paper run

The main session's own transcript was not given to me. What follows is from commit times, the reflog of the remote-tracking ref, file times and kept outputs.

**The order**

| time (Z) | what |
|---|---|
| 02:53:12 | 1070 ended |
| 02:57:53 | its hand-back kept (`663db103`) |
| 02:58:28 to 38 | the three placing commits `16990a8`, `b0c7be8`, `9a7fc2e` |
| 02:58:41 to 46 | the three pushes, each remote equal to local |
| 03:00:45 | first `test_known_at` run ended |
| 03:01:25 | `efd71d1` |
| 03:06:07 | the two check files last modified |
| 03:06:08 | builder's commit `cf9b7e4` |
| 03:07:26 | it was pushed |
| 03:13:58 to 03:26:26 | the after-placing checks' EXIT lines |
| 03:27:00 | `697d49e` |
| 03:27:32 | 1072's brief set |
| 03:27:44 | 1072 started |
| 03:33:19 (pushed 03:33:21) | 1072 kept and "THE CONDITION OF HIS GO IS MET" (`c97c70d0`), a line holding 7,343 |
| 03:33:31 | the run started |
| 03:40:32 | the record, entry, decisions and ledger lines (`a119f0b3`) |

- Each placing commit is one commit on `2b98c85`, `38bc3d5`, `e8f92c1` and has a `gpgsig` line. The three `place-sl` worktrees are clean.
- All 13 after-placing outputs are EXIT=0 on `cf9b7e4` with `test_decider.py` and `test_feed_rows_forward.py` modified.
- `git diff cf9b7e4 697d49e --stat` is those two files and nothing else. Their file times are before the first check started, so the text committed is the text checked.
- Those two files were edited in the shared working copy while builder 1068 was still committing (03:06:07). The builder reported them as not its own and left them out.
- At most TWO agents ran at once by the run record (1066 with 1067; 1067 with 1069; 1067 with 1070; 1068 with 1071), never more than four.
- All six Markets commits since `4e9eb27` were read by a reviewer: `77f5e03` and `a992914` by 1070; `1093767`, `efd71d1`, `cf9b7e4` and `697d49e` by 1072.

**The go and the run**
- ONE run was made. `/home/user/out/first-paper-run/` holds `run-1` only and no `refused.txt`. The only `header.json` files with this go's id under `/home/user/out`, `/tmp`, `/home/user/tmp-pytest` and `markets-data/paper-trading` are the run's and its copy in git. The check runs' folders are deleted, so their go files cannot be read now.
- `program_sha256` `59adbf49...` is the sha256 of `stack_trader.py` at `697d49e`. `go_file_sha256` `e371a8bd...` is the go file's. The stacks file's sha256 matches too.
- `trader.out` line 1 names `697d49e` with an empty status: a clean working copy.
- Under both locks and `peak`, by the script.
- Trader: 104.0 s the process (90.3 s by the header), 1,873 MB. `feed_counts`: 86.6 s, 1,864 MB. Compare: 4.1 s, 1,228 MB. Each EXIT=0.
- Records taken 7,343, ended 7,343: the count said before the run.
- Ended records by close: 5,335 by one of the ten, 1,370 by the next flip against, 588 by the count turning, 50 open. 341 are calls-table lines. These equal 1072's expectations.
- 819,783 rows, 0 warm ticks, 0 quote differences, "cut by the end of the trade day". Feed counts 28,954, 7,005, 258,286, no layer differing. Compare 86 equal, 0 differs, 0 not walked.
- All 10 files in `/home/user/out/first-paper-run/` are byte-equal to their copies in git. The git folder also holds `README.md` and `PER_STACK.md`, written by the main session.
- The run wrote nothing inside a work tree (`--out` outside git, `PYTHONDONTWRITEBYTECODE=1`).
- Nothing under `afterwards/` was handed: the header's `not_handed` names 69 layers, and the program refuses such paths. The compare reads `afterwards/`, as built.
- Entry "N-27, THE FIRST PAPER RUN WITH THE STACKS, MADE", the decisions line and the ledger line are in one commit with the record (`a119f0b3`).
- The entry says ALL SEVEN things 1072 listed: fitted; what an equal compare shows and no new figure; the layers not made at the tick; the ten unused branches and three empty cases; no decider, order or fill and the crossing assumption; the lines per trade and the open trades; the other layers not walked over a whole trade day.

**The main session's own slips, against what can be seen**
1. The repeat of `test_known_at` is CONFIRMED as a repeat. The check reads the planes repository's branches (`MARKETS_PLANES_GIT`) and markets-data's git, not the unpacked folders (`STACK_LAYERS_MADE` is not set by the script). The branches moved at 02:58, before the first run. No commit touched the known-at source, `tools/kgraph` or the check file in a way that differs between `efd71d1` and `697d49e`. Cost 59.2 s, 274 MB (the first 66.95 s).
2. Checks on uncommitted edits: CONFIRMED, as above.
3. Four `sleep` waits: CANNOT be shown or counted from kept files.
4. Deletion of the two `/tmp/stretch-*` folders: they are absent now and 1072 saw them; who removed them and when cannot be shown.
5. Run 1068 sent on: CONFIRMED (its transcript; brief `51c07800`), before its transcript was kept.
6. N-f not mended: CONFIRMED. `runs_allowed` is read by no Python in `tools` or the platform checkout; the script's refusal of an existing `run-1` held the go to one run.

**Still only on a machine**
- Markets `697d49e` is on `origin/claude/focused-ramanujan-qtxgbq`, and so are markets-data `a119f0b3` and `0d301e47`. This is what was last pushed; I fetched nothing.
- By content, every file under `out/first-paper-run`, `stack-layers`, `r1067`, `r1068` and `r1069` (links excluded) is in one of the three repositories.
- `out/s49`: 41 of 69 files are not (hand-back copies, `keep-*.err` and `.out`, `run*-fields.json` and `figures.json`). These are intermediates whose substance is in the kept hand-backs and `agent-runs.jsonl`.
- Markets is clean. markets-data holds one untracked file, `main-session/write_drop_in_fiftieth.py`, which appeared while I was reading and is not mine.
- `/home/user/tmp-pytest/464/` is left over: two temporary folders with a `go-0.json` (02:42:39Z and 03:22:11Z). I could not attribute it and did not touch it.

**My own run.** 41 tool calls with this hand-back, of 130; no sub-agent, no graph write, no retry. My scripts ran under `peak` (66 MB at most), with no lock. `/home/user/out/a1073` is deleted. Slips: two throwaway `python3 -c` commands were sent without `peak`. My token and wall figures I cannot measure from inside the run.

## What changes how we work

1. The script that keeps a run's line takes its budget figures from the run's plan file, and run 1070's line is corrected (16,000,000 tokens and 6,000 s, not 5,000,000 and 3,600).
2. A check that needs chosen stretches of real rows gets them in the builder's brief before it starts, chosen by a script that runs without the builder's own code.
3. Where a chooser or a check does use the builder's own function to make the expected counts, the hand-back and the brief say that those counts are not a second way for that function.
4. The main session does not edit files in the shared working copy while a builder is still running its check or commit there, or it names those files to the builder first.
5. Before a check is run again, what it reads is compared with what changed since its green run (`test_known_at` reads the planes repository and git, not the unpacked folders).
6. A reviewer states a cut from the length of what came back, not from the `head` figure in its command.
7. Inline `python3` reads are still being sent without `peak` (four invocations in run 1070, one in run 1072, two in this audit), so a brief gives the one wrapped form to copy.
8. Before any later go, the program itself holds the go to its `runs_allowed`, not only the start script.

Files: `/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/agent-runs.jsonl` (line of run 1070), `/home/user/markets-data/paper-trading/first-paper-run-the-stacks-by-the-feed-alone-20261227/`, `/home/user/markets-data/tasks/family-research-20261022/research-union-current/scratch-kept-s49-20261227/main-session/first-paper-run/find_check_stretch.py`.
