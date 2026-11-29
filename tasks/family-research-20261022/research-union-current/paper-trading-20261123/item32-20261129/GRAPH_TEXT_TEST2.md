# Session context, built from the knowledge graph
Built 2026-11-29T04:36:24Z by code:tools.kgraph.context@af8a8def5b from 2694 claims read out of 12 documents (this text is built from those 12 documents and no others).
Manual of the agent program: Markets tools/README_AGENT_PROGRAM.md.
Scope: the things the task names. Task: the 48 tickets of the agent build in paper-trading-20261123/tickets-44-20261124, by group, with the four kinds of agent: scout, builder, reviewer, performance auditor
Budget 6000 tokens, estimated at 4 characters a token (no tokenizer was called).
A line reads: what is claimed [c:<claim id> | file:line | who | when]. A claim can be followed back to its file, and `python3 -m tools.kgraph.grounding claim claim:<id>` checks it.
CURRENT VERSIONS (as last read into the graph):
- Markets (code): branch ccr-c5bddb47-56g29o, head af8a8de (2026-11-29), first read at 2026-11-29T04:35:40Z
- markets-data (records, graph, tickets): branch HEAD, head 7a472d3 (2026-11-29), first read at 2026-11-29T04:35:40Z
- paper-trading-platform (the platform; OUR change is on this branch): branch ccr-c5bddb47-56g29o, head de2d342 (2026-11-29), first read at 2026-11-29T04:35:40Z
- paper-trading-platform, Codex's branch (his; our change is NOT on it): branch origin/codex/strategy-trades-and-mbo-capture, head 47fa1c5 (2026-11-24), first read at 2026-11-29T03:50:42Z
- tools/decider/programs/README.md: version 9c5f88e, authored by none: made outside the agent runs [outside the agent runs]
- tools/decider/programs/decider_v1.md: version 073f43d, authored by run:0087 [outcome text of a builder]
- tools/decider/programs/decider_v1.py: version 04f4378, authored by run:0087 [outcome text of a builder]
- tools/decider/programs/loop_decider.py: version 131a9dc, authored by run:0088 [outcome text of a builder]
- tools/decider/programs/skip_all.py: version 1d0a6dc, authored by run:0085 [outcome text of a builder]
- tools/ratchet/programs/packet_graph_v1.md: version 92a0cf4, authored by none: made outside the agent runs [outside the agent runs]
- tools/ratchet/programs/paper_rules.md: version 643bdd7, authored by none: made outside the agent runs [outside the agent runs]
- tools/ratchet/programs/platform_decider.md: version 131a9dc, authored by run:0088 [outcome text of a builder]
- tools/ratchet/programs/platform_exit.md: version 35d1537, authored by run:0069 [outcome text of a builder]
- 32 rule files, 7 execution plans, 189 run plans, 7 plan files, 4 agent files
These are the versions as last read into the graph; check each with git before trusting it.

## WHAT GREG DECIDED (newest first)
- The reviewer runs with no cap. [c:589864d76b42 | ROOT_GAMEPLAN_DECISIONS.md:6228 | Greg | 2026-11-24]
- Budgets for the twenty-first session: scout 300,000 tokens, builder 600,000, reviewer 250,000. [c:3808c3d678f0 | ROOT_GAMEPLAN_DECISIONS.md:6084 | Greg | 2026-11-24]
- Greg: start the run as soon as the reviewer is done. [c:6478900ec05d | ROOT_GAMEPLAN_DECISIONS.md:6004 | Greg | 2026-11-24]
- Greg declared for this session a builder budget of 300,000 and a reviewer budget of 250,000. [c:3343b7313a0f | NEXT_SESSION_HANDOFF_20261124W.md:130 | Greg | doc 2026-11-24]
- Claude's call: the reviewer's run is aimed at the order path (can it send twice, send anywhere but the sandbox, leave a position), not at rule wording that will be rewritten. [c:88ae908702f3 | ROOT_GAMEPLAN_DECISIONS.md:5976 | Claude | 2026-11-24]
- (a reading, not a measurement) Claude's call, his to strike: the reviewer is aimed at the order path only. [c:8eb3f15e96eb | NEXT_SESSION_HANDOFF_20261124W.md:70 | Claude | doc 2026-11-24]
- (a later claim says otherwise: c:483762ddd98b) The main session builds, not the builder agent, and the build has no token limit. [c:7e8fbd346aaf | ROOT_GAMEPLAN_DECISIONS.md:6121 | Claude | 2026-11-24]
- (a reading, not a measurement) (by words) Taken as Greg's go to build the loop on the decider program and to have an agent write its first version. [c:3e742ef4d7e6 | ROOT_GAMEPLAN_DECISIONS.md:7152 | Claude | doc 2026-11-24]
- (by words) Both kinds of decider go through one door, with the same checks and the same record, one line a decision. [c:4135f96cf504 | ROOT_GAMEPLAN_DECISIONS.md:7138 | Greg | doc 2026-11-24]
- (by words) Greg decided a decider may be a program the agents wrote, beside an agent answering live. [c:3dc098377d8f | ROOT_GAMEPLAN_DECISIONS.md:7138 | Greg | doc 2026-11-24]
- (by words) The platform commits were held off Codex's branch until the reviewer has read them, Claude's choice said to Greg. [c:06b23dc7fbd6 | ROOT_GAMEPLAN_DECISIONS.md:7108 | Claude | doc 2026-11-24]

## RULES THAT STAND
- The reviewer is told it may make no finding of its own on the sandbox's behaviour. [c:564ba7134dc7 | ROOT_GAMEPLAN_DECISIONS.md:6226 | Claude | doc 2026-11-24]
- A brief to the builder has to say which of those rules are lifted and why. [c:8de8d563c518 | NEXT_SESSION_HANDOFF_20261124W.md:135 | - | doc 2026-11-24]
- The builder's own definition says to show a diff and wait and never to run against market data. [c:6ae1cecd7a63 | NEXT_SESSION_HANDOFF_20261124W.md:134 | - | doc 2026-11-24]
- Bringing the Markets branch in first makes the four agents (scout, builder, reviewer, frankie-performance-auditor) available to the session. [c:90768d0a336a | NEXT_SESSION_HANDOFF_20261124W.md:49 | - | doc 2026-11-24]
- A print with no side is never shown to a rule; what it does reaches the rule at the next print that has a side. [c:1b1044b0fba2 | NEXT_SESSION_HANDOFF_20261124V.md:104 | - | doc 2026-11-24]
- (by words) The decider takes every signal unless one of four named grounds says skip. [c:9c70a2221c6f | ROOT_GAMEPLAN_DECISIONS.md:7156 | builder agent | doc 2026-11-24]
- (by words) Every agent pushes each piece as it stands, and no agent is briefed to hold a commit. [c:ed2e7633292c | ROOT_GAMEPLAN_DECISIONS.md:7110 | Claude | doc 2026-11-24]
- (by words) The builder was briefed to start nothing that puts the tape through the engine. [c:6b8bdeba057e | ROOT_GAMEPLAN_DECISIONS.md:7054 | Claude | doc 2026-11-24]
- (by words) The tokens are written by the main session from the harness's own report, never by the agent. [c:87c3ad1776e7 | ROOT_GAMEPLAN_DECISIONS.md:7052 | Claude | doc 2026-11-24]
- (by words) The stop button is how Greg's message gets through; it is not a judgement on the agent's work. [c:67ec96752559 | ROOT_GAMEPLAN_DECISIONS.md:6910 | Greg | 2026-11-24]
- (by words) STANDING RULE, HIS: an agent stopped by his stop button is started again without asking, unless he says otherwise. [c:fdf10d851876 | ROOT_GAMEPLAN_DECISIONS.md:6909 | Greg | 2026-11-24]
- (by words) On Codex's branch the implement build is build only, with no checks or tests. [c:d5c92d4ad31b | ROOT_GAMEPLAN_DECISIONS.md:6655 | - | doc 2026-11-24]
- (by words) From that point every file the session or an agent writes is committed and pushed as it lands. [c:a1f49402d560 | ROOT_GAMEPLAN_DECISIONS.md:6421 | Claude | doc 2026-11-24]
- (by words) The new file .github/workflows/run_end_notice.yml sends a phone notice when any of the four manual workflows ends other than in success. [c:45e94a92eac6 | ROOT_GAMEPLAN_DECISIONS.md:6388 | Claude | 2026-11-24]
- (by words) No figure of a build run is a ceiling, and each run's tokens are still written down. [c:18693a5fa5f7 | ROOT_GAMEPLAN_DECISIONS.md:6256 | - | doc 2026-11-24]
- (a reading, not a measurement) (by words) Claude's reading: nothing the agent program makes from here on may rest on the parked sandbox and thin-feed issues. [c:8e2301ab4793 | ROOT_GAMEPLAN_DECISIONS.md:6221 | Claude | doc 2026-11-24]
- (by words) Markets ccr-532eaea6-vgz20z (65f71a9) is brought in first on the session's own branch; the agent program's code goes on the session's own branch; nothing goes to the trunk without Greg's word. [c:982004f29e91 | ROOT_GAMEPLAN_DECISIONS.md:6079 | Greg | 2026-11-24]
- (by words) Builder run B2 had no sign-in, no network and no order. [c:0bb504b7abbd | ROOT_GAMEPLAN_DECISIONS.md:5970 | - | 2026-11-24]
- (by words) If an agent budget is hit, stop and tell Greg at once. [c:01c4d93b0c3f | ROOT_GAMEPLAN_DECISIONS.md:5866 | Greg | 2026-11-24]
- (by words) Greg: use the four agents, each with a declared budget, each run's model and tokens recorded. [c:fa73d75392c8 | ROOT_GAMEPLAN_DECISIONS.md:5865 | Greg | 2026-11-24]
- (by words) Each agent writes a line of notes after each step and commits and pushes each piece as it stands. [c:b1d3f654dc93 | NEXT_SESSION_HANDOFF_20261124AA.md:158 | - | doc 2026-11-24]
- (by words) A stopped agent is started again without asking. [c:1e6c977c5f15 | NEXT_SESSION_HANDOFF_20261124AA.md:158 | - | doc 2026-11-24]
- (by words) Greg's stop button kills agents, so every agent is to be briefed to read the notes and the state of git first. [c:6e666c6c72b1 | NEXT_SESSION_HANDOFF_20261124AA.md:157 | - | doc 2026-11-24]
- (by words) A stopped agent is always started again unless Greg says otherwise. [c:7fd30c6a899f | NEXT_SESSION_HANDOFF_20261124AA.md:105 | Greg | 2026-11-24]
- (by words) The agent_run.yml workflow starts the agent run only on Greg's go. [c:c09bd322efd9 | NEXT_SESSION_HANDOFF_20261124Y.md:63 | - | doc 2026-11-24]
- (by words) Codex's handoff says this pass is build only, with no checks, validation or tests on that branch. [c:5887fee4889f | NEXT_SESSION_HANDOFF_20261124Y.md:45 | Codex | doc 2026-11-24]
- (by words) An agent run's tokens are read from the notice the harness sends when it returns and are written to paper-trading-20261123/agent-runs.jsonl until stage 2 gives them a home. [c:afb5d695c08b | NEXT_SESSION_HANDOFF_20261124X.md:87 | - | doc 2026-11-24]
- (by words) Outputs of the agent program go to markets-data only: graph/ and experiments/, each with a MANIFEST.json entry. [c:feb6d9d84f3c | NEXT_SESSION_HANDOFF_20261124X.md:68 | - | doc 2026-11-24]
- (by words) The code of the agent program goes to Markets, on the session's own branch; the plan names tools/exp_dag.py. [c:6c857c33456d | NEXT_SESSION_HANDOFF_20261124X.md:66 | - | doc 2026-11-24]
- (by words) Deleting any file already saved still needs Greg's go, the aws-* agent files of stage 1 included. [c:c320b96733fd | NEXT_SESSION_HANDOFF_20261124X.md:61 | Greg | doc 2026-11-24]
- (by words) No paper run is made until all the steps of the agent program are finished. [c:3b7c98c48d57 | NEXT_SESSION_HANDOFF_20261124X.md:9 | Greg | 2026-11-24]
- (by words) Claude checks Codex's build and adjusts it only when Greg says Codex is done. [c:05eaea7812c7 | NEXT_SESSION_HANDOFF_20261124V.md:33 | - | doc 2026-11-24]
- (by words) The budget rule holds for agent runs too. [c:48b26c668689 | NEXT_SESSION_HANDOFF_20261123U.md:84 | Greg | doc 2026-11-23]
- (by words) If one of the four names is missing, tell Greg which one. [c:4b83f12bd3e1 | NEXT_SESSION_HANDOFF_20261123U.md:70 | - | doc 2026-11-23]
- (by words) First thing in a session, check that the four names are set, names only, never printing a value. [c:219fea4a5719 | NEXT_SESSION_HANDOFF_20261123U.md:69 | - | doc 2026-11-23]
- (by words) Every agent run gets a declared budget first. [c:c82c46cb6c8e | NEXT_SESSION_HANDOFF_20261123U.md:36 | - | doc 2026-11-23]
- (by words) Unchanged for both tasks: read-only, no code changes, no commits, launch HOLD, four trade days, gross only. [c:a4ab053edda3 | CODEX_PROMPT_AMENDMENTS_20261123.md:77 | Claude | doc 2026-11-23]
- (by words) Still in force: data in markets-data with MANIFEST.json entries, the four trade days through for_calculations(), and gross only. [c:64e2a700f297 | README_HANDOFF_20261123.md:65 | - | doc 2026-11-23]
- (by words) The updated auditor file has no AWS anywhere in it and is committed over b0e5546's version. [c:b6f8283226e7 | CODEX_PROMPT_AMENDMENTS_20261123.md:47 | Greg | 2026-11-23]
- (by words) Every agent run is recorded as an AgentRun entry in the graph with model, input tokens, output tokens, wall clock and outcome. [c:8a4854a2a9fa | CLAUDE_ARCH_PLAN_GRAPH_ENGINEERING_ADOPTION_20261123.md:47 | Claude | doc 2026-11-23]
- (by words) The four trade days through for_calculations() remain in force. [c:4f9c85d1caef | CLAUDE_ARCH_PLAN_GRAPH_ENGINEERING_ADOPTION_20261123.md:35 | Claude | doc 2026-11-23]
- (by words) The reviewer's grounding check (plan stage 4c) and the verifier's check register are the same mechanism: one implementation. [c:a2cf38d446d9 | CODEX_PROMPT_AMENDMENTS_20261123.md:32 | Greg | 2026-11-23]
- (by words) Claim lineage is the experiment DAG (stage 2); auditor findings are source-tagged claims. [c:84cbf8127165 | CODEX_PROMPT_AMENDMENTS_20261123.md:28 | Greg | 2026-11-23]
- (by words) There are four agents in total; no more. [c:36f26cea3295 | CODEX_PROMPT_AMENDMENTS_20261123.md:25 | Greg | 2026-11-23]
- (by words) The verifier's Phase 3 independent reviewer is reviewer.md, not a new agent. [c:fe7e337e2f38 | CODEX_PROMPT_AMENDMENTS_20261123.md:24 | Greg | 2026-11-23]
- (by words) Any deterministic checks the verifier later needs are built by the builder. [c:e518a6049c5e | CODEX_PROMPT_AMENDMENTS_20261123.md:24 | Greg | 2026-11-23]
- (by words) The audit goes to the auditor (Sonnet); independent review goes to the reviewer (Opus). [c:de0d8fc11ae7 | CODEX_PROMPT_AMENDMENTS_20261123.md:21 | Greg | 2026-11-23]
- (by words) The main session sends locating and inventory work (file:line, SHAs, receipts, PR contents, markets-data manifests) to the scout (Haiku) and passes its pointers on. [c:c83045bea9c9 | CODEX_PROMPT_AMENDMENTS_20261123.md:20 | Greg | 2026-11-23]

## WHERE THINGS STAND
- The reviewer was stopped again by Greg's message, since a message sent while agents run stops them. [c:18a714653c92 | ROOT_GAMEPLAN_DECISIONS.md:6274 | Greg | 2026-11-24]
- No further scout run is started. [c:e76056846789 | ROOT_GAMEPLAN_DECISIONS.md:6239 | - | doc 2026-11-24]
- With the locate run of 125,570, the scout has spent 458,390 tokens, plus what the stopped canary used. [c:e8da6cd8a70f | ROOT_GAMEPLAN_DECISIONS.md:6238 | - | doc 2026-11-24]
- The scout was started on handoffs V and U, with 174,430 of its 300,000 tokens left. [c:1213cac93df4 | ROOT_GAMEPLAN_DECISIONS.md:6236 | Claude | 2026-11-24]
- The scout's declared allowance was 300,000 tokens. [c:8da19e03438e | ROOT_GAMEPLAN_DECISIONS.md:6234 | Greg | doc 2026-11-24]
- The scout was started again; its canary, run 17, had been stopped by the first interrupt. [c:0a64c56ea6ec | ROOT_GAMEPLAN_DECISIONS.md:6232 | - | doc 2026-11-24]
- (a reading, not a measurement) Claude's reading is that a read of a document into claims is part of the build, for Greg to strike. [c:2e489dcdb714 | ROOT_GAMEPLAN_DECISIONS.md:6164 | Claude | doc 2026-11-24]
- The scout's and reviewer's budgets were not changed by Greg's words: scout 300,000, of which 174,430 was left before run 17; reviewer 250,000. [c:3382c4ebdf14 | ROOT_GAMEPLAN_DECISIONS.md:6125 | - | 2026-11-24]
- The agent types scout, builder and reviewer appeared later in the session. [c:9a6800e59ad6 | ROOT_GAMEPLAN_DECISIONS.md:6111 | - | 2026-11-24]
- Scout run 14 used 125,570 tokens against the 80,000 cap Claude gave it. [c:3810affaf997 | ROOT_GAMEPLAN_DECISIONS.md:6110 | - | 2026-11-24]
- Agent budgets left at the close: builder 102,225 of 300,000; reviewer 187,551 of 250,000. [c:02efca8f7435 | ROOT_GAMEPLAN_DECISIONS.md:6045 | - | 2026-11-24 | also NEXT_SESSION_HANDOFF_20261124X.md:86 (c:aa8790f10aca) "Agent budgets left from the twentieth session: builder 102,225 of 300,000 tokens and reviewer 187,551 of 250,000 tokens."]
- Builder total spent is 197,775 of the 300,000 declared. [c:6d6e87c9dcb3 | ROOT_GAMEPLAN_DECISIONS.md:6000 | - | 2026-11-24]
- Reviewer (agent run 13, Opus), capped by Claude at 100,000 of the 250,000, spent 62,449. [c:094877c4c091 | ROOT_GAMEPLAN_DECISIONS.md:6000 | - | 2026-11-24]
- Agent budget left at the start of the twentieth session: builder 300,000 tokens, reviewer 250,000. [c:e055eab4c616 | ROOT_GAMEPLAN_DECISIONS.md:5866 | Greg | 2026-11-24]
- The true spend of a reviewer was 3 to 5 million tokens across all calls. [c:b764bb60f442 | NEXT_SESSION_HANDOFF_20261124Z.md:62 | - | doc 2026-11-24]
- No scout budget was declared in the twentieth session. [c:774995c30544 | NEXT_SESSION_HANDOFF_20261124X.md:86 | - | doc 2026-11-24]
- The agent types scout, builder and reviewer were not available at the start of the twentieth session. [c:870678997046 | NEXT_SESSION_HANDOFF_20261124X.md:43 | - | doc 2026-11-24]
- When handoff X was written, stage 4b (filling the graph: calc outputs and manifests with no model, the scout turning the handoffs, kickoffs and research notes into claims tied to their source, then merging names that mean one thing) was not built. [c:c572fe12bc4f | NEXT_SESSION_HANDOFF_20261124X.md:30 | - | 2026-11-24]
- The agent types builder, reviewer and scout were not available at the start of the session. [c:5ad3e41eb3a1 | NEXT_SESSION_HANDOFF_20261124W.md:133 | - | doc 2026-11-24]
- The reviewer on the order path spent 62,449. [c:a4f055c06dac | NEXT_SESSION_HANDOFF_20261124W.md:131 | - | doc 2026-11-24]
- Left: builder 102,225 and reviewer 187,551. [c:86c751ee3877 | NEXT_SESSION_HANDOFF_20261124W.md:131 | - | doc 2026-11-24]
- The reviewer on the code is declared at 250,000, and the total declared is 1,200,000 in all. [c:39cc464fc1c6 | NEXT_SESSION_HANDOFF_20261124V.md:130 | - | doc 2026-11-24]
- The builder budget of 600,000 was split by Claude into two runs of 300,000. [c:284627e272b3 | NEXT_SESSION_HANDOFF_20261124V.md:129 | - | doc 2026-11-24]
- (a later claim says otherwise: c:16d38cf66dd7, c:a6c5bd84d03c) When handoff X was written, stage 4c (the grounding check: the reviewer checks a claim against the graph and says what evidence is missing) was not built; the reviewer's definition already names it. [c:6efbbd110e2d | NEXT_SESSION_HANDOFF_20261124X.md:31 | - | 2026-11-24]
- (by words) The same run closed what the reviewer's second read found. [c:09b7e3ea54c0 | ROOT_GAMEPLAN_DECISIONS.md:7168 | builder agent | doc 2026-11-24]
- (by words) The builder said the close path was never run, and run 86 reads the fixes. [c:ddf920c6f0e4 | ROOT_GAMEPLAN_DECISIONS.md:7151 | builder agent | doc 2026-11-24]
- (by words) The reviewer found that the wait for a decider counted against the run's clock. [c:fea654b54ffa | ROOT_GAMEPLAN_DECISIONS.md:7147 | reviewer agent | doc 2026-11-24]
- (by words) The reviewer also found that a close by answer ended the rule's own research idea. [c:a343c038370e | ROOT_GAMEPLAN_DECISIONS.md:7147 | reviewer agent | doc 2026-11-24]
- (by words) With answers or a decider on it, the reviewer found that a malformed answer could stop a run. [c:37a712061ff6 | ROOT_GAMEPLAN_DECISIONS.md:7146 | reviewer agent | doc 2026-11-24]
- (by words) The idea does help with the deciders at the tick, where a live agent costs seconds and tokens at each of about 217 opening signals in a half hour. [c:57e4d43ec3db | ROOT_GAMEPLAN_DECISIONS.md:7134 | Claude | doc 2026-11-24]
- (by words) The test gave a fresh agent only that text and 15 things a new session must know. [c:6189e9c8f74d | ROOT_GAMEPLAN_DECISIONS.md:7117 | Claude | doc 2026-11-24]

## PLANNED, NOT DONE
- The run with orders starts when builder run B2's code has been checked and the reviewer has looked at the order path. [c:05133ffe2818 | ROOT_GAMEPLAN_DECISIONS.md:5990 | - | 2026-11-24]
- The canary waits for the reviewer to look at the order path, capped at 100,000 of its 250,000 tokens. [c:3b70a5c577bc | ROOT_GAMEPLAN_DECISIONS.md:5981 | Claude | 2026-11-24]
- Step 0: have the scout locate what stage 4b and stage 6 read: the calc outputs and manifests, the handoff and kickoff files, the dipole events' stored layers, and the Granite receipts for stage 8. [c:a8bfbaed4715 | NEXT_SESSION_HANDOFF_20261124X.md:46 | - | doc 2026-11-24]
- Step 0: bring Markets ccr-532eaea6-vgz20z (65f71a9) onto the session's own branch first, which is what makes the agent types scout, builder and reviewer available. [c:5cb572b3c0a5 | NEXT_SESSION_HANDOFF_20261124X.md:42 | - | doc 2026-11-24]
- The builder's hand-back points that are Greg's are to be put to him; they are not yet put. [c:6fd62385195e | NEXT_SESSION_HANDOFF_20261124V.md:99 | - | doc 2026-11-24]
- Reviewer on Opus takes plans touching core Frankie paths, repeated failures, final diffs and the grounding check. [c:e938eb76b621 | README_HANDOFF_20261123.md:34 | Claude | doc 2026-11-23]
- Stage 1: three agents. Scout on Haiku finds things and extracts findings for the graph; Builder on Sonnet implements a settled plan, diff first. [c:6e9c22c87b26 | README_HANDOFF_20261123.md:33 | Claude | doc 2026-11-23]
- (by words) The packet passes all of the data through, whole for a written decider and as text within the token budget for a live agent, the two lines first. [c:8ec19ecdb29e | ROOT_GAMEPLAN_DECISIONS.md:7192 | Claude | doc 2026-11-24]
- (by words) A first version of the decider is to be written by an agent, each line naming the claim it rests on, and shown only the packet's layout from a different stretch of tape. [c:a60bbe581630 | ROOT_GAMEPLAN_DECISIONS.md:7141 | Claude | doc 2026-11-24]
- (by words) An agent can write the decision procedure once between runs, and the program then answers at every signal with no model call. [c:253fe6f5b6bd | ROOT_GAMEPLAN_DECISIONS.md:7136 | Claude | doc 2026-11-24]
- (by words) The same 15 questions are put to a fresh agent again after the fix. [c:b55822d7db6e | ROOT_GAMEPLAN_DECISIONS.md:7128 | Claude | doc 2026-11-24]
- (by words) The context builder is being fixed (agent run 80) to give each section a share of the budget. [c:7a3523bbf3ec | ROOT_GAMEPLAN_DECISIONS.md:7126 | Claude | doc 2026-11-24]

## OPEN, NOT ANSWERED
- The builder's points a to d are an open item to put to Greg. [c:cfa6766ea39a | NEXT_SESSION_HANDOFF_20261124V.md:135 | - | doc 2026-11-24]

## SLIPS, SO THEY ARE NOT MADE AGAIN
- The builder's definition says to show a diff and wait and never to run against market data, so a brief has to say which of those are lifted and why, or the builder stalls. [c:cf8054d9b02c | NEXT_SESSION_HANDOFF_20261124X.md:89 | - | doc 2026-11-24]

## WORDS AND WHAT THEY MEAN
- The scout runs on Haiku to read and locate, and the builder runs on Sonnet to write code from a settled plan. [c:ccc9eaf2f036 | NEXT_SESSION_HANDOFF_20261123U.md:33 | - | doc 2026-11-23]
- The reviewer runs on Opus to check plans and final changes. [c:e6ed04a03f3f | NEXT_SESSION_HANDOFF_20261123U.md:33 | - | doc 2026-11-23]

## NOT IN THIS TEXT
- 0 claims are not shown for want of budget. A larger budget or a task brings them.
- 59 claims are shown only because their own text holds the task's words (marked "by words"); the named things do not reach them.
- 2587 claims are about things the task does not name (not reached in 1 hop(s)).
- 238 claims have something against them (61 with a later claim that says otherwise, 181 parked as tastytrade platform issues). Nothing is removed: each is marked and called last, so it is the first to fall under the budget; a larger budget shows it. 531 more only name the tastytrade platform and are marked.
- 1 claims are folded into a line that carries the same words from another file (cited there).
- 97 documents (14301 lines) have not been read into claims; 1 were read at an earlier wording and have changed since. `python3 -m tools.kgraph.extract coverage` lists them.
  - ROOT_GAMEPLAN_DECISIONS.md: read to line 6152 of 6234; the lines after are not in this text
- 30 claims a reader returned were not believed as they are; they are kept as Task lines. By reason: 13 the quote is not on those lines word for word (whole words, in a row); 9 the quote is not on those lines word for word; 6 no quote, or a quote of fewer than 4 words; 2 no quote, or a quote of fewer than 6 words.
- 82 checks on record; 53 of them ask for evidence (decision "revise"). By decision: 29 no decision, 53 revise. (`python3 -m tools.kgraph.grounding all`).
