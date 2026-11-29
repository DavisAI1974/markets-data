# Reviewer run 376 (Opus): ticket 45, reader two, tickets 01, 02, 03, 04, 06, 26, 32, 38, 43, 25, 37

Read-only. No check file, no pytest, nothing through the engine or the tape. Nothing put back, so no `git checkout -- .` was needed.

## How it was read (applies to every ticket)
- Repositories: Markets `/home/user/Markets`, branch tip `origin/ccr-57e9d43c-rwvpjl` = `eec56b1`. The checkout's own HEAD is `080e5d3`, which is not the tip, so every grep of Markets was made at the tip with `git grep <pattern> origin/ccr-57e9d43c-rwvpjl`, and the line numbers below are the tip's. markets-data `/home/user/rec/markets-data` HEAD `fb92152e`. Platform `/home/user/paper-trading-platform` HEAD `de2d342` (branch ccr-57e9d43c-rwvpjl).
- Each commit id: `git cat-file -e <id>^{commit}` in all three repos, then `git show -s --format='%h %cI %s'` and the last line of `--stat`. For a Markets id: `git merge-base --is-ancestor <id> origin/ccr-57e9d43c-rwvpjl`. For the other two: ancestor of HEAD.
- `auditor_called`: I TRIED to run it (`cd /home/user/Markets && python3 -m tools.kgraph.auditor_called --data /home/user/rec/markets-data --ticket NN` for all eleven tickets), and the session's permission classifier REFUSED the call. I did not try any other way round it. So for every ticket below, the exit code and last line were NOT measured by this read. Each ticket's "exited 0" is the ticket file's own words.
- Check counts are not run again. Each one is given with the commit and the run the ticket file names.
- Earlier reviewers' reports were not opened, before or after the findings.

## Ticket 01
(1) What is missing: "NO CLAIM MADE TODAY WAS CHALLENGED BY ANYONE BUT ITS PROPOSER. The first written decider's four conditions, and its five inferences, were written by one agent and read by no independent reviewer. The loop's proposer hands in a change with the claims it rests on, and nothing challenges it before its trial."
Shown done by: "every claim made this session (the first decider's four conditions and five inferences, then each later proposal) has an independent challenge on record in the graph"
(2) In git (markets-data, each an ancestor of HEAD):
- e4b93df5 2026-11-29T05:17 "the agent runs through 305 and the current versions re..."
- cc4c9a36 2026-11-29T05:53 "the ten claims of the first written decider registered": Claim.jsonl +10, Artifact +10, Source +13, SUPPORTS +34, PRODUCED +20, MENTIONS +10, as the ticket says.
- 5cf761e2 2026-11-29T06:00 "the ten independent challenges of reviewer run 307": Evaluation.jsonl +10, EVALUATES +10.
At HEAD:
- Each of the ten ids `claim:reg-70bed7b1dcb9 ... -1181790d9124` has 1 line in graph/nodes/Claim.jsonl.
- Evaluation.jsonl: 10 lines carry 'independent challenge v1'.
- `"saw_proposer_reasoning": false` occurs 20 times and `true` 0 times (grep -o).
- AgentRun.jsonl: id run:0119 has 6 lines, id run:0307 has 2.
- claims-20261124/decider_v1/ holds 10 claim files, and challenges-run-0307/ holds 20 files.
(3) Pieces:
- "four conditions and five inferences": condition-1..4, inference-1, -2, -3, -4a, -4b, -4c (ten files; the file explains the sixth). Each is registered (cc4c9a36).
- "independent challenge on record in the graph": 10 Evaluation nodes (5cf761e2). Whether the challenger is someone other than the proposer: run:0307 against run:0119, two AgentRun ids. The file itself says the code cannot hold that the same agent is not behind two run numbers.
- "then each later proposal": the file's own words, "there is none yet. The loop has never run".
(4) Rules:
- No made-up data: the claims are the decider's real conditions.
- After-the-fact: the brief withholds the proposer's side (see 03).
- No breach found in what was read.
(5) THE TICKET FILE ITSELF SAYS A PIECE IS NOT DONE: "then each later proposal" ("there is none yet").

## Ticket 02
(1) What is missing: "NO CLAIM IS REGISTERED BEFORE ITS OUTCOME IS SEEN. The contract asks for: the hypothesis, the exact claim, its scope, its mechanism, its alternative explanations, its falsifiers written beforehand, the code commit and the data hashes. The graph's layout has these fields; nothing fills them. A proposal today carries a one-sentence hypothesis and a list of claim ids."
Shown done by: "a claim is registered as a node of the graph with the contract's fields (hypothesis, exact claim, scope, mechanism, alternatives, falsifiers written beforehand, code commit, hashes, outcome not yet seen), before any trial; one command shows it"
(2) In git (Markets): every id exists and is an ancestor of the tip.
- 071777f, 3a6ac09 (2026-11-24, defend.py and its checks)
- 9ca6a48 ("UNFINISHED, STOPPED BY HIS STOP"), ef55c31 ("UNFINISHED")
- 68d65a6, c832307, dc44b3a, 7e27239, de1b3e0
- b12d8ef and 931b2b3 (merges)
- 5a5b4df, 55abdea, 7fe4a97 (2026-11-29)
- 10d2185 (merge)
- markets-data cc4c9a36, as under 01.
At the tip:
- `tools/kgraph/defend.py:884`: verbs register, challenge-brief, challenge, show, undefended, check, unchecked, withdraw-link, conflicts, disposition.
- `defend.py:799`: `def show(store, claim_id, run=None)`.
- Counts as the file gives them: test_defend.py 88 passed and test_outcome.py 20 passed, the main session's own run on Markets 10d2185. Under ticket 04 the file says the test_outcome figure was of the graph before the registration, and that 88 also ran on the graph as it stands (06:28 UTC).
(3) Pieces:
- "registered as a node with the contract's fields": cc4c9a36, the 10 Claim lines. I did not open the field set inside each Claim line (the lines are long); the field list is the ticket's.
- "before any trial": the file's own words, "no trial of this decider has been run on the tape".
- "outcome not yet seen": the file's own words, "Each of the ten says of itself 'registered after an outcome was seen'". So the contract's field holds the value "seen", not "not yet seen".
- "one command shows it": defend.py:884 and :799.
(4) Rules: nothing replaced, only added. cc4c9a36 is "lines only added" by the ticket. Its stat shows MANIFEST.json 18 deletions, which is the manifest's own rewrite.
(5) THE TICKET FILE ITSELF SAYS A PIECE IS NOT DONE: "outcome not yet seen" (each of the ten is registered as after an outcome was seen).

## Ticket 03
(1) What is missing: "NO COMPETING EXPLANATION, NO FALSIFIER, NO DISTINGUISHING OBSERVATION is asked of anyone. The plan asks the reviewer for at least one of each, \"without feeding it the proponent's conclusions first\"."
Shown done by: "the reviewer's brief holds the claim and the admissible evidence and not the proposer's reasoning; the reviewer's challenge (a competing explanation, a falsifier, the observation that tells them apart) is an Evaluation node naming its rubric"
(2) In git: the same Markets ids as 02 (all present), and markets-data 5cf761e2.
- `defend.py:108`: `RUBRIC = ("independent challenge v1: ...`.
- `defend.py:765-766`: saw_proposer_reasoning must be a bool.
- `defend.py:738`: a refused challenge-brief is retained.
- The sealed briefs are kept: challenges-run-0307/, 20 files.
(3) Pieces:
- "brief holds the claim and admissible evidence and not the proposer's reasoning": the briefs are kept in git. I did not read their contents. The file says none gives mechanism, alternatives, falsifiers or what was seen.
- "Evaluation node naming its rubric": 10 lines with the rubric (5cf761e2).
- "competing explanation, falsifier, distinguishing observation": the schema field list at defend.py:58 and :126. The values inside the 10 nodes were not opened.
- The file's own words: "WHAT CODE CANNOT HOLD: that the reviewer did not open what it was told not to".
(4) Rules: after-the-fact kept out of what a decider reads. Here the challenger's brief withholds the proposer's side. No breach found.
(5) EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT

## Ticket 04
(1) What is missing: "NOTHING KEEPS THE OUTCOME FROM THE CHALLENGER until the challenge is on record. Built today: the proposer is handed the last trial's after-the-fact record; no rule says who may see it when."
Shown done by: "the code hands the after-the-fact record to a challenger only once the challenge is on record, and a check proves it"
(2) In git (Markets): all present and ancestors of the tip.
- 2026-11-24: eb66c37, 82e32cd, 821c2a0, 17869d4, e9e052f
- 2026-11-29: ea885fb, 734d2dc (merge), 4f37c17, b465e17, 11dfcbe, c602730, 23444fd
- markets-data: d6660465, a0609d36, b277642d, all present.
At the tip:
- `tools/kgraph/outcome.py:69` `may_see_outcome(store, claim_id, run=None)`. With a reviewer run it returns true only on `own_current_challenge`. With no run it returns true when ANY current challenge is on record.
- `outcome.py:134` `def release(...)`, with :159 and :210 going through may_see_outcome.
- `tools/decider/afterwards.py:333,335`: --rests-on-none and --claim need --run.
- `afterwards.py:338` calls `may_see_outcome(store, cid, a.run)`, which is the reading run, as point 1 of run 287 says.
- `tools/ratchet/file_proposer.py:114-117,129,131,141`: a trial with no rests, or only unregistered rests, is held with its reason. This is the ruling.
- `file_proposer.py:122` calls `may_see_outcome(store, cid)` with NO run.
- The counts the file gives: the main session's own run on Markets 23444fd with markets-data b277642d: test_defend.py 88, test_outcome.py 20, test_decider_loop.py 30.
(3) Pieces:
- "hands the after-the-fact record to a challenger only once the challenge is on record": outcome.py:69-87 and afterwards.py:338.
- "a check proves it": the counts above, as the file gives them on 23444fd.
- The proposer's channel, file_proposer.py:122, uses the no-run branch. That shows the proposer a trial once any independent challenge is on record. This is not the challenger's channel, so it is outside the done-line's words.
- The file's own words: "WHAT CODE CANNOT HOLD: ... whether a trial is held rests on the proposer's own `rests_on`; `--rests-on-none` rests on the caller's word".
(4) Rules: after-the-fact kept out of what a decider reads. The channels read go through may_see_outcome. No breach found in the lines read.
(5) EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT

## Ticket 06
(1) What is missing: "NO ADVERSE EVIDENCE IS ON RECORD. The graph has no CONTRADICTS link at all; a refutation is to be kept beside the claim it refutes, both standing."
Shown done by: "evidence against a claim is a CONTRADICTS link in the graph, both standing; the session text shows open conflicts"
(2) In git (Markets, all present and ancestors of the tip):
- 3f77478, fab6f02, 2204af7, cf8afaa (ticket 05)
- 699aeec [13], e3c5429 [18], ab93da8 [14], 8186495 [15]
- 2a9d590, dfaf5f0, d51857c, a20374e, b7c86be
- markets-data e7aa593e and ad208ee9 present.
THE SEVEN IDS THE FILE CORRECTS DO NOT EXIST in any of the three repos: a2bc0ef, a3f1c42, cb1e9d7, f60da84, 09c8d12, 5b7e2a9, d83b1c6. The file itself says so in its "CORRECTED" section.
At the tip:
- `tools/kgraph/verify.py:253` writes `link("CONTRADICTS", ...)`.
- `verify.py:321-324` lists the live CONTRADICTS edges.
- `verify.py:339-354` `open_conflicts_lines`.
- `context.py:409` puts it in the session text.
- `defend.py:85`: an objection writes no link.
- Check names in tests/agent_program/test_verify.py at :438, :478, :553, :562, :588.
- Count as the file gives it: 50 passed in 1086.33s, the main session's run on Markets b7c86be with markets-data ad208ee9.
- Real graph at HEAD: no `CONTRADICTS.jsonl` in graph/edges (the edge files listed are DEPENDS_ON, DERIVED_FROM, EVALUATES, FILLS, MEMBER_OF, MENTIONS, PINNED_AT, PLACED_BY, PRODUCED, RESOLVED_TO, SUPERSEDES, SUPPORTS).
(3) Pieces:
- "CONTRADICTS link, both standing": verify.py:253 plus the check at test_verify.py:438. On the real graph, none exists. The file's own words: "the REAL graph holds no CONTRADICTS link yet ... his go, ticket 40". The check's seen case is a real line with the named thing changed.
- "session text shows open conflicts": context.py:409 and verify.py:339-354.
- What builder 327 names as open stands, in the file's words: an after-the-fact root under another name is not caught. That is verify.py:55, which matches by name only.
(4) Rules:
- Capped: `verify.py:345-353` caps the open conflicts at CONFLICT_SHARE of the budget, and `:352-353` prints how many are not shown and the command that lists all of them. This is budgeted graph context (allowed, Greg 2026-11-23), and each cut item stays in the graph.
- Made-up data: the seen cases are changed real lines, by the file.
(5) EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT. The real graph holds no CONTRADICTS link, and the file itself says so; the done-line's words do not ask for one on the real graph.

## Ticket 26
(1) What is missing: "NO OPEN CONFLICTS in the session context (the plan asks for them): there is no CONTRADICTS link to show."
Shown done by: "the session text has a section of open conflicts that shows a CONTRADICTS link when one exists"
(2) In git:
- Markets 8186495 [15] ("OPEN CONFLICTS in th...", 4 files) and b7c86be: present and ancestors of the tip.
- markets-data ad208ee9: present.
- `verify.py:342` is the "OPEN CONFLICTS:" heading.
- `:344` "- No open conflict is on record."
- `:324` iterates `store.edges("CONTRADICTS")`.
- `context.py:409`.
- Checks at test_verify.py :553, :562, :588.
(3) Pieces:
- "section of open conflicts in the session text": context.py:409.
- "shows a CONTRADICTS link when one exists": verify.py:321-353 plus test_verify.py:562, whose count is as given under 06.
- The file's own words: on the real graph the section says none is on record.
(4) Rules: the 8 per cent cap, as under 06. The count not shown is printed (verify.py:352-353).
(5) EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT

## Ticket 32
(1) What is missing: "The session start from the graph does not hold yet; the short page beside it is not written or tested."
Shown done by: "the short page written fresh beside the graph by task; a fresh agent answers the 15 questions from the pair; each miss named"
(2) In git:
- Markets ids, all present and ancestors of the tip: 64b07f5 (merge), 5ec9370, 9ace2ee, db57fa7, d4dd3b4, af8a8de, fbe40a3.
- markets-data 1e810897 and 82bb4832: present.
- e4b93df5: present (under 01).
- `tools/kgraph/short_page.py`: :97 where_things_are, :151 standing_rules, :197 needs_his_go ("Still on Greg's go" at :204), :47 uncommitted changes, :249 main with --data, --markets and --platform required (:251-253).
- tests/agent_program/test_short_page.py at the tip has 20 `def test_` lines. The file says 20 passed, the main session's own run "on the tip" (it names fbe40a3 as the tip).
- Files in markets-data, all tracked: QUESTIONS_32_SESSION_START_20261129.md (6,020 B); SHORT_PAGE_TEST1 (14,818), GRAPH_TEXT_TEST1 (23,928), SHORT_PAGE_TEST2 (20,219) and GRAPH_TEXT_TEST2 (23,935). Those byte counts are the same as the ticket's character counts.
- The scout answers of runs 296 and 301: tracked.
(3) Pieces:
- "the short page written fresh": short_page.py at the tip.
- "beside the graph by task": the GRAPH_TEXT files, with the task words recorded in the file.
- "a fresh agent answers the 15 questions from the pair": scouts 296 and 301 (16 questions; the file explains 16 against 15). That they read only the two files is from the auditors' rows, which I did not read.
- "each miss named": the per-question lists are in the ticket file.
- The file's own words: "WHAT THE BOX DOES NOT SAY: that a session can start from the pair alone. Six of the sixteen are not in it and four are there in part".
(4) Rules: no rule bullet is cut. The file says the page gives the lead and the first sentence, not the whole bullet, by the main session's choice. That is a stated cut, with a pointer to the CLAUDE.md line. Nothing averaged.
(5) EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT. The file says six of sixteen are not carried; the done-line asks that the misses be named, which they are.

## Ticket 38
(1) What is missing: "The packet with every data layer (ROOT's stored planes, the whole state beside the brief, the after-the-fact file): stopped mid-work twice; pushed unfinished."
Shown done by (box 1): "the packet holds every layer known at the moment, the whole state beside the brief, the after-the-fact file; its checks on real records"
Shown done by (box 2): "ADDED on Greg's word, 2026-11-24 (\"We should compare that against the excel daily sheets or just one day. They should have same columns on each day\"): the four trade days' Excel daily sheets are compared with each other (same columns on each day, every difference named), and for one trade day (2023-10-02) every column of its sheet is placed in exactly one of: the packet at the signal's moment, the after-the-fact file, or not placed with the reason. A check on the real workbook holds it, so a column added later fails until someone places it."
(2) In git:
- Markets ids, all present and ancestors of the tip: e55da89, 1992e8e, 4706fef, 2ac873f, 73ccaa7, 522c1e3, 3336512, 6d8a1d9, 793c5af, 49c52d2, 7d39dd5, 19bbb9e, 9c5f88e, 547e59b2 (as 547e59b, 2026-11-24), 1b7365e (merge), 2bd0594, b266cd9 (b266cd9's subject is "ticket 14: a rejected program answer...").
- markets-data f17a096a and 89d13de8: present.
- `tools/kgraph/known_at.py:20`: SOURCE_COMMIT = f17a096a...
- `known_at.py:156-157`: research-trace-first-steps strict=True (reviewer point F1).
- `tools/decider/serve.py:240-244`: afterwards_root_of, `<mailbox>-afterwards` beside the mailbox.
- `serve.py:494`: --afterwards-root.
- Checks: test_decider.py :585 (afterwards beside, reaching no decider), :977, :1154; test_live_platform.py :221 (same columns on the four days) and :235 (every column of 2023-10-02 placed in one of three).
- KNOWN_AT_TABLE_38_20261129.json is tracked (39,495 B).
- Counts as the file gives them: Markets b266cd9 with markets-data 89d13de8 and the planes present: test_decider.py 50 in eight slices, test_known_at.py 9, test_live_platform.py 9. The main session's own run.
(3) Pieces:
- "every layer known at the moment": known_at.py, 63 layers through the table (the count is the file's). The trade day window is in afterwards.py:98's docstring ("18:00 ET the evening before to 17:00 ET"). A grep of signal_packet.py and known_at.py for the 18:00 window found no line, so where the packet applies the window was not located by this read.
- "whole state beside the brief": state.json, layers.json and planes_since.json are by the file. Not grepped.
- "the after-the-fact file": serve.py:240-244 and the check at test_decider.py:585.
- "its checks on real records": the counts above.
- Box 2 "same columns ... every difference named": test_live_platform.py:221.
- Box 2 "placed in exactly one of ... or not placed with the reason": test_live_platform.py:235. The file gives "the program's own trades" as the third place. The done-line's third place is "not placed with the reason".
- The file's own words: "WHAT THE BOX DOES NOT SAY: a first question's folder is large (263 MB ...); rows sections D and E and the order of step b against end z in research_threads.py were not read by the one read; the two crypto and ng columns that are values of the 20-second line are his question on the sheet; what a live decider opens outside its mailbox is not held by code".
(4) Rules:
- No data layer dropped: the ten-column read is gone, by the file. Not measured by this read.
- After-the-fact kept out: serve.py:240-244 plus the check at :585.
- Trade day: afterwards.py:98.
- Four trade days only: by the file ("Only the four trade days"). The grep for `for_calculations` in tools/decider/*.py and known_at.py found no line; the gate was not located by this read.
(5) EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT. Not located by this read: the line where the packet applies the 18:00 ET window, and the four-trade-day gate.

## Ticket 43
(1) What is missing: "Nothing starts the live graph follower when a run starts."
Shown done by: "the live graph follower starts by itself when a run starts"
(2) In git:
- Platform ids, all present and ancestors of HEAD de2d342: 0b0d7c7, c0d4172, 6c9792b, 0fe6057, 4a20b3d, de2d342. Each subject begins "PROPOSED, NOT YET READ BY THE REVIEWER".
- `paper_platform/journal_publication.py:23-32`: follower_command and launch_follower (Popen, start_new_session=True).
- `journal_publication.py:144`: `_start_follower`.
- `.github/workflows/purchased_mbo_paper.yml:96-200`: the steps check inputs, check out the Markets follower code and the graph data, and wait. No step runs `tools.kgraph.live follow`; `:255` passes --graph-follower and --graph-data to paper_platform.run.
- paper_platform/test_follower.py: 6 `def test_` lines.
- markets-data e7d61d1d 04:16:51 "Paper start through journal sequence 0" and e9b4136a 04:21:53 "Paper final through journal sequence 2182": both present, NOT ancestors of HEAD (on remotes/origin/paper-runs/7be0085aaafd44478039048fdbc87512).
- receipt.json at e9b4136a, lines 680-699: "graph_follower": started true, pid 2533, time 2026-11-29T04:16:52.631139+00:00, the command `python3 -m tools.kgraph.live follow --data ... --run 7be0085a... --watch --fetch --platform ...`.
- events.jsonl at e9b4136a has 2,183 lines (the file: 2,183 events).
- 110dbf95 is present.
- 2b6ddcec (the follower's commit on branch graph-follow/7be0085a...) DOES NOT EXIST in /home/user/rec/markets-data or /home/user/markets-data, and no branch matching *graph-follow* is in either.
(3) Pieces:
- "starts by itself": journal_publication.py:144 plus the receipt at e9b4136a:680-699, with no workflow step starting it.
- "when a run starts": the receipt's time 04:16:52.63, against the first publication e7d61d1d at 04:16:51.
- What the follower wrote (2b6ddcec, 923 Order and 902 Fill nodes) is not one of the done-line's pieces. NO EVIDENCE FOUND IN GIT here for 2b6ddcec (searched: cat-file in both markets-data checkouts and `branch -a --list '*graph-follow*'`).
- The file's own words: "NOT READ: the follower's log"; "NOT DONE BY THIS TICKET: the follower's graph is NOT in the real graph".
(4) Rules: nothing replaced, only added (the follower writes to its own branch). No breach found in what was read.
(5) EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT. Its supporting record 2b6ddcec was not found in either local markets-data.

## Ticket 25
(1) What is missing: "NO ARTIFACT NODES AND NO METRIC NODES. The paper's invariant: every artifact has an authoring run and a version. The plan's session context is to include \"the current artifact versions\". The graph holds neither kind of node, so it cannot say where things are now. This is the cause of the wrong-branch answer in both tests, and it was in the plan all along."
Shown done by: "plans, control files, decider programs, rule files and each repository's branch and head are Artifact nodes with authoring run and version; measured figures are Metric nodes; the session text shows current versions"
(2) In git:
- Markets ids, all present and ancestors of the tip: b245ee3, 6de2e47, 74006f2 (merge), 3f03d0e, 11cc642, 09bcffe (merge), 5a7c3dd.
- markets-data a83fd9bc ("ticket 25: artifact and metric nodes written into the r...", 2,117 insertions) and 4c03e5eb: present.
- At a83fd9bc~1, graph/nodes/Artifact.jsonl does not exist.
- At 4c03e5eb: Artifact.jsonl 232 lines and Metric.jsonl 1,543 lines. The file says 226 artifacts plus 4 branch artifacts = 230; I did not establish what the 2 more lines are.
- At HEAD: Artifact 407 lines and Metric 2,215 (later loads).
- `tools/kgraph/ingest_artifacts.py:174` authorship, with :184 the field basis and :192 the builder's outcome text.
- `context.py:406-407`: CURRENT VERSIONS in the fixed head.
- Count as the file gives it: test_ingest_artifacts.py 30 passed, builder run 234's own run "before its last merge". No count by the main session on the tip is given in the file.
(3) Pieces:
- Artifact nodes with authoring run and version: a83fd9bc and 4c03e5eb, plus ingest_artifacts.py:174.
- Metric nodes: 1,543 lines at 4c03e5eb.
- The session text shows current versions: context.py:406-407.
- The file's own words: the authoring basis "main session's commits 122, outside the agent runs 94". By its build notes, the builder said the "main session" step over-claims, and the file states the authorship rule was changed (5a7c3dd).
(4) Rules: nothing averaged. In CURRENT VERSIONS the block is "held to a tenth or saying it is not" (11cc642), which is budgeted context. No breach found.
(5) EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT

## Ticket 37
(1) What is missing: "Rule versions are not nodes of the experiment record for the own platform (the plan: each rule edit a commit, each version a node there); they are in the graph only."
Shown done by: "each platform rule version is a node of the experiment record as well as of the graph"
(2) In git:
- Markets 60489fd, 80d784c, e12d2d1: present and ancestors of the tip.
- markets-data f9c4212a: present.
- Platform 1757145 and 95400eb: ancestors of HEAD.
- Platform afcf107, 4142f97, 7e506e5, 0d6226e, 13ddfa9: present, not ancestors of HEAD (another branch).
- `tools/kgraph/rule_versions.py:38` RULE_FILES are the old runner's two; `:41` OWN_RULES_DIR = paper_platform/rules; `:73` and `:102` key `rule-version:<commit>`.
- experiments/trials.jsonl at HEAD: exactly 7 `rule-version:` keys, one each (afcf107, 4142f97, 7e506e5, 0d6226e, 13ddfa9, 1757145, 95400eb).
- graph/nodes/Entity.jsonl: 60 lines with entity_kind "rule version", whose commits are 1757145 (28), 95400eb (2), 562b6f3 (17), 74b1f22 (13).
- Neither 562b6f3 nor 74b1f22 has a `rule-version:` key. Both are run commits of the old runner: 562b6f3 touches tasty/paper/close_out.py, and 74b1f22 touches no rule file.
- The record's rule-version:13ddfa9 line links exp-1c51cc953e8b, which is the trial named in `rulever:CL05@74b1f22345`'s attrs.
(3) Pieces:
- "a node of the experiment record": the 7 keys.
- "as well as of the graph": for the own platform, 1757145 and 95400eb are on both sides (30 entities, which matches the file's "30 own-platform rule entities tied").
- For the old runner, the graph's 30 entities are named by run commit (562b6f3, 74b1f22), and the record's five are by rule-file commit. They meet through the trial link (13ddfa9 to exp-1c51cc953e8b).
- No graph entity is named at afcf107, 4142f97, 7e506e5, 0d6226e or 13ddfa9.
(4) Rules: nothing replaced, only added (f9c4212a: 10 insertions, 7 deletions, the deletions not opened). No breach found.
(5) EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT, for the own platform's two rule versions. The old runner's five record versions have no graph entity at their own commit; see the speculation below.

## Speculation (labelled; not findings)
- 37: the done-line's "each platform rule version" may mean the own platform only (the "What is missing" line says "for the own platform"). On that reading, the old runner's naming by run commit is outside it. On a reading that covers the old runner too, the graph's rule versions at 562b6f3 and 74b1f22 are a different identity from the record's at 13ddfa9.
- 04: file_proposer.py:122 calling may_see_outcome without a run may be intended (the proposer is not a challenger). If a proposer ever also challenges, the no-run branch would not apply the own-challenge test.
- 25: the 232 against 230 Artifact lines at 4c03e5eb may be revision lines of the same artifacts.

## Open after this read
- For a builder: none of the points above calls for a code change by the ticket's own done-line. Candidates for a builder to look at, with file:line:
  - verify.py:55 (an after-the-fact root is known by name only; builder 327's own open point);
  - file_proposer.py:122 (no-run call);
  - the four-trade-day gate and the 18:00 ET window, not located in signal_packet.py or known_at.py by grep.
- For the main session:
  - auditor_called was refused by the permission classifier in this run, so all eleven "exited 0" stand only on the ticket files.
  - 2b6ddcec (ticket 43) is not in either local markets-data.
  - The seven non-existent ids of ticket 06 remain in the ticket file's first state section (corrected below it).
  - Ticket 02's "outcome not yet seen" is stated by the file as "seen".
  - Ticket 01's "each later proposal": none exists.
- What code cannot hold (from the files):
  - that a reviewer did not open what it was told not to;
  - the same agent under two run numbers;
  - `rests_on` and `--rests-on-none` rest on the caller's word;
  - what a live decider opens outside its mailbox;
  - whether the follower keeps up or is alive.
