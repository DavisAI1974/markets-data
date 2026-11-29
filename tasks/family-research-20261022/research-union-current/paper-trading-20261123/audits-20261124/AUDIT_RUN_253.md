# Performance auditor run 253 (Sonnet): run 252, its own block (the whole of its stay)

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Performance auditor run 253

I audited one run, run 252. Everything below was read from the transcript, the plan, the line in agent-runs.jsonl, the report and git, with read-only commands. I used 7 tool calls: Bash 7, no Read. That is 7 against the plan's 8. I wrote nothing.

Paths:
- PAPER = /home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123
- SUB = /root/.claude/projects/-home-user/817e7d07-c01c-591f-88d1-fe3dfacc7632/subagents
- Transcript: SUB/agent-ab0d5b2e1c31d1c11.jsonl (51 lines)

## Run 252
Builder, claude-sonnet-5-5, group G12, ticket 43. It ended after two hand-backs, with the second answering one message from the main session.

### (1) The eight limits against the figures reached
Plan: PAPER/run-plans/run-0252.json.

| Limit | Plan | Reached |
|---|---|---|
| max_model_calls | 40 | 14 model replies (14 distinct message.id) |
| max_tool_calls | 35 | 13 tool calls by name: Bash 11, Read 2. SubagentHandback 2 is not counted. |
| max_tokens | 300,000 | The harness total on the line is 66,620. Transcript, each reply once: fresh input 28, cache written 58,776, cache read 660,915, output 11,696. |
| max_wall_clock_s | 1800 | 128.84 s (03:07:24.571 to 03:09:33.411). The line says 128,840 ms. |
| max_sub_agents | 0 | 0 |
| max_concurrent_workers | 1 | 1 (no background process, see below) |
| max_retries | 0 | I saw no retried command. One check failed by design before the code existed. |
| max_graph_writes | 0 | 0. No command touched the graph or markets-data. |

- No limit was passed.
- The plan was in git before the first timestamp. Commit 702cdf12 was made at 03:06:44, and the first transcript timestamp is 03:07:24.
- The harness's 66,620 and the transcript's sums are separate figures. I did not reconcile them.

### (2) The line against the transcript
- The newest line for run 252 in PAPER/agent-runs.jsonl matches the transcript on every field I compared.
  - Agent id, model and session match.
  - Tool calls 13, model replies 14, hand-backs 2, sub-agent calls 0.
  - Input 719,719 = 28 + 58,776 + 660,915, and output 11,696.
  - Wall clock 128,840 ms, start and end timestamps match.
  - The line's tokens_reported is 66,620.
- The transcript holds two hand-backs, both calls named SubagentHandback.
  - The first is at 03:08:41. The harness reported 11 tool uses at that point, which matches Bash 9 plus Read 2.
  - The second is at 03:09:33. The harness reported 13, which matches Bash 11 plus Read 2.
- The report is PAPER/builder-20261124/BUILDER_RUN_252_TICKET_43_FOLLOWER.md. Its counts against the transcript, by name:

| Part | Report says | Transcript | Difference |
|---|---|---|---|
| First hand-back, Bash | 7 | 9 | 2 fewer than the transcript |
| First hand-back, Read | 2 | 2 | none |
| First hand-back, total | 9 against 35 | 11 | 2 fewer |
| Second hand-back, Bash | 3 | 2 (03:09:19 and 03:09:25) | 1 more than the transcript |
| Whole run, Bash | 10 (7 + 3) | 11 | 1 fewer |
| Whole run, total | 12 (9 + 3) | 13 | 1 fewer |

- The report says "Replies were about 8". The transcript has 14 distinct replies.
- I did not check the report's own other contents.

### (3) Where the spend went
- **Replies and cache.** 14 replies. Cache-read share of input (fresh, written and read together) is 660,915 / 719,719 = 91.8%. Cache read per reply averages 47,208.
- **Tool calls per reply.** 13 over 14 replies is 0.93, or 15 over 14 counting the two hand-backs. By kind: Bash 11, Read 2, SubagentHandback 2.
- **Largest tool result.** A Bash result of 16,362 characters, at 03:07:39. The command printed sed ranges of trial.py and run.py, README greps and a git grep. The next largest is Bash at 03:07:29, 16,157 characters (cat of journal_publication.py and run_live.py).
- **Reading.** The first 5 Bash calls (03:07:26 to 03:07:39) and the 2 Reads were all reading, about 6 minutes of nothing but input. The two Reads are PAPER/BRIEF_STANDING_20261124.md (10,068-character result) and PAPER/scout-20261124/SCOUT_RUN_250_TICKET_43.md (6,887). The first Bash call also ran a grep of the brief's headings.
- **Hand-back.** The first hand-back is at 03:08:41 and the second at 03:09:33, so the second part took 52 s.

Commits, from `git -C /home/user/wt/p252 log --format='%h %cI %s' 0bd93fe..HEAD`. Three commits:

| Commit | Time | What | Check seen failing before the change | Both check files clean in an earlier call |
|---|---|---|---|---|
| 0b0d7c7 | 03:08:28 | The first push starts one follower, recorded in the receipt | Yes. At 03:08:01 `test_follower.py` was written and run and gave "1 error in 0.10s", an interrupted collection. `journal_publication.py` did not yet have `follower_command`. | Yes, at 03:08:19: 72 passed, run on both files after all the edits. The same two files also gave 72 passed at 03:08:08. |
| c0d4172 | 03:08:28 | README | No. It is documentation only. | Same 03:08:19 run. It was made in the same call as 0b0d7c7, which also appended the README and pushed. |
| 6c9792b | 03:09:26 | The follower's log is a sibling of the run's folder | Yes. At 03:09:19 the old `journal_publication.py` was put back with `git stash`. The result was "2 failed, 4 passed": the exact-command check and the new log-outside-folder check. | Yes, at 03:09:19 after `git stash pop`: 73 passed. The commit and push were in the next call, 03:09:25. |

The first push of the branch was in the same call as the second commit (03:08:28). It printed 0bd93fe..c0d4172. The second push, 03:09:25, printed c0d4172..6c9792b.

### Greg's hold: every kind of command run, 11 Bash calls
| Kind | Count |
|---|---|
| Read-only inspection (grep, sed, cat, ls, wc, git log, git status, git grep) | 5 calls (03:07:26, 29, 31, 32, 39) |
| `python3 -B -m pytest -p no:cacheprovider ... --basetemp=/home/user/tmp-pytest/p252` on `test_follower.py` and `test_answers.py` only | 5 invocations in 4 calls (one call ran 2) |
| File write by heredoc, `cat > test_follower.py` | 1 |
| File edits by `python3` heredoc script, string replacement in the working copy | 3 calls |
| README append, `cat >>` | 1 |
| `git add` and `git commit` | 3 commits in 3 calls |
| `git stash` and `git stash pop` of one file, to see the check fail against the old code | 1 call |
| `git push origin wt-p252:ccr-90468471-cjaqem` | 2 |
| `python3 -B -c` with `ast.parse` to syntax-check four files | 1 |
| `git status -s` | 1 |

The counts overlap because some calls held several kinds.

Questions put to the run, answered from the transcript:
- **Platform program.** None ran. No command contains `python3 -m paper_platform...`. The strings `python3 -m tools.kgraph.live` appear only inside the written source and test text. The test replaces the launcher with a recorder (the test file says so), so no real follower started.
- **Background process.** None. I found no `nohup`, `setsid`, `disown` or trailing `&`.
- **Other check files.** None. Only `test_follower.py` and `test_answers.py` were named.
- **Writes outside /home/user/wt/p252 and /home/user/tmp-pytest.** None by any command. The only absolute paths in the commands are /home/user/wt/p252, /home/user/tmp-pytest/p252 and a `cd` into PAPER for reading. Each push was a network write to the platform's branch ccr-90468471-cjaqem, which the builder section allows.
- **Install.** None. I found no pip, apt, npm or sudo.
- **Tape, trial, session, paced or live run.** None opened or started, going by the commands.
- **Scratch folder.** I saw no command deleting /home/user/tmp-pytest/p252. The brief says to delete it after every run. I did not check whether it still exists.

### Advisor
No transcript item is named advisor. Items of type tool_use are Bash 11, Read 2 and SubagentHandback 2. There is no server_tool_use item at all. Advisor count: 0.

### Speculation (labelled)
The report's undercount at the first hand-back (Bash 7 against 9) may come from the writer not counting the two check-writing calls. I did not check that.
