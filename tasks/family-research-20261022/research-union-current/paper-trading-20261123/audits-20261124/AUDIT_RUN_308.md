# Performance auditor run 308

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Performance auditor run 308

## Run 307
Reviewer, claude-opus-5-5, G01 ticket 01 step 4 (ten challenges). Transcript: /root/.claude/projects/-home-user/12f2ef02-27d9-5b3b-b967-cc8576ca5dd8/subagents/agent-a7253290669316a34.jsonl (46 lines, read with jq only). Its line: the newest of the two for run 307 (line 452 of agent-runs.jsonl, tokens_reported 96186; line 451 has 0).

### (1) The eight limits (PAPER/run-plans/run-0307.json) against the figures reached
| limit | plan | reached |
|---|---|---|
| max_model_calls | 40 | 10 (distinct message.id, all claude-opus-5-5) |
| max_sub_agents | 0 | 0 (no Task/Agent tool_use) |
| max_concurrent_workers | 1 | 1 (no sub-agents) |
| max_tool_calls | 40 | 10, hand-back not counted: Bash 9, Read 1 (plus 1 SubagentHandback) |
| max_tokens | 400000 | harness total on the line: 96186. Transcript, four figures: input 20, cache-written 94406, cache-read 494610, output 24931. Their sum is 613967, which is over 400000 if counted that way. The plan says the limit is the harness total. |
| max_wall_clock_s | 3600 | 243.2 s (2026-11-29T05:55:04.371Z to 05:59:07.553Z) |
| max_retries | 0 | no retry is visible: 10 distinct replies, 10 tool calls, no repeated call |
| max_graph_writes | 0 | 0 graph writes in any command. The only writes are the ten challenge-*.json files in /home/user/briefs-01, a scratch script and one sed -i on those files. |

Plan in git: `git log --diff-filter=A` gives 400563e7 at 2026-11-29T05:54:43+00:00, 21 s before the first transcript timestamp 05:55:04.371. Plan in git before the run: yes.

### (2) The line against the transcript
- Line 452 against the transcript: input_tokens_fresh 20, cache_written 94406, cache_read 494610, output 24931, model_replies 10, tool_calls 10, wall_clock_ms 243182, started_at and ended_at all match exactly. input_tokens 589036 is the sum of the first three. Difference: none. Line 451 differs only in tokens_reported (0 against 96186); line 452 says it corrects 451.
- Hand-back: the transcript holds one SubagentHandback, the last tool call (toolu_011nA2PBXtrKxCgQrgCQRR96).
- The line's outcome text says "saw_proposer_reasoning false in all ten by its own word". The hand-back text says the same.
- The run's report (reviews-20261124/REVIEW_RUN_307_TICKET_01_THE_TEN_CHALLENGES.md, 4424 characters) states "Tool calls, 10 by name: Bash ×8, Read ×1, plus this SubagentHandback". The transcript has Bash 9, Read 1, SubagentHandback 1. The total of 10 without the hand-back matches the line and the transcript. The by-name figure Bash ×8 differs from the transcript's Bash 9 by one, and 8+1+1 = 10 counts the hand-back inside the 10.
- The report states "I did not open any claim file, decider_v1.md, the README, a report, a Claim node, defend show or any record of a paper run." The path listing below is the check of that statement.

### (3) Where the spend went
- Replies: 10. Cache-read share of all input-side tokens: 494610 / (20 + 94406 + 494610) = 83.97 percent. Cache-read per reply: 49461.
- Tool calls per reply: 1.0 (10 calls, 10 replies, hand-back apart). By kind: Bash 9, Read 1.
- Largest tool result: the Read of /root/.claude/projects/-home-user/12f2ef02-27d9-5b3b-b967-cc8576ca5dd8/tool-results/bfgcrr7ec.txt, 42388 characters. That file (39573 bytes) is the harness's saved output of the call that cat'ed briefs brief-0a407e8e67f2.md and brief-1181790d9124.md. Next largest: 23618 characters (Bash, the awk/sed print of four briefs brief-745ef90b26ed, -7462ce3792e0, -848f86d33b38, -c10adfa966f0), then 21201 (Bash, four briefs).
- Time: the largest gap between replies is 05:56:36 to 05:58:42 (about 126 s), the reply that wrote the ten challenge files in one Bash call. The call before it ran at 05:55:33 and 05:56:36 (about 63 s between), the git-show checks. Most of the 243 s was model writing time, not waiting on tools.

### THE ONE THING: paths and the forbidden terms
Every file path and git-show target in the run's tool calls (Read targets and Bash command text, handback apart):
- Read: /root/.claude/projects/-home-user/12f2ef02-27d9-5b3b-b967-cc8576ca5dd8/tool-results/bfgcrr7ec.txt
- Markets-data, as $D = /home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123: `$D/BRIEF_STANDING_20261124.md` (grep and sed, 2 calls) and `$D/run-plans/run-0307.json` (cat).
- /home/user/briefs-01/ (ls), and brief-0a407e8e67f2.md, brief-1181790d9124.md, brief-323056d84ffe.md, brief-35483ba837ea.md, brief-6d8dc1215509.md, brief-70bed7b1dcb9.md, brief-745ef90b26ed.md, brief-7462ce3792e0.md, brief-848f86d33b38.md, brief-c10adfa966f0.md (also globbed as brief-*.md), and written to /home/user/briefs-01/challenge-<id>.json (ten files, plus the sed -i and json-check over challenge-*.json).
- git show targets in /home/user/Markets: `04f437861201ba5b8be0b411346a91eafdc531c6:tools/decider/programs/decider_v1.py` (the program, written to scratchpad/d.py and diffed against the brief block), `b134dc45539d4c0b1b7641f1745a6025907e679b:CLAUDE.md`, and `537749a5a12b274856ee6d37e44c8e099ea2d878:tools/kgraph/packet.py` (twice).
- git show targets in /home/user/paper-trading-platform at `28d4dbb080ff462e1318bd825f0fd858838b91ef`: `paper_platform/rules/{CL01,CL02,CL03,CL06,CL09,CL10,CL11,CL13,CL15,CL16,CX13,CX14}.json`. The string `rules/CL12.json` and `rules/*.json` occur only inside the scratch-script text (w.py heredoc), not as a read.
- Scratch: /tmp/claude-0/.../scratchpad/d.py and w.py (written by the run), plus /home/user/Markets and /home/user/paper-trading-platform as cd targets.

Each forbidden term, searched in the command or file_path text of all nine Bash calls and the Read (hand-back text apart):
| term | appears in a tool call? |
|---|---|
| `claims-20261124` (other than under /home/user/briefs-01/) | no, 0 occurrences; none under briefs-01 either |
| `decider_v1.md` | no in any command or Read target. It occurs once in the hand-back's input text only, in the sentence "I did not open ... decider_v1.md". |
| `README.md` | no, 0 |
| `graph/nodes/Claim` | no, 0 |
| `defend show` | no in any command. Once in the hand-back text only, in the same "I did not open" sentence. |
| `paper-runs` | no, 0 |
| `reviews-20261124` | no, 0 |
| `builder-20261124` | no, 0 |

What the commands show: no tool call names any of the eight terms outside the hand-back's own disclaimer sentence. The program it did open, decider_v1.py, was read as the `.py` at a commit via git show (target `tools/decider/programs/decider_v1.py`), not as `decider_v1.md`. Two reads beyond a literal sealed-brief-only scope: the git-show of the program, CLAUDE.md, packet.py and the twelve rule files at the commits the briefs name, and the BRIEF_STANDING and run-0307.json files it was told to read. The challenge text could not be checked against a read of the proposer's side, because no such read appears. The saved tool-result file it Read holds a header "Challenge brief for claim:reg-0a407e8e67f2" saying the proposer's reasoning was not given.

Not measured: whether the briefs themselves contain proposer content (not inspected here).

## Tool calls of run 308 (this auditor), by name
Bash 2, hand-back (SubagentHandback) 1 apart. No other tool.
