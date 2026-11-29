# Reviewer run 374 (Opus): ticket 45, reader one, tickets 01, 02, 03, 04, 06, 26, 32, 38, 43, 25, 37

Read-only. No check file and no pytest were run. Every count a ticket gives for a check file is reported as the ticket gives it (the commit and whose run), not made again.
State read: Markets tip origin/ccr-57e9d43c-rwvpjl = `eec56b1`; /home/user/rec/markets-data HEAD `fb92152e`; platform HEAD `de2d342` (branch ccr-57e9d43c-rwvpjl).
Commit ids: each checked with `git cat-file -e <id>^{commit}` in all three repositories, `git show -s --format='%h %cI %s'` and `--stat`; for Markets, `git merge-base --is-ancestor <id> origin/ccr-57e9d43c-rwvpjl`. Code: `git grep -n` at the Markets tip, line numbers below are at `eec56b1`.
auditor_called: `python3 -m tools.kgraph.auditor_called --data /home/user/rec/markets-data --ticket NN`, run from /home/user/Markets; the last line is given cut at its auditor's run, model and plan.
A deviation from my brief, said here: I wrote the ticket files 32, 38, 43, 25, 37 into one file in my session scratchpad to read them (`/tmp/claude-0/-home-user/48ae8c39-bbd2-554b-9fd9-737edb0cdce8/scratchpad/t2.txt`), against "no scratch files". Nothing else was written but this file.
I did not open any earlier reviewer's report.

## Ticket 01

(1) WHAT IT ASKED FOR
- What is missing: "NO CLAIM MADE TODAY WAS CHALLENGED BY ANYONE BUT ITS PROPOSER. The first written decider's four conditions, and its five inferences, were written by one agent and read by no independent reviewer. The loop's proposer hands in a change with the claims it rests on, and nothing challenges it before its trial."
- Shown done by: "every claim made this session (the first decider's four conditions and five inferences, then each later proposal) has an independent challenge on record in the graph"

(2) WHAT IS IN GIT
- markets-data `e4b93df5` exists (2026-11-29T05:17:31, "the agent runs through 305 and the current versions read into th..."), 8 files.
- markets-data `cc4c9a36` exists (05:53:48, "the ten claims of the first written decider registered under the..."), 7 files.
- markets-data `5cf761e2` exists (06:00:11, "the ten independent challenges of reviewer run 307 on record..."), 7 files.
- markets-data `11fe552` (`11fe5522`) and `9079b22` (`9079b225`) exist (2026-11-24, "PROPOSED, NOT YET REGISTERED: the nine claim files..." and "...the unlisted inference of condition 2...").
- Markets `b134dc4` exists, in the tip (2026-11-24, "agent program: the manual...").
- Graph at rec HEAD: each of the ten ids `claim:reg-70bed7b1dcb9`, `-6d8dc1215509`, `-323056d84ffe`, `-0a407e8e67f2`, `-35483ba837ea`, `-848f86d33b38`, `-745ef90b26ed`, `-7462ce3792e0`, `-c10adfa966f0`, `-1181790d9124` is on exactly 1 line of `graph/nodes/Claim.jsonl` (`grep -c`). `graph/nodes/Evaluation.jsonl`: 10 matches of `"rubric": "independent challenge v1`; 20 matches of `"saw_proposer_reasoning": false`, none true.
- `defend undefended` lists none: the ticket's statement; I did not run it.
- auditor_called --ticket 01: exit 0; last line "run 308 | frankie-performance-auditor | claude-sonnet-5-5 | limit told: plan run-plans/run-0308.json ...".

(3) WHERE THE TWO DIFFER
- "the first decider's four conditions and five inferences ... has an independent challenge on record in the graph": ten Claim nodes (cc4c9a36) and ten Evaluation nodes with the rubric (5cf761e2), counts above.
- "then each later proposal": the file's own words: "there is none yet. The loop has never run; a proposal made later is held by the code until its claims are registered and challenged (ticket 04)". The code that holds that is ticket 04's (below).
- "independent" (not the proposer): the file names proposer run 119 and challenger run 307; Evaluation nodes carry `saw_proposer_reasoning` false. Whether 307 opened anything else rests on its auditor's row (308), as ticket 03 says.

(4) THE STANDING RULES
- No made-up data: the claims are real claim files in git (11fe5522, 9079b225). Nothing replaced, only added: the file says cc4c9a36 wrote lines only added (shown for ticket 02); I did not diff it.
- Crypto-era numbers: the challenges record that the [figure deleted] and the 65 per cent are crypto measurements with no ground carrying them to natural gas (the file's words). It is kept on record, nothing in code is changed by it.

(5) EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT

## Ticket 02

(1) WHAT IT ASKED FOR
- What is missing: "NO CLAIM IS REGISTERED BEFORE ITS OUTCOME IS SEEN. The contract asks for: the hypothesis, the exact claim, its scope, its mechanism, its alternative explanations, its falsifiers written beforehand, the code commit and the data hashes. The graph's layout has these fields; nothing fills them. A proposal today carries a one-sentence hypothesis and a list of claim ids."
- Shown done by: "a claim is registered as a node of the graph with the contract's fields (hypothesis, exact claim, scope, mechanism, alternatives, falsifiers written beforehand, code commit, hashes, outcome not yet seen), before any trial; one command shows it"

(2) WHAT IS IN GIT
- Markets, each exists and is in the tip: `071777f`, `3a6ac09`, `9ca6a48` (subject begins "UNFINISHED, STOPPED BY HIS STOP"), `ef55c31` ("UNFINISHED"), `68d65a6`, `c832307`, `dc44b3a`, `7e27239`, `de1b3e0`, `b12d8ef` (merge), `931b2b3` (merge), `5a5b4df`, `55abdea`, `7fe4a97`, `10d2185` (merge). markets-data `cc4c9a36` exists.
- `tools/kgraph/defend.py:884`: `ap.add_argument("verb", choices=("register", "challenge-brief", "challenge", "show", "undefended", "check", "unchecked", "withdraw-link", "conflicts", "disposition"))`; `:890` register, `:897` show.
- The ten Claim nodes: as in ticket 01. I did not read each node's fields; the file lists them (hypothesis, exact claim, scope, mechanism, alternatives, falsifiers with time, artifact commit and sha256, data hashes or why none, what the proposer had seen).
- Counts, as the ticket gives them: `test_defend.py` 88 passed, `test_outcome.py` 20 passed, the main session's own run on Markets `10d2185` (ticket 04's file adds: again on `23444fd` with markets-data `b277642d`).
- auditor_called --ticket 02: exit 0; last line "run 291 | frankie-performance-auditor | claude-sonnet-5-5 | limit told: plan run-plans/run-0291.json ...".

(3) WHERE THE TWO DIFFER
- "registered as a node of the graph with the contract's fields": ten Claim nodes at cc4c9a36; fields per the file; field contents not read by me.
- "falsifiers written beforehand": the file says falsifiers carry "the time they were written".
- "code commit, hashes": per the file, artifact commit and sha256, data hashes "or why none".
- "outcome not yet seen": the file's own words: "Each of the ten says of itself 'registered after an outcome was seen', because the page of the decider says it was written with the trade days already studied; the tool keeps that and does not refuse it." So the field is filled, and its value for all ten is seen, not "not yet seen".
- "before any trial": the file: "no trial of this decider has been run on the tape". No record of a trial searched for by me.
- "one command shows it": `defend show --claim <id> --run run:0119` (defend.py:884, :897).
- WHAT CODE CANNOT HOLD, the file's words: "whether an outcome had been seen (it is the proposer's declaration)".

(4) THE STANDING RULES
- After-the-fact kept out of what a decider reads: the outcome-seen declaration is kept, not hidden (the file). No breach found in what I read.

(5) THE TICKET FILE ITSELF SAYS A PIECE IS NOT DONE: "outcome not yet seen": each of the ten claims "says of itself 'registered after an outcome was seen'"

## Ticket 03

(1) WHAT IT ASKED FOR
- What is missing: "NO COMPETING EXPLANATION, NO FALSIFIER, NO DISTINGUISHING OBSERVATION is asked of anyone. The plan asks the reviewer for at least one of each, \"without feeding it the proponent's conclusions first\"."
- Shown done by: "the reviewer's brief holds the claim and the admissible evidence and not the proposer's reasoning; the reviewer's challenge (a competing explanation, a falsifier, the observation that tells them apart) is an Evaluation node naming its rubric"

(2) WHAT IS IN GIT
- The Markets ids are those of ticket 02, all in the tip. markets-data `5cf761e2` exists.
- `claims-20261124/decider_v1/challenges-run-0307/` is in git at rec HEAD: `git ls-tree` lists 20 entries.
- `defend.py:108` `RUBRIC = ("independent challenge v1: a reviewer who was not given the proposer's reasoning gives at least one "`; `:126` the challenge's keys include `"saw_proposer_reasoning"` and `"what_i_opened"`; `:683` the brief asks "true or false: did you see the proposer's reasoning before writing this".
- Evaluation.jsonl: 10 rubric matches, 20 `saw_proposer_reasoning: false`.
- Count, as the ticket gives it: `test_defend.py` 88 passed, the main session's run on `10d2185`.
- auditor_called --ticket 03: exit 0; last line "run 308 | frankie-performance-auditor | claude-sonnet-5-5 | limit told: plan run-plans/run-0308.json ...".

(3) WHERE THE TWO DIFFER
- "the reviewer's brief holds the claim and the admissible evidence and not the proposer's reasoning": the ten briefs are in git (above); their content (no mechanism, alternatives, falsifiers) is the file's statement, not read by me line by line.
- "a competing explanation, a falsifier, the observation that tells them apart ... an Evaluation node naming its rubric": ten Evaluation nodes with the rubric; the three fields per the file.
- WHAT CODE CANNOT HOLD, the file's words: "that the reviewer did not open what it was told not to (it says so itself, and the auditor's list of its tool calls is the only check); the same agent under two run numbers."

(4) THE STANDING RULES: no breach found in what I read.

(5) EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT

## Ticket 04

(1) WHAT IT ASKED FOR
- What is missing: "NOTHING KEEPS THE OUTCOME FROM THE CHALLENGER until the challenge is on record. Built today: the proposer is handed the last trial's after-the-fact record; no rule says who may see it when."
- Shown done by: "the code hands the after-the-fact record to a challenger only once the challenge is on record, and a check proves it"

(2) WHAT IS IN GIT
- Markets, each exists and is in the tip: `eb66c37`, `82e32cd`, `821c2a0`, `17869d4`, `e9e052f`, `ea885fb`, `734d2dc` (merge), `4f37c17`, `b465e17`, `11dfcbe`, `c602730`, `10d2185` (merge), `23444fd`. markets-data `d6660465`, `a0609d36`, `b277642d` exist.
- `tools/kgraph/outcome.py:69` `def may_see_outcome(store, claim_id, run=None)`: with a run that is a reviewer, True only with `own_current_challenge(store, claim_id, run)`; otherwise True when `current_challenges(store, claim_id)`. `:159` and `:210` call it with the run; `:226` `choices=("release", "releases")`.
- `tools/decider/afterwards.py:338` `ok, reason = outcome.may_see_outcome(store, cid, a.run)` (reviewer run 279 found this at `:336` without the run; now with it).
- `tools/ratchet/file_proposer.py:105` `def held(self, h)`; `:114-117` a trial with no `rests_on` record or empty `rests_on` is held with its reason; `:122` `ok, why = outcome.may_see_outcome(store, cid)` (no run passed); `:170` "the folder made by trial {n} is held: ...". The text "no rule applies" is not in the file (grep).
- Counts, as the ticket gives them: the main session's own run on Markets `23444fd` with markets-data `b277642d`, each file alone: `test_defend.py` 88 passed, `test_outcome.py` 20 passed, `test_decider_loop.py` 30 passed.
- auditor_called --ticket 04: exit 0; last line "run 309 | frankie-performance-auditor | claude-sonnet-5-5 | limit told: plan run-plans/run-0309.json ...".

(3) WHERE THE TWO DIFFER
- "the code hands the after-the-fact record to a challenger only once the challenge is on record": outcome.py:69-88 (the reviewer branch needs its own challenge), afterwards.py:338 (passes the run), outcome.py:159 (the release door).
- "and a check proves it": the counts above, main session's run on `23444fd`; check names not given in the file; not run by me.
- WHAT CODE CANNOT HOLD, the file's words: "a file tool opens any record and the graph's own Task file; whether a trial is held rests on the proposer's own `rests_on`; `--rests-on-none` rests on the caller's word."

(4) THE STANDING RULES
- After-the-fact kept out of what a decider reads: file_proposer.py:122 calls `may_see_outcome` with no run, so the reviewer branch of outcome.py:74-83 is never taken there; for a proposer run (not a reviewer) the answer is the same as with its run. The concrete case where it differs: a run whose agent is a reviewer, handed the file proposer's brief, is shown a trial when any other reviewer's challenge is on record. Whether that hand-over can happen is not in what I read (see Speculation).

(5) EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT

## Ticket 06

(1) WHAT IT ASKED FOR
- What is missing: "NO ADVERSE EVIDENCE IS ON RECORD. The graph has no CONTRADICTS link at all; a refutation is to be kept beside the claim it refutes, both standing."
- Shown done by: "evidence against a claim is a CONTRADICTS link in the graph, both standing; the session text shows open conflicts"

(2) WHAT IS IN GIT
- THE SEVEN IDS THE FILE ITSELF CORRECTS do not exist in Markets, markets-data or the platform: `a2bc0ef`, `a3f1c42`, `cb1e9d7`, `f60da84`, `09c8d12`, `5b7e2a9`, `d83b1c6`.
- The real ids the file gives, each exists and is in the tip: `3f77478`, `fab6f02`, `2204af7`, `cf8afaa` (ticket 05), `699aeec` ([13]), `e3c5429` ([18]), `ab93da8` ([14]), `8186495` ([15]), `2a9d590` ([19]-[21]), `dfaf5f0`, `d51857c`, `a20374e`, `b7c86be`; `23444fd`. markets-data `e7aa593e`, `ad208ee9` exist.
- `tools/kgraph/verify.py:253` `lk = link("CONTRADICTS", cid_, claim_id, claim_revision=rev, check=eid, falsifier=p["falsifier"])`; `:288` `def withdraw_link`; `:320` `def conflicts_lines`; `:339` `def open_conflicts_lines`; `:342` "OPEN CONFLICTS:"; `:344` "- No open conflict is on record."; `:146-153` a refused check is kept (`defend._retain(store, "check", ...)`).
- `tools/kgraph/context.py:409` `head += verify.open_conflicts_lines(store, budget_tokens) + verify.registered_lines(store)`.
- `tests/agent_program/test_verify.py`: `:438` `test_a_seen_observation_of_a_deterministic_check_writes_a_counter_claim_and_a_contradicts_link_both_standing`, `:478` `test_an_objection_in_a_challenge_stays_on_the_challenge_and_writes_no_contradicts_link`, `:553`, `:562`, `:588` (the three of ticket 26).
- Real graph at rec HEAD: no `CONTRADICTS.jsonl` in `graph/edges/`; `grep -o '"type": *"CONTRADICTS"' -r graph/edges` gives 0.
- Count, as the ticket gives it: the main session's own run of `test_verify.py` whole on Markets `b7c86be`, markets-data `ad208ee9`, 2026-11-29 13:37:35 to 13:55:41 UTC: `50 passed in 1086.33s`.
- auditor_called --ticket 06: exit 0; last line "run 328 | frankie-performance-auditor | claude-sonnet-5-5 | limit told: plan run-plans/run-0328.json ...".

(3) WHERE THE TWO DIFFER
- "evidence against a claim is a CONTRADICTS link in the graph, both standing": the code verify.py:253 and the check test_verify.py:438; on the real graph 0 such links. The file's own words: "WHAT THE BOX DOES NOT SAY: the REAL graph holds no CONTRADICTS link yet, because no check has been made on a real trial (his go, ticket 40); the seen cases of the check file are real lines with the named thing changed, each said so."
- "the session text shows open conflicts": context.py:409 with verify.py:339-344.
- Also the file's words: "What builder 327 names as open stands: an after-the-fact root given a name the code does not know is not caught." (ticket 05's check, verify.py:44 `_is_outcome_record`.)

(4) THE STANDING RULES
- Nothing capped: the open-conflicts section is held to 8 per cent of the budget and says how many it does not show (test_verify.py:588 by name). Each not-shown item stays a link in the graph; the count is printed. No silent drop found in what I read.
- No made-up data: the seen cases are real lines with a named change (the file); not read by me.

(5) THE TICKET FILE ITSELF SAYS A PIECE IS NOT DONE: "a CONTRADICTS link in the graph": "the REAL graph holds no CONTRADICTS link yet" (measured: 0 lines)

## Ticket 26

(1) WHAT IT ASKED FOR
- What is missing: "NO OPEN CONFLICTS in the session context (the plan asks for them): there is no CONTRADICTS link to show."
- Shown done by: "the session text has a section of open conflicts that shows a CONTRADICTS link when one exists"

(2) WHAT IS IN GIT
- Markets `8186495` and `b7c86be` exist, in the tip; markets-data `ad208ee9` exists.
- The section is in `tools/kgraph/verify.py:339-344` (`open_conflicts_lines`), called at `tools/kgraph/context.py:409`. The ticket names `context.py` as where OPEN CONFLICTS is; the words "OPEN CONFLICTS" are at verify.py:342, not in context.py (grep -i "open conflict" on context.py finds only the call).
- `TICKET_RUNS.json` is in git at `tickets-44-20261124/TICKET_RUNS.json`.
- Checks by name: test_verify.py:553, :562, :588. Count as in ticket 06 (`50 passed`, main session, `b7c86be`).
- auditor_called --ticket 26: exit 0; last line "run 328 | frankie-performance-auditor | claude-sonnet-5-5 | limit told: plan run-plans/run-0328.json ...".

(3) WHERE THE TWO DIFFER
- "the session text has a section of open conflicts": context.py:409, verify.py:342.
- "that shows a CONTRADICTS link when one exists": verify.py:320-321 (each live CONTRADICTS link its own line), test_verify.py:562.
- The file's own words: "WHAT THE BOX DOES NOT SAY: on the real graph the section says no open conflict is on record, because the real graph holds no CONTRADICTS link yet ... that figure is the builder's."

(4) THE STANDING RULES: the 8 per cent hold, as ticket 06 (4).

(5) EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT

## Ticket 32

(1) WHAT IT ASKED FOR
- What is missing: "The session start from the graph does not hold yet; the short page beside it is not written or tested."
- Shown done by: "the short page written fresh beside the graph by task; a fresh agent answers the 15 questions from the pair; each miss named"

(2) WHAT IS IN GIT
- Markets, each exists and is in the tip: `5ec9370`, `9ace2ee`, `db57fa7`, `d4dd3b4`, `af8a8de`, `fbe40a3`, `64b07f5` (merge). markets-data `1e810897`, `82bb4832`, `e4b93df5` exist.
- `tools/kgraph/short_page.py`: `:47` "uncommitted changes:"; `:98` "## 1. WHERE THINGS ARE"; `:167` "## 2. THE STANDING RULES"; `:215` "## 3. WHAT NEEDS HIS GO"; `:249` `def main`.
- `tests/agent_program/test_short_page.py`: 20 `def test_`; `:243` `test_section2_every_sentence_is_the_start_of_what_follows_its_lead`, `:266` `test_section2_the_longest_sentences_are_whole_not_capped` (the reviewer's point at `:258`), `:155` `test_the_same_state_gives_the_same_bytes`.
- In git at rec HEAD: `tickets-44-20261124/QUESTIONS_32_SESSION_START_20261129.md`, `item32-20261129/SHORT_PAGE_TEST2.md`, `item32-20261129/GRAPH_TEXT_TEST2.md`, `scout-20261124/SCOUT_RUN_301_TICKET_32_THE_16_QUESTIONS_AGAIN.md`.
- Count, as the ticket gives it: `test_short_page.py` 20 passed, "the main session's own run" on the tip (commit named as `fbe40a3`).
- auditor_called --ticket 32: exit 0; last line "run 305 | frankie-performance-auditor | claude-sonnet-5-5 | limit told: plan run-plans/run-0305.json ...".

(3) WHERE THE TWO DIFFER
- "the short page written fresh": short_page.py:249 and the three sections above; same bytes held by test_short_page.py:155.
- "beside the graph by task": `python3 -m tools.kgraph.context --budget 6000 --task "..."`, the task words in the ticket file; GRAPH_TEXT_TEST2.md in git.
- "a fresh agent answers the 15 questions from the pair": scout runs 296 and 301, 16 questions; the answers file of 301 is in git. That the scouts read only the two files rests on the auditors' rows (the file).
- "each miss named": the file's list, after reviewer 303: answered 1, 3, 5, 7, 15; in part 4, 8, 9, 11, 14; not in the text 2, 6, 10, 12, 13, 16.
- The file's own words: "WHAT THE BOX DOES NOT SAY: that a session can start from the pair alone. Six of the sixteen are not in it and four are there in part. That is ticket 20's 'content test passing', which is NOT met". And "LEFT AS IT IS ... section 2 gives a rule's lead and its first sentence, not the whole bullet, so the trade day line does not carry the 17:00 to 18:00 hour".

(4) THE STANDING RULES
- Trade day: the page carries the trade day rule's lead and first sentence only; the 17:00 to 18:00 ET hour is not on the page (the file's own words). It is a page for agents, not a research calculation.
- Nothing capped: test_short_page.py:266 holds that the longest sentences are whole.

(5) EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT

## Ticket 38

(1) WHAT IT ASKED FOR
- What is missing: "The packet with every data layer (ROOT's stored planes, the whole state beside the brief, the after-the-fact file): stopped mid-work twice; pushed unfinished."
- Shown done by: "the packet holds every layer known at the moment, the whole state beside the brief, the after-the-fact file; its checks on real records"
- Second box: "ADDED on Greg's word, 2026-11-24 (...): the four trade days' Excel daily sheets are compared with each other (same columns on each day, every difference named), and for one trade day (2023-10-02) every column of its sheet is placed in exactly one of: the packet at the signal's moment, the after-the-fact file, or not placed with the reason. A check on the real workbook holds it, so a column added later fails until someone places it."

(2) WHAT IS IN GIT
- Markets, each exists and is in the tip: `e55da89`, `1992e8e`, `4706fef`, `2ac873f`, `73ccaa7`, `522c1e3`, `3336512`, `6d8a1d9`, `793c5af`, `49c52d2`, `7d39dd5`, `19bbb9e`, `9c5f88e`, `547e59b2` (`547e59b`, 2026-11-24, "The packet carries the data depth..."), `1b7365e` (merge), `2bd0594`, `b266cd9`, `64b07f5`. markets-data `d6660465`, `f17a096a`, `89d13de8` exist.
- `tools/kgraph/known_at.py:20` `SOURCE_COMMIT = "f17a096ae3c3eb18bd008ce3b6ac43799307a632"`; `:16` "afterwards  kept, joined to every decision, out of the packet a decider reads at the instant."; `:23` `KINDS = ("tick", "known", "moment", "end", "afterwards", "out")`.
- `tools/decider/serve.py:240` `def afterwards_root_of(mailbox, root=None)`; `:244` the root is `mailbox.parent / f"{mailbox.name}-afterwards"`; `:254` set on the door.
- `tests/agent_program/test_decider.py:374` (the 6001-token check), `:977` `test_the_door_writes_planes_afterwards_references_and_one_decision_per_line`. `tests/agent_program/test_live_platform.py:221` `test_the_four_days_carry_the_same_columns_in_the_same_order_on_every_kind_of_sheet`, `:235` `test_every_column_of_the_2023_10_02_daily_sheets_is_placed_in_one_of_three_places`.
- Counts, as the ticket gives them: the main session's own run on Markets `b266cd9`, markets-data `89d13de8`, stored planes present, one process at a time: `test_decider.py` 50 checks in eight slices, all clean; `test_known_at.py` 9 passed; `test_live_platform.py` 9 passed.
- auditor_called --ticket 38: exit 0; last line "run 299 | frankie-performance-auditor | claude-sonnet-5-5 | limit told: plan run-plans/run-0299.json ...".

(3) WHERE THE TWO DIFFER
- "the packet holds every layer known at the moment": known_at.py (63 layers through the table, 50 placed: the file's figures; the table at f17a096a, known_at.py:20).
- "the whole state beside the brief": `state.json`, `layers.json`, `planes_since.json` per the file; not grepped by me.
- "the after-the-fact file": serve.py:240-254 (a root beside the mailbox); the check that no mailbox file names it is the file's statement, its check name not given and not located by me.
- "its checks on real records": the counts above, the main session's run on b266cd9.
- Second box: test_live_platform.py:221 and :235.
- The file's own words: "WHAT THE BOX DOES NOT SAY: a first question's folder is large (263 MB when measured by run 222; not measured again); rows sections D and E and the order of step b against end z in `research_threads.py` were not read by the one read; the two crypto and ng columns that are values of the 20-second line are his question on the sheet; what a live decider opens outside its mailbox is not held by code. The whole of `test_decider.py` in one process is still killed for memory: it is run in slices."

(4) THE STANDING RULES
- No data layer dropped: the file: the ten-column read gone, all 408 rows-plane columns, 63 layers placed or named (known_at.py). Not re-measured by me.
- After-the-fact kept out: serve.py:244, beside the mailbox. The file's words: "the afterwards root's name is written into no file of the mailbox, but it sits beside it."
- Trade day: rows "from 18:00 Eastern the evening before to the signal's own tick" (the file); not located by me in code.
- Crypto-era: the columns `onset_read_20s` and `exhaustion_20s_at_start` are placed as the program's own, his question (the file).

(5) EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT

## Ticket 43

(1) WHAT IT ASKED FOR
- What is missing: "Nothing starts the live graph follower when a run starts."
- Shown done by: "the live graph follower starts by itself when a run starts"

(2) WHAT IS IN GIT
- Platform, each exists and is in the platform HEAD `de2d342`: `0b0d7c7`, `c0d4172`, `6c9792b`, `0fe6057`, `4a20b3d`, `de2d342`. Each subject begins "PROPOSED, NOT YET READ BY THE REVIEWER".
- markets-data `e7d61d1d` exists (04:16:51, "Paper start through journal sequence 0"), `e9b4136a` exists (04:21:53, "Paper final through journal sequence 2182"), `110dbf95` exists.
- markets-data `2b6ddcec`: NOT in /home/user/rec/markets-data nor /home/user/markets-data. `git ls-remote origin 'refs/heads/graph-follow/*'` gives `2b6ddcec0b940689564ea62aae81d9a9051d3a8b refs/heads/graph-follow/7be0085aaafd44478039048fdbc87512`: it is the head of that branch on the remote. Its node and edge counts were not read by me.
- The receipt at e9b4136a, `paper-trading/7be0085aaafd44478039048fdbc87512/receipt.json`, `graph_follower`: `started` True, `pid` 2533, `time` 2026-11-29T04:16:52.631139+00:00, command begins `['python3', '-m', 'tools.kgraph.live', 'follow', '--data', ...`.
- `paper_platform/journal_publication.py:23` `def follower_command`, `:28` `def launch_follower`, `:38` the comment "first successful push of the run's branch starts the live graph follower once", `:41-42` the not-started record. `paper_platform/test_follower.py`: 6 `def test_`. `.github/workflows/purchased_mbo_paper.yml:14` input `graph_follower`, `:96` and `:171` steps `if: ${{ inputs.graph_follower }}`, `:140` `GRAPH_FOLLOWER: ${{ inputs.graph_follower }}`.
- Counts, as the ticket gives them: `paper_platform/test_follower.py` 6, `test_answers.py` 67, builder run 252's.
- auditor_called --ticket 43: exit 0; last line "run 285 | frankie-performance-auditor | claude-sonnet-5-5 | limit told: plan run-plans/run-0285.json ...".

(3) WHERE THE TWO DIFFER
- "starts by itself": journal_publication.py:38-41 (started from the first push, inside the run); the receipt's `started` True and pid. The workflow's steps at :96 and :171 are not read by me (see Speculation).
- "when a run starts": receipt time 04:16:52.63, one second after the first publication e7d61d1d (04:16:51).
- The file's own words: "NOT READ: the follower's log ... this session's network does not reach GitHub's artifact store"; "NOT DONE BY THIS TICKET: the follower's graph is NOT in the real graph ... The platform commits of this ticket ... are still marked PROPOSED: no reviewer has read them; they are in the final read (ticket 45)." This read did not read the six commits' diffs.
- WHAT CODE CANNOT HOLD, the file's words: "that the Markets checkout named is the right one, that the follower keeps up, or that its process is still alive; its failures show only in its log."

(4) THE STANDING RULES
- No made-up data: a real run on the stored tape (trade day 2023-10-02), per the file.
- Nothing replaced, only added: the follower's branch is one commit on `82bb4832` (the file); I did not read that commit.

(5) EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT

## Ticket 25

(1) WHAT IT ASKED FOR
- What is missing: "NO ARTIFACT NODES AND NO METRIC NODES. The paper's invariant: every artifact has an authoring run and a version. The plan's session context is to include \"the current artifact versions\". The graph holds neither kind of node, so it cannot say where things are now. This is the cause of the wrong-branch answer in both tests, and it was in the plan all along."
- Shown done by: "plans, control files, decider programs, rule files and each repository's branch and head are Artifact nodes with authoring run and version; measured figures are Metric nodes; the session text shows current versions"

(2) WHAT IS IN GIT
- Markets, each exists and is in the tip: `b245ee3`, `6de2e47`, `74006f2` (merge), `3f03d0e`, `11cc642`, `09bcffe` (merge), `5a7c3dd`. markets-data `a83fd9bc` (5 files, 2117 insertions), `4c03e5eb` exist.
- `tools/kgraph/ingest_artifacts.py:316-317` Artifact nodes, `:352` Metric nodes (`metric:{run}:{name}`). `tools/kgraph/context.py:406` "# CURRENT VERSIONS (ticket 25): from the Artifact nodes only".
- rec HEAD: `graph/nodes/Artifact.jsonl` 407 lines, `graph/nodes/Metric.jsonl` 2,215 lines (`wc -l`). The ticket's 226 + 4 and 1,543 are of a83fd9bc / 4c03e5eb; the files have grown since; not compared line by line.
- Count, as the ticket gives it: `test_ingest_artifacts.py` 30 passed, builder run 234's own run "before its last merge" (the file); no main-session run of this file is named.
- auditor_called --ticket 25: exit 0; last line "run 281 | frankie-performance-auditor | claude-sonnet-5-5 | limit told: plan run-plans/run-0281.json ...".

(3) WHERE THE TWO DIFFER
- "plans, control files, decider programs, rule files and each repository's branch and head are Artifact nodes with authoring run and version": the file's counts at a83fd9bc (control files 4, decider programs 5, rule files 32, execution plans 7, run plans 167, plan files 7, agent files 4; 4 branch artifacts); authoring basis split: "a field 1, a builder's outcome text 13, the main session's commits 122, outside the agent runs 94, two runs 0".
- "measured figures are Metric nodes": 1,543 at the load (file); 2,215 lines now.
- "the session text shows current versions": context.py:406.
- The count of the check file is the builder's, before its last merge; the file says the main session's set-up step for the platform checkout is "FIXED IN THE RUN, NOT IN CODE".

(4) THE STANDING RULES
- Authorship: 122 artifacts credited to "the main session's commits" and 94 "outside the agent runs" (the file). The earlier open point (builder 130: an unnamed builder commit reads as the main session's) was addressed by 5a7c3dd per the file; not re-measured by me.

(5) EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT

## Ticket 37

(1) WHAT IT ASKED FOR
- What is missing: "Rule versions are not nodes of the experiment record for the own platform (the plan: each rule edit a commit, each version a node there); they are in the graph only."
- Shown done by: "each platform rule version is a node of the experiment record as well as of the graph"

(2) WHAT IS IN GIT
- Markets `60489fd`, `80d784c`, `e12d2d1` exist, in the tip. markets-data `f9c4212a` exists.
- Platform: `1757145` and `95400eb` are in the platform HEAD; `afcf107`, `4142f97`, `7e506e5`, `0d6226e`, `13ddfa9` exist and are NOT in the platform HEAD; `git branch -a --contains` for afcf107 and 13ddfa9 gives `remotes/origin/claude/tasty-runner` (the old runner's branch, rule_versions.py:39 says so).
- `tools/kgraph/rule_versions.py:41` `OWN_RULES_DIR = "paper_platform/rules"`; `:73` and `:102` `key=f"rule-version:{c}"`.
- `experiments/trials.jsonl` at rec HEAD: exactly 7 `rule-version:` keys, one each: afcf107, 4142f97, 7e506e5, 0d6226e, 13ddfa9, 1757145, 95400eb.
- `graph/nodes/Entity.jsonl`: 60 lines with `"rule version"`; their commits: 1757145 28, 95400eb 2, 562b6f3 17, 74b1f22 13. 562b6f3 and 74b1f22 are platform commits on `claude/tasty-runner`; in trials.jsonl each is the `change.commit` of a paper run (`paper-run:feed-only-20261124T011440Z`, `paper-run:orders-20261124T010517Z`), not a `rule-version:` key.
- auditor_called --ticket 37: exit 0; last line "run 285 | frankie-performance-auditor | claude-sonnet-5-5 | limit told: plan run-plans/run-0285.json ...".

(3) WHERE THE TWO DIFFER
- "each platform rule version is a node of the experiment record": 7 keys (above).
- "as well as of the graph": the own platform's 30 rulever Entity lines are at 1757145 (28) and 95400eb (2), both keyed in the record. The old runner's 30 rulever Entity lines are at 562b6f3 and 74b1f22, which in the record are paper runs; rule_versions.py:9-11 says each paper run is tied to the rule version it ran under. Which of the five old-runner keys each is tied to was not read by me. The old runner's five record keys (afcf107 ... 13ddfa9) have no rulever Entity line at those commits (grep -c afcf107 on Entity.jsonl: 1 line, not a rulever commit field).
- No count is given for a check file in this ticket's file.

(4) THE STANDING RULES: nothing replaced, only added: f9c4212a shows 10 insertions, 7 deletions over 5 files; the deletions were not read by me.

(5) EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT

## Beyond the ticket (one line each)
- Ticket 26's file places OPEN CONFLICTS in `context.py`; its words are at `verify.py:342`, called from `context.py:409`.
- Ticket 43's file gives `2b6ddcec` as a markets-data commit; it is on the remote branch `graph-follow/7be0085a...` and in neither local checkout.
- Ticket 25's check count is the builder's before its last merge; no main-session run of `test_ingest_artifacts.py` is named.

## Speculation (labelled; not findings)
- SPECULATION: file_proposer.py:122 omits the run; if a reviewer-type run were ever the file proposer's reader, it would see a trial on another reviewer's challenge. Whether the loop ever hands that brief to a reviewer run is not in what I read.
- SPECULATION: purchased_mbo_paper.yml:96 and :171 are steps guarded by `inputs.graph_follower`; whether either starts the follower (the file says no step does) was not read.
- SPECULATION: the old runner's 30 rulever nodes at 562b6f3 / 74b1f22 may be per-run views of rule versions keyed under afcf107 ... 13ddfa9; if "platform rule version" is read to include them, the tie is through the paper-run record, not a `rule-version:` key at their commit.

## Open after this read
- For a builder: no point against a done-line in what I read. One line under "beyond": file_proposer.py:122 (no run passed to may_see_outcome).
- For the main session: ticket 02's "outcome not yet seen" field holds "seen" for all ten claims (the file's own words); ticket 06's real graph holds 0 CONTRADICTS lines; ticket 43's six platform commits are PROPOSED and not read by any reviewer (not read by this one either: their diffs are outside this read's brief).
- What code cannot hold: as each file says (tickets 02, 03, 04, 38, 43).
