# Performance auditor run 1071

Forty-ninth session, 2026-12-27 UTC. Audited: reviewer run 1065 and builder runs 1066, 1067 and 1069. Read from: each run's plan, brief, line of `agent-runs.jsonl`, kept transcript and kept hand-back; git; and listings of `/home/user/out`. Transcripts were searched by script; the scripts printed short excerpts of commands and tails of tool results, never a whole transcript. Nothing is averaged or totalled across runs. "By the transcript" means the sum of each model reply's usage record, each reply counted once. PAPER is `/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123`.

About my own run: 45 tool calls (43 Bash, 1 Read, this hand-back) of 130. No sub-agent, no retry of the same command, no graph write, nothing edited, committed, fetched or pushed. One command of mine failed (branch names guessed wrong in `planes.git`) and was followed by a different one. My scripts ran under `peak` with no lock (19 MB at most) under `/home/user/out/a1071`, which is deleted. Seen and disclosed: I listed file names under `tools/decider` (which shows run 1068's new file names; no content read); I read the time figures kept for unaudited run 1070; one search printed a fragment of one line of numbers from the research file, which I did not use.

## Run 1065

Reviewer, `claude-opus-5-6`, the plan before anything was built. Ended by its hand-back.

Limits (`run-plans/run-1065.json`)

| limit | allowed | reached |
|---|---|---|
| max_model_calls | 120 | 10 |
| max_sub_agents | 0 | 0 |
| max_concurrent_workers | 1 | 1 |
| max_tool_calls | 120 | 40 (30 Bash, 9 Read, 1 hand-back) |
| max_tokens | 16,000,000 | 1,787,995 by the transcript (fresh 20, cache written 288,852, cache read 1,458,479, output 40,644); harness figure 297,310 |
| max_wall_clock_s | 6,000 | 386.5 |
| max_retries | 0 | 0 |
| max_graph_writes | 0 | 0 |

- Plan and brief in git before the start: yes (`24792e5b`, 02:05:14Z; first message 02:05:26Z).
- Line against transcript: tokens, replies, tool calls, wall clock and times all agree. The kept hand-back is the transcript's word for word under its added heading. The hand-back's "40 of 120" agrees.
- Result figures: `own_steps`, `across_steps`, `sum_`, `_result` and `closed_by` appear in the outputs of its calls 1, 4, 7, 8, 9, 12, 14, 15, 17, 18, 21, 24, 28 and 38 (brief, plan, source text, READ-FIRST). None appears in a command it wrote, and no output line holds one of these names followed by a number. Its own three scripts print counts of stacks, lines, calls, rows and known words; call 33 also prints run-header counts, wall seconds and peak memory of the kept paper run. By that search it read the names and printed no value.
- Edits, commits, push, fetch, pull: none. 2023-10-18 or 2023-10-16: the only occurrence is a search of source text for the refusal of 10-16. Outside services: none (tools used were Bash, Read and the hand-back). No `sleep`, loop or poll. No background command.
- Scripts: all three under the heavy lock and `peak` on first run (7.1 s / 1,075 MB; 1.8 s / 89 MB; 28.7 s / 1,269 MB). No lock wait visible. Heaviest 1,269 of 16,087 MB.
- `export GIT_OPTIONAL_LOCKS=0` is the first line of all 30 commands.
- Writes: only `/home/user/out/r1065`, which is gone.
- Where the spend went: 40 calls in 10 replies (7 at most in one reply); cache read share of written plus read 0.835; cache read per reply from 0 on the first to 269,695 at most; no rewrite after a wait. Largest tool result: a Read of its own saved output, 33,162 characters.
- Partial reads: three outputs were saved as over-long (calls 18, 19, 29). Only call 18's file was read back (call 21). For call 19 it printed parts again (calls 22, 23); its hand-back's line ranges for `known_at.py` and `tape.py` match what it saw. For call 29 the hand-back says lines 1 to 19 of READ-FIRST came in a preview; it does not say that the file listing printed by the same call was also seen only as a preview.
- What it could not show and its slips (receipts not opened, its trader reading arrays in memory, one unfinished count): nothing in the transcript contradicts them.

## Run 1066

Builder, `claude-sonnet-5-6`, the three stack layers and their known-at entries. Ended by its hand-back.

Limits

| limit | allowed | reached |
|---|---|---|
| max_model_calls | 150 | 39 |
| max_sub_agents | 0 | 0 |
| max_concurrent_workers | 1 | 1 |
| max_tool_calls | 150 | 50 (35 Bash, 7 Read, 2 Write, 4 Edit, 1 Grep, 1 hand-back) |
| max_tokens | 14,000,000 | 7,319,557 (fresh 82, written 442,793, read 6,818,646, output 58,036); harness 240,958 |
| max_wall_clock_s | 9,000 | 808.2 |
| max_retries | 0 | 0 |
| max_graph_writes | 0 | 0 |

- Plan and brief in git before the start: yes (final `345a95b9`, 02:18:36Z; first message 02:18:57Z; a draft at `856c188d`).
- Line against transcript: figures agree. The line does not carry the run's own slips.
- **The hand-back says 48 tool calls; the transcript holds 50.** The kept hand-back is otherwise word for word.
- Git: `77f5e03` (two named files) and `1705ce11` (the source JSON) only; both signed (`gpgsig`), subjects as the head says, co-author line present. No push, fetch or pull. `77f5e03` (02:23:21Z) came after its three checks ended green (02:22:22, 02:22:54, 02:23:13) and were read in an earlier call. `known_at.py` and its check were left uncommitted while red.
- 2023-10-18 or 10-16: only in refusal text and refusal tests. No outside service, no `sleep`, no poll. Background outputs were read after their completion notices.
- `export` is at the start of the first line of all 35 commands.
- Its own slips, held against the transcript:
  - Plan read cut: confirmed. Call 2 took `head -c 29000` of a file then 32,500 bytes; the rest was read at call 49 (02:31:44Z), after both commits. The unread 3,500 bytes were inside section 7, the note that holds over the body.
  - Scripts without the heavy lock on first run: confirmed, six (calls 9, 23, 27, 39, 41, 46), each 16 MB or less.
  - `research.lock` in place of the heavy lock (call 45): confirmed.
  - Line ranges beyond the brief: consistent with its calls.
- Checks and locks: making and check of 2023-10-02 had no wait to speak of. The known-at check was launched at 02:23:37Z, ran 169 s and ended 02:30:20Z, so it started about 02:27:31Z, the second builder 1067's first proof ended. It waited about 3 min 54 s on the heavy lock for a check measured at 275 MB.
- **The cost of that wait: the reply at 02:30:21Z wrote 209,507 tokens to the cache and read 7,360.** That one reply is 209,507 of the run's 442,793 cache-written tokens. The 6 min 44 s gap passed the five-minute cache life, against line (2) of audit 1053.
- Heaviest command 1,734 MB (check of 10-03).
- Writes: its named files, `/home/user/out/stack-layers/` (16 MB, kept on purpose), and scripts under the session scratchpad. **Six scripts are still in `/tmp/claude-0/s/436818352936/scratchpad/s1066/`.** The hand-back says the pytest folder and the HEAD copy are deleted and does not mention these.
- Where the spend went: 50 calls, 36 replies with tools (5 at most); cache read share 0.939; read per reply from 0 to 231,047; largest result a Read of saved output, 67,038 characters. Two over-long outputs (calls 3 and 8) were both read back.
- What it could not show: the manifest. It looked only in the root `MANIFEST.json`; the entry was in PAPER's `MANIFEST.json`, so the hand-back did not find the stale entry it had made.

## Run 1067

Builder, `claude-sonnet-5-6`, the feed reads forward in pieces. Ended by its hand-back; a machine restart fell inside it.

Limits

| limit | allowed | reached |
|---|---|---|
| max_model_calls | 200 | 37 |
| max_sub_agents | 0 | 0 |
| max_concurrent_workers | 1 | 1 |
| max_tool_calls | 200 | 39 (31 Bash, 2 Read, 3 Grep, 2 Write, 1 hand-back) |
| max_tokens | 22,000,000 | 5,788,938 (fresh 80, written 190,167, read 5,535,836, output 62,855); harness 199,490 |
| max_wall_clock_s | 12,600 | 1,880.1 (restart inside) |
| max_retries | 0 | **1: `test_packet_by_place` run again after 8 failures** |
| max_graph_writes | 0 | 0 |

- Plan and brief in git before the start: yes (`345a95b9`).
- Line against transcript: figures agree; the retry is said in the line and the hand-back. The kept hand-back is word for word. Its "39" agrees.
- Git: one commit, `1093767` (its three files), signed, subject as the head says, co-author line present, 02:49:21Z, after the last check ended (02:49:13Z) and was read in an earlier call. No existing check file changed. No push, fetch or pull. No 10-18 or 10-16 but refusals. No outside service, no `sleep`, no poll. Outputs read after their notices.
- `export` at the start of the first line of all 31 commands.
- Which checks, under which lock (both locks for every pytest run), and peaks:

| check | times run | result | peak MB |
|---|---|---|---|
| `test_feed_rows_forward` | 2 (script changed between) | 3 failed, 7 passed; then 12 passed | 2,938; 3,205 |
| `test_feed_rows` | 1 | 48 passed, 13 skipped | 1,418 |
| `test_row_feed_run` | 1 | 32 passed, 1 skipped | 1,873 |
| `test_row_feed_seat` | 1 | 17 passed | 409 |
| `test_gate_on_rows` | 1 | 16 passed | 487 |
| `test_wiring_job_d` | 1 | 18 passed | 1,780 |
| `test_wiring_job_d_laid` | 1 | 8 passed | 1,585 |
| `test_packet_by_place` | 3 launches | cut by restart; 8 failed; 22 passed | none; 5,001; 5,166 |
| `test_closing_options` | 1 | 34 passed | 2,453 |
| `test_decider_carried` | 1 | 21 passed | 1,940 |
| `test_cl_rules_files` | 1 | 12 passed | 470 |

  No heavy check ran in the foreground beside a background one. `test_decider.py` and `test_live_platform.py` were not run. Heaviest 5,166 of 16,087 MB.
- **The 8 failures and the shared working copy.** The hand-back says the entries came with `a992914` (02:42:52Z), after that run ended. The entries were already in the working file from no later than 02:40:20Z, when run 1069's writing script returned. The failed run started about 02:40:09Z (02:42:34Z less 144.5 s). My inference: it imported `known_at.py` while run 1069 was about to write it. So the failure, and the retry, came from two builders in one working copy.
- **Not re-run on the final tip:** the 12-test proof and six existing files had ended before `a992914` changed `known_at.py` (which `feed_rows.py` imports). Only packet, closing, carried and CL files ran after the file held the entries.
- The first proof's failure: confirmed, `9230 == 9699`, a number in its own check taken from the plan. The first text `/home/user/out/r1067/test_feed_rows_forward.first-text.py` **is not in git**. The diff against the committed text is three assertion blocks and one constants line; the assertions say more, not less. The hand-back, which is in git, carries that diff and the result, which meets line (4) of audit 1064 by its "or its diff with its output"; the full `forward-1.out` is on the machine and, as far as it was printed, in the kept transcript.
- The restart: it lost a `test_packet_by_place` run about 20 s old (an 8-byte output). The cost in replies was two: the status read at 02:40:03Z (175,438 tokens all four figures) and the relaunch at 02:40:08Z (178,126), of which cache written 823 and 2,302. The cache survived. The wall clock between the cut and the relaunch was about 73 s.
- Lock waits: its second edit script waited about 36 s; its third edit script, chained with reads (its own slip, confirmed, call 20), waited behind run 1066's known-at check from 02:27:48Z to 02:30:20Z and was moved to the background, for a script of 14 MB. The second proof, issued 02:30:29Z, began about 02:31:23Z, when run 1066's check of the unchanged tip ended.
- Its other slips (extra lines of two check files read): consistent. `python3 --version` (call 12) ran without `peak`; it is not a script.
- Writes: its named files and `/home/user/out/r1067` (3.9 MB: `rows/` kept for run 1068, the check outputs, the first text). Scripts and pytest folders deleted.
- Where the spend went: 37 replies, 39 calls in 31 of them (4 at most); cache read share 0.967; read per reply 0 to 186,226; largest result 25,263 characters (the first read of brief, head and plan). Three waits came close to the five-minute cache life without passing it (4 min 55 s, 4 min 40 s, 4 min 18 s).
- **Performance of what it built, measured only on short windows:** the kept span gave old 2,938 MB against new 638 MB (small sizes) and 1,420 MB (default). On the late-day border windows the new walk took 21.5, 31.8, 38.8 and 36.3 s against 9.6, 12.0, 13.3 and 12.6 s for the old, at the check's batch of 500 rows, because it reads forward from the file's start. **A whole trade day has not been walked: there is NO BASELINE for its time or memory.**

## Run 1069

Builder, `claude-sonnet-5-6`, the 25 `afterwards` entries and B2's Markets half. Two hand-backs.

Limits

| limit | allowed | reached |
|---|---|---|
| max_model_calls | 70 | 32 |
| max_sub_agents | 0 | 0 |
| max_concurrent_workers | 1 | 1 |
| max_tool_calls | 70 | 39 (29 Bash, 5 Read, 2 Write, 1 Edit, 2 hand-backs) |
| max_tokens | 7,000,000 | 4,327,107 (fresh 66, written 157,841, read 4,137,582, output 31,618); harness 167,945 |
| max_wall_clock_s | 3,600 | 479.7 |
| max_retries | 0 | 0 (the command the restart cut was made again; it had not failed) |
| max_graph_writes | 0 | 0 |

- Plan and brief in git before the start: yes (`b1c960e4`, 02:35:09Z; first message 02:35:21Z). The brief was added to mid-run (`df7d03a0`, 02:37:50Z), before the run was sent on at 02:38:07Z, and before its transcript was kept.
- Line against transcript: figures agree. Both kept hand-backs are word for word; their counts (19 at the first stop, 39 over the whole) agree.
- **The sending-on wrote no cache again:** the first reply back wrote 3,725 and read 133,693. Part 1 (12 replies) wrote 126,333 and read 1,069,233; part 2 (20 replies) wrote 31,508 and read 3,068,349. A new short run would have written its context afresh (this run's own first reply wrote 29,440, and brief, head and run 1066's hand-back came after) but would have begun each reply far below 134,000 to 163,000. I cannot state a net figure.
- **The changed assertions** (`git diff 4e9eb27 a992914`): five lines removed: `TOTALS`, `DAY_TOTALS`, `len(footers) == 622`, `== union and len(union) == 738`, `63 + 675 ... == 675`. Each is replaced with larger counts. The two set comparisons now subtract the three `NOT_PLACED_YET` layers and assert beside it that those three have entries and lie on no branch. For every placed layer no assertion says less. One limit of it: the 25 per-layer column counts in `_AFTERWARDS_COLUMNS_20261227` were written by script from the same footers the check reads, so they pin what the branches held that night and are not a second, independent count.
- The check: 15 passed, `EXIT=0 2026-12-27T02:42:45Z`, read at 02:42:46Z; commit `a992914` at 02:42:52Z, in a later call. It ran with no lock as its brief's measured figure allows (140.8 s, 257 MB).
- Git: `5dda8274` (the source JSON) and `a992914` (two files, run 1066's edits with its own, as briefed), both signed, subjects as the head says, co-author line present. No push, fetch, pull or `git add -A`. No 10-18 or 10-16 opened. No outside service, no `sleep`. `export` is the first line of all 29 commands.
- Scripts under `peak`, no lock (its brief said so). No lock wait.
- Restart: call 23 came back "interrupted"; it checked the files and git, wrote the script again and ran it (calls 24 to 26). Confirmed as said.
- Heaviest command 257 MB. Writes: its named files and `/home/user/out/r1069`, where only `check-known-at.out` remains. It deleted `paths.out` and `copy.out`, which its first hand-back cites, and says so.
- Where the spend went: 39 calls in 31 replies with tools (4 at most); cache read share 0.963; read per reply 7,360 to 163,403; largest result a Read of `paths.out`, 30,193 characters.
- Its slips (one command wrote and ran a script; lines read beyond the brief; diff not shown whole): consistent.

## The main session around the runs

From git and the kept files. The main session's own transcript was not given to me.

**The order, as git and the transcripts show it**
- Plan `24792e5b` 02:05:14Z, before reviewer 1065 (02:05:26Z).
- 1065 ended 02:11:52Z; section 7 and the final briefs `345a95b9` 02:18:36Z; both builders started 02:18:57Z. Drafts of their briefs (`856c188d`, 02:11:14Z) were committed while 1065 was still ending.
- The answer to 1069's stop `df7d03a0` 02:37:50Z, before it was sent on (02:38:07Z).
- Section 8 `ffde40ea` 02:43:16Z.
- Agents at once: 1065 alone; 1066 with 1067 (02:18:57 to 02:32:25); 1067 with 1069 (02:35:21 to 02:43:20); 1067 with 1070 (02:45:52 to 02:50:17); then 1068 (from after 02:51:35Z) with 1070 (to 02:53:12), and with this audit. **Never more than two at one instant, the main session apart.** The limit of four held.

**Greg's words**
- The decisions file records "Yes to all three, go ahead with the builders" as not a go for a run, "Yes, make the feed-alone run the first paper run" as an answer and not the go, and "Yes go" as the go for one run with its condition.
- The go file was committed `40553029` at 02:46:32Z. The program it names, `tools.decider.stack_trader`, is in no commit (run 1068 is writing it now).
- **No sign of a paper run, a run of the trader, or a placed layer:** `planes.git` branches stand at `2b98c85`, `38bc3d5`, `e8f92c1` (committed 01:10Z) with no `stack-lines`, `stack-calls`, `stack-closes` or `STACK-LAYERS` file; `markets-data/paper-trading` holds no run newer than `13dd4a06`. This is the local mirror; I fetched nothing.
- **The go's condition is not yet met for one part:** it names the feed's mend among what the reviewer must have read. Run 1070's task names the layers and the known-at entries. No read of `1093767` is in the record I saw.

**The eight slips, against what can be seen**
1. "1,775 of 1,801 seconds": the correction is in the plan's section 7 (N9) and in the decisions file. Holds.
2. "9,699 rows": builder 1067's red check holds (`9230 == 9699`). The plan still says 9,699 with no note of the 469 places (lines 44, 120, 264), and I found no correction in the decisions file. It is in 1067's hand-back and in run 1068's brief.
3. The stale manifest entry: from `1705ce11` (02:23:27Z) to `a765ab90` (02:44:06Z). Now PAPER's `MANIFEST.json` gives 514,248 bytes and sha256 `85ac658d...`, which matches the file as committed at my read's first check.
4. Sending on 1069 and 1067: confirmed. Both before their transcripts were kept, so the head's rule on kept transcripts held.
5. Run 1070 started 02:45:52Z while 1067's packet check (about 02:44:31Z to 02:49:13Z) held the heavy lock: confirmed. The head holds two lines that differ on this (1059 line 2 allows it with a figure; 1061 says launch while no heavy run holds the lock).
6. "Two and then three builders wrote in one working copy at once": the record shows **two at once at most**. Run 1066 ended before 1069 began. What was three is the uncommitted work of three runs lying in the copy together.
7. The push: `origin`'s Markets ref moved once, 4e9eb27 to `1093767`, at 02:52:18Z, during 1070's read. So "before the reviewer's read ended" holds. But `77f5e03` (committed 02:23:21Z) lived only on the machine for about 29 minutes, across the restart, as did 1066's and 1067's uncommitted work until the 02:40Z copy, which holds 1067's files only.
8. The restart copy in `scratch-kept-s49-20261227/main-session/builders-work-at-the-restart/`: all three files are identical to what `1093767` committed. It now duplicates the commit.

**Still only on a machine, at my read (about 02:59Z)**
- `/home/user/out/stack-layers/` (16 MB): the made layers of the three trade days, not placed, and the builders' make and check outputs.
- `/home/user/out/r1067/` (3.9 MB): every check output behind "12 passed" and the existing files, and the first text. `r1069/check-known-at.out` likewise. None is in git as a file; the lines that were printed are in the kept transcripts.
- `/home/user/out/s49/` (19 MB): third-lay outputs already on the branches, hand-back texts and record fields.
- Markets `1093767` is on `origin/claude/focused-ramanujan-qtxgbq` (as of the last push).
- markets-data at `b281c64d`: **the known-at source JSON `KNOWN_AT_TABLE_38_20261129.json` is modified and uncommitted** (8 lines added, file time 02:57:23Z, while I read), and run 1070's report and transcript are untracked. I did not open the change.

**Decision for the runtime question:** MEASUREMENT NEEDED. The whole-day walk has no measured time or memory. The smallest missing observation is the seconds, peak MB and bytes read of the feed over the whole of 2023-10-02, at the run's default part, window and batch sizes, with and without the three stack layers. The go file already names a `feed_counts` over that day for the three stack layers; it gives the measure only for those layers. Any run beyond what the go names is Greg's to allow.

## What changes how we work

1. A check measured under 2,000 MB gets its figure in the builder's brief and takes no lock (run 1066's 275 MB known-at check waited about 4 minutes and its next reply wrote 209,507 tokens to the cache).
2. A script that only edits a file takes no heavy lock (run 1067's 14 MB edit waited about 2.5 minutes).
3. While two builders share one working copy, a check that imports a file the other is writing is run after that other's commit (run 1067's 8 failures and its retry).
4. A count of rows in a plan says which gate passes it, and a count found wrong is corrected in the plan itself (9,699 against 9,230).
5. The check outputs a hand-back cites are copied into the kept folder in the commit that records the run.
6. A builder's commit is pushed when its run ends, not when the last builder's does (`77f5e03` crossed the restart on the machine only).
7. Every builder's brief names its scratch folder, so that no script is left in the session scratchpad (run 1066, six files).
8. A run's tool count in its hand-back is counted from its calls (run 1066 said 48; there were 50).
9. The head keeps one line, not two, on launching a reviewer while a heavy run holds the lock.
10. Before the first paper run, Markets `1093767` is read by a reviewer, because the go's own condition names the feed's mend.
