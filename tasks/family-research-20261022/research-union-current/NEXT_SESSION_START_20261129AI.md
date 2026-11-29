# Start page AI, 2026-11-29 (written by the thirty-first session while its last agents were still working; its foot says what was in flight). The page before this one: `NEXT_SESSION_START_20261129AH.md`.

Greg, 2026-11-29, his words of the thirty-first session, each recorded in the decisions file under "## Thirty-first session"
as he said it: "We should only be testing new changes or additions. We shouldn't be rerun things if they haven't changed";
"Definitely bring over codex. Don't use crypto number"; "We need to find ng number, not crypto"; "Do A"; "Because when we
do a trade tracking whether it goes with or against us is the most important thing"; "If it's going with us then we ride
it as long as we can"; "That's what all of our dipole research and everything else is for to figure out how long that run
will last after we make the trade"; "We should be looking at all of the data depth that we have to make decisions";
"I feel that the number was arbitrarily put in there and is now holding some significance it shouldn't".

TWENTY-FOUR OF THE 49 TICKETS ARE MARKED DONE (ticket 48 was added in this session): 03b, 21, 31, 15, 18, 19, 27, 37, 25,
46, 43, 32, 02, 01, 03, 38, 14, 04, 16, 13, 06, 26, 30 (before); 09 (the thirty-first session).

## READ FIRST, EVERY SESSION (his word)

Unchanged from page AH, its section of the same name: ALL EIGHT files of `frankie_handoff_20261123_2/` whole, the verifier
plan, `READ_FIRST_UNTIL_THE_AGENTS_PART_IS_DONE.md`; then the decisions file
(`root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md`) from "## Thirty-first session" to its end, and
`paper-trading-20261123/BRIEF_STANDING_20261124.md` whole (add the next session's section: its SUB folder, its branch).
FOUR KINDS OF AGENT, no general agents. SAY IN YOUR FIRST MESSAGE the Pocock skills in your list (the same eleven five
sessions running) and whether `paper-trading-platform` has push access (it did). THE AGENT TYPES TRAP held again: the four
types load only at his next message after the Markets branch is moved.

## What he has settled about how the work is run (do not ask again)

Everything on pages AF, AG and AH stands. Added in the thirty-first session:
- ONLY WHAT IS NEW OR CHANGED IS TESTED. A check whose code and whose input have not changed since its last recorded run
  is not run again: its saved count stands, named with the commit it was run on. An agent runs the check file it
  changes or writes and no other. A whole file is run once on the committed tip when the work on it is done.
- THE RULE FOR A WRITE INTO THE REAL GRAPH, as his word changed it: scratch copy first; on it, ONLY the check files that
  take what the write adds or changes as their input (named beforehand, from each file's own text); then the real
  write, committed at once. NOT "the whole suite".
- A "GO" OF HIS IS A GO FOR THE ONE THING LAST PUT TO HIM, nothing wider (the main session over-read one and brought
  Codex's files over before he had said so; said to him).
- A STOPPED AGENT CANNOT BE SENT ON (the harness refuses): it starts again under a NEW run number with its plan written
  first; the stopped run is recorded as stopped and still needs an auditor's row.
- THE NUMBER HAS NO STANDING. The [figure deleted] of the first written decider (a pooled crypto count, two days, the 30 minutes
  before an entry) is not used; the first decider is NOT tried in any run; no single figure on the flow line is sought
  for natural gas either. Question F of the sheet is answered.
- WHAT EVERY READ SERVES (his words above): whether the price goes WITH the trade or AGAINST it is the first thing
  tracked; a trade going with us is ridden as long as it goes; all the research is to tell HOW LONG THE RUN WILL LAST
  AFTER THE TRADE IS MADE; ALL the data depth is looked at to decide, not one line.
- CODEX'S DOCUMENTS ARE BROUGHT OVER AND READ: `strategy-20261123-codex/EVIDENCE.md` (34 lines) and `VERSIONS.md` (171 lines)
  are in the working branch since markets-data `7f6f9019` (byte for byte from `ad109214`); the rest of Codex's folder
  stays on its branch unless he says.

## Set up before anything else

As page AH's section of the same name, with the branch named at the foot. The helpers of the thirty-first session were
scratch files under `/home/user/h/` and are gone with its machine; write them again from page AH's lines and these:
`rec.sh`, `recfix.sh`, `handback.sh`, `slicer.py`; `ids.txt` (which agent id is which run, written as each starts);
briefs are written to files under `/home/user/out/briefs/` and an agent is started with a short prompt that names its
brief file (it keeps the main session's context small); a reviewer of ticket 45 writes ONE findings file outside git
and hands back 300 words; a wait for a heavy check names the heavy files only, anchored (`pgrep -f "^python3 -m pytest
tests/agent_program/(test_ingest_artifacts|...)"`), never every pytest.

## Where things are (check each with git before trusting it)

| Repository | Branch | Head |
| --- | --- | --- |
| Markets (code) | `ccr-57e9d43c-rwvpjl` | see the foot |
| markets-data (records, graph, tickets) | `ccr-57e9d43c-rwvpjl` | the commit that holds this page, or a later one named at the foot |
| paper-trading-platform | `ccr-57e9d43c-rwvpjl` | `de2d342` (nothing changed in it) |
| markets-data, Codex's blind strategy folder | `codex/ng-blind-20261123` | `ad109214` (two of its documents are brought over) |
| markets-data, the stored rows of each trade day | `root-rows-20231002`, `-20231003`, `-20231017`, `-20231018` | fetched by name when ticket 48 has his go |
| the rest | as page AG's table | |

## Where the work stopped, group by group

| Group | Where it stands | Next |
|---|---|---|
| G04 (05, 06, 09) | 06 and 09 DONE. 05: its line ends "shown on a real trial". | 05: the 30 minute test gives the real trial. |
| G07 (38, 39) | 38 DONE. 39: THE SECOND WRITE IS MADE (markets-data `94d4f788`): revision 1 of the sixteen claims registered AND challenged (reviewer 325, audited by 369); builder 380's one pass on the five points done (Markets `2b33a31` to `4522869`, audited by 381); revision 2 of the sixteen registered, NOT YET CHALLENGED. | Reviewer 382's sixteen challenges of revision 2 (see the foot); auditor 383; the THIRD WRITE applies them; `defend undefended` lists none; the box. |
| G12 (40, 41) | HIS GO FOR THE 30 MINUTE TEST IS GIVEN, with its limits (the go file `paper-trading/go/go-20261129-30-minute-test-decider-v2.json`: ONE trial on the session's machine, trade day 2023-10-02, minutes 30 to 60, the SECOND decider only, answers on; no model, no tokens, 15 minutes at most). The dry check was clean. NOT RUN. | Run it ONLY after revision 2 is challenged and applied (the third write). The command is in the decisions file and in `tools/decider/trial_with_decider.py --dry`. Then ticket 40's four things read from its output; tickets 05, 09 (real decisions into the graph), 41. |
| G02 (07, 08) | The fourteen reads are in the graph. Builder 368 is building the ties on the plan `tickets-44-20261124/PLAN_07_08_THE_TIES_20261129.md` (see the foot). Codex's two documents are brought over, NOT YET READ. | 368's hand-back; send it the write's commit `94d4f788` to pin its checks to; reviewer 363 (the one read), auditor 364 (also the stopped run 362); scouts 384, 385, 386 read Codex's two documents (reading scouts: at most four a session), auditor 387; the third write (the reads, then `rule_ties tie`, `rule_versions check --record`, revision 2 of the first decider's condition-4 with its claim ids) and that revision's own independent challenge; the boxes. |
| G06 (20) | The three reads are in the graph. | The content test once more by scout 365 on the ten questions (auditor 366); the box only if it then holds. |
| G09 (12) | Its line asks for a scout's read written into the graph by the main session: the second write did that. | Read its done-line against the second write; `auditor_called --ticket 12`; the box if it holds. |
| G11 (44) | The checks of `test_ingest_artifacts.py` are fixed (builder 367, Markets `21d8ac4`, `9b02f80`, `db3bdc9`, `5e4d290`; its auditor 359 out). | 44's other pieces wait on ticket 45 and the token test (its file). |
| Ticket 45 | THE 23 TICKETS MARKED BEFORE THIS SESSION ARE READ by two readers each (runs 374 to 377, audited by 378 and 379; findings under `paper-trading-20261123/reviews-20261124/ticket-45-readers-20261129/`). No reader named a marked ticket with a piece missing that its own file does not say. | At the end only the tickets marked after that are read (09 and later). Owed by the main session from the readers: ticket 14's file names no commits for builder runs 238, 242, 246; ticket 46 names run 209 where its state names 202. |
| Ticket 48 (new) | WRITTEN AGAIN on his words: how long the run lasts after a step, set beside everything in play at that step, from the step lines ALREADY STORED (`move_steps`, 32 columns a line; scout 394). The first plan (one figure) is set aside; nothing was calculated. | The new plan (an addition to `root/research_threads.py`, which made the counts already in git, from stored files only; the layers not on a step line joined at the step's tick by ticket 38's known-at table); the reviewer's read of it; his go, told with its limits and its counts of lines. |
| G13 (22, 23) | Located (scout 372): four control files, each with its direction empty because the figure the loop is steered by is his to choose. | His figure and his go. |
| G10, G14, held | 10, 36, 42: not yet / after the test (his answers). 17, 24, 28, 29, 33, 34, 35: his go or decision. | The sheet. |
| G15 (47) | LAST, after the 30 minute test. | |

Nothing is on the trunk. The repositories go private when the build is done: that step is his; remind him.

## WHAT IS LEFT THAT NEEDS NO WORD OF HIS

(1) Record what was in flight (the foot). (2) Reviewer 382's challenges applied in the third write; box 39. (3) THE 30
MINUTE TEST (his go is given): one trial of the second decider, then read its journal first for WITH or AGAINST. (4)
Builder 368's ties: reviewer 363, auditor 364; Codex's reads (384 to 387); the third write; boxes 07 and 08. (5) Ticket
20's content test (365, 366); ticket 12's box. (6) The small builder point: a line beside the [figure deleted] in Markets
`CLAUDE.md` (the dipole research section) and on the first decider's page saying what it is and that it is not used,
and the loop's control file saying the first decider is a record and is not run (his words and the date; nothing
taken out; the session's branch only). (7) Ticket 48's new plan and its reviewer's read, then his go.

## Still his (the sheet has each)

For ticket 48 when its plan is ready: his go. Ticket 22: the figure the loop is steered by, and his go. Not put to him
yet: ticket 29 (who makes the gold set); the auditor's row by a command with no model; the 20 columns of the crypto and
ng program's trades; the three `trade-legs` tables; the `dipole_peaks` check; `LEAN_NS` and `LINE_NS`; the seven unit
checks; the repeated lines of `AgentRun.jsonl`; the seven refused pairs; the two columns `onset_read_20s` and
`exhaustion_20s_at_start`; whether `.claude/agents/builder.md`'s line "show the diff and wait" is brought to his "As is".
From the second decider's builder: [P4] keeps "not later than the tick" (the main session's answer, his to correct).
The gos still to come: ticket 11's trial; the loop; the swarm; the token test.

## Faults and findings of the thirty-first session

- THE MAIN SESSION'S OWN: it was about to run the whole suite again on files that had not changed (he stopped it: the
  rule above); it took one "Go" of his as a yes to three things; it read "Don't use crypto number" as "measure nothing"
  and then planned a calculation of one natural gas figure without first looking at what is stored: a good part of it
  was already in git (`move_steps`; `strategy-20261123-claude/EVIDENCE_COUNTS.md`), found only when he asked what the
  number was for; it started six and five reading scouts side by side in the session before (the auditors' rows).
- THE AUDITORS' COMMON FINDINGS: every agent's own tally of its tool calls was off or approximate; several wrote scratch
  files their brief did not allow and removed them; an `auditor_called` loop of one reader was refused by the
  permission classifier.

## THE FOOT: the state when this page was written, and what was in flight

- IN FLIGHT WHEN THIS FOOT WAS WRITTEN (a later line below, if there is one, says how each ended):
  - BUILDER RUN 368 (tickets 07 and 08, the ties). Pushed so far to Markets `ccr-57e9d43c-rwvpjl`, read from the remote by
    the main session: ticket 07 [1] `6cd92f1`, [2] `b13c34e`, [3] `1a5a2ba`, [4] `eec56b1`, [5] `b9ee8af`, [6] `535f99a`;
    ticket 08 [1] `54320b3`, [2] `4bc63d0`, [3] `81a4375`. Its working copy `/home/user/wt/b368`, its scratch graph
    `/home/user/tmp-graph/362/`. NOT RECORDED. It is owed the write's commit (`94d4f788`) by message.
  - REVIEWER RUN 382 (ticket 39: the sixteen challenges of revision 2, from sealed briefs made from the real graph into
    a folder outside git). NOT RECORDED. If the session ended before it handed back: the briefs are made again with
    `defend challenge-brief`, and a new reviewer run with its own plan challenges them.
  - AUDITOR RUNS 359 (builder 367, and the stopped runs 358 and 326) and 395 (scout 394). NOT RECORDED.
- PLANS IN GIT, RUNS NOT STARTED: 363 (reviewer, the one read of 368's work), 364 (auditor of 362's stop, 368 and 363), 383
  (auditor of 382), 384, 385, 386 (scouts: Codex's two documents), 387 (their auditor), 365 and 366 (ticket 20), 392 and
  393 (the builder and auditor of ticket 48's FIRST plan: set aside, not to be started). THE NEXT NEW RUN IS 396.
- AGENT RUNS RECORDED IN THIS SESSION: 325, 326 (stopped), 336, 356, 357, 358 (stopped), 360, 361, 362 (stopped), 367, 369
  to 381, 388 to 391, 394. `auditor_called` at this point EXITS 1: not audited are 326, 358, 362, 367, 394 (359, 364 and
  395 give them their rows).
- THE SECOND WRITE: markets-data `94d4f788` (47 commands, each exit code 0; what each printed is in the decisions file).
  The scratch copy is removed.
- MANIFEST ENTRIES for the files the thirtieth and thirty-first sessions added to `paper-trading-20261123/` and to
  `graph/reads/` are OWED (`python3 -m tools.kgraph.manifest_check --data <data> --range ad208ee9..HEAD` lists them).
- Markets head when this was written: `7be4a93` on `ccr-57e9d43c-rwvpjl` (the main checkout stands at `4522869`). The
  platform's: `de2d342`. markets-data: the commit that holds this page.
- ADDED AFTER THE FOOT ABOVE: auditor 395 handed back and is recorded (scout 394: no limit passed; six spot checks hold).
  Still in flight: builder 368, reviewer 382, auditor 359.
- ADDED LATER: BUILDER 368 HANDED BACK ITS FIRST PART AND IS RECORDED (nine commits, Markets `6cd92f1` to `81a4375`, each id
  checked in git; `test_rule_ties.py` 23 passed on `81a4375` by its own run against its scratch graph). It is sent on
  by message with the write's commit (`94d4f788`) to pin its checks to. WHAT IT FOUND that the next session must carry:
  (1) on the scratch graph 17 CL rule versions get 503 ties, the 13 CX get none until Codex's document is read; of
  the platform's 30, 10 then have a path and 20 still ask (13 CX; CL01, CL02, CL06, CL13, CL14 because a tied claim
  is an inference; CL16, CL17 because a tied claim's words are gone from the current document): ticket 07's
  done-line asks for the two counts on record, not for 30 of 30; (2) the grounding check does NOT follow the first
  decider's new ties to the three read claims of `CLAUDE.md` (`claim:846735cb6005`, `claim:ad245738bc92`,
  `claim:a7602c88940d`): ticket 08's done-line says "names their claim ids", which the revised claim file does; whether
  grounding is changed to follow them is a point for reviewer 363; (3) `test_stage7f_rule_versions.py` was NOT run by
  it (the permission classifier refused the call three times): the main session's own run of that one file on the
  tip is owed, since `rule_versions.py` gained seven lines; (4) the commands for the write are at the foot of its
  report (`builder-20261124/BUILDER_RUN_368_TICKETS_07_08_THE_TIES.md`); the revised claim file is in a scratch folder
  of the machine and is made again by `rule_ties cited-claims --write-revised`.
- ADDED LATER STILL: auditor 359 handed back and is recorded (builder 367: no limit passed, two whole-file runs only, every
  put-back undone; the stopped runs 358 and 326 have their rows). `auditor_called` now lists two runs as not audited:
  362 (stopped) and 368; auditor 364 gives them their rows after reviewer 363. `auditor_called --ticket 44` exits 0.
  Builder 368 is sent on by message (the same run) to pin its checks to markets-data `94d4f788`; it keeps its working
  copy `/home/user/wt/b368` for the reviewer's points. The branch `b358` still stands in the Markets checkout at
  `080e5d3` from the stopped run 358: it holds nothing and may be deleted. Still in flight: builder 368 (second part),
  reviewer 382.
- ADDED: BUILDER 368 HANDED BACK A SECOND TIME AND IS RECORDED (Markets `01b5e17`, checked in git: its 23 checks read the
  graph from git at markets-data `94d4f788`; the whole file 23 passed by its own run; no count differs). Markets' head on
  `ccr-57e9d43c-rwvpjl`: `ee8548a`. REVIEWER 363 (the one read of its work) IS OUT; its working copy `/home/user/wt/b368`
  is kept for the reviewer's points. In flight: reviewer 363, reviewer 382. Owed after them: auditors 364 and 383.
- ADDED, THE LAST STRETCH OF THE SESSION: THE THIRD WRITE IS MADE (markets-data `b88b31c1`: reviewer 382's sixteen challenges
  of revision 2; `defend undefended` lists none; reviewer 382 audited by 383). TICKET 39 IS MARKED: TWENTY-FIVE of the 49
  (add 39 to the list at the top; G07's row above is DONE). THE 30 MINUTE TEST WAS RUN ONCE on his go and THE GO IS
  USED: the trial ran clean (exit code 0, 217 questions) but THE DECIDER NEVER DECIDED: the door's guard skipped all
  217 because each question's state is not the state its journal row's hash names. Kept with a README in
  `paper-trading-20261123/trials-20261129/`. So G12's row above reads now: find the fault from the kept files (a scout,
  then a builder: which side of the state's hash is wrong; and why the trial's four decider counts read 0), then HIS
  GO for a second trial. Reviewer 363 handed back (two points for builder 368, sent on by message; the main session's
  two answers are in the decisions file). STILL IN FLIGHT: builder 368 (its pass on the two points). OWED AFTER IT:
  auditor 364 (runs 362, 368, 363), the main session's own run of `test_stage7f_rule_versions.py` and of
  `test_rule_ties.py` on the tip, Codex's reads, the write of the ties. PUT TO HIM, not answered: reviewer 382's seven
  further points in the second decider's program (no second builder pass is made on them).
- ADDED: BUILDER 368 HANDED BACK A THIRD TIME, ITS ONE PASS ON THE REVIEWER'S TWO POINTS, AND IS RECORDED (Markets `d1e11cc`,
  `50b42f1`, each id checked in git; `test_rule_ties.py` 25 passed on `50b42f1` by its own run; its working copy and
  scratch graph are removed). Markets' head on `ccr-57e9d43c-rwvpjl`: `50b42f1`. AUDITOR 364 (runs 368, 363 and the
  stopped 362) IS OUT: when it is recorded `auditor_called` should list none. The revised claim file of the first
  decider's divergence condition and what `tie` printed on the scratch graph are kept in git:
  `paper-trading-20261123/claims-20261124/decider_v1/revision-2-written-not-registered-20261129/`. STILL OWED for tickets
  07 and 08, in order: the main session's own runs on the tip of `test_rule_ties.py` and `test_stage7f_rule_versions.py`
  (the two files this work changed or whose module it changed); Codex's reads (scouts 384 to 386, auditor 387) so the
  thirteen CX versions can be tied; then the write on a scratch copy first (the reads loaded, `rule_ties tie` twice,
  `rule_versions check --record`, the revised condition-4 registered under `run:0119`), the check files that read it,
  the real write; the independent challenge of that revision by a new reviewer run; the boxes.
- THE LAST FOOT (2026-11-29, thirty-first session): AUDITOR 364 IS RECORDED (builder 368 passed two of its limits: 98 replies
  and 99 tool calls against 70 each; reviewer 363 passed none; the stopped run 362 has its row). NOTHING IS IN FLIGHT.
  `auditor_called` exited 0 at the close; its last line is in the decisions file. Runs recorded in this session: 325,
  326, 336, 356 to 364, 367 to 383, 388 to 391, 394, 395 (392 and 393 were never started; 365, 366, 384 to 387 have
  plans and were not started). THE NEXT NEW RUN IS 396. Markets' head on `ccr-57e9d43c-rwvpjl`: `50b42f1` (the main
  checkout stands at `4522869`: fast-forward it before any run on the tip). The platform's: `de2d342`. markets-data:
  the commit that holds this line.
