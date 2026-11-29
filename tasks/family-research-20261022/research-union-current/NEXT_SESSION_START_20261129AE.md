# Start page AE, 2026-11-29 (written at the close of the twenty-seventh session). The page before this one: `NEXT_SESSION_START_20261124AD.md`.

Greg, 2026-11-29, his last instructions of the twenty-seventh session: "I don't want to run out of context";
"When start new session?"; "Let's do new workflow in new chat". Earlier the same session: "Let's get groups of
agents working at the same time so we can get this done soon"; "If they need more to complete the jobs then give
it to them. We don't want to stop just because of the limits. And the builders should stay on the tickets/groups
until it's completed"; "Let's keep on other tickets too while the long one is working".

TEN OF THE 48 TICKETS ARE MARKED DONE: 03b, 21, 31 (before); 15, 18, 19, 27, 37, 25, 46 (the twenty-seventh
session). `python3 -m tools.kgraph.auditor_called --data <data>` exited 0 at the close (see the foot of this page
for its last line).

## JOB 1: THE ONE RUN HE HAS ALLOWED, FOR TICKET 43 (his word: "Let's do new workflow in new chat")

His go, 2026-11-29: "you have my go", then "Go". It is ONE run and it is NOT USED: GitHub run 9 of the platform's
workflow stopped itself in 13 seconds before the tape was opened (the workflow fetched the follower's code with a
token that is empty in that repository), and his "Re-run" was skipped (the workflow runs only on a first attempt).
The fault is fixed (platform `de2d342`): the follower's code is fetched with no credential and its graph is pushed
with the deploy key the run already uses.

WHAT THE RUN IS, as told to him: trade day 2023-10-02; the stored tape from 18:30 to 18:35 Eastern; the same
execution plan as run 058313bb; no decider, no answers, no phone page; it writes its own branch
`paper-runs/<run id>` and the follower's branch `graph-follow/<run id>` in markets-data and nothing else; about
five minutes of tape, then up to ten minutes waiting for the follower; no model is called.

HE STARTS IT (only he can: the job runs only when DavisAI1974 presses the button, on a first attempt). On GitHub:
paper-trading-platform, Actions, "Purchased NG MBO paper replay", "Run workflow", then:

| Field | Value |
|---|---|
| Use workflow from | branch `ccr-90468471-cjaqem` (or the new session's branch, once it holds `de2d342`) |
| go_file | `paper-trading/go/go-20261129-ticket43-follower.json` |
| data_ref | `fc2ecada9dd903da9ed84cce8492048b22c3b3dd` |
| graph_follower | checked |
| markets_ref and graph_ref | the branch that holds the follower code and the graph (`ccr-90468471-cjaqem`, or the new session's) |
| follower_wait_minutes | `10` |
| greg_go | checked |
| trade_day | `2023-10-02` |
| tape | `purchased-archive` |
| original_run | empty |
| execution_plan | `ngx3-12be6ea6e40347def5f574b1c2f36093bba99200.json` |
| market | `nymex-ng` |
| message_budget and event_budget | `825874` |
| stop_after_minutes | `30+5` |
| phone_page | unchecked |

It will show as run 10. NOT PROVEN until it runs: that the deploy key may write a branch named `graph-follow/...`.
If the run opens the tape and that last step fails, the go is used and another run needs his word. WHEN IT HAS
RUN: read the job's steps and log (the GitHub tools: `actions_list`, `get_job_logs`), the branches
`paper-runs/<id>` and `graph-follow/<id>`, the receipt and the follower's log; record it in the decisions file;
bring the follower's graph in on his word if it is to be kept; then ticket 43's box (its state is in `43.md`).
He asked whether Claude can start the workflow itself: that is the first question added to the sheet at this
close (the workflow's own line lets only him start a run; Claude has a tool that could try and has not used it).

## READ FIRST, EVERY SESSION (his word)

Unchanged from page AD, its section of the same name: read ALL EIGHT files of `frankie_handoff_20261123_2/` whole
(beside this page), the verifier plan, then `READ_FIRST_UNTIL_THE_AGENTS_PART_IS_DONE.md`. THERE ARE FOUR KINDS OF
AGENT (scout, builder, reviewer, performance auditor). No general agents. Then read the decisions file
(`root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md`) from "## Twenty-seventh session" to its end, and
`paper-trading-20261123/BRIEF_STANDING_20261124.md` whole (what every agent's brief points at; three sections
were added on 2026-11-29).

SAY IN YOUR FIRST MESSAGE: which Pocock skills are in your list (in the twenty-seventh session:
`mattpocock-skills:` `diagnosing-bugs`, `tdd`, `prototype`, `research`, `domain-modeling`, `codebase-design`,
`code-review`, `resolving-merge-conflicts`, `wizard`, `grilling`, `writing-for-agents`), and whether
`paper-trading-platform` has push access (it did in the twenty-seventh session).

THE AGENT TYPES TRAP: `scout`, `builder`, `reviewer` and `frankie-performance-auditor` load from
`/home/user/Markets/.claude/agents/` only after a new message from him. If they are "not found" in the first
turn, do NOT use a general agent: do the set-up, and they are there after his next message.

## HOW THE WORK IS RUN NOW (his words of 2026-11-29; the detail is in the standing brief)

- GROUPS OF AGENTS AT THE SAME TIME. One builder for one chain of files; no more than 20 agents at once (the
  harness's own cap).
- A LIMIT IS A FIGURE REPORTED AGAINST, NOT A STOP. Limits are still written, pushed and told to him before a run
  starts.
- A BUILDER STAYS ON ITS TICKET OR GROUP UNTIL IT IS DONE. It is answered by `SendMessage` to the same agent: the
  SAME run number. Each later hand-back is recorded with `run_record append --corrects`, the report made again
  from the whole transcript, and `run_record keep` (it keeps the earlier part as `run-NNNN.partK.jsonl.gz`). The
  scratch helper for this was `reccont.sh`; write it again from this description.
- EVERY RUN HAS ITS AUDITOR'S ROW, the later parts of a run that went on included. The auditor goes out when the
  run it audits is back; its report's first line is `# Performance auditor run N` and each audited run has its own
  `## Run NNN`. No box is marked before `auditor_called --ticket NN` exits 0.
- ONE REVIEWER READ FOR A TICKET, THEN ONE BUILDER PASS. No read after read.
- A HAND-BACK CAN BE LOST: an agent that hands back, goes on, and hands back again is refused by the harness. If
  a notification says so, ask it by message for its report again.
- AGENTS IN FLIGHT DIE WITH THE SESSION. Before a close: tell each builder by message to finish the point it is
  on, push and hand back; record and audit each; only then write this page.
- REAL DATA IS WRITTEN BY THE MAIN SESSION ONLY, tried first on a scratch worktree of markets-data
  (`git worktree add --detach /home/user/md-apply HEAD`), one writer at a time, committed at once.
- TELL HIM WHEN IT IS TIME FOR A NEW CHAT, before the context is short, and print the drop-in.

## Set up before anything else

- Put the session's Markets, markets-data AND paper-trading-platform branches on top of `ccr-90468471-cjaqem`
  (heads in the table below). markets-data must hold its WHOLE history (`git fetch --unshallow` of that branch
  only; never fetch every branch of Markets: it is over 32 GB). Put the platform checkout ON ITS BRANCH TIP, not
  detached on an old commit (the artifact load names whatever the checkout is on).
- The environment's set-up script was replaced in the twenty-seventh session (he approved it): it clones the
  platform, installs pyarrow and the platform's requirements, makes the bare folder of `root-rows-20231002` at
  `/home/user/planes.git`, and fetches the `paper-runs/*` branches of markets-data. UNPROVEN until this session:
  check each of those is there. NOT in it yet, installed by hand last session: `pip install networkx` (one check
  of `test_stage4a_graph_store.py` needs it); `anthropic` and `matplotlib` are missing too (two checks of the
  token test, which is on hold).
- The working copies' platform link: `ln -s /home/user/paper-trading-platform /home/user/wt/paper-trading-platform`
  (without it 63 checks of `test_defend.py` fail in a builder's worktree).
- Checks: `MARKETS_DATA=<data> [MARKETS_PLANES_GIT=/home/user/planes.git] python3 -m pytest
  tests/agent_program/<file> -q -rs -rf -p no:cacheprovider --basetemp=<a folder OUTSIDE every git repository>`.
  ONE heavy file at a time on the machine (runs side by side are killed for memory, exit 137). The long files and
  their times are in the standing brief. markets-data must be CLEAN (committed) while a check runs.
- A builder's working copy: `git worktree add` under `/home/user/wt/`; it pushes `<its branch>:<the session's
  branch>`, fetches and merges when refused, never forces.
- Recording a run: `python3 -m tools.kgraph.run_plan write`, `run_record report|append|keep`, the ticket's entry
  in `tickets-44-20261124/TICKET_RUNS.json`, commit at once. An auditor's line then gets a correcting line with
  `audits` and `audit_report{repo,path,commit}` (the scratch helper was `recaud.sh`; write it again).

## Where things are (check each with git before trusting it; `python3 -m tools.kgraph.context --budget 6000` now opens with CURRENT VERSIONS)

| Repository | Branch | Head |
| --- | --- | --- |
| Markets (code) | `ccr-90468471-cjaqem` | see the foot of this page |
| markets-data (records, graph, tickets) | `ccr-90468471-cjaqem` | the commit that holds this page |
| paper-trading-platform (our change; push access) | `ccr-90468471-cjaqem` | `de2d342` |
| paper-trading-platform, the old runner's rule commits | `claude/tasty-runner` | read by name by the rule-versions walk |
| markets-data, the go for the one run | `paper-trading/go/go-20261129-ticket43-follower.json` | at `fc2ecada` |
| markets-data, the stored planes of the four trade days | `root-rows-20231002`, `-20231003`, `-20231017`, `-20231018` | `360fdaa`, `c8a0b75`, `733442a`, `1bd670e` |
| Markets, Codex's discovery pipeline (ticket 47, LAST) | `od-refrag/markets-handoff` | `93ac56f` (only its README is read) |

Agent runs are recorded through 285 (280 and 283 have plans and were not started: see below). THE NEXT RUN IS 286.

## Where the work stopped, group by group

Each worked ticket's own file ends with its state. `tickets-44-20261124/GROUPS.md` has the table of groups.

| Group | Where it stands | Next |
|---|---|---|
| G01 (01, 02, 03, 11) | 02 and 03: the three small points of the fifth read are built (builder run 223: Markets `5a5b4df`, `55abdea`, `7fe4a97`; `test_defend.py` 88 passed). The eight grounds have their commit (markets-data, `claims-20261124/decider_v1/`): all ten claim files REGISTER on a scratch graph under run:0119. | `test_outcome.py` whole on the tip. Then boxes 02 and 03 (`auditor_called --ticket`). Then ticket 01's four steps: they write into the REAL graph (the main session, scratch first) and need a challenger that is not the proposer: its limits told first. |
| G03 (04) | The 11 failing checks cleared (run 223, `ea885fb`; 79 passed). The ONE reviewer read (run 279) was out at the close: see the foot. | The one builder pass on its open list; then the box. Then G04 (05, 06, 09), the same chain of files, the same builder. |
| G05 (25, 26, 37) | 25 and 37 DONE. | 26 waits on 06. |
| G06 (20, 32) | UNBLOCKED. Scout run 282 located it: THE 15 QUESTIONS ARE WRITTEN NOWHERE (topics only, decisions file 7113 to 7128 and 7249 to 7264); no short page exists and no command writes one. | `32.md` has the four steps in order. Auditor run 283 (plan in git) is owed for scout run 282. |
| G07 (38, 39) | Points 6 and 7 of parts C and D built; the known-at table complete (`KNOWN_AT_TABLE_38_20261129.json`, 63 layers). Builder run 222 was on parts A, B and E at the close: see the foot. | ONE reviewer read with the stored planes present; then ticket 14's two packet-file points (`serve.py`, `signal_packet.py`) by the same builder. |
| G08 (18, 19) | DONE. Three failing checks cleared at the close and a loader fault fixed (run 221). | |
| G09 (12, 13, 14, 15, 03b, 16) | 15 and 03b DONE. 14: the read complete (runs 182, 183, 231, 233); the platform pass done (run 242); the Markets side done (run 246, eight points, `test_decider_loop.py` 23 passed). | 14's box after the two packet-file points and `auditor_called --ticket 14`. 12: a write-up. 13 and 16: his (the sheet). |
| G11 (27, 30, 31, 21, 44, 46) | 21, 27, 31, 46 DONE. 44: the whole suite run with every failure named (`suite-20261129/`, `44.md`). | 44: two open failures (`test_stage6_swarm.py`, the token test's missing modules); the files to run again on the tip are listed in `44.md`. 30 waits on 44. |
| G12 (40, 41, 43) | 43: built in the platform; the workflow fixed; waits on JOB 1 above. | The run, then 43's box. 40, 41: the 30 minute test, his go, told with its limits. |
| G02, G10, G13, G14, held | Not started: each needs his go or his decision. | The sheet. |
| G15 (47) | LAST, on his word: after the 30 minute test without the operator coefficients. | |
| Ticket 45 | The independent review at the end. | After every worked ticket. |

ALL CODE OF THE TWENTY-SEVENTH SESSION IS MARKED "PROPOSED, NOT YET READ BY THE REVIEWER" in its commit. Nothing is
on the trunk. The repositories go private when the build is done: that step is his; remind him.

## Faults of the twenty-seventh session that are still open (the main session's own)

- THE GRAPH'S AGENT-RUN FILE HOLDS REPEATED LINES. `ingest_agent_runs` was run on the real graph twice before
  builder run 221 found that each load wrote every earlier revision of a run again (fixed, Markets `62b0b28`).
  Taking the repeated lines out is a deletion: his to say (the sheet).
- SEVEN TRUE PAIRS WERE REFUSED by the graph's order rule and are not linked (ticket 46's foot; the sheet).
- CHECKS STOOD ON RECORDS THAT GROW: three files failed for that reason and were fixed; others may. The rule is
  in the standing brief now (a check on a real record names the commit it reads it at).
- `test_decider.py` HAS NO WHOLE COUNT: killed for memory twice (the suite's run and builder 222's). Run it alone.
- NOT RUN WHOLE ON THE TIP since the last changes: `test_outcome.py`, `test_stage3_proposer.py`,
  `test_ingest_artifacts.py`.
- THE SET-UP SCRIPT is unproven and lacks networkx.
- `paper-trading-20261123/MANIFEST.json` was last written before the close's files: `python3 -m
  tools.kgraph.manifest_check write` for the folder again.
- AUDITOR RUN 283 (scout 282) is owed; auditor run 280's plan names reviewer 279 and the later parts of 244 and
  252 (those two were audited by run 285).

## Still his (none holds a builder; `paper-trading-20261123/to-questionnaire-what-only-greg-can-say.md` has each as one yes or no)

Tickets 07 and 08, 28, 10, 16, 22, 29, 36, 42; the auditor's row by a command with no model; the program's 20
trade columns; the trade-legs tables on the other days; the dipole_peaks polarity check; `LEAN_NS` and `LINE_NS`
beside the two functions; real tape rows for seven platform checks; the [figure deleted] figure; ticket 13 (diff first, or
"the brief is the go"); and the four added at this close: Claude starting a workflow run on his go; the repeated
agent-run lines; the seven refused pairs; the 15 questions. The 30 minute test of the deciders needs its own go,
told with its limits. Ticket 47 after it. Ticket 45 at the end.

DO NOT ASK HIM WHAT HE HAS ALREADY ANSWERED: the sheet's first section lists it.

## THE FOOT: what came in after this page was first written (the same close)

- G03, TICKET 04: THE ONE REVIEWER READ IS IN (run 279) AND THE DONE-LINE IS NOT MET. Two things: the afterwards
  brief gives the after-the-fact record to a reviewer with no challenge of its own on record (`afterwards.py:336`);
  and three checks of `test_outcome.py` fail at the tip because of Markets `4f37c17` (ticket 14's point 5), which
  goes against ticket 04's rule. FIRST STEP for this ticket: the main session RULES on that conflict from the
  plans' words (`04.md` names where), then the ONE builder pass on the reviewer's three points. No second read.
- G07, TICKET 38: PARTS A, B AND E ARE BUILT AND PUSHED (builder run 222, tip `64b07f5`): every column of every
  layer goes to the decider by the known-at table; 425 of the sheets' 458 columns to the packet, 13 to the
  afterwards layer, 20 the program's own. THE CHECK FILES DID NOT FINISH (`test_decider.py` killed for memory
  twice). A first question's folder is 263 MB. Next: the checks to a count, then the one reviewer read (`38.md`).
- Markets head at the close: `64b07f5`. The platform's: `de2d342`.
- Auditor runs 280 (reviewer 279) and 283 (scout 282) are in; neither is owed. Auditor run 226 covers builder run
  222, the whole of it.
- ONE CHECK FAILS AT THE TIP, owner not found: `test_the_two_lines_at_earlier_signals_come_from_the_journals_own_question_rows`
  ("6001 estimated tokens, budget 6000").
- THE AUDITOR CHECK AT THE CLOSE: `python3 -m tools.kgraph.auditor_called --data /home/user/markets-data` EXITED 0.
  Its last line: `COUNTS runs=285 not_audited=0 record_only=106 with_own_row=126 outside_roster=26 auditor_runs=53
  no_report=0 plan_no_line=0`. Every run of the twenty-seventh session has its auditor's row (auditor run 226
  covers builder run 222 whole). The next run is 286.
- From auditor run 226, for the next builder of ticket 38: a whole run of `test_decider.py` at 03:26 gave 7 failed,
  32 passed in 953 s, before the builder's last changes; the builder then ran the failing ones in subsets. So the
  whole file's count at the tip is NOT known. Three whole runs were killed for memory, not two.
- WHAT THE AUDITORS FOUND IN COMMON (five reports of this close): most of a builder's time and replies went on
  calls that only waited on a check (about 60 to 75 percent of the wall clock in runs 222 and 246). In a builder's
  brief: start a long check ONCE in the background and be woken when it ends; never poll.
