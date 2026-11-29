# Start page AG, 2026-11-29 (written at the close of the twenty-ninth session). The page before this one: `NEXT_SESSION_START_20261129AF.md`.

Greg, 2026-11-29, his words of the twenty-ninth session: "Leave" (the follower's graph stays on its branch); "Let's get
groups of agents going to finish what is left"; "When we get to the point where the list of questions has to be
answered to do anything more we'll go over them"; "16 retire the 3"; "Keep building other tickets while that runs";
"When these agents are done start new session". How each was taken is in the decisions file under "## Twenty-ninth
session".

NINETEEN OF THE 48 TICKETS ARE MARKED DONE: 03b, 21, 31, 15, 18, 19, 27, 37, 25, 46, 43, 32, 02, 01, 03, 38, 14, 04
(before); 16 (the twenty-ninth session). Any marked at the very close are named at the foot.

## READ FIRST, EVERY SESSION (his word)

Unchanged from page AF, its section of the same name: read ALL EIGHT files of `frankie_handoff_20261123_2/` whole
(beside this page; four at its top and four under `.claude/agents/`), the verifier plan (Markets
`research/kalshi/FRANKIE_INDEPENDENT_SCIENTIFIC_VERIFIER_PLAN.md`), then `READ_FIRST_UNTIL_THE_AGENTS_PART_IS_DONE.md`.
THERE ARE FOUR KINDS OF AGENT (scout, builder, reviewer, performance auditor). No general agents. Then the decisions
file (`root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md`) from "## Twenty-ninth session" to its end, and
`paper-trading-20261123/BRIEF_STANDING_20261124.md` whole (its last section is this session's; add the next one's).

SAY IN YOUR FIRST MESSAGE: which Pocock skills are in your list (the same eleven three sessions running) and whether
`paper-trading-platform` has push access (it did).

THE AGENT TYPES TRAP, seen again: `scout`, `builder`, `reviewer` and `frankie-performance-auditor` load from
`/home/user/Markets/.claude/agents/` only after a new message from him, once the Markets branch is on the working
head. In the first turn: do the set-up, write the first group's limits, push, tell them to him. Send the agents at
his next message with the briefs already written. The three `aws-*` agent types are retired (ticket 16); a session
cut from an old tip may still list them: do not use them.

## What he has settled about how the work is run (do not ask again)

Everything on page AF's list stands. Added in the twenty-ninth session:
- THE SHEET'S QUESTIONS WAIT UNTIL THEY STAND IN THE WAY: work every ticket that needs no answer of his; when nothing
  more can move without his answers, tell him and go through the sheet with him then.
- A scout or a builder that hands back short is SENT ON BY MESSAGE, the same run number (`SendMessage` to its agent
  id); each later hand-back is recorded with `--corrects`, the report made again from the whole transcript, the
  earlier part kept; the later part gets its own auditor run.

## Set up before anything else

- Put the session's Markets, markets-data AND paper-trading-platform branches on top of `ccr-588c1e7c-mzmdb6` (heads
  at the foot). Fetch that one branch of each; never every branch of Markets. The platform's session branch is cut
  from its `main`, which is NOT inside the working branch: `git checkout -B <session branch>
  origin/ccr-588c1e7c-mzmdb6` there, then push.
- ALSO FETCH BY NAME, in the platform checkout: `codex/strategy-trades-and-mbo-capture` and `claude/tasty-runner`.
- `python3 -c "import networkx"` (it WAS there this session, from the set-up script). Still missing by design:
  `anthropic`, `matplotlib` (the token test's own checks; `test_stage8_token_test.py` fails 2 for that reason).
- `mkdir -p /home/user/wt && ln -sfn /home/user/paper-trading-platform /home/user/wt/paper-trading-platform`.
- THE DISK: one working copy of Markets is about 5 GB. `df -h /home/user` before adding one; remove a finished one.
- THE MEMORY: 15 GB. ONE heavy check file at a time over the whole machine. `test_decider.py` in slices of seven with
  a plugin `slicer.py` (`pytest_collection_modifyitems` keeps `items[SLICE_FROM:SLICE_TO]`), `PYTHONPATH=<its folder>
  ... -p slicer`. `test_verify.py` whole takes 20 to 23 minutes; `test_ingest_artifacts.py` 6; `test_stage3_proposer.py`
  10 to 20; `test_consolidate.py` 4.5; `test_ingest_decisions.py` 2.5.
- Checks: `MARKETS_DATA=<data> MARKETS_PLANES_GIT=/home/user/planes.git python3 -m pytest tests/agent_program/<file>
  -q -rs -rf -p no:cacheprovider --basetemp=<a folder OUTSIDE every git repository>`.
- A SCRATCH COPY OF MARKETS-DATA for a write that is tried first: `git -C /home/user/markets-data worktree add
  --detach /home/user/<name>/markets-data HEAD` (the folder must be NAMED `markets-data`) and `ln -sfn
  /home/user/paper-trading-platform /home/user/<name>/paper-trading-platform` beside it (without the link
  `test_live_platform.py` skips 8 of 9).
- Recording a run: the three scratch helpers of this session, to write again from these lines. `rec.sh RUN AGENTID
  ROLE TICKETS REPORT_PATH TITLE STAGE TASK OUTCOME [CORRECTS] [CODE_COMMIT]`: `run_record report --transcript
  SUB/agent-<id>.jsonl --out <report> --title <title>`; `run_record append --data --run --transcript --role
  --agent-id --stage --task --outcome --tickets --agent-type [--corrects] [--code-commit]`; `run_record keep`; add
  the run to each ticket's list in `tickets-44-20261124/TICKET_RUNS.json` (indent 1); commit and push. `recfix.sh RUN
  TEXT key=json ...`: copy the NEWEST line of the run in `agent-runs.jsonl`, set the keys (`tokens_reported`, and for
  an auditor `audits` and `audit_report{repo,path,commit}`), set `corrects` to the text, append, commit, push. The
  harness's token total comes in the notification AFTER the hand-back.
- THIS SESSION'S TRANSCRIPTS of sub-agents are kept in `paper-trading-20261123/transcripts/` (runs 310 to 332).

## THE RULE FOR A WRITE INTO THE REAL GRAPH (held this session; the write itself is the next session's first job)

Scout run 323 (`paper-trading-20261123/scout-20261124/SCOUT_RUN_323_TICKET_39_CHECKS_ON_THE_REAL_GRAPH.md`) named the
check files that read the real graph AS IT STANDS: `test_decider.py`, `test_decider_v1.py`, `test_decider_v2.py`,
`test_decider_afterwards.py`, `test_consolidate.py`, `test_live_platform.py`, `test_ingest_artifacts.py`,
`test_stage3_proposer.py`, `test_stage4a_graph_store.py`, `test_stage4b_extract.py`, `test_stage4b_resolve.py`,
`test_stage4c_grounding.py`, `test_stage5a_context.py`, `test_stage6_swarm.py`, `test_stage7d_paper.py`,
`test_stage8_token_test.py`; not settled by the scout and run as well: `test_manifest_check.py`,
`test_stage7d_platform.py`, `test_stage4b_det.py`, `test_platform_scope.py`.
THE ONE WRITE THAT IS READY, tried on a scratch copy and NOT made on the real graph: (a) ticket 30's three commands
(`extract coverage`, `extract recheck`, `platform_scope mark`, each with `--data --markets --platform`); (b)
`ingest_agent_runs` and `ingest_artifacts`; (c) `defend register --run run:0319 --claim-file <each of the fifteen
files of claims-20261124/decider_v2/>`. On the scratch copy each ran without a refusal; what each printed is in
ticket 30's file and the decisions file. THE CHECK RUN ON THAT SCRATCH COPY (the main session's own, Markets
`b9773f3`): the sixteen short files ran, fifteen clean and `test_stage8_token_test.py` with its two known failures;
the four long ones (`test_consolidate.py`, `test_ingest_artifacts.py`, `test_stage3_proposer.py`, `test_decider.py`
in slices) were NOT run: the session closed first. THE NEXT SESSION: make the scratch copy again on the Markets
TIP (builder run 327 has since added two node types to `schema.py`), apply (a) (b) (c), run ALL the files above on
it, compare any failure with the same check on the data as it stands, then make the write on the real graph and
commit it at once.

## Where things are (check each with git before trusting it)

| Repository | Branch | Head |
| --- | --- | --- |
| Markets (code) | `ccr-588c1e7c-mzmdb6` | see the foot |
| markets-data (records, graph, tickets) | `ccr-588c1e7c-mzmdb6` | the commit that holds this page |
| paper-trading-platform (our change; push access) | `ccr-588c1e7c-mzmdb6` | `de2d342` (nothing changed in it this session) |
| markets-data, the one run for ticket 43 | `paper-runs/7be0085aaafd44478039048fdbc87512` | `e9b4136a` |
| markets-data, the follower's graph of that run (STAYS on its branch: his word, "Leave") | `graph-follow/7be0085aaafd44478039048fdbc87512` | `2b6ddcec` |
| markets-data, the stored planes of the four trade days | `root-rows-20231002`, `-20231003`, `-20231017`, `-20231018` | `360fdaa`, `c8a0b75`, `733442a`, `1bd670e` |
| Markets, Codex's discovery pipeline (ticket 47, LAST) | `od-refrag/markets-handoff` | `93ac56f` (only its README is read) |

## Where the work stopped, group by group

Each worked ticket's own file ends with its state.

| Group | Where it stands | Next |
|---|---|---|
| G01 (01, 02, 03, 11) | 01, 02, 03 DONE. | 11 waits on a trial's check, which needs a trial (his go). |
| G03 (04) | DONE. | |
| G04 (05, 06, 09) | 05 and 06: THE ONE READ (reviewer 310) AND THE ONE BUILDER PASS (builder 327: Markets `d51857c`, `a20374e`) ARE DONE; the foot says what the main session's own run gave and which box is marked. 05's line ends "shown on a real trial at the first pass on tape": his go. 09: PLANNED (`tickets-44-20261124/PLAN_09_DECISIONS_IN_THE_GRAPH_20261129.md`) and BUILT by builder 327 (`c19f5b3` to `b7c86be`), NOT READ. | 09: ONE reviewer read against its done-line and the plan's points [1] to [7] and the builder's four readings at the foot of `09.md`; then one builder pass. |
| G05 (25, 26, 37) | 25 and 37 DONE. 26: built with 06 (the plan's point [15]); the foot says whether its box is marked. | |
| G06 (20, 32) | 32 DONE. 20: THE CONTENT TEST DOES NOT PASS when each question is asked of the graph as its own task (scout 331): six answered, three in part, one not in the text. | 20 waits on HIM (the sheet): the go to read the documents that hold the missing answers, or what "the content test passing" is to mean. |
| G07 (38, 39) | 38 DONE. 39: THE SECOND DECIDER IS WRITTEN (builder 319, two parts; Markets `2527a9a`, `b719c6e`, `904506f`, `1459049`, `d66c259`); fifteen claim files in `claims-20261124/decider_v2/`; NOT registered on the real graph, NOT challenged, NOT tried. | The write above; then reviewer run 325 (its plan is in git: the independent challenge of each of the fifteen claims from its sealed brief; `defend challenge-brief`) and its auditor 326; apply the challenges; the box. |
| G08 (18, 19) | DONE. | |
| G09 (12, 13, 14, 15, 03b, 16) | 14, 15, 03b, 16 DONE. 16: the three `aws-*` agent files removed on his word (Markets `9add5dd`). | 12: its line asks for a read written into the graph (his go). 13: his (the sheet). 16's `aws-mcp` entry: his (the sheet). |
| G11 (27, 30, 31, 21, 44, 46) | 21, 27, 31, 46 DONE. 44: two checks that stood on a record that grew are fixed (builder 313: Markets `24d4802`, `b9773f3`). 30: its three commands tried on a scratch copy; what each printed is in `30.md`. | 30: the write above, then what each printed on the real graph, then its box. 44: what keeps its box open is at the foot of `44.md` (the two-reader review and the handoff, at the end). |
| G12 (40, 41, 43) | 43 DONE. | 40, 41: the 30 minute test, his go, told with its limits. It is also the first real state the second decider can be checked on. |
| G02, G10, G13, G14, held | Not started: each needs his go or his decision. | The sheet. |
| G15 (47) | LAST, on his word: after the 30 minute test without the operator coefficients. | |
| Ticket 45 | The independent review at the end. | Every commit of the twenty-seventh, twenty-eighth and twenty-ninth sessions is marked PROPOSED. |

Nothing is on the trunk. The repositories go private when the build is done: that step is his; remind him.

## WHAT IS LEFT THAT NEEDS NO WORD OF HIS (it is short)

(1) The write into the real graph, as above; ticket 30's box on it. (2) Ticket 39: the challenge (runs 325, 326),
its box. (3) Ticket 09: the one read, the one pass, its box. (4) The main session's own runs named at the foot, if
any is owed. AFTER THOSE, EVERYTHING ELSE WAITS ON HIM: tell him so and go through the sheet with him, as he said.

## Still his (the sheet, `paper-trading-20261123/to-questionnaire-what-only-greg-can-say.md`, has each as one yes or no)

As page AF lists, less what he answered this session (the follower's graph: leave; ticket 16: retire the three),
plus three added in the twenty-ninth session: ticket 20 (the reads, or what the test is to mean); the `aws-mcp`
entry of `.mcp.json`; the second decider has no real state to be checked on until the first pass on tape.
DO NOT ASK HIM WHAT HE HAS ALREADY ANSWERED: the sheet's "ANSWERED" sections list it.

## Faults and findings of the twenty-ninth session

- THE MAIN SESSION'S OWN: it told him the first group's token limits added to 2,010,000 (they add to 1,860,000;
  corrected in the record); it listed ticket 13 among the tickets it could finish alone (13 is on his sheet;
  corrected to him); its summary of ticket 16 to him left out the `aws-mcp` entry, so his "retire the 3" could
  only cover the three files; its briefs wrote `PAPER/` as if it were a folder and three scouts lost calls on it.
- THE AUDITORS' COMMON FINDINGS: every builder's and reviewer's own tally of its tool calls was short (by 1 to 11);
  most of a long run's wall clock is waiting on check files (2,253 of 2,505 s for reviewer 310; 2,686 of 2,847 s
  for builder 313); a builder ran a whole-file check in a working copy it went on editing (run 327). Each is in
  the standing brief's last section.

## THE FOOT: the state at the close

- NO AGENT WAS IN FLIGHT at the close. Agent runs are recorded through 332; every run of the session that ran (310 to
  324 and 327 to 332) has its auditor's row. Runs 325 (reviewer) and 326 (its auditor) have plans and were NOT
  started: they are ticket 39's challenge, after the write into the real graph. THE NEXT NEW RUN IS 333.
- Markets head at the close: `b7c86be`. The platform's: `de2d342` (unchanged). markets-data: the commit that holds
  this page. All three on `ccr-588c1e7c-mzmdb6`, pushed. No working copy is left under `/home/user/wt/`, and no
  scratch copy of markets-data.
- NO BOX WAS MARKED AT THE VERY CLOSE. Nineteen of the 48 stand marked.
- THE MAIN SESSION'S OWN RUN OF `test_verify.py` WHOLE ON THE TIP WAS STARTED AND NOT FINISHED (he asked that it
  carry into the next session so other work goes on beside it; a running check does not outlast the machine, so
  it is run again). THE NEXT SESSION'S FIRST BACKGROUND JOB, started in its first turn, the data as it stands,
  Markets `b7c86be`: `test_verify.py` whole (20 to 23 minutes; the builder's own count was 50 passed, on a working
  copy it went on editing, so that count stands on no commit). On it: ticket 06's box (its line: "evidence against
  a claim is a CONTRADICTS link in the graph, both standing; the session text shows open conflicts"; what the box
  does not say: the real graph holds no CONTRADICTS link yet, because no check has been made on a real trial) and
  ticket 26's box (first add the runs that worked on it to its list in `TICKET_RUNS.json`: 287, 309, 310, 312, 327,
  328; `auditor_called --ticket 26` exits 1 until then).
- CHECKS ON THE TIP AT THE CLOSE, the main session's own runs, the data as it stands, Markets `b7c86be`:
  `test_stage4a_graph_store.py` 15; `test_ingest_decisions.py` 16. On Markets `b9773f3`, on a scratch copy that held
  the write: `test_decider_v2.py` 13, `test_decider_v1.py` 4, `test_decider_afterwards.py` 13,
  `test_stage4a_graph_store.py` 15, `test_stage4b_extract.py` 14, `test_stage4b_resolve.py` 3 and 1 skipped,
  `test_stage4b_det.py` 6 and 2 skipped, `test_stage4c_grounding.py` 12, `test_stage6_swarm.py` 19 and 3 skipped,
  `test_stage7d_paper.py` 9, `test_stage7d_platform.py` 5 and 1 skipped, `test_manifest_check.py` 27,
  `test_platform_scope.py` 7, `test_stage5a_context.py` 18 and 2 expected failures, `test_live_platform.py` 9.
  FAILING: `test_stage8_token_test.py`, 2 of 23 (the two modules not on the machine). BUILDERS' OWN COUNTS, not the
  main session's: `test_ingest_artifacts.py` 30 (run 313, Markets `24d4802`); `test_verify.py` 50 (run 327, see
  above). NOT RUN this session by anyone: `test_outcome.py`, `test_defend.py`, `test_decider_loop.py`,
  `test_stage3_proposer.py`, `test_consolidate.py`, `test_decider.py`; builder 327 changed `verify.py` and
  `schema.py`, so they are run on the tip before the build is called clean.
- THE AUDITOR CHECK AT THE CLOSE: `python3 -m tools.kgraph.auditor_called --data /home/user/markets-data` EXITED 0. Its
  last line: `COUNTS runs=330 not_audited=0 record_only=106 with_own_row=146 outside_roster=26 auditor_runs=78
  no_report=0 plan_no_line=2` (the two plans with no line are runs 325 and 326, not started).
- THE FIRST GROUP OF THE NEXT SESSION, ready to be told to him with limits in its first message: reviewer for
  ticket 09's one read with its auditor; then, after the write into the real graph, reviewer 325 and auditor 326
  for ticket 39 (their plans are in git: 45 tool calls, 450,000 tokens, 60 minutes; 12, 120,000, 15 minutes).
