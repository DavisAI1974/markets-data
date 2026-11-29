# Performance auditor run 330

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Performance auditor run 330

## Run 313
Later part of builder run 313 (Sonnet), ticket 44, from the main session's message to the second `SubagentHandback`. Every figure comes from jq over `/root/.claude/projects/-home-user/38bf5851-8c58-5f97-a025-1fb659dd18eb/subagents/agent-a2a7b3b3759cdf803.jsonl` (lines 62 to 80 are the later part; lines 1 to 61 the first). Plan figures come from `run-plans/run-0313.json`. The newest line comes from `agent-runs.jsonl`.

**(1) Figures against the plan's eight limits (whole run)**
- Model calls. The limit is 40. The transcript holds 23 replies, 16 in the first part and 7 in the later part.
- Sub-agents. The limit is 0 and the figure is 0. The line says `sub_agent_calls` 0, and the transcript has no tool named Agent or Task.
- Concurrent workers. The limit is 1. I did not measure it. The transcript shows one agent's calls only.
- Tool calls. The limit is 40. The transcript holds 22 tool calls: Bash 18 and Read 4. The 2 `SubagentHandback` calls are not counted. The first part has 16 (Read 4, Bash 12). The later part has 6 (Bash 6), which matches the harness's 6.
- Tokens. The limit is 400,000.
  - The harness total on the newest line is 84,012. The older line for run 313 said 73,145.
  - Transcript, whole run: fresh input 48, cache written 332,475, cache read 1,210,538, output 9,427.
  - Transcript, first part: fresh 34, written 257,259, read 726,445, output 5,278 (16 replies).
  - Transcript, later part: fresh 14, written 75,216, read 484,093, output 4,149 (7 replies).
- Wall clock. The limit is 3,600 s.
  - First part: 12:00:58.500Z to 12:48:25.178Z, 2,846.7 s.
  - Gap between the first hand-back result (12:48:25.178Z) and the next user message (13:07:31.949Z): 1,146.8 s.
  - Later part: 13:07:31.949Z to 13:09:04.253Z, 92.3 s.
  - Whole run, first to last timestamp: 12:00:58.500Z to 13:09:04.253Z, 4,085.753 s, which is 485.753 s over 3,600.
  - The newest line's `wall_clock_ms` is 4085753.
- Retries. The limit is 0. I did not count them separately. The only repeated pytest call in the later part is a different command: the `-k` run, then the whole file.
- Graph writes. The limit is 0. No call in the later part named the graph tools. This is from reading the six commands.

**(2) The newest line against the transcript**
- `input_tokens` 1,543,061 (equal to 48 + 332,475 + 1,210,538), fresh 48, cache written 332,475, cache read 1,210,538 and output 9,427 all equal the transcript's.
- `model_replies` 23, `tool_calls` 22, `hand_backs` 2, `sub_agent_calls` 0, `started_at` 12:00:58.500Z, `ended_at` 13:09:04.253Z and `wall_clock_ms` 4085753 all equal the transcript's.
- `tokens_reported` 84,012 is the harness total and cannot be checked in the transcript.
- The transcript holds 2 hand-backs.
- Stated counts for the whole run, "true count: 21. Read: 4, Bash: 14 ..., Edit: 1", against the transcript by name:
  - Read: stated 4, transcript 4.
  - Bash: stated 14, transcript 18 (12 in the first part, 6 in the later part).
  - Edit: stated 1, transcript 0. The edit was a `python3` heredoc inside a Bash call.
  - Total: stated 21, transcript 22.
  - The report is `builder-20261124/BUILDER_RUN_313_TICKET_44_INGEST_ARTIFACTS_AT_A_NAMED_COMMIT.md`, line 80. Line 33 states 15 for the first part, against 16 in the transcript.

**(3) Later part only**
- **Cache read per reply**, in order: 7,175; 74,807; 78,093; 79,546; 80,447; 81,740; 82,285 (the last reply is the hand-back).
  - Cache written per reply: 67,632; 3,286; 1,453; 901; 1,293; 545; 106.
  - Fresh input is 2 on each reply.
  - Output per reply: 273; 271; 422; 1,213; 252; 99; 1,619.
- **Tool calls by kind:** Bash 6, Read 0, Edit 0. Each of replies 1 to 6 holds one call, and reply 7 is the hand-back.
- **Largest tool result:** 6,943 characters, from Bash call 1. That call ran `df`, fetch, `worktree add` and `sed -n 1,75p` plus `sed -n 480,535p` on `tests/agent_program/test_manifest_check.py`.
  - The other results are 2,602, 1,071, 660, 205 and 2 characters.
  - Call 2 output included a `pgrep` that listed two other agents' pytest processes (`b327x`, `b327w`).
- **Pytest calls (2):**
  - Call 3: `-k write_adds_an_entry`, before the edit, ran 1.1 s. Its last line is `1 failed, 26 deselected in 0.58s`. The failing assertion is at `test_manifest_check.py:492`, `assert not (folder / "MANIFEST.json").exists()`.
  - Call 4: the whole file, after the edit, call time about 28.9 s. Its last line is `27 passed in 27.79s`.
- **Changed check seen failing before the edit:** yes, call 3, which precedes the edit in call 4.
- **Whole file run before the committing call:** yes. The whole-file run is in call 4 and the commit is in call 5.
- **Working copy removed after the push:** call 5 committed and ran `git push -q origin b313:ccr-588c1e7c-mzmdb6`. It then fetched and `git branch -r --contains HEAD` printed `origin/ccr-588c1e7c-mzmdb6`. The `git worktree remove /home/user/wt/b313 && rm -rf /home/user/tmp-pytest/b313` is call 6.
  - The push command ran with `-q` and its output was cut by `tail -3`, which printed nothing.
- **Wait loop:** none. No `sleep`, `until`, `while` or `for` loop waiting on a process appears in the six commands. One `for` loop in call 3 only checks three file names with `cat-file`.
- **Writes outside the working copy:**
  - `/home/user/markets-data`: no write. The commands there were `log`, `rev-parse` and `cat-file`. Pytest clones from it with `--shared --no-checkout` into the basetemp.
  - `/home/user/paper-trading-platform`: not touched.
  - `/home/user/Markets` itself: no file edited in its working tree. `git fetch` and `git worktree add` / `worktree remove` write into `/home/user/Markets/.git`.
  - The edit and the commit were in `/home/user/wt/b313`.
  - The commit is `b9773f3`, 2026-11-29T13:08:46+00:00. It changed `tests/agent_program/test_manifest_check.py` by 6 insertions and 2 deletions.

My own tool calls, by name, true count: Bash 2 (the two calls before this hand-back), Read 0, other 0; `SubagentHandback` is not counted.
