# Performance auditor run 1116

Audited: reviewer run 1115, then the main session since auditor run 1114's report. Inspection only: I ran no check and no program of ours, changed no file in any repository, and used no outside service. PAPER = `/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123`. Its report = `PAPER/reviews-20261124/REVIEW_RUN_1115_THE_WHOLE_DIFF_OF_THE_WIDENING_BEFORE_THE_RUN_ON_20231002.md`.

**Read this first.** Run 1115 never opened three of the stored programs its brief named as what the code must equal: `root/swing_candidates.py`, `root/crypto_ng_tick.py` and `root/tape.py` (under `/home/user/out/s51/review-1115/stored/`). Its report does not say so.

## Run 1115

Reviewer, Opus (`claude-opus-5-6`), read only. It ended with its hand-back.

### (a) The eight limits

| Limit | Allowed | Reached |
|---|---|---|
| max_model_calls | 300 | 15 |
| max_sub_agents | 0 | 0 |
| max_concurrent_workers | 1 | 1 |
| max_tool_calls | 300 | 64 with the hand-back (harness: 63) |
| max_tokens | 80,000,000 | 2,521,508 (input 30, cache written 542,058, cache read 1,942,033, output 37,387) |
| max_wall_clock_s | 14,400 | 448.2 (harness: 448.329) |
| max_retries | 0 | 0 |
| max_graph_writes | 0 | 0 |

- The harness's 225,146 tokens is the last reply's usage, not the run's sum.
- The plan was in git (`df981b17`, 08:42:32Z) and the brief's last change too (`d319bc11`, 08:46:18Z) before the first user message (10:21:41.061Z). Queued attachments carry 08:32:33.
- The line in `agent-runs.jsonl` matches the transcript: the four token figures, 15 replies, 64 calls, 448,201 ms, both times.
- The kept transcript equals the live one byte for byte (sha256 `093fbb7b...`).
- The token sum holds no usage for the context summary's own call. The transcript records none.

### (b) Tools

- Read 4, Bash 59, SubagentHandback 1. That is 64, as its report says.
- It edited, wrote, committed, pushed, fetched and pulled nothing. It ran no program, check or test of ours, and called no outside service.
- It ran two inline python reads of JSON, both under `peak` with `PYTHONDONTWRITEBYTECODE=1`, without `-I`.
- All 59 Bash commands begin with `export GIT_OPTIONAL_LOCKS=0`.

### (c) Paths

- No input names `20231002`, `2023-10-02`, `20231018`, `2023-10-18`, `20231016`, `2023-10-16`, `planes.git` or `first-paper-run`. None names `/home/user/Markets` or `/home/user/paper-trading-platform`.
- `1002` stands only in exclusion patterns, in calls 49 and 54.
- It opened or searched the byte copies, the named pages of markets-data, and its own saved over-long results.
- Beyond the brief it listed `/home/user/out`, `r1111`, `r1113` and `s51`, and searched the `.txt` and `.log` files of `s51` for one count pattern.
- It read `/home/user/out/r1113/outputs` (build days). Both `compare.json` there equal the kept copies.

### (d) The report

It was written once, only in the hand-back call. There is no plain text block in the transcript. The kept file equals the hand-back from its line 3; two lines were added above it (the header and a blank line), where the brief says one.

### (e) What it read against what it says it read

**Holds:**
- The 13 files of `root_real_time/` whole (1,489 lines).
- `real_time_feed.py` (497) and `real_time_compare.py` (517) whole.
- The eleven files of the check folders (2,155 lines). Two were cut at 200 and 240 characters a line, as it says.
- `stack_layers.py` and `stack_trader.py` whole, and the ranges it lists for the other stored programs it opened.

**Differs, or is not said:**
1. **Three named stored programs were not opened.**
   - `swing_candidates.py` (496 lines), `crypto_ng_tick.py` (833) and `tape.py` (263) appear only in a `wc -l` (call 3).
   - `starts.py:1-2` says it holds the statements of `root.swing_candidates.new_prices` and `root.swing_lows.the_starts`. Only `swing_lows.py` of the two was read.
   - `names.py:4` and `real_time_compare.py:33` import from `crypto_ng_tick`.
   - (A) says it held the "calls, starts, lines and door against the stored programs". (D) 8 speaks only of parts and cut lines, and (E) has no line for the three files.
2. **The builders' check outputs** under the `checks-and-runs/builder-1105` to `builder-1113` folders, which the brief named, were listed (call 4) and not opened. It read `r1113/outputs` instead, and (E) lists that.
3. **`before/`** was not read. (E) does not claim it.
4. **The diff.** Only the check hunks and `CLAUDE.md` were read, and it says so.
5. **Cuts not named.** After the summary the package was read again at 165 to 190 characters a line. `head` cuts were used on listings (calls 4, 49, 54, 55).
6. **Line numbers.** Call 47 numbered `swing_fitting.py` 82-215 from 1. The report cites no line of that stretch.

**Cut or errored results:**
- Five results were saved as too large (calls 20, 21, 26, 57, 58). The audits were read back whole, `swing_fitting.py` 82-339 was read again in parts, and the package parts were read again (first read whole before).
- One error, call 54 (exit 1 on a directory loop). It was not run again.

**Launch-message point (1), the summary.**
- The context was summarized once, at 10:26:23Z (373,464 tokens to 45,157, automatic).
- The summary was made at call 37 and calls 38 to 44 (the check files) were kept word for word. So its "Read 4 and Bash 33" is right for the summarized part, and it does not mention the 7 kept calls.
- Ten later calls (138,440 characters) read the package and both programs again.

**Point (2), his rules.**
- It did not read the two sections from the byte copy. Its commands printed the `##` headings, one `settle` line, the first lines of bold bullets cut at 150, and the diff's `CLAUDE.md` hunk.
- Its context did carry the current `CLAUDE.md`, byte-equal (less the final newline) to `CLAUDE-at-aef7d72.md`, at 10:21:41 and again after the summary.
- So (D) 9 is accurate, and the head's line that an agent's copy is the old one of 2026-11-16 was not true for this run.

**Point (5), the two python commands:** as in (b).

### (f) MUST and SHOULD

- **(A):** nothing must be mended. Its two cited lines hold (`real_time_compare.py:509`, `:513`).
- **B-1 to B-10:** the cited files and lines carry what it quotes or describes. For B-6, `stack_trader.py:48-49` has the 10 counts, the three named ones among them.
- **B-11:** the lines hold except one. It says `members.py:1` "has the same stale count". The line reads `"""THE TEN MEMBERS AND EVERY FORM OF THE COUNT AS A MEMBER, read at an origin and handed as words: the statements of`, and that module holds `TEN` and `OF_THE_FORMS` (lines 26-27). The 57 are in `wide.py`.

### (g) The twelve questions

- All twelve are answered. I found no verdict on a piece, way out or member, and nothing set over another.
- Question 8 asked which assertions changed between the five runs. The answer is from the removed lines of the net diff `4c37c5e` to the tip.

### (h) Where the tokens went

- 15 replies, 64 tool calls.
- Cache reads are 1,942,033, or 77.0% of the sum.
- Reply 10, the first after the summary, wrote 103,280 to cache and read 6,602.
- The largest output was reply 15 (12,912), then reply 8 (8,340).
- The largest results, in characters: 34,508 (call 23, audits 1110 and 1112 read back), 33,887 (call 22), 33,375 (call 1, the head), 29,287 (call 17), 28,065 (call 18), 27,794 (call 52, the feed read again).

## The main session since auditor run 1114

**(1) Order.** Builder 1113 was kept at 10:15:45, audit 1114 at 10:20:47 with its lines at 10:21:21, and the reviewer was launched at 10:21:40. Plan and brief were in git before.

**(2) Byte copies.** All equal git:
- `tip/` 26 of 26 against `a186b1e`.
- `before/` 16 of 16 against `4c37c5e`.
- `stored/` 68 of 68 against `a186b1e`.
- The diff file's sha256 equals `git diff 4c37c5e a186b1e`, 23 files.
- `git diff --stat 697d49e a186b1e` over the paths named is empty. No file under `tools/` that existed at `697d49e` shows as modified.
- The copies' `README.txt` says 27 tip and 17 before files; the folders hold 26 and 16.

**(3) What it ran and opened.** No check and no test.
- **Fetched and unpacked trade day 2023-10-02 before the reviewer was back:** fetch 10:23:42, unpack 10:23:59, commit `86c6de25` 10:26:34. The reviewer's report came at 10:29:09. It fetched by the branch's name and used `git rev-parse`, not `git branch`.
- Also of 2023-10-02:
  - At 10:23:20-24 it listed the 2026-12-27 test folder and read its `run_steps_1_and_2.sh` and README.
  - The fetch command listed the unpacked folder's file names.
  - At 10:24:05 it read the 2026-12-27 go file and its run record.
- It wrote the go file and run script, and ran the platform's `read_go` on the go file (10:30:13).
- It ran the run script, `real_time_feed` in `facts-only` then `real_time_compare` (call at 10:30:22).
- I saw no outside service among its calls, which are Bash, Agent and one Skill (`claude-api`).

**The go before the run: holds.**

| Event | Time (UTC, 2026-12-29) |
|---|---|
| Commit `38b138ae`, holding the go file and the run script | 10:30:13 |
| Push confirmed in the same command (`HEAD` = `FETCH_HEAD` = `38b138ae`) | 10:30:16.8 |
| Run script called | 10:30:22.6 |
| `utc_start` in `<go file>.runs.jsonl` | 10:30:45.006 |
| Background completion notice | 10:33:18.3 |

- The go file is unchanged in the tree, and the record has one line.
- On the correction I was sent: the transcript shows the script called at 10:30:22.6. 10:30:40.5 is when that call returned as moved to the background. The first launch message's "about 11:00" was wrong.

**(4) Writes into `/home/user/Markets` since builder 1113:** none. The tip is `a186b1e`, the tree is clean, and no file is newer than 10:15:45.

**(5) Programs it read itself.**
- One `grep` of the byte copy of `real_time_feed.py` for the go's fields (10:24:05).
- The ledger's three new lines name neither that search nor the use of `read_go`, against head line 58 (2).
- The ledger's "THE MAIN SESSION READS NOTHING OF THE DIFF ITSELF" was written at 10:21, before that search.

**(6) Taken.** All six lines of audit 1114 are taken: four in the head, `make_review_copies.sh` in git (`a8880575`), and the `git branch` rule, which it kept in this stretch. The eight of audit 1112 were taken before (`57765deb`; audit 1114 says so).

Not held in this stretch:
- **Head line 61 (8).** Four inline or script python reads of run results and row files ran without `peak`: 10:25:28 (whole run tables into Python objects), 10:25:50, 10:25:56 and 10:26:10.
- One command at 10:25:09 did not begin with the `export` line.

**(7) The user.**
- No message from him since audit 1114's report. His last was at 08:39:12. The decisions file is unchanged in this stretch.
- The go file's `his_words` and `Yes go ahead with the join, thinking is down` are exact. The third quote beside them is exact against the decisions file, line 11793.
- The fourth item under `his_words_beside_it`, the sentence beginning "(d) THE MAIN SESSION holds the widened version", is the session page's own text. It stands in the page he pasted as his first message. It is not a sentence he wrote for this.

**(8) Not in git.**
- Uncommitted: only `go-20261229-...-20231002.json.runs.jsonl`, untracked.
- Only on the machine: the run's outputs (`/home/user/out/s51/run-20231002`, not opened), the review copies (remade by the kept script), the unpacked rows, and the main session's transcript.

**Also seen:** the `claude-api` skill put 117,608 characters into the main session at 10:22:02, and its context was compacted at 10:23:11 (355,500 tokens before). The line kept for run 1115, and the ledger, repeat "held statement for statement to the stored programs" without the three unopened files.

## WHAT CHANGES HOW WE WORK

1. Before the widening's read is relied on for more than the run now made, `swing_candidates.py`, `crypto_ng_tick.py` and `tape.py` should be read against the package by a new short run, or the record should say they were not read.
2. A reviewer's (E) should name every file its brief listed that it did not open, and the main session should hold (E) against the brief's list before writing the read into the run's line.
3. The head's line on the old `CLAUDE.md` should say to check which one the context carries, since this run carried the current one.
4. The main session's python reads of run results and stored rows go under `peak`.
5. Every search or use of a program by the main session is named in the ledger in the next commit.
6. A go file's field for his words holds only words he wrote, and the page's sentences go in a field named as the page's.
7. A time given in a launch message is taken from the transcript or `date`.
8. A whole skill loaded to look up a few figures is weighed against the room left in the context.

## My own figures and departures

- **Tool calls before the hand-back, counted from my calls:** 47 (Read 3, Bash 44). Two of the Bash calls did not run, because a message arrived first, and I sent them again.
- **Transcripts:** my scripts printed cut excerpts of commands, results and messages, the reviewer's launch message and summary parts, and its report whole. One main-session result I printed listed file names of 2023-10-02.
- **2023-10-02:** I opened none of its outputs, rows or wall. I read the go file, the run script and the run record's mode and start time.
- **Scratch:** `/home/user/out/a1116` is deleted.
