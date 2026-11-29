# Performance auditor run 378

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Performance auditor run 378

## Run 374
(1) Limits against the figures reached:
- Model calls: limit 70; transcript 20 replies (distinct message.id), model claude-opus-5-5.
- Tool calls: limit 70; true 20 (Bash 18, Read 2) plus 1 SubagentHandback. The harness says 20, the line says 20, and the run's own tally says Bash 18, Read 2.
- Tokens: limit 600,000; harness total 132,425. Transcript: fresh input 40, cache-written 131,209, cache-read 1,563,359, output 32,454.
- Wall clock: limit 5400 s; transcript 328.473 s (15:25:53.544 to 15:31:22.017); harness 328,498 ms.
- Sub-agents 0, retries 0, graph writes 0 (no graph tool or write call seen).
- The plan entered git at 7f6f9019, 15:24:10, before the first timestamp.

(2) The line (agent-runs.jsonl, newest) matches the transcript on tokens, replies, tool calls and wall clock. One difference: its outcome says it "wrote one scratch file against its brief". Call 6 redirected the tickets into `/tmp/claude-0/.../scratchpad/t2.txt`, and call 7 read it back. The transcript holds a hand-back, call 21.

(3) Independence and what it ran:
- No call opened, listed or searched anything under /home/user/out/review45/ except the write of its own findings file. No call touched reviews-20261124 or review-20261124.
- No pytest or check file was run. The test_*.py names appear only as `git grep` targets and in the findings text.
- `auditor_called`: one call (call 14) looped over all 11 tickets; each exited 0.
- No call was refused.
- Files written: call 6 wrote the scratch file; call 20 wrote the findings file. `cmp` of the two findings paths shows them identical.
- The findings file holds 11 "## Ticket" headings for 11 tickets. The last line is "EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT" for 01, 03, 04, 26, 32, 38, 43, 25 and 37. For 02 and 06 it is the "THE TICKET FILE ITSELF SAYS A PIECE IS NOT DONE" form with a quoted phrase added (02: outcome not yet seen; 06: no CONTRADICTS link in the real graph).

Where the spend went:
- Cache-read was 90.5% of all input and output tokens, 78,168 per reply. There was about 1 tool call per reply.
- Calls by kind: Bash 18, Read 2.
- Largest result: Read of /root/.claude/projects/.../tool-results/b2mjfb4av.txt, 51,465 characters.

## Run 376
(1) Limits against the figures reached:
- Model calls: limit 70; transcript 27 replies, model claude-opus-5-5.
- Tool calls: limit 70; true 26 (Bash 24, Read 2) plus 1 SubagentHandback. The harness says 26 and the line says 26. The run's own tally says "Bash 25 (one refused), Read 2, 27 in all", so its Bash count is one above the transcript's 24.
- Tokens: limit 600,000; harness total 127,246. Transcript: fresh input 54, cache-written 126,127, cache-read 2,175,801, output 29,174.
- Wall clock: limit 5400 s; transcript 313.547 s (15:25:53.583 to 15:31:07.130); harness 313,603 ms.
- Sub-agents 0, retries 0, graph writes 0.
- The plan entered git at 7f6f9019, 15:24:10, before the first timestamp.

(2) The line matches the transcript on tokens, replies, tool calls and wall clock. Its outcome says "its own count Bash 25 (one refused)", which is one higher than the transcript's 24 Bash calls. The transcript holds a hand-back, call 27.

(3) Independence and what it ran:
- No call opened, listed or searched anything under review45 except the write of its own findings file. No call touched reviews-20261124 or review-20261124.
- Call 24 read tracked and untracked records under item32-20261129, tickets-44-20261124 and scout-20261124 (two scout reports). None is a reviewer report.
- No pytest or check file was run.
- `auditor_called`: one call (call 17), a loop over 11 tickets combined with `git show` counts. The permission classifier refused it (reason "Destructive or Unwanted Actions"; the result is marked an error). It was not retried, so no `auditor_called` exit code exists in this run.
- Files written: call 26 wrote the findings file only. `cmp` against the kept copy shows them identical.
- The findings file holds 11 "## Ticket" headings for 11 tickets. The last line is "EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT" for 03, 04, 26, 25, and for 06, 32, 38, 43, 37 with sentences added. For 01 and 02 it is the "THE TICKET FILE ITSELF SAYS A PIECE IS NOT DONE" form with a quoted phrase added.

Where the spend went:
- Cache-read was 93.3% of all input and output tokens, 80,585 per reply. There was about 1 tool call per reply.
- Calls by kind: Bash 24, Read 2.
- Largest result: Read of /root/.claude/projects/.../tool-results/bxhvzpgmp.txt, 51,417 characters.

My own tool calls (hand-back apart): Bash 9, Read 0. Total 9.
