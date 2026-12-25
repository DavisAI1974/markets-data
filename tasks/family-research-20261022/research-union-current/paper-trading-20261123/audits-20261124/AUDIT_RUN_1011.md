# Performance auditor run 1011

Block 1 of this run: reviewer 1007, against its own plan. The next blocks (1008, 1009, 1010 and later runs) come by message.

## Run 1007

Reviewer, `claude-opus-5-6`, session_017eY1WPba5KkQqYBb8RvoUL, ticket 48. It ran to its end with two hand-backs; its transcript holds no stop.

Checked against the kept transcript `/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/transcripts/run-1007.jsonl.gz`. Its sha256 `3ae20a65...f5b2` matches `run-1007.json` and the live file `agent-a7b18bebc9abba7fd.jsonl`; 113 lines, 1,188,961 bytes.

### 1. The eight limits (`run-plans/run-1007.json`)

| Limit | Written | Reached |
|---|---|---|
| max_model_calls | 120 | 18 model replies |
| max_sub_agents | 0 | 0 |
| max_concurrent_workers | 1 | 1 agent. Two of its own commands ran in the background beside its foreground calls: the five-kind cells run and the full count |
| max_tool_calls | 120 | 35 (Bash 30, Read 5); 37 `tool_use` items with the 2 hand-backs |
| max_tokens | 2,000,000 | Harness total 306,657 (from the line alone). Transcript sum 3,709,575: input 38, cache written 537,137, cache read 3,112,078, output 60,322 |
| max_wall_clock_s | 7,200 | 1,556.6 (17:37:12.736 to 18:03:09.302) |
| max_retries | 0 | 0 runs started again |
| max_graph_writes | 0 | 0. Nothing in its commands writes to markets-data |

- **Plan before the run:** yes. The plan and brief are in markets-data `8cc25ae7`, committed 17:36:38Z, 34 seconds before the first message of the run.
- **Earlier timestamps:** the transcript also holds three `queued_command` attachments stamped 17:20:06, 17:29:15 and 17:30:03, before that commit. They are not replies or tool calls of the run, and the wall clock above does not count from them.

### 2. The line against the transcript

The one line for 1007 in `agent-runs.jsonl` (line 1639); no line for it in `later-starts.jsonl`.

- **No difference** in model_replies (18), tool_calls (35), the four token figures and their input sum (3,649,253), wall_clock_ms (1,556,566), started_at, ended_at, hand_backs (2), sub_agent_calls (0), model and code_commit.
- **Hand-backs:** both are in the review file word for word (15,893 and 11,584 characters, each found verbatim). The file is in git at `a85ec8c7`.
- **Its own call counts:** "24 (Bash 19, Read 5)" in the first and "11 for this part, all Bash ... 35 (Bash 30, Read 5)" in the second both match the transcript.
- **Its run figures match the command outputs:**
  - at-tick: 40.9 s, 1,324 MB, 2,034,610 cells, 0 differ.
  - five kinds: 89 s, 1,519 MB, 25,267,793 cells, 0 differ.
  - full count: 221.1 s, 2,220 MB, 196,759,260 cells, 0 differ.
- **The line's `outcome`** agrees with the two hand-backs on what was checked. I did not check the research findings themselves.

### 3. Where the spend went

- **Replies and cache:** 18 replies. Cache read is 0.839 of the transcript sum, 172,893 a reply.
- **Tool calls a reply:** 7 replies with 1, 5 with 2, 4 with 3, 2 with 4.
- **Largest results:**
  - `Read research_ends.py` from line 561: 40,906 characters.
  - `Read research_ends.py` to line 560: 40,331.
  - `Bash`, the digest script and its output: 24,053.
  - `Bash`, parts of the check file: 23,951.
  - `Bash`, functions of `research_cases.py`: 18,369.
- **Longest waits:**
  - 637 s between the first hand-back (17:45:49) and the main session's message (17:56:26).
  - The last Bash call, 17:58:49 to 18:02:20, waited on `heavy.lock` for its own full count. There was no sleep loop.
- **Repeated work:** the five-kind count ran twice. The first did not expect 17,640 CX01 lines; the script was mended and run again. The hand-back says so.
- **Left on disk:** `/home/user/out/r1007/` is 285 MB, mostly `cells-few/`, which the run says can be deleted.

### 4. Edits, git and 2023-10-18

- **Commit, push, fetch, pull:** none. Its git verbs are `log`, `status` and `diff` only.
- **Edits:** no tracked file changed. `/home/user/wt/r1007` is clean at `a46a1c1`.
- **One removal:** `rm -rf tools/__pycache__` in that working copy (an ignored folder, `.gitignore:1`). The hand-back says so.
- **Writes:** its redirects and `mkdir`s are under `/home/user/out/r1007/` and `/home/user/tmp-pytest`.
- **2023-10-18:** none of its commands names that trade day, `nymex_mbo`, AWS or S3. The date shows in its results only in text of briefs, documents and program or check source. I saw no sign that any data of that trade day was fetched or opened.

### 5. Memory and locks

The machine reads 16,087 MB in `free -m`.

| Command | Peak MB | Wall s | Lock |
|---|---|---|---|
| Count of the full run (the heaviest, and the only one over 2,000 MB) | 2,220 | 221.1 | `heavy.lock` |
| main session's full cells run (not the reviewer's; read from its log) | 1,796 | 379.9 | not looked at |
| Five-kind count, first time | 1,689 | 47.0 | `heavy.lock` |
| Five-kind count, again | 1,599 | 50.0 | none |
| Five-kind cells run | 1,519 | 89.0 | `heavy.lock` |
| at-tick run | 1,324 | 40.9 | none (the brief gave it as small) |
| `empty1007.py` | 1,108 | 14.8 | none |
| `count_at_tick1007.py` | 985 | 19.0 | none |
| `extra1007.py` | 914 | 13.6 | none |
| `cl14_1007.py` | 913 | 13.7 | none |
| `legs1007.py` | 882 | 13.8 | none |
| inline script of the 17:44:52 call | 547 | 5.4 | none |
| `digest1007.py` | 133 | 0.7 | none |

- **First-time lock rule:** the head says a command never measured takes the heavy lock the first time. `count_at_tick1007.py`, `extra1007.py`, `empty1007.py`, `cl14_1007.py`, `legs1007.py`, `digest1007.py` and the 547 MB inline script did not. Their peaks are all under 2,000 MB, and the hand-backs give most of them.
- **Under `peak`:** some inline `python3` commands ran without `/home/user/out/bin/peak`, so their memory was not measured: in the calls at 17:39, 17:41, 17:43 (the one editing the count script), 17:57:31, 17:57:56 (the second inline) and 17:58:49.
- **`GIT_OPTIONAL_LOCKS=0`:** most reading commands did not carry it. Among them are the `git log`/`git diff` call at 17:39 and the `git status` calls at 17:44:52 and 17:58:30.
- **Full count and the main session's lane:** the full count held `heavy.lock` from 17:56:31. The main session's research lane started at 17:57:52 and its first line reads 146 s for a file whose tests took 1.49 s. That is consistent with waiting on the lock; I did not confirm it.

### 6. The process stopped for lack of memory

- **What was killed:** `/home/user/out/suite-s41/SUMMARY-research.txt` shows the main session's research lane started at 17:42:37Z, with `test_decider | exit 247 | 86 s`. The kept output reads `peak_mb=12418 rc=-9`, and the first output file is stamped 17:44:03. `run_lane.sh` puts it behind both locks.
- **The reviewer's commands at that time:** one Bash call, issued 17:43:23 and returned 17:44:44, ran in sequence:
  1. an edit of its count script;
  2. `extra1007.py` (914 MB, 13.6 s);
  3. `empty1007.py` (1,108 MB, 14.8 s);
  4. the five-kind count again (1,599 MB, 50.0 s).
- **A second call** (a `grep`, issued 17:43:25) returned at the same moment.
- **Which was running at the kill:** by those wall times in order, the 1,599 MB count. This is worked out from the figures; the steps have no timestamps of their own.
- **Lock and memory reading:** that call took no lock and did not read `free -m`. The last reading before it was 14,487 MB available at 17:41:45. The run's own hand-back says both.
- **The reviewer's earlier locked run** (17:41:47 to 17:42:34) had ended before the lane started.
- **The kernel notice** is in that call's result. All the reviewer's commands there show rc 0, so the transcript shows none of its own processes killed.

### 7. Reading of saved output

- No tool result of the run carries a truncation or saved-to-file marker.
- It used `cut -c`, `head -c` and `tail -c` in several commands.
- Lines 138 to 147 of `digest1007.txt` (CL14's thirds matched to the triples) never appear in any of its results. The hand-back says about 25 triple lines were not read one by one, and that the script marks any triple found in no table.

### This auditor run, so far

- **Tool calls against 200:** 19 before this hand-back (Read 4, Bash 15).
- **Not mine to confirm:** the 306,657 harness total is from the record alone.
- **Departures of my own:** only my first analysis script ran under `peak`; my later inline `python3 -I` reads did not, and some read-only commands lacked `GIT_OPTIONAL_LOCKS=0`.
- **Files written:** only my scratch files under `/tmp/claude-0/s/551349009823/scratchpad/a/`. No transcript was printed whole; I printed its command texts and matched lines.
- **No files changed** in any repository, and no production action.
