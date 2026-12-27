# Performance auditor run 1102

Paths: PAPER is `/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123`. KEPT is `.../research-union-current/scratch-kept-s50-20261227/main-session/checks-and-runs/builder-1101`. All times are UTC, 2026-12-27.

## Run 1101

Builder, model `claude-sonnet-5-6`. It ended at its hand-back. Checked against the transcript: the kept gzip and the live file have the same sha256, `bc4de893...163ed`.

**(a) The eight limits** (`run-plans/run-1101.json`)

| limit | written | reached |
|---|---|---|
| max_model_calls | 400 | 41 replies |
| max_sub_agents | 0 | 0 |
| max_concurrent_workers | 1 | 1 (its four background commands never overlapped) |
| max_tool_calls | 400 | 74 with the hand-back, 73 without |
| max_tokens | 80,000,000 | 10,021,540 (input 82; cache write 633,020; cache read 9,261,592; output 126,846) |
| max_wall_clock_s | 21,600 | 2,818.7 (06:45:37.810 to 07:32:36.478) |
| max_retries | 0 | 0 (one edit failed at call 44 and call 46 replaced it; no command was run again) |
| max_graph_writes | 0 | 0 |

- Plan and brief were in git at 06:41:52 (`52bec120`), before the first user message at 06:45:37. The transcript's first stamp, 06:26:27, is a queued note attached at the start.
- The line's tokens, replies, wall clock, start and end match the transcript. `tokens_reported` 356,383 is the last reply's usage sum.
- Two differences in the line:
  - `tool_calls` is 74, which includes the hand-back; the standing brief says the line does not count it. The hand-back says 75, and the true figure with itself is 74.
  - The outcome says of the cut tape "0 differences and nothing written at or before the cut". The hand-back and the logs say nothing **extra** was written. See (g).

**(b) Tools.** Bash 61, Write 6, Edit 4, Read 2, SubagentHandback 1. No push, fetch or pull, and no outside service.

**(c) What it wrote**
- Commit `4c37c5e` on `9493e46`: 12 files, 1,661 insertions, 9 deletions.
  - `root_real_time/`: `ways.py` (new), `door.py`, `names.py`, `__init__.py`.
  - `tests/root_real_time/`: `test_slice_5.py` (new), `test_slices_1_2.py`, `test_slices_3_4.py`, `test_text.py`.
  - `tools/decider/`: `real_time_feed.py`, `real_time_compare.py` (both new).
  - `tests/agent_program/`: `test_real_time_feed.py`, `test_real_time_cut_tape.py` (both new).
- Outside the commit it wrote only under `/home/user/out/r1101/` (wrappers, outputs, wall links, scratch, which it deleted).
- `git diff --stat` of `697d49e..HEAD` and `9493e46..HEAD` over `tools root crypto_ng tests/root` shows only the two new programs.
- `stack_trader.py` is `59adbf49...0062` and `feed_rows.py` is `812d223b...0a82`, both as required.
- The platform is clean at `7cf28a1`.
- The commit has a `gpgsig` line, the required subject start and ` [skip ci]` end. The only model name is in the co-author line.
- Files of run 1099's commits that it changed: `door.py`, `names.py`, `__init__.py`, `test_slices_1_2.py`, `test_slices_3_4.py`, `test_text.py`.

Every removed line of the three earlier check files against `9493e46`:
- `test_slices_1_2.py`: `assert set(out) == {"stack-lines", "stack-calls", "stack-closes"} and not out["stack-closes"]`
- `test_slices_3_4.py`: the same line.
- `test_text.py`: `"root.swing_trades": {"KINDS", "NO_START", "ORDER"},` (re-added with `"OUT_NAMES"`).

In both slice files the assertion that no close is given was taken out. Its replacement asserts the key set, and that each close given carries the current row's position. **It asserts less about closes in those two files.**
- The brief said "no assertion taken out or made weaker".
- The door now gives closes, so the old line could not stand. `test_slice_5.py` (check 16) holds the closes against the stored table.
- The edit was made at call 47, before any run of those files, not between a red and a green run. The hand-back says it.

**(d) What it opened and ran**
- No command or Read named a path of 2023-10-02, -18 or -16, and no tool input names `planes.git`. The hits for those dates are text only:
  - Call 50: the feed program's docstring (-18, -16).
  - Call 57: refusal tests (-02 twice, on a folder that does not exist; -18 and -16 in a loop). Each is refused before any path is read.
- **No trader was built and no trade made.** No tool input holds `Trader(`, `stack_trader.run` or `stack_trader.main`.
  - `with-the-trader` appears in the new program's text (call 50) and in two refusal tests (call 57, lines 113 and 144).
  - The feed program imports three names from `stack_trader`.
- Go files: only the check's own `go.json` in pytest's temporary folder under scratch. The brief said "for trade day 2023-10-03"; the check follows `RESEARCH_DAY`, so it also wrote and ran one for 2023-10-17. Nothing newer than 06:45 is under `markets-data/paper-trading/go/`.
- The first paper run's folder is not in any of its tool inputs.
- Every `real_time_feed` run was on 2023-10-03 or 2023-10-17:

| how | mode | out folder |
|---|---|---|
| `check19.sh` (call 62), no go | the-book-alone | `outputs/book-<N>` |
| `check19.sh`, no go | facts-only | `outputs/facts-<N>` |
| feed check (call 66), the check's go | the-book-alone, once a day | pytest temporary folder in scratch (deleted) |
| cut-tape check (call 66) | facts-only, five cuts a day | cut folders in scratch (deleted) |

- It ran `real_time_compare` once a day. It ran no paper run.

**(e) Order of check and commit.** Every check and run was under the heavy lock and `peak`. Every output has `EXIT=0` and an end time.

| what | 2023-10-03: s / MB, end | 2023-10-17: s / MB, end |
|---|---|---|
| slice 5 (3 passed) | 59.6 / 1756, 06:52:45 | 51.9 / 1730, 06:55:16 |
| text (4 passed, one run) | 0.5 / 61, 06:55:17 | |
| slices 1-2 (9) | 68.3 / 1759, 06:56:25 | 52.9 / 1771, 06:58:40 |
| slices 3-4 (6) | 81.7 / 1779, 06:57:47 | 68.4 / 1726, 06:59:48 |
| book alone | 13.3 / 1304, 07:00:10 | 12.7 / 1322, 07:02:43 |
| facts only | 135.0 / 1596, 07:02:25 | 130.5 / 1590, 07:04:54 |
| compare | 5.9 / 875, 07:02:31 | 5.5 / 843, 07:05:00 |
| feed checks (6) | 291.2 / 2575, 07:10:08 | 269.0 / 2565, 07:14:37 |
| cut tape (5) | 443.6 / 2425, 07:22:00 | 435.4 / 2347, 07:29:16 |

- The commit (call 71, 07:29:37) came after the last check ended and after calls 68 to 70 read the results.
- No file of the commit was written after call 58 (06:55:35). The `compare.py` edits (calls 54 to 56) came before both compare runs.
- There was no red run, so no check was changed between red and green, and no check failed twice.
- One of the `compare.py` edits (call 55) removed a second `REFUSED_DAYS` test. `refuse_day` still holds it.

**(f) The text rule**
- The package imports no `pyarrow`, `pathlib`, `os` or `root.tape`.
- From `root/` it takes only capitalised names, all in `names.py`. `test_text.py` checks each is not a class, function or module.
- `crypto_ng.tick.reads` and `line` are imported and used in `lines.py`, which passes the `bought` and `sold` of `reads` into `line`.
- There is no `cumsum` or `deque`.
- **The package does make one sum of bought less sold of its own:** `prints.py:33` and `:40` keep a running sum of signed sizes, and `:51` takes its difference for the `contracts` figure. Run 1101 did not change `prints.py`.
- `EASTERN` and `HALT_EASTERN` are not in the package.
- It makes no calendar arithmetic. `door.py:34` parses a date from text, and `names.py` takes `NS_PER_SECOND` from `root.calendar`.

**(g) Hand-back against outputs**
- The counts I compared match their files:
  - The seconds and memory table.
  - Check 16: 121,165 and 114,530 closes, 151,900 and 139,316 not compared, open lines and ways, bail 1.
  - Check 20: ticks and rows laid.
  - Check 21: all ten cuts.
  - The compare's sections on both days.
  - The wall's 17 and 15 files.
- Both `differences.jsonl` files have 0 lines, so no difference is missing from the hand-back.
- The 53 kept outputs are byte for byte those on the machine.
- The kept hand-back below its added first line and empty line equals the transcript's. It was written once.
- **The cut tape holds less than the brief asked.** The brief said every fact and inside value written by a cut run is held to the whole-day run.
  - `test_real_time_cut_tape.py:114-118` sets aside rows with no `given_at_position_on_tape` (reads and humps made when told the day had ended). It asserts only that each lies after the cut row's time.
  - On 2023-10-03's first cut that is 6 humps, 16 reads of line20 and 130 of line60. Every cut has some.
  - The hand-back says so.
- The hand-back's diff shortens the `__init__.py` docstring lines with "...".

**(h) Departures and spend**

Departures from the head and brief:
- Calls 43, 44 and 47 only edit files but took the heavy lock (head, lines of run 1071, (2)).
- Call 62: `check19.sh` ran an inline `python3 -c` for the calendar under `peak` with no lock.
- Waits longer than five minutes on background work were not ended or batched (call 62 to 64, about 5 minutes; call 66 to 68, about 24 minutes).
- Calls 60, 63 and 67 are empty `true` commands. It says so.
- Call 38's output was cut (45.7 KB) and only parts were re-read. It says so.
- The brief said to read both earlier hand-backs whole. It read run 1099's to line 330 of 747 and did not open run 1097's. It says so.
- Every Bash command starts with the `export` line.

It did not poll or sleep. Each background output was read after its notice (calls 52, 61, 64, 68). The three "completed" reports were replies ending in plain text while a command ran.

Spend:
- Cache reads are 9,261,592 of 10,021,540 and grow from 36,857 to 320,322 a reply.
- **Reply 36, after the 1,439 s wait, read 0 from cache and wrote 308,842** (of 633,020 written in the run).
- The other long waits were 303 s and 230 s.
- 24 replies made one call each; the other 17 made the rest.
- The largest outputs were replies 41 (30,409, the hand-back), 20 (25,839) and 11 (15,663).
- The largest results, in characters:

| call | read | characters |
|---|---|---|
| 21 | `root/swing_trades.py` 100-339 | 23,871 |
| 3 | the head | 22,197 |
| 33 | `stack_trader.py` | 21,259 |
| 2 | the brief | 20,418 |

**Context notes copied in from the main session** (one line each, in my words):

| time | what the note held |
|---|---|
| 06:26:27 | go for the second builder run |
| 06:27:44 | asks for four questions to be explained |
| 06:55:36 | go for step 3; yes to three questions; crypto-and-ng functions may be imported without crypto data |
| 06:56:51 | go for anything else |
| 06:59:42 | asks what results there are |
| 07:02:16 | asks whether Desktop's research is in the stacks |
| 07:10:17 | an intraday gap-filling piece before going live |
| 07:12:20 | nothing dropped; reread the agent build documents |
| 07:14:41 | widen the list after the test |
| 07:16:20 | keep pieces usable singly |
| 07:17:45 | calculate only what is used |
| 07:19:10 | claim machinery only where needed |
| 07:19:53 | keep the reviewer and auditor as they are |

The first two arrived before its first message. Nothing it did after any later one follows from that note: the last file write was call 58 (06:55:35), and after it came only wall links, runs, checks, reads and the commit.

## The main session since auditor run 1100

This covers 06:44:21 to about 07:35, from its transcript (searched by script) and git.

**(1) Order**
- Run 1100's transcript ends 06:44:00 and its report was kept at 06:44:21 (`5f5897c1`). Builder 1101 was launched at 06:45:37.
- The plan and brief of 1101 were committed at 06:41:52, while run 1100 was still running and before 1101's first message.

**(2) Markets**
- No command wrote into `/home/user/Markets` while the builder ran.
- At 07:32:50 it pushed with `git push ... HEAD:claude/vigilant-albattani-wcb965`; `origin` contains `4c37c5e`. The push printed "Repository is approaching its size quota".
- Afterwards it committed `CLAUDE.md` (`1921307`, 07:35:00), also on `origin`.

**(3) Runs**
- I found no check, test, paper run, fetch, pull or outside service. Its tools were Bash, Read, Grep and Agent.
- It ran `tools.kgraph.auditor_called` once (06:45:24) and its own record scripts (`enter_*.py`, `write_reviewer_brief_1103.py`, `keep_run.py`, `line_run.py`), and pushed markets-data after commits.

**(4) Programs it read**
- Lines 1 to 260 of the builder's hand-back (07:32:40 and 07:32:44). That runs about 90 lines into the diff, so it saw new program text of `door.py`, `names.py` and the start of `ways.py`. The ledger gives the line range.
- `git log` and `status` of Markets, and `tools/README_AGENT_PROGRAM.md`. The ledger names both.
- I found no other read or search of a program.
- At 07:02:46 and 07:03:13 it read the first paper run's README and `stack-pieces.json`, result files of trade day 2023-10-02. The ledger names them.

**(5) Auditor 1100's five lines**

| line | what the record shows |
|---|---|
| 1, no edit chained with a check | added to the head |
| 2, `export` first and `peak` | head says what the main session holds itself to; no command since lacks the `export` line |
| 3, name every search | ledger names the two left out |
| 4, ask before step 3 | asked; he answered "Yes go for step 3" at 06:55:36 |
| 5, reviewer brief names the bought-less-sold sum | `run-1103.md:57` |

**(6) Uncommitted**
- At `0eff95fd` (07:35:20) markets-data was clean with nothing ahead of `origin`. It went on committing after that (`810524cb`, 07:37:52), which I did not look at.
- Only on the machine:
  - `/home/user/out/s50/review-1103/` (copies made from git).
  - `/home/user/out/r1101/wall` (links) and `outputs` (identical to KEPT).
  - The unpacked daily files.
  - Working files under `/home/user/out/s50`: 103 of 120 have no byte-identical copy in git (`handback-*.txt`, `fields-*.json`, `figures-*.json`, and a few others). I did not check whether their content is kept in another form.

**His messages in the decisions file** (`root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md`)
- **Nine messages were entered, not seven**, in the nine commits the launch message names. Each is there whole, word for word.
- Two since 06:44 are not entered: 06:59:42 (a question) and 07:02:16. The second restates an instruction: use Desktop's research as a base and fill its gaps. I did not find its words in the decisions file, the research file or the ledger.
- Where an entry takes more than the words name:
  - `3e7fe0fe`: "Go for anything else" names no run and no trade day. It is taken as his go for the stack-trader paper runs on 2023-10-03 and 2023-10-17. The main session told him that reading at 06:57:26 ("say so if ..."); I saw no later message about it. The entry also says "these three words"; the message has four.
  - `c4c64b8a`: it amends his 2026-11-24 word on data depth and changes ticket 38's measure. It is marked as his to correct.
  - `f14eebd8`: "SETTLED" for the three-part reading rests on "Yes that's right, keep the reviewer and auditor as they are". The reading had been put to him at 07:19:38.
  - `e14308e7` and `d04aa254`: the questions and lines they quote as put to him are in the main session's messages.

## WHAT CHANGES HOW WE WORK

1. The reviewer of 1103 should be given `test_real_time_cut_tape.py:114-118` by name, because rows with no tick are not held to the whole-day run; its brief asks what the cut tape does not test but does not name this.
2. The run line of 1101 should say "nothing extra written at or before the cut", with the unheld rows named.
3. A builder's brief should say how to handle a wait over five minutes, since one 24-minute wait re-wrote 308,842 tokens to cache.
4. A builder's brief should repeat that a script which only edits files takes no lock.
5. Before a go file for 2023-10-03 or 2023-10-17 is written, he should be asked in one sentence naming those two days, because "Go for anything else" names neither.
6. His 07:02:16 words on Desktop's research should be entered, or the file that already holds them named.

## My own figures and departures

- **Tool calls:** 48 (Bash 40, Read 8), the hand-back apart. No sub-agents, retries or graph writes. I ran no check and no program of ours.
- **Scratch:** `/home/user/out/a1102` is deleted (I remade it once for one last script and deleted it again).
- **Transcripts:** read by script; I printed chosen commands, notes and message parts, some at length, never a whole transcript.
- **Cuts in my reads:**
  - Many results were cut by character limits or `head`.
  - Of the builder's hand-back I read lines 1 to 170 by eye and compared the rest by script.
  - One over-long `compare.json` output was seen only as a preview; I took its figures from later reads.
  - Of the standing brief I read lines 1 to 77 and 324 to 333.
- **Files:** to answer (6) my script hashed the files under `/home/user/out/s50` (bar `programs/` and `review-1103/`) without printing their content. I opened no file of 2023-10-02, -16 or -18 and did not touch `planes.git`.
