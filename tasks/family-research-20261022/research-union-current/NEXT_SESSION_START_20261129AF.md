# Start page AF, 2026-11-29 (written at the close of the twenty-eighth session). The page before this one: `NEXT_SESSION_START_20261129AE.md`.

Greg, 2026-11-29, his words of the twenty-eighth session: "Go for you doing workflow"; "Go for 43"; "And go for any
other agents". How each was taken is in the decisions file under "## Twenty-eighth session".

EIGHTEEN OF THE 48 TICKETS ARE MARKED DONE: 03b, 21, 31, 15, 18, 19, 27, 37, 25, 46 (before); 43, 32, 02, 01, 03, 38,
14, 04 (the twenty-eighth session). Ticket 04 was marked, TAKEN BACK and marked again the same day (below). The last line of
`python3 -m tools.kgraph.auditor_called --data <data>` at the close is at the foot of this page.

## READ FIRST, EVERY SESSION (his word)

Unchanged from page AE, its section of the same name: read ALL EIGHT files of `frankie_handoff_20261123_2/` whole
(beside this page), the verifier plan, then `READ_FIRST_UNTIL_THE_AGENTS_PART_IS_DONE.md`. THERE ARE FOUR KINDS OF
AGENT (scout, builder, reviewer, performance auditor). No general agents. Then read the decisions file
(`root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md`) from "## Twenty-eighth session" to its end, and
`paper-trading-20261123/BRIEF_STANDING_20261124.md` whole (two sections were added on 2026-11-29 in the
twenty-eighth session: what is different in a session, and the disk).

SAY IN YOUR FIRST MESSAGE: which Pocock skills are in your list (twenty-eighth session: `mattpocock-skills:`
`diagnosing-bugs`, `tdd`, `prototype`, `research`, `domain-modeling`, `codebase-design`, `code-review`,
`resolving-merge-conflicts`, `wizard`, `grilling`, `writing-for-agents`), and whether `paper-trading-platform` has
push access (it did).

THE AGENT TYPES TRAP: `scout`, `builder`, `reviewer` and `frankie-performance-auditor` load from
`/home/user/Markets/.claude/agents/` only after a new message from him. In the first turn: do the set-up, write the
first group's limits and tell them to him; they are there after his next message.

## What he has settled about how the work is run (do not ask again)

- CLAUDE STARTS A WORKFLOW RUN ON HIS GO ("Go for you doing workflow"). GitHub counts a start through the session's
  GitHub connection as his (`DavisAI1974`), so the workflow's own line lets the job run. Each run is still told to
  him with its limits first and needs his go; then Claude dispatches it (`actions_run_trigger`, string inputs).
- AGENTS GO OUT WITHOUT WAITING FOR A REPLY ("And go for any other agents"): an agent of the four kinds is started
  once its limits are written, pushed and told to him in the same message. NOT a go for the engine, the tape, a
  paper run, the 30 minute test, a swarm, a token test, Frankie, Granite, a pod, AWS or the trunk.
- Unchanged from page AE: groups of agents at the same time; a limit is a figure reported against, not a stop; a
  builder stays on its ticket or group until it is done (answered by `SendMessage`, the same run number; each later
  hand-back recorded with its report made again from the whole transcript, the earlier part kept); every part of
  every run has its auditor's row; one reviewer read for a ticket, then one builder pass; real data is written by
  the main session only, scratch copy first, committed at once; tell him when it is time for a new chat.

## Set up before anything else

- Put the session's Markets, markets-data AND paper-trading-platform branches on top of `ccr-c5bddb47-56g29o` (heads
  at the foot). Fetch that one branch of each with its whole history (`git fetch --unshallow origin <branch>`); never
  every branch of Markets. The platform's session branch may not exist on GitHub yet: make it at the tip and push.
- ALSO FETCH BY NAME, in the platform checkout: `codex/strategy-trades-and-mbo-capture` and `claude/tasty-runner`
  (`git fetch origin "<b>:refs/remotes/origin/<b>"`). Two things read them by name and fail without them.
- The environment's set-up script now installs networkx (he approved it in the session). UNPROVEN until a fresh
  session: check `python3 -c "import networkx"`. Still missing by design: `anthropic`, `matplotlib` (the token
  test's own checks; on hold).
- `ln -s /home/user/paper-trading-platform /home/user/wt/paper-trading-platform`.
- THE DISK: one working copy of Markets is 4.7 GB and the machine filled up once with nine. Remove a finished
  agent's copy as soon as nothing in it is unpushed. `df -h /home/user` before adding one.
- THE MEMORY: `test_decider.py` is never run whole. In slices of seven: a plugin `slicer.py` (it keeps
  `items[SLICE_FROM:SLICE_TO]` in `pytest_collection_modifyitems`), `PYTHONPATH=<its folder> ... -p slicer`; write
  it again from this line. 50 checks today, eight slices, the largest about 4.5 GB and 3 minutes.
- Checks: `MARKETS_DATA=<data> MARKETS_PLANES_GIT=/home/user/planes.git python3 -m pytest tests/agent_program/<file>
  -q -rs -rf -p no:cacheprovider --basetemp=<a folder OUTSIDE every git repository>`. One heavy file at a time over
  the whole machine. A queue that waits for "no other pytest" can starve for an hour behind builders: run the main
  session's own check as soon as a builder hands back, not behind a guard.
- Recording a run, as page AE says. The three scratch helpers of this session, to write again: `rec.sh` (report
  from the transcript, `run_record append`, `run_record keep`, the ticket's entry in `TICKET_RUNS.json`, commit),
  `recaud.sh` (an auditor's correcting line with `audits` and `audit_report{repo,path,commit}`, push, the check),
  `rectok.sh` (a correcting line with the harness's token total, which arrives after the hand-back).
- THIS SESSION'S TRANSCRIPTS of sub-agents are kept in `paper-trading-20261123/transcripts/` (runs 286 to the last).

## THE RULE THE MAIN SESSION BROKE, to hold from here

BEFORE ANY WRITE INTO THE REAL GRAPH: find which check files copy the real graph "as it stands" (a scout's job), and
run them on a scratch copy that holds the write. The registration of the ten claims (right by the plan) made seven
checks of `test_outcome.py` fail on the data as it stands, and ticket 04's box had to be taken back.

## Where things are (check each with git before trusting it; the short page gives them from the checkouts)

`python3 -m tools.kgraph.short_page --data <data> --markets <Markets> --platform <platform>` writes where things
are, the standing rules and what needs his go, from git alone (ticket 32). `python3 -m tools.kgraph.context --budget
6000 --task "<the task>"` is the graph's text beside it. The pair does NOT yet carry all a session needs (six of
sixteen questions are not in it): this page and the reading above still stand.

| Repository | Branch | Head |
| --- | --- | --- |
| Markets (code) | `ccr-c5bddb47-56g29o` | see the foot |
| markets-data (records, graph, tickets) | `ccr-c5bddb47-56g29o` | the commit that holds this page |
| paper-trading-platform (our change; push access) | `ccr-c5bddb47-56g29o` | `de2d342` (nothing changed in it this session) |
| markets-data, the one run for ticket 43 | `paper-runs/7be0085aaafd44478039048fdbc87512` | `e9b4136a` |
| markets-data, the follower's graph of that run (NOT in the real graph: his word) | `graph-follow/7be0085aaafd44478039048fdbc87512` | `2b6ddcec` |
| markets-data, the stored planes of the four trade days | `root-rows-20231002`, `-20231003`, `-20231017`, `-20231018` | `360fdaa`, `c8a0b75`, `733442a`, `1bd670e` |
| Markets, Codex's discovery pipeline (ticket 47, LAST) | `od-refrag/markets-handoff` | `93ac56f` (only its README is read) |

THE NEXT AGENT RUN NUMBER is at the foot.

## Where the work stopped, group by group

Each worked ticket's own file ends with its state.

| Group | Where it stands | Next |
|---|---|---|
| G01 (01, 02, 03, 11) | 01, 02, 03 DONE: the ten claims of the first written decider are registered on the real graph under the proposer's run 119 and each has an independent challenge on record (reviewer run 307). | 11 waits on 05. What the ten challenges raise is at the foot of `01.md`: for the check after a trial (05) and the refute wave (10, his go). |
| G03 (04) | DONE. Marked, taken back (seven checks of `test_outcome.py` stood on the real graph as it stands), fixed by builder run 287 (Markets `23444fd`: the checks read the graph at a named commit), and marked again on the main session's own run on the data as it stands: `test_defend.py` 88, `test_outcome.py` 20, `test_decider_loop.py` 30. | |
| G04 (05, 06, 09) | 05 and 06 BUILT, NOT READ: builder run 287, point by point as `PLAN_03b_04_05_06_v2.md` says (Markets `3f77478` to `2a9d590`, `tools/kgraph/verify.py`, `test_verify.py` 42 passed by its own count). The real commit ids and what the builder says of its own work are at the foot of `05.md` and `06.md`. | ONE reviewer read of 05 and 06 together (against their done-lines and the plan's bracketed points [9] to [21]), then one builder pass. 09 has no plan yet: a scout first. |
| G05 (25, 26, 37) | 25 and 37 DONE. | 26 waits on 06 (its section is 06's OPEN CONFLICTS). |
| G06 (20, 32) | 32 DONE. 20 NOT: the two sizes are on record (the pair 44,154 characters, the pile 117,066) but the content test does not pass (six of sixteen not in the pair, four in part). | 20: what would carry the six (the runs not scored; a checkout's whole history; the phone page; the one file a trial changes; run 47; a shallow checkout) is a question of what the graph's text takes for a session's task. A scout, then a plan. |
| G07 (38, 39) | 38 DONE, both boxes: the one read (run 286), the one builder pass (run 298), the known-at table's five changes (markets-data `f17a096a`); the main session's own run on Markets `b266cd9`: `test_decider.py` 50 checks clean in eight slices, `test_known_at.py` 9, `test_live_platform.py` 9. | 39 is unblocked (it waited on 38, 02 and 03): read `39.md`. |
| G08 (18, 19) | DONE. | |
| G09 (12, 13, 14, 15, 03b, 16) | 14, 15, 03b DONE. 14: every finding fixed with its commit or listed as open in `14.md` (five listed). | 12: its done-line asks for a scout's read written into the graph by the main session; the reads are his go (tickets 07, 08). 13 and 16: his (the sheet). |
| G11 (27, 30, 31, 21, 44, 46) | 21, 27, 31, 46 DONE. 44: the swarm check fixed (run 289). `test_stage3_proposer.py` whole on the tip: 22 passed, 1 skipped. `test_ingest_artifacts.py`: 28 passed, 2 failed (one from the platform branch not fetched, fixed in the set-up above; one, `test_session_text_without_artifacts_says_none_on_record`, stands on the real graph, which holds artifacts now). | 44: a builder for that one check (a named commit); run the file again; the token test's two modules are his. 30 waits on 44. |
| G12 (40, 41, 43) | 43 DONE: the one run he allowed ran whole (GitHub run 10); the follower started by itself. | 40, 41: the 30 minute test, his go, told with its limits. |
| G02, G10, G13, G14, held | Not started: each needs his go or his decision. | The sheet. |
| G15 (47) | LAST, on his word: after the 30 minute test without the operator coefficients. | |
| Ticket 45 | The independent review at the end. | After every worked ticket. Every commit of the twenty-seventh and twenty-eighth sessions is marked PROPOSED. |

Nothing is on the trunk. The repositories go private when the build is done: that step is his; remind him.

## Still his (the sheet, `paper-trading-20261123/to-questionnaire-what-only-greg-can-say.md`, has each as one yes or no)

As page AE lists, less the three he answered (Claude starting a workflow run; the agents; the 15 questions, written
from the topics, his to correct), plus three added in the twenty-eighth session: bring the follower's graph of the
one run into the real graph, or leave it on its branch; the two crypto and ng sheet columns that are values of the
20-second line (`onset_read_20s`, `exhaustion_20s_at_start`); skip or take when a packet gives a decider no ground.
The 30 minute test of the deciders needs its own go, told with its limits. Ticket 47 after it. Ticket 45 at the end.

DO NOT ASK HIM WHAT HE HAS ALREADY ANSWERED: the sheet's "ANSWERED" sections list it.

## Faults of the twenty-eighth session (the main session's own)

- A WRITE INTO THE REAL GRAPH BROKE CHECKS THAT READ IT AS IT STANDS (ticket 04's box taken back). Above.
- THE DISK FILLED: nine working copies. Above.
- A QUEUED CHECK RAN IN THE WRONG FOLDER after its working copy could not be made (it is how the first fault was
  seen); another sat behind a guard until its time limit and never ran (`test_ingest_artifacts.py`, second run).
- THE GRAPH'S AGENT-RUN FILE STILL HOLDS REPEATED LINES from before the loader's fix (his to say; the sheet).
- `paper-trading-20261123/MANIFEST.json`: `python3 -m tools.kgraph.manifest_check write` for the folder again.

## THE FOOT: the state at the close

- NO AGENT WAS IN FLIGHT at the close. Agent runs are recorded through 309; every part of every run of the session
  (286 to 309) has its auditor's row. THE NEXT RUN IS 310.
- Markets head at the close: `23444fd`. The platform's: `de2d342` (unchanged). markets-data: the commit that holds
  this page. All three on `ccr-c5bddb47-56g29o`, pushed. Every working copy under `/home/user/wt/` was removed after
  checking nothing in it was unpushed.
- THE NEXT WORK, in order of what is ready: (1) G04: ONE reviewer read of tickets 05 and 06, its auditor with it;
  then one builder pass. (2) Ticket 44: a builder for `test_session_text_without_artifacts_says_none_on_record`
  (it stands on the real graph), then `test_ingest_artifacts.py` whole. (3) Ticket 39 (unblocked). (4) Ticket 09: a
  scout, then a plan. (5) Ticket 20: a scout on what the graph's text would need to carry the six. (6) Ticket 26
  after 06 is read. Then what is his: the sheet.
- CHECKS ON THE TIP AT THE CLOSE, the main session's own runs unless said: `test_defend.py` 88, `test_outcome.py` 20,
  `test_decider_loop.py` 30 (Markets `23444fd`, data as it stands); `test_decider.py` 50 in eight slices,
  `test_known_at.py` 9, `test_live_platform.py` 9 (Markets `b266cd9`); `test_short_page.py` 20;
  `test_stage3_proposer.py` 22 and 1 skipped; `test_stage6_swarm.py` 19 and 3 skipped (builder's);
  `test_verify.py` 42 (builder's). FAILING: `test_ingest_artifacts.py`, 2 of 30 when last run (one of them the
  missing platform branch, fetched since; not run again). NOT RUN this session: the rest of the suite of ticket 44.
- THE AUDITORS' COMMON FINDING, again: a builder's wall clock is mostly waiting on long check files (half to
  nine tenths), and every builder's own tally of its tool calls was wrong (low by 4 to 33); the transcript's count
  is the figure. A builder also reported commit ids that do not exist: check each with `git cat-file -e`.
- THE AUDITOR CHECK AT THE CLOSE: `python3 -m tools.kgraph.auditor_called --data /home/user/markets-data` EXITED 0. Its
  last line: `COUNTS runs=309 not_audited=0 record_only=106 with_own_row=136 outside_roster=26 auditor_runs=67
  no_report=0 plan_no_line=0`.
