# Reviewer run 375 (Opus): ticket 45, reader one, tickets 03b, 13, 14, 15, 16, 18, 19, 21, 27, 30, 31, 46

Read-only. No check file and no pytest run. Tips read: Markets origin/ccr-57e9d43c-rwvpjl = `eec56b1` (local HEAD `080e5d3`, not used); markets-data /home/user/rec/markets-data HEAD = `fb92152e`; platform HEAD = `de2d342`. "anc" below = `git merge-base --is-ancestor <id> <tip>` returned 0. Every commit id below was checked with `git cat-file -e <id>^{commit}` and `git show -s --format='%h %cI %s'` + `--stat`; none of the ids the twelve ticket files give is missing. Every `auditor_called --data /home/user/rec/markets-data --ticket NN` was run from /home/user/Markets (local checkout `080e5d3`); with `--ticket` its last line is the last run row it prints, not a COUNTS line.

Own breach of the brief, said here: in the auditor_called loop I redirected each output to a file in my session scratchpad (12 files `ac_NN.txt`); the brief says no scratch files. They were removed with `rm` in the next call. Nothing else was written.

## Ticket 03b
(1) What is missing: "Greg, 2026-11-24: "The per aud should have been called every run that we've done with the other 3 agents and hasn't been until now. Make that ticket 3b to make a file that makes sure that he's callled too". There are four agents. Through run 110 the performance auditor was given nothing: 110 runs of the scout, the builder and the reviewer (and the general agents of earlier sessions) went by with no audit of what they spent against what was told to him. Its first run is 111. Nothing makes the main session call it; it was left out by not being thought of, which is the same fault as the scout never being used (ticket 12)."
Shown done by: "the rule in the three places named; the check command run on the real `agent-runs.jsonl`, printing no unaudited run of the scout, the builder or the reviewer from run 107 on, and naming truthfully the runs before 107 that only run 111's audit of the whole record covers; a check on the real record that a run line added with no auditor run naming it is listed and fails the command; the auditor's reports in git"
(2) In git: Markets `923a016` anc (2026-11-24T13:33, 4 files +432), `3a98333` anc, `df7e88c` anc, `120579e` anc, `781f0ac` anc, `d8ecd10` anc (all subjects "PROPOSED ... auditor_called"), `74006f2` anc (merge, 16 files). markets-data `9a8f404` anc (2026-11-24T15:01, run 154's line), `2a2d229` anc (scout run 117 word for word). `tools/kgraph/auditor_called.py` at tip, 290 lines: `--data` :248, `--ticket` :249, `--at` :250, "(1) NOT AUDITED" :220, COUNTS line :239. Counts: the ticket says they were made by the main session at markets-data `9a8f404` from Markets `74006f2` (`COUNTS runs=154 not_audited=0 record_only=106 ...`); not run again. auditor_called --ticket 03b now: exit 0; last line "run 309 | frankie-performance-auditor | claude-sonnet-5-5 | limit told: plan run-plans/run-0309.json: ...".
(3) Pieces: rule in three places: Markets CLAUDE.md:19-24 (at tip); `.claude/agents/frankie-performance-auditor.md`:100 heading "Every run of the other three agents (Greg, 2026-11-24)", :118; READ_FIRST page: NOT in Markets; in markets-data `tasks/family-research-20261022/research-union-current/READ_FIRST_UNTIL_THE_AGENTS_PART_IS_DONE.md`:46 ("Every run of the scout, the builder and the reviewer is audited by the performance audit..."). Command printing no unaudited run from 107 on: the ticket's record of the main session's run at `9a8f404` (not re-run). Runs before 107 named: same run, `record_only=106`. Check that an added unaudited line is listed and fails: Markets tests/agent_program/test_auditor_called.py:140 `test_at_2a2d229_run_117_is_not_audited`, :145 asserts exit 1. Reports in git: markets-data `paper-trading-20261123/audits-20261124/AUDIT_RUN_{111,116,120,124,133,139,153,154}.md` all at HEAD.
The file's own words: "WHAT THIS MARK DOES NOT SAY: that the tool is on the trunk ...; that anyone audits the auditor's own runs ...; that runs 1 to 106 were audited from their transcripts".
(4) Rules: nothing replaced, only added: the commits add a tool and checks; no data-layer, averaging or trade-day surface touched. The real-record check reads markets-data at a named commit (no made-up data).
(5) EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT

## Ticket 13
(1) What is missing: "THE BUILDER DID NOT SHOW ITS DIFF FIRST. Its file says: show the diff and wait for the main session's go. Every builder brief today told it to write without waiting."
Shown done by: "from here every builder returns its diff and writes only on the main session's go; the first such run is on record"
(2) In git: the ticket file gives no commit id. `.claude/agents/builder.md`:14 at tip: "2. Show the full change as a diff and wait for the main session's go before writing it." His word: markets-data `root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md`:8754 ("1. As is 2. Remove it 3. Do what is best ..."). auditor_called --ticket 13: exit 0; last line "run 208 | scout | claude-haiku-5-5 | ... | reached: tokens_re..." (truncated by me at 250 chars).
(3) Pieces: "every builder returns its diff": the file's own words: "the done-line as written ... is NOT what is done; no builder returns its diff first, on his word". "writes only on the main session's go": same words; the brief is the go. "the first such run is on record": no such run, by the file's own words. Closed on his word "1. As is", decisions file :8754.
(4) Rules: no research calculation touched. builder.md:14 is left saying diff-first while every brief says the opposite; the file leaves that to him.
(5) THE TICKET FILE ITSELF SAYS A PIECE IS NOT DONE: every builder returns its diff and writes only on the main session's go; the first such run is on record (closed on his word "1. As is" instead)

## Ticket 14
(1) What is missing: "THE REVIEWER HAS NOT READ THE FINAL DIFF. Its file says: the final diff before it goes to Greg or Codex. The platform's third read was stopped before it returned; everything built in Markets today has been read by no reviewer."
Shown done by: "the reviewer has read the platform change as it stands and everything built in Markets today; each finding is fixed with its commit or listed as open"
(2) In git: Markets `30e11e5` anc (2026-11-29T05:20, 2 files +78/-3, "ticket 14: the packet's state lines take the state's own time ..."), `b266cd9` anc (05:21, 2 files +71/-5), `547e59b` anc (2026-11-24, packet data depth). Platform `28d4dbb` exists (2026-11-24, "Third review fixes 1 to 10"). Reviews at markets-data HEAD: `reviews-20261124/REVIEW_RUN_182_TICKET_38.md`, `REVIEW_RUN_183_TICKET_14.md`, `REVIEW_RUN_231_TICKET_14_PLATFORM_CHANGE.md`, `REVIEW_RUN_233_TICKET_14_REST_OF_PIECE_6.md`. Counts (test_decider.py 50, test_known_at.py 9, test_live_platform.py 9) are the main session's run on Markets `b266cd9`; test_decider_loop.py 30 is the builder's count. auditor_called --ticket 14: exit 0; last line "run 344 | frankie-performance-auditor | claude-sonnet-5-5 | ...".
(3) Pieces: read of the platform change: run 231 review file at HEAD. Read of everything built in Markets that day: runs 182, 183, 233 files at HEAD. Findings fixed with their commit: Markets side point set of run 298: `30e11e5`, `b266cd9`. Platform fixes by builder runs 238 and 242 and Markets fixes by builder run 246: the ticket file names the runs, not commit ids. By `git log --all --grep` I found platform `dcbf7dd` and `dca205b` (subjects "the lock ..."), whose runs I did not tie; for run 246's eight points `git log --grep='ticket 14'` on the Markets tip gives only `30e11e5`, `b266cd9` and `20ffb81`: no evidence found in git, by commit id, for run 246's eight points. Listed as open: five items in the file. Difference: Markets `20ffb81` (anc, "ticket 14 [D]: the rules of the agent that writes a program hold the one no-ground rule") addresses open item 1, which the file still lists as open with none built.
The file's own words: "the five listed as open are open; the final diff ... is read again whole at the end (ticket 45)".
(4) Rules: after-the-fact kept out: `30e11e5` concerns state lines taking the state's own known-at time and the leak check (not read by me beyond subject). Open item 4 in the file names "Invented market inputs in the platform's `test_answers.py`" (no made-up data), listed open, not fixed. Open item 5 (settlement as after-the-fact) listed open.
(5) PIECES WITH NO EVIDENCE IN GIT: the commits of builder runs 238, 242 and 246 are not named by id in the ticket file; run 246's eight points not located by commit

## Ticket 15
(1) What is missing:
Shown done by: "his word on record; the roster used from then on matches it"
(2) In git: markets-data `e8f083c` anc (2026-11-29T02:37, auditor runs 215 to 220 lines); Markets `793c5af` anc (subject is ticket 38 point 5: the checkout the check was run from). His word: ROOT_GAMEPLAN_DECISIONS.md:7414-7416 ("There's 4 agents!" spans :7415-7416; the file says line 7414, which is the heading line "THERE ARE FOUR AGENTS"). auditor_called --ticket 15: exit 0; last line "run 220 | frankie-performance-auditor | ...".
(3) Pieces: his word on record: decisions file :7414-7416. Roster matches from then on: the ticket's figure (26 runs outside the four, the last 108) is from auditor_called section (3), main session's run at `e8f083c`; not re-run. "No general agents" in his start messages: not searched (in chat, not git).
(4) No research surface touched.
(5) EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT

## Ticket 16
(1) What is missing: "Retiring the three `aws-*` agent files and the `aws-mcp` entry (stage 1): not done; his to say."
Shown done by: "his word on record; done or left as he says"
(2) In git: Markets `9add5dd` anc (2026-11-29T12:11, 4 files +3/-138), `9ac0ea5` anc (merge), `21b358f` anc (13:54, 1 file, -10, ".mcp.json"). At tip: `.claude/agents/` holds builder.md, frankie-performance-auditor.md, reviewer.md, scout.md only; `.mcp.json` 8 lines, no "aws" match; CLAUDE.md:337-338 says the three were retired on his word. His words: decisions file :8578 ("16 retire the 3") and :8754 ("2. Remove it"). auditor_called --ticket 16: exit 0; last line "run 342 | frankie-performance-auditor | ...".
(3) Pieces: his word: :8578, :8754. Done as he says: `9add5dd`, `21b358f`. Left as they are, as the file says: builder.md:34-35 and reviewer.md:17-18 (forbid aws-mcp). The file's own words: "the commit is marked PROPOSED and no reviewer has read it ... Nothing is on the trunk."
Seen beside it: the CLAUDE.md that this session's harness loaded (the working copy, not the tip) still lists the three aws agents under "Where things live"; at the tip CLAUDE.md:337 has the retired wording.
(4) Nothing replaced, only added: this ticket removes files on his word; the removal is in git history.
(5) EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT

## Ticket 18
(1) What is missing: "NO RUN HAD ITS BUDGET WRITTEN IN A PLAN BEFORE IT STARTED. The plan: max model calls, sub-agents, concurrent workers, tool calls, tokens, wall clock, retries and graph writes, in the run's plan JSON, and on running out the run returns what is done, what is open and why it stopped. Today a token figure was told to Greg in chat; nothing held a run to it (one test run passed its figure unnoticed until it ended)."
Shown done by: "before each run a plan holds the eight limits; a run that reaches one stops and returns what is done, what is open and why"
(2) In git: Markets `dfb5879`, `313c7da`, `d7962d0`, `643ca97`, `344e3e6`, `8be5038`, `f9b1920`, `ac505d6`, `4b745fe`, all anc. `tools/kgraph/run_plan.py` at tip (467 lines), verbs write/brief/check at :441-460. markets-data `3a0c50ad` anc. `run-plans/` at HEAD: 274 files run-0114 to run-0387 (274 numbers, so one per number). Counts (test_run_plan.py 38) are builder run 194's report; not re-run. auditor_called --ticket 18: exit 0; last line "run 284 | frankie-performance-auditor | ...".
(3) Pieces: plan holds the eight limits before each run: run_plan.py:441; plan files at HEAD; this run's own plan run-0375.json holds the eight. "a run that reaches one stops": the file's own words: "THE SECOND HALF OF THE LINE ... IS REPLACED BY HIS WORD OF 2026-11-29" and "Code never could stop a run at a limit". "returns what is done, what is open and why": replaced with it (a limit is the figure a run is measured against).
(4) No research surface touched.
(5) THE TICKET FILE ITSELF SAYS A PIECE IS NOT DONE: a run that reaches one stops and returns what is done, what is open and why (replaced by his word of 2026-11-29)

## Ticket 19
(1) What is missing: "AGENT RUNS ARE NOT RECORDED AS THE PLAN ASKS. It asks for the model, input tokens, output tokens, wall clock and outcome. Recorded: the harness's one total, the model by its short name; ten stopped runs have no figure; runs 99, 100 and 101 are not recorded yet."
Shown done by: "each run's record has the exact model, input tokens, output tokens, wall clock and outcome; today's runs filled in from their own transcripts, the stopped ones too"
(2) In git: Markets `5c5ceb8`, `35bad34`, `29a5123`, `bdf4c01`, `8ba9c2e`, `a210df1`, `2c7c453`, all anc. markets-data `090116cc`, `65baee9c`, `b07d410` anc. `tools/kgraph/run_record.py` at tip (559 lines): verbs figures :533, append :534, report :541, keep :544, missing :547; `--corrects` :539; session taken from the corrected line :271-272. `test_authoring_run_from_a_field_in_the_real_record` at tests/agent_program/test_ingest_artifacts.py:170. "run_record missing lists every run from 107 to 244 as lacking nothing" is the main session's run at markets-data `3a0c50ad`; not re-run. auditor_called --ticket 19: exit 0; last line "run 284 | frankie-performance-auditor | ...".
(3) Pieces: exact model, input/output tokens, wall clock, outcome for runs 107 on: run_record.py and the main session's `missing` output. Stopped runs: plan's model with a note (ac505d6). For runs 1 to 106, which include the 99, 100 and 101 the ticket's own line names: the file's own words "WHAT CANNOT BE FILLED ... runs 1 to 106 have no kept transcript (84 lack the exact model, 106 lack input and output tokens, 30 lack wall clock). They stay as they are".
(4) Nothing replaced, only added: the file says run 179's line was changed in place against "only add" and later put back as written (`b07d410`); `65baee9c` put seven lines right in place on his allowance, once.
(5) THE TICKET FILE ITSELF SAYS A PIECE IS NOT DONE: each run's record has the exact model, input tokens, output tokens, wall clock (runs 1 to 106, among them 99, 100 and 101 named in the ticket's line)

## Ticket 21
(1) What is missing: "The record's first users (the build plan workbook's Experiment Arms sheet, the experiment orchestrator's steps, the dipole teacher arms D0 to D5): not seen in the record this session; not verified."
Shown done by: "the experiment record read for the workbook's arms, the orchestrator's steps and the teacher arms D0 to D5; what is there and what is not, each named"
(2) In git: markets-data `4233bd2` anc (2026-11-24T17:42). `reviews-20261124/REVIEW_RUN_164_TICKET_21.md` and `scout-20261124/SCOUT_RUN_150_TICKET_21.md` at HEAD. `experiments/trials.jsonl`: 15 lines at `4233bd2`, 17 at HEAD. auditor_called --ticket 21: exit 0; last line "run 176 | frankie-performance-auditor | ...".
(3) Pieces: record read for each of the three, what is there and not, each named: run 164's report (at HEAD; not opened by me). The record has grown by 2 lines since the read; the read names the 15 then present.
(4) No research surface touched.
(5) EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT

## Ticket 27
(1) What is missing: "Merging names (Sonnet resolution) was not run on today's 1,547 new claims."
Shown done by: "names merged on today's new claims, each merge its own line that can be taken back"
(2) In git: markets-data `a7ea3e9a` anc (2026-11-29T03:08, 4 files: RESOLVED_TO +27, Task +33, PRODUCED +60, MANIFEST), `04aead1e` anc, `3b63c78a` anc; Markets `4f91af3` anc. RESOLVED_TO.jsonl lines: 82 at `a7ea3e9a~1`, 109 at `a7ea3e9a` and HEAD. 33 distinct `task:merge-held:` ids in `a7ea3e9a`. `claims-20261124/MERGES_BRIEF_RUN_248_TICKET_27.txt` 981 lines; `MERGES_RUN_248_TICKET_27.json` 60 merges. `tools/kgraph/resolve.py`: cutoff 0.9 :197, :369; under-cutoff kept as Task :252-253; `undo` :375. auditor_called --ticket 27: exit 0; last line "run 249 | frankie-performance-auditor | ...".
(3) Pieces: names merged: 27 RESOLVED_TO lines. Each its own line: +27 lines. Can be taken back: resolve.py:375 undo. On today's new claims: brief covers the whole graph (2,694 claims), per the file.
(4) Confidence cutoff (allowed, Greg 2026-11-23): each of the 33 under it is recorded as a Task in the graph (33 ids counted). Nothing dropped by count: 27 + 33 = 60.
(5) EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT

## Ticket 30
(1) What is missing: "The graph's own count of documents read is stale (its refresh waits on the Markets checkout's history), and the handoff's commands for the real graph (`extract recheck`, `platform_scope mark`) were not run today."
Shown done by: "the count of documents read refreshed; `extract recheck` and `platform_scope mark` run on the real graph; what each printed"
(2) In git: Markets `d6b9fbd` anc (merge, 1 file); markets-data `f2530c86` anc, `9ca710bc` anc (2026-11-29T14:52, 15 files +1065/-42: Evaluation +60, EVALUATES +60, Source +8, Claim +16, Task +4, AgentRun +108, Metric +400 ...), `72506b2c` anc, `b21156e3` anc. What each printed is in the ticket file as the main session's run; not re-run. auditor_called --ticket 30: exit 0; last line "run 176 | frankie-performance-auditor | ...".
(3) Pieces: count refreshed: the printed figures in the file; Source +8 and DEPENDS_ON +1 in `9ca710bc`. recheck: 60 Evaluation lines in `9ca710bc` match "marks_written": 60. platform_scope mark: "new": 0, no graph line expected. What each printed: in the file. The file's own words: "the whole suite was run on the scratch copy, not again on the real graph after the write; `test_ingest_artifacts.py` has four failing checks on the data as it stands".
(4) Nothing replaced, only added: recheck marks are Evaluation nodes beside claims; `9ca710bc` has 42 deletions, which by stat fall in MANIFEST.json (84 lines changed) and elsewhere; I did not read which lines.
(5) EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT

## Ticket 31
(1) What is missing: "Whether the files added to markets-data today have their MANIFEST.json entries: not checked."
Shown done by: "every file added to markets-data today has its MANIFEST entry, or the ones that do not are named"
(2) In git: Markets `703e77c`, `60f8086`, `5a9579d`, `20c13a1`, `cd19085`, `6b99c04` anc; `tools/kgraph/manifest_check.py` at tip, `--range` :151. markets-data `557a3b0`, `84439dbd`, `ef6f54ba` anc. My own `git diff --diff-filter=A --name-only --no-renames 557a3b0 84439dbd | wc -l` = 142, the ticket's figure. Counts (25 checks) are reviewer run 193's; not re-run. auditor_called --ticket 31: exit 0; last line "run 205 | frankie-performance-auditor | ...".
(3) Pieces: the ones that do not have an entry named: the 142, by the command (reviewer run 193's run); count reproduced by git above. The file leaves open whether 398 entries under "file"/"address"/"package_path" count.
(4) No research surface touched.
(5) EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT

## Ticket 46
(1) What is missing: "Greg, 2026-11-24: "we just have toncome up with a solution to stop that vonsolidation drift. Make it a tciket to fix it". Every new read adds claims, and nothing runs the pass again, so the graph drifts back to old and new claims side by side with nothing to say which stands. That is what misled a fresh agent in both of today's tests."
Shown done by (box 1): (box 2): "The date fault that refused a true pair today (a folder's date read as the document's) cannot return: a check holds it"
(2) In git: 32 at `05f329a9~1`, 81 at `05f329a9` and HEAD. 15 `APPLY_read-*` files; `HELD_PAIRS_NOT_APPLIED.json` 22 pairs; `REVIEW_RUN_277_TICKET_46_THE_78_PAIRS.md` at HEAD. Count 16 passed is builder run 244's on Markets `141af10`. auditor_called --ticket 46: exit 0; last line "run 285 | frankie-performance-auditor | ...".
Each with reason and run: `ee1c5f1`. Manual: tools/README_AGENT_PROGRAM.md:95-104 ("A read is NOT finished until ... status shows it ...").
(4) Rules: candidate narrowing (`7b667d7`, 10,177 against 16,679 pairs): README :95-99 says the pairs the older rule would also have proposed are counted at the brief's foot and `brief --wide` lists them all. Held and refused items: the 7 refused are on the reads' Task lines in `05f329a9` (refused counts 1+1+2+3 = 7 across four Tasks); the 22 held are in a JSON file under `builder-20261124/`; I found no `held` field on the Task lines of `05f329a9` (grep `"held..."`), so I found no record of the 22 in the graph itself.
(5) EVERY PIECE OF THE DONE-LINE HAS EVIDENCE IN GIT

## Speculation (labelled)
- Ticket 46: I did not run it.
- Ticket 14: platform `dcbf7dd`/`dca205b` may be builder runs 238/242's commits; not tied by me.

## Open after this read
- For a builder: ticket 46, the 22 held pairs have no record in the graph that I found (05f329a9 graph/nodes/Task.jsonl, no held field); ticket 13, .claude/agents/builder.md:14 still says diff first (his to say).
- For the main session: ticket 14's file lists open item 1 as unbuilt while Markets `20ffb81` names it; name commit ids for builder runs 238, 242, 246; ticket 15 cites decisions-file line 7414, the quote is at :7415-7416.
- What code cannot hold: runs 1 to 106 figures (ticket 19); stopping a run at a limit (ticket 18).
