# Performance auditor run 366

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Performance auditor run 366

## Run 365

Scout, model claude-haiku-5-5. Agent id ad3d081ae0dc5c238. Ticket 20. Transcript: SUB/agent-ad3d081ae0dc5c238.jsonl, 41 lines. First timestamp 2026-11-29T17:20:31.017Z, last 17:21:08.518Z. Plan: run-plans/run-0365.json. Line: the newest line for run 365 in agent-runs.jsonl (it is the only one of 365 that I saw). Report: scout-20261124/SCOUT_RUN_365_TICKET_20_TEN_QUESTIONS_EACH_ASKED_AGAIN.md. Brief: /home/user/out/briefs/brief-0365.txt.

### (1) The eight limits against the figures reached
Each figure came from `jq -s` on the transcript, grouped by `message.id`, last usage of each id. The line's figures are from agent-runs.jsonl.

| Limit (plan) | Figure reached |
|---|---|
| max_model_calls 15 | 3 model replies (transcript and line agree) |
| max_sub_agents 0 | 0 (line: sub_agent_calls 0; no Task or Agent call in the transcript) |
| max_concurrent_workers 1 | 1 (one transcript, no sub-agent) |
| max_tool_calls 15 | 11 by the line's rule, which leaves the hand-back out. All 11 are Read. The transcript holds 12 tool_use items with SubagentHandback. |
| max_tokens 250000 | Harness total on the line: 142,887 (tokens_reported). Transcript's four figures, kept apart: fresh input 6, cache written 134,946, cache read 45,549, output 8,673. Their sum is 189,174. The line's input_tokens 180,501 is the first three added. |
| max_wall_clock_s 1200 | The line gives 37,501 ms. The transcript's first and last timestamps give 37.5 s. |
| max_retries 0 | No retry in the transcript. All 11 Reads returned a result, and no tool call repeats a path. |
| max_graph_writes 0 | 0. The transcript holds no tool but Read and the hand-back. |

Plan in git: `git log --diff-filter=A` gives e1d37ccc, 2026-11-29T15:02:41+00:00. The transcript's first timestamp is 17:20:31Z, so the plan was in git 2 h 18 min before it.

Per reply, [fresh, cache written, cache read, output]:
- Reply 1: [2, 20187, 0, 66]
- Reply 2: [2, 5175, 20187, 668]
- Reply 3: [2, 109584, 25362, 7939]

### (2) The line against the transcript, and the run's own report against the transcript
- **Line against transcript.** No difference in model replies (3), tool calls (11), sub-agents (0), hand-backs (1), tokens (the four split figures and the 180,501 input), wall clock or start/end times. The line's outcome says "11 Read calls (its brief and the ten texts), no other tool". The transcript shows exactly those 11 Reads.
- **Hand-back.** The transcript holds one, a SubagentHandback call.
- **Report against transcript.** The report ends "Tool calls by name: Read x11 (1 for the brief, 10 for the question files). No other tool was called." The transcript has Read 11 and the hand-back. The count agrees.
- **Standing brief.** The report ends "The standing brief was not read." No Read of BRIEF_STANDING_20261124.md is in the transcript. Its own brief (brief-0365.txt) said to read the standing brief whole once, then said "Read the ten files below and NOTHING ELSE". The run took the second sentence.
- **Word count.** The brief asked for 900 words at most. The hand-back text is 939 words (`wc -w` of the SubagentHandback message). That is 39 over. The kept report file is 985 words, with the main session's two wrapper lines added. The hand-back's first line, "# Scout run 365 (Haiku): ticket 20, the ten questions each asked of its own text", is as the brief asked.
- **Files in the kept report.** The kept file's heading line reads "...after the second and third writes". That line is the main session's. The hand-back's own text under it differs from the kept file only by the wrapper, which my `cmp` showed at character 81 of line 1.

### (3) Where the spend went
- **Replies.** 3. Reply 1 made 11 parallel tool_use items, with its brief and the ten texts. Reply 2 was 668 output tokens. Reply 3 wrote the hand-back, 7,939 output tokens.
- **Cache read.** 45,549 of the 189,174 transcript sum is 24.1 percent. That is 15,183 per reply on the three-reply mean. Cache written is 134,946 (71.3 percent); 109,584 of it is in reply 3, after the ten results arrived.
- **Tool calls per reply.** 11 in the first reply (tool_use items), none after it but the hand-back. The 11 are all Read. The ten question texts are the ten files of the brief, and the first Read is brief-0365.txt.
- **Largest tool result.** Read of /home/user/out/t20/q-11.txt, 24,502 characters (by `jq` over the tool_result contents). The others are 24,400 to 24,485 characters for the nine other question texts, and 3,096 for brief-0365.txt. The line count of each text is 72 to 84 claims.
- **Waiting.** No sleep, poll or wait call in the transcript.

### Other files opened
The transcript's tool inputs name only /home/user/out/briefs/brief-0365.txt and the ten files /home/user/out/t20/q-02, 04, 06, 09, 10, 11, 12, 13, 14 and 16.txt. No other file was opened. No search, no Bash, no Grep, no Glob.

### Six spot checks (`rg -n -o` on each question's own text file)
1. c:68b14c4d078d, question 04: stands at q-04.txt:140, "[c:68b14c4d078d | NEXT_SESSION_HANDOFF_20261124X.md:103 | Greg | doc 2026-11-24]", under "## OPEN, NOT ANSWERED". The words "the figure each keep-if-better loop goes by (stage 3)" are there.
2. c:931e6c72c604, question 10: stands at q-10.txt:73, "The page is not to be deployed during a run.", ROOT_GAMEPLAN_DECISIONS.md:6824.
3. c:d19920a667cb, question 11: stands at q-11.txt:60, "Who answers at the tick was decided by Greg on 2026-11-24: the agents decide.", AGENT_BUILD_CHECKLIST_20261124.md:158.
4. c:047406ecc091, question 11: stands at q-11.txt:136, "Who answers at the tick is left for Greg to say.", ROOT_GAMEPLAN_DECISIONS.md:7078, author "-", under "OPEN, NOT ANSWERED". The report gives it as the differing statement with those same words.
5. c:01528b9b89ad, question 12: stands at q-12.txt:135, "The control file's one changeable file is paper_platform/execution_plans/loop-trial.json.", ROOT_GAMEPLAN_DECISIONS.md:6949, builder agent, 2026-11-24.
6. c:710ebbda91e4, question 12: stands at q-12.txt:133, "The loop's one changeable file is the decider program, starting from 'take every signal'...", ROOT_GAMEPLAN_DECISIONS.md:7140, Claude, doc 2026-11-29, under "## WHERE THINGS STAND".

All six ids stand in their question's own text with the words the report gives. I did not check the other ids of the report.

### Counts that differ, and limits passed
- Passed: no plan limit. The run stayed at or under 15 replies and tool calls, 250,000 tokens and 1,200 s.
- Over: the brief's 900-word cap, by 39 words in the hand-back (939).
- Not done by the run: the standing brief read, which its brief named once.

## My own tool calls by name
Read 2, Bash 4, SubagentHandback 1 (the hand-back, not counted in the 6). That makes 6 calls before it: Read of brief-0366.txt, Read of BRIEF_STANDING_20261124.md, and four Bash calls (standing-brief headings; plan, line and git log; transcript jq with the report; spot checks and the four text lines). Writes made: none. Nothing was run through the engine or tape.
