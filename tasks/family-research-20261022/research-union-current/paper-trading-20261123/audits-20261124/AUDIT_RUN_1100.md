# Performance auditor run 1100

## Run 1099

Builder, `claude-sonnet-5-6`, ended by its hand-back. It was checked against its kept transcript (`transcripts/run-1099.jsonl.gz`). "T" numbers below are its tool calls in order.

### (a) Limits, from the transcript

| Limit | Allowed | Reached |
|---|---|---|
| max_model_calls | 350 | 30 |
| max_sub_agents | 0 | 0 |
| max_concurrent_workers | 1 | 1 (its background checks ran one after another) |
| max_tool_calls | 350 | 51, the hand-back among them |
| max_tokens | 60,000,000 | 6,129,850 (input 64, cache written 275,948, cache read 5,766,769, output 87,069) |
| max_wall_clock_s | 18,000 | 961.4 (06:21:37.054Z to 06:37:38.503Z) |
| max_retries | 0 | 0 (every second run followed a change to a check) |
| max_graph_writes | 0 | 0 (no command of its own wrote into markets-data) |

- **Plan and brief in git before the first message:** plan `9f3ff68f` at 06:16:13Z; brief corrected at `11380f72`, 06:21:25Z; first message 06:21:37Z.
- **Brief after the first message:** neither the brief nor `head.md` has a later commit, and the tree shows no change to either.
- **The line of `agent-runs.jsonl`:** replies, tool calls, the four token figures, wall clock and code commit `9493e46` equal the transcript's. `tokens_reported` 294,247 is the harness figure, and the line says so.

### (b) Tools

- Bash 46, Read 4, SubagentHandback 1.
- No push, fetch or pull. No outside service.
- All 46 Bash commands begin with `export GIT_OPTIONAL_LOCKS=0`.

### (c) What it wrote

- **Commit `e9cde6f`, 13 files, 908 insertions, 66 deletions:**
  - New: `root_real_time/{book,calls,errors,members,prints}.py` and `tests/root_real_time/{stored_rows,test_slices_3_4}.py`.
  - Files of run 1097 that it changed: `root_real_time/{__init__,door,lines,names}.py` and `tests/root_real_time/{test_slices_1_2,test_text}.py`. `starts.py` is unchanged.
- **Commit `9493e46`:** one line of `test_slices_3_4.py`.
- **Outside the three allowed folders:** nothing found, in its write targets or by file time under `/home/user/Markets`. The files were written by shell heredocs and scripts, not by Write or Edit.
- **Protected folders:** `git diff --stat 697d49e HEAD -- root crypto_ng tests/root tools` is empty.
- **Platform:** status clean, tip `7cf28a1`.
- **Bytecode:** no `.pyc` under Markets carries a time inside the run.
- **Commits:** each carries one `gpgsig` line. Each subject begins `PROPOSED, NOT YET READ BY THE REVIEWER: ` and ends ` [skip ci]`. The only model name is in the co-author line.

Every removed line of the two checks against `241ac87`:

```
-def rows():
-    """The stored rows of the trade day the rows gate passes, one dict at a time."""
-    tape.stored_row_files(ROWS, TRADE_DAY)
-    for _, values in tape.rows_for_calculations(ROWS, TRADE_DAY, list(COLUMNS)):
-        yield dict(zip(COLUMNS, values))
-    real = RealTimeRoot(TRADE_DAY)
-    real.seat(None)
-    for k, row in enumerate(rows()):
-        out = real.tick(row)
-        assert set(out) == {"stack-lines", "stack-calls", "stack-closes"} and not out["stack-calls"] and not out["stack-closes"]
-         + f"; prints {len(real.print_times)}; counted (c) {len(real.counted['c'])}, (d) {len(real.counted['d'])}")
-    assert s["position"].tolist() == day["real"].print_positions and s["time"].tolist() == day["real"].print_times
-    ours = [tuple(line[c] for c in columns) for _, line in day["given"]]
-    assert all(set(line) == set(columns) for _, line in day["given"])
-    real = RealTimeRoot(TRADE_DAY)
-    for k, row in enumerate(rows()):
-        given += [(k, line) for line in real.tick(row)["stack-lines"]]
-    real = RealTimeRoot(TRADE_DAY)
-    stream = rows()
-    first, second = next(stream), next(stream)
(test_text.py)
-on the text; the wall is the folder the feed is given."""
-TAKEN = {"root.calendar": {"EASTERN", "HALT_EASTERN", "NS_PER_SECOND"},
-         "root.price_swings": {"STEPS_PER_DOLLAR"},
-         "root.swing_trades": {"KINDS", "ORDER"},
```

| Removed assertion | What stands in its place | Weaker? |
|---|---|---|
| `... and not out["stack-calls"] and not out["stack-closes"]` | `not out["stack-closes"]`, plus every given call's tick equals the row just handed | The "no call is given back" part is gone, because calls are now made. The new tick assertion alone does not show that calls exist; checks 9 and 10 of `test_slices_3_4.py` compare them. |
| `print_positions` and `print_times` equality | the same equality on `prints.positions` and `prints.times` | No |
| `set(line) == set(columns)` | 11 columns, plus 5 `at_the_origin__` columns, plus any `m__` columns numbering exactly 10 | It does not fix the ten names here. The 26 columns are compared in `test_slices_3_4.py`. |

- **Check 7 comparison:** it now compares table 0 rows only. This is a changed line, not a removed assertion; table 1 flips are compared in check 12.
- **`test_text.py`:** no assertion was removed. `EASTERN`, `HALT_EASTERN` and `STEPS_PER_DOLLAR` left the allowed list. New module names and `NO_START` joined it, which widens what the package may take. A new test of forbidden words and `open(` was added.

### (d) What it opened

- No tool input names `20231002`, `2023-10-02`, `20231018`, `2023-10-18`, `20231016`, `2023-10-16` or `planes.git`.
- It ran no trader, no program of `tools/decider/` and no paper run.
- It read `tests/root/test_tape.py` 100 to 151 (T29), the lines run 1097 lost. No result of any call was cut by the tool.
- T46 printed lines of run 1097's hand-back from 131 on, skipping some. What it skipped there was blank lines, two headings and the closing tool count; the diff's code was shown.

### (e) Order of check and commit

All check runs took the heavy lock under `peak`. The output files are under `/home/user/out/r1099/outputs/`.

| Output | Trade day | Seconds, MB | EXIT and end time |
|---|---|---|---|
| `text.txt` (inside T34) | none | 0.8, 60 | 0, 06:27:15 |
| `slices34-20231003-at-e9cde6f.txt` (T35) | 10-03 | 74.8, 1,764 | 0, 06:28:33 |
| `slices34-20231017-at-e9cde6f.txt` (T37) | 10-17 | 66.5, 1,746 | 0, 06:29:45 |
| `slices12-20231003-first-failed.txt` | 10-03 | 32.9, 1,611 | 1, 06:30:18 |
| `slices12-20231017-first-failed.txt` | 10-17 | 27.7, 1,614 | 1, 06:30:46 |
| `slices12-20231003.txt` (T41) | 10-03 | 58.3, 1,794 | 0, 06:31:53 |
| `slices12-20231017.txt` (T41) | 10-17 | 50.1, 1,685 | 0, 06:32:43 |
| commit `e9cde6f` (T43) | | | 06:32:51, after reads at T36, T38 and T42 |
| `slices34-20231003.txt` (T48) | 10-03 | 75.4, 1,743 | 0, 06:34:55 |
| `slices34-20231017.txt` (T48) | 10-17 | 67.0, 1,756 | 0, 06:36:03 |
| commit `9493e46` (T50) | | | 06:36:07, after the read at T49 |

- **The two red runs:** one cause. The check read `real.print_times`, a name the door no longer has, inside the shared fixture (1 passed, 8 errors on each day). The script ran both days before either was looked at, so the same cause failed twice before any mend.
- **The mend (T40):** `print_times` and `print_positions` became `prints.times` and `prints.positions` at lines 103 and 192. It asserts no less.
- **The change after green (`9493e46`):** `[:20]` was removed from a failure message's set difference. It asserts no less.
- **Rerun after that change:** only the two `slices34` runs. `slices12` and `test_text.py` were not run again; neither reads the changed file.
- The earlier `slices34` outputs were kept under their own names before the rerun.

### (f) The text rule, what stands there

- No file of the package imports `pyarrow`, `pathlib`, `os`, `root.tape` or a function or class of `root/`. `names.py` takes capitalised names only.
- `door.py:3` imports `datetime`, used at `door.py:33` to make a date from a text. `lines.py` imports `numpy`.
- `crypto_ng.tick.reads` is called at `lines.py:66` and `line` at `lines.py:72`.
- `deque` and `cumsum`: no hit. `lines.py:72-75` passes `bought` and `sold` through from `reads`.
- **The package does have arithmetic of bought and sold of its own.** `door.py:99` signs a print's size. `prints.py:40` keeps a running bought-less-sold, and `prints.py:51` differences it for the old stretch's "contracts" figure. It is not used for either line.
- `EASTERN`, `HALT_EASTERN` and `STEPS_PER_DOLLAR` are gone from the package. I found no close-time or calendar arithmetic.

### (g) Hand-back against outputs

- **Equal to the output files, both days:** rows walked, seconds and memory, calls, values compared, readings, lines, members, the six prefix rows, most waiting, not-made rows and columns, and the zero counts of (c), (d), clears and empty book sides. The ten-member table matches on both days.
- **Not from a check output:** `NOT_SEEN` 914 and 818, `NO_START` 28 and 38, and empty `print_steps` 4 and 2 come from an inline read (T45). The 786 and 1,029 column counts come from T31. These are only in the transcript.
- **Not checked by me:** "27" and "7" columns compared.
- The never-exercised list covers the refusals I found by searching `door.py`, `book.py` and `calls.py` for `raise`.
- The kept file below its added first line equals the transcript's hand-back, apart from surrounding blank space.
- The report was written once; its other plain texts are short waiting notes.
- The nine outputs copied into git are identical to those on the machine.

### (h) Departures and spend

- **Departures it states:** diff not shown before writing; one empty inline `python3` not under `peak`; shell wrappers not under `peak`; run 1097's diff read after the first commit; reads beyond the named lines; a helper file added.
- **One it does not state:** T34 edits the check files and runs `test_text.py` in the same command. The head says an edit and a check are never chained.
- **Spend:** 30 replies, 51 calls. Cache reads are 94.1% of tokens, about 192,000 a reply.
- **Largest results:** `head.md` 21,459 characters (T2), `swing_fitting.py` 208 to 378 20,656 (T13), the list 19,595 (T6), the plan 18,745 (T5), run 1097's hand-back 18,652 (T46).
- **Largest outputs:** 20,522 tokens (writing the package), 18,297 (hand-back), 15,749 (the checks).
- **Longest waits:** 143 s, 128 s and 110 s on background checks; 75 s on the first one.

## The main session since auditor run 1098

Its transcript was searched by script from 06:18:28Z to its call 228 (06:41:52Z).

**(1) Order.**
- Auditor 1098 handed back at 06:18:28. Its report was committed at 06:18:48 (`25673a34`) and its line at 06:21:25 (`11380f72`).
- Builder 1099 started at 06:21:37.
- Its plan and brief were first written at `9f3ff68f`, 06:16:13, while auditor 1098 was still running (06:14:12 to 06:18:28). The brief was corrected after that report came back.

**(2) Markets during the run.**
- Calls 213 to 221 wrote only into markets-data. None wrote into `/home/user/Markets`.
- The builder's two commits were pushed at 06:37:51, 13 s after it ended. `git branch -r --contains 9493e46` shows the session's branch.

**(3) Checks and programs.**
- No check, test, paper run, fetch or pull. No outside-service tool. It pushed only.
- Programs of ours it ran: `tools.kgraph.auditor_called` (call 211), `keep_run.py`, `line_run.py`, and its own entry and brief-writing scripts.
- From 06:18:28 to call 226, none of its python commands ran under `peak`; call 227 did.
- Call 209 has no `export GIT_OPTIONAL_LOCKS=0`. Calls 206, 208 and 210 set it after a `cd`.

**(4) Its own reads of programs.**
- The ledger names them: the def searches (call 209); `feed_rows.py`, `stack_trader.py`, `stack_layers.py` and `answers.py` (calls 217 to 220, in `c0432ddb`); and the reads for brief 1101 (calls 225 and 226, in `52bec120`).
- **Not named:** call 217 also searched `swing_fitting.py` for `ways_out`, `hold_state` and `life`, and `fitting_walk.py` for `closer_at`, `print_across`, `first_of`, `walk` and `b1`.

**(5) Auditor 1098's six lines were all taken.**
- Lines 1, 3 and 4 are in the head (truncation, `wc -l`, `PYTHONDONTWRITEBYTECODE`).
- Line 2 is in brief 1099.
- Line 5 is corrected in the ledger.
- Line 6's output is in git.

**His message on the test's trade day** (06:26:27), word for word:

> Yes carry on with the second builder run here and use whichever of our test days you want as long as we have the calcs we need already done to grade against what we do iin real time

- The decisions file's line (`17ed93c4`) quotes it exactly.
- **What the line takes that the message does not say:** that the day is 2023-10-02 (the main session's choice, and the line says so), and that this is "HIS GO FOR THE TEST", in three steps, the third running the stack trader, under one go file.
- The message contains no "go", trader or paper run. The line rests that reading on his earlier message, which I found verbatim at 05:05:54, and labels it "TAKEN AS, HIS TO CORRECT".
- The chat reply at 06:42:03 names the three-step test on 2023-10-02 "under a go file holding your two sentences". In the replies I searched, I found no sentence asking him to confirm that his words are the go.

**(6) Uncommitted and machine-only.**
- At my last look, markets-data and Markets had nothing uncommitted, and markets-data had nothing ahead of its tracking branch.
- After my launch the main session committed the plans and briefs of runs 1101 and 1102 (`52bec120`, 06:41:52). Its transcript showed no launch of 1101 up to call 228.
- Only on the machine: `/home/user/out/s50` (field, figure and hand-back copies, extract and error logs, byte copies of programs; I did not check each against git), the unpacked daily files and `planes.git`, the empty `/home/user/out/r1101` folders, and the session transcripts.
- `/home/user/out/r1099/outputs` has identical copies in git.

## WHAT CHANGES HOW WE WORK

1. A command that edits a check file does not also run a check, which builder 1099 did at T34 without saying so.
2. The main session puts `export GIT_OPTIONAL_LOCKS=0` first in every command and runs its inline python under `peak`, or the head says it is not held to that.
3. The ledger names every search of a program the main session makes, including the two at call 217 that it left out.
4. Before the test's third step, he is asked in one plain sentence whether his two messages are his go for the stack trader on 2023-10-02.
5. The next reviewer brief names the package's own bought-less-sold sum (`prints.py:40` and `:51`), so it is read against the stored program's "contracts" figure.

## My own figures and departures

- **Tool calls:** 48, all Bash, the hand-back apart.
- **Limits:** no sub-agents, no retries, no graph writes; I ran no check and no program of ours.
- **Scratch:** `/home/user/out/a1100` is deleted.
- **Printing transcripts:** by script I printed chosen commands, results and messages from both transcripts, some at length, though never either transcript whole.
- **Cuts:** several of my reads were cut by character limits or `head`. The main session's commands 208 to 226 were seen cut at 2,200 to 2,600 characters.
