# Start page AH, 2026-11-29 (written by the thirtieth session while its last agents were still working; its foot says what was in flight). The page before this one: `NEXT_SESSION_START_20261129AG.md`.

Greg, 2026-11-29, his words of the thirtieth session: "Let's do the questions while everything is running"; "don't
have agents stop processes because of limits. They can go through to finish tasks"; "1. As is 2. Remove it 3. Do
what is best And go for start agents"; "D. Read E. Not yet F. What is the number and how did we get it? G. I'm fine
either way". How each was taken is in the decisions file under "## Thirtieth session".

TWENTY-TWO OF THE 48 TICKETS ARE MARKED DONE: 03b, 21, 31, 15, 18, 19, 27, 37, 25, 46, 43, 32, 02, 01, 03, 38, 14,
04, 16 (before); 13, 06, 26 (the thirtieth session). Ticket 16's last piece (the `aws-mcp` entry) is closed too.

## READ FIRST, EVERY SESSION (his word)

Unchanged from page AG, its section of the same name: ALL EIGHT files of `frankie_handoff_20261123_2/` whole, the
verifier plan, `READ_FIRST_UNTIL_THE_AGENTS_PART_IS_DONE.md`; then the decisions file
(`root-redesign-20261116/ROOT_GAMEPLAN_DECISIONS.md`) from "## Thirtieth session" to its end, and
`paper-trading-20261123/BRIEF_STANDING_20261124.md` whole (add the next session's section: its SUB folder, its
branch). FOUR KINDS OF AGENT, no general agents. SAY IN YOUR FIRST MESSAGE the Pocock skills in your list (the same
eleven four sessions running) and whether `paper-trading-platform` has push access (it did).
THE AGENT TYPES TRAP held again: the four types load only at his next message after the Markets branch is moved;
an AskUserQuestion answer does NOT count as that message.

## What he has settled about how the work is run (do not ask again)

Everything on pages AF and AG stands. Added in the thirtieth session:
- NO AGENT STOPS A PROCESS BECAUSE OF A LIMIT: his words go at the head of every brief, word for word.
- THE SHEET IS GONE THROUGH WHILE AGENTS RUN, a few questions at a time, each with what it is in plain words and
  the main session's lean said as a lean. He answers by letter or number. He asks back when a question is not
  plain to him: answer first, then take his word.
- TICKET 13: the brief stays the go (his "As is"). NO GROUND (his "Do what is best"): the rule's signal is the
  ground to take; skip when the packet speaks against it; skip when the packet does not hold what the decider
  needs to read at the signal's tick; with the state there and nothing against, take.

## Set up before anything else

As page AG's section of the same name (the session's three branches on top of the branch named at the foot; the
platform's by `git checkout -B`; the two platform branches fetched by name; networkx; the link under
`/home/user/wt`). Added:
- ALSO FETCH BY NAME in markets-data: `codex/ng-blind-20261123` (`ad109214`), which holds Codex's two strategy
  documents the rule files name. Nothing of it is merged.
- THE HELPERS of the thirtieth session were scratch files and are gone with its machine; write them again from
  page AG's lines: `rec.sh`, `recfix.sh`, and three more: `handback.sh AGENTID OUT` (jq: the `message` of the LAST
  `SubagentHandback` tool call of `SUB/agent-<id>.jsonl`); `suite.sh DATA OUT` (every check file of the rule
  below, one at a time, then `test_decider.py` in slices of seven with the `slicer.py` plugin); a loop that
  records a reading scout (hand-back to a file, count its claims, `rec.sh`, `recfix.sh`).
- WRITE THE SESSION'S RECORDS IN A SECOND WORKING COPY (`git worktree add --detach /home/user/rec/markets-data
  HEAD`, push `HEAD:<branch>`) while a whole-file check reads `/home/user/markets-data`; fast-forward the main
  checkout when the check ends; then remove the second copy.
- A READING SCOUT'S WHOLE JSON LANDS IN THE MAIN SESSION'S OWN CONTEXT (found in the thirtieth session: eleven
  reads of about 150 lines each used up most of what the session had left). So: pieces of at most 150 lines, AT
  MOST FOUR READING SCOUTS IN ONE SESSION, and none in a session that still has the write and the close to do.

## THE RULE FOR A WRITE INTO THE REAL GRAPH, and where the first write stands

The rule and the list of check files are on page AG, its section of the same name (sixteen short files, four long).
THE FIRST WRITE IS STILL NOT MADE ON THE REAL GRAPH. It is now TWENTY-ONE commands: ticket 30's three (`extract
coverage`, `extract recheck`, `platform_scope mark`, each `--data --markets --platform`), `ingest_agent_runs`,
`ingest_artifacts`, and `defend register` for each of the SIXTEEN claim files of
`paper-trading-20261123/claims-20261124/decider_v2/` (`--run run:0343` for `inference-8.json` and `inference-9.json`,
`--run run:0319` for the other fourteen; `ingest_agent_runs` first, so both runs are in the graph).
TRIED ON A SCRATCH COPY in the thirtieth session (markets-data `72506b2c`, Markets `d6b9fbd`): all twenty-one
ended with exit code 0 and no refusal; what each printed is in the decisions file. THE CHECK SUITE ON THAT COPY
WAS RUNNING when this page was written (the foot says how far it got). THE NEXT SESSION: make the scratch copy
again on the tips, apply the twenty-one, run `suite.sh` on it WHOLE (about an hour, nothing heavy beside it),
compare any failure with the same check on the data as it stands, then make the write on the real graph, commit
at once, add what each printed to `tickets-44-20261124/30.md`, and mark ticket 30 (`auditor_called --ticket 30`
first).

## THE SECOND WRITE (after the first, the same rule)

(a) `extract load --result <file> --run run:NNNN` for each read kept in `paper-trading-20261123/reads-20261129/`
(`read-0337.json` the build checklist, `-0338` ticket 44's file, `-0339` start page AG: ticket 20; `-0345` to
`-0347` our `EVIDENCE.md`, `-0348` to `-0353` our `VERSIONS.md`: ticket 07; `-0354` and `-0355` the two sections of
Markets `CLAUDE.md`: ticket 08; each file's run is its number; the `.pieces.json` of each brief is made again by
`extract prompt --doc <the same doc and lines> --out <file>`: the docs and line ranges are in the run plans). Keep
each JSON under `graph/reads/` in the same write. (b) `defend challenge` for each of the sixteen claims, from
reviewer 325's challenge files. Then `defend undefended` lists none.

## Where things are (check each with git before trusting it)

| Repository | Branch | Head |
| --- | --- | --- |
| Markets (code) | `ccr-6fa6aea4-gjc4jo` | see the foot |
| markets-data (records, graph, tickets) | `ccr-6fa6aea4-gjc4jo` | the commit that holds this page, or a later one named at the foot |
| paper-trading-platform | `ccr-6fa6aea4-gjc4jo` | `de2d342` (nothing changed in it) |
| markets-data, Codex's blind strategy folder | `codex/ng-blind-20261123` | `ad109214` (read only; his word whether it is brought over) |
| the rest | as page AG's table | |

## Where the work stopped, group by group

| Group | Where it stands | Next |
|---|---|---|
| G04 (05, 06, 09) | 06 DONE. 05: its line ends "shown on a real trial": his go. 09: THE ONE READ IS DONE (reviewer 333, audited by 334: six points, two put-backs no check noticed); THE ONE BUILDER PASS IS RUN 335 (see the foot). | 09: check 335's commit ids in git; auditor 336 on it; the main session's own runs on the tip (`test_ingest_decisions.py` whole; `test_verify.py` whole, 18 minutes, because the pass changes `verify.py`); `auditor_called --ticket 09`; the box. |
| G05 (25, 26, 37) | ALL DONE. | |
| G06 (20, 32) | 32 DONE. 20: his go given ("Go: read them"); the three reads are back and audited (run 340), not loaded. | The second write loads them; then the content test once more by a fresh scout on the ten questions (`tickets-44-20261124/20.md`); the box only if it then holds. |
| G07 (38, 39) | 38 DONE. 39: the no-ground rule built (builder 343, audited by 344); SIXTEEN claim files; the sixteen sealed briefs made once on a scratch graph (they are made again by `defend challenge-brief --claim <id> --out <file>` after the first write; the claim ids are in the decisions file). | Reviewer 325 (its plan stands; sixteen claims) and auditor 326 AFTER the first write; the second write applies the challenges; the box. |
| G09 (12, 13, 14, 15, 03b, 16) | 13, 14, 15, 03b, 16 DONE. | 12: its line asks for a read written into the graph: tickets 07 and 08's reads may serve; look at its line after the second write. |
| G11 (27, 30, 31, 21, 44, 46) | 30: waits on the first write. 44: as page AG. | The first write; box 30. |
| G02 (07, 08, 10) | 07 and 08: his go given ("D. Read"); ELEVEN reads back (ten recorded; the foot says of the eleventh), auditors 356 and 357 OWED. 10: not asked to an answer yet. | Auditors 356 (runs 345 to 350) and 357 (351 to 355); the second write; then a builder ties each of the 30 platform rule versions to the claims of the document it points at (07's done-line) and the first decider's divergence condition to CLAUDE.md's claims (08's): plan first. |
| G12 (40, 41, 43) | 43 DONE. | 40, 41: the 30 minute test, his go, told with its limits. |
| G10, G13, G14, held | Not started: his go or his decision. | The sheet. |
| G15 (47) | LAST. | |
| Ticket 45 | The independent review at the end. | Every commit of the twenty-seventh to thirtieth sessions is marked PROPOSED. |

Nothing is on the trunk. The repositories go private when the build is done: that step is his; remind him.

## WHAT IS LEFT THAT NEEDS NO WORD OF HIS

(1) The first write, box 30. (2) Auditors 336, 356, 357 (and the eleventh read's record). (3) Ticket 09's box. (4)
Reviewer 325 and auditor 326; the second write; box 39. (5) Ticket 20's content test again after the second
write. (6) The plan and the builder for tickets 07 and 08's ties. THEN the sheet again.

## Still his (the sheet has each; its "ANSWERED" sections list what is settled)

Asked in the thirtieth session and NOT answered yet: H (ticket 10's refute wave: yes or not yet), K (ticket 36:
Frankie's events as the trigger, now or after the test), L (ticket 42: build the gate for a paced or live run).
Asked back by him and answered, his word still owed: F (the first decider's [figure deleted]: leave the first decider as a
record and try only the second, or have a natural gas figure measured on the four trade days, a calculation that
needs his go). New, put to him once, not answered: Codex's two strategy documents (bring them over and read them,
or leave them). Not put to him yet this session: tickets 22, 29; the auditor's row by a command with no model;
the 20 columns of the crypto and ng program's trades; the three `trade-legs` tables; the `dipole_peaks` check;
`LEAN_NS` and `LINE_NS`; the seven unit checks; the repeated lines of `AgentRun.jsonl`; the seven refused pairs;
the two columns `onset_read_20s` and `exhaustion_20s_at_start`; whether `.claude/agents/builder.md`'s line "show
the diff and wait" is brought to his "As is". Ticket 28: "Not yet". The gos: the 30 minute test; ticket 11's trial.

## Faults and findings of the thirtieth session

- THE MAIN SESSION'S OWN: it sent eleven reading scouts whose whole JSON came back into its own context and ran
  short before the first write was made (the rule above); it flipped nothing to skip blindly, but it changed a
  decider's behaviour on "Do what is best" (said to him at once with the reason; his to correct); its line for
  run 338 said claims on lines 1 to 51 where the first is on line 3 (corrected by a later line).
- THE AUDITORS' COMMON FINDINGS: every builder's and reviewer's own tally of its tool calls was off (by 1 to 8);
  two auditors wrote scratch files (the brief now says: no file anywhere); a builder's one-line text changes
  ([C], [D] of run 343) had no check written for them.

## THE FOOT: the state when this page was written, and what was in flight

- IN FLIGHT WHEN THIS FOOT WAS WRITTEN (a later foot below, if there is one, says how each ended):
  - BUILDER RUN 335 (ticket 09, the one pass on reviewer 333's six points). Pushed so far to Markets
    `ccr-6fa6aea4-gjc4jo`, each id read from git by the main session: [R1] `96ded7b`, [R2] `e683693`, [R3] `6cccef8`,
    [R4] `01b1c18`, [R5] `55812f7`; [R6] (the check that trips when an Afterwards node leaks into a packet) not yet
    pushed. Its working copy is `/home/user/wt/b335`. IT IS NOT RECORDED: no line in `agent-runs.jsonl`, no report,
    no kept transcript, no auditor's row (run 336 has its plan). If the session ended before it handed back, the
    next session reads `git log --no-merges d6b9fbd..origin/ccr-6fa6aea4-gjc4jo` in Markets, takes what is pushed
    as the pass so far, records run 335 as "the session ended before its hand-back; what it pushed is in git" with
    `--outside-roster` or as the record tool allows, and gives [R6] to a new builder run with its own plan.
  - THE CHECK SUITE ON THE SCRATCH COPY THAT HOLDS THE FIRST WRITE (the main session's own, Markets `d6b9fbd`, the
    scratch copy of markets-data `72506b2c` with the twenty-one commands applied). Run so far, each its own count:
    `test_decider_v2.py` 15, `test_decider_v1.py` 4, `test_decider_afterwards.py` 13, `test_stage4a_graph_store.py`
    15, `test_stage4b_extract.py` 14, `test_stage4b_resolve.py` 3 and 1 skipped, `test_stage4b_det.py` 6 and 2
    skipped, `test_stage4c_grounding.py` 12, `test_stage6_swarm.py` 19 and 3 skipped, `test_stage7d_paper.py` 9,
    `test_stage7d_platform.py` 5 and 1 skipped, `test_manifest_check.py` 27, `test_platform_scope.py` 7 (the first
    three counts are read from the suite's own file; no failure in any of the thirteen). NOT YET RUN when this was
    written: `test_stage5a_context.py`, `test_live_platform.py`, `test_stage8_token_test.py`, and the four long
    ones (`test_consolidate.py`, `test_ingest_artifacts.py`, `test_stage3_proposer.py`, `test_decider.py` in
    slices). A running check does not outlast the machine: THE WRITE IS NOT MADE on a suite that did not finish.
- AGENT RUNS ARE RECORDED THROUGH 355 except 335 (above), 336 (its auditor, not started), 325 and 326 (plans of the
  twenty-ninth session, not started), 356 and 357 (plans, not started: the audits of the eleven reads of tickets
  07 and 08; `auditor_called` lists runs 345 to 355 as not audited until they are made). THE NEXT NEW RUN IS 358.
- EVERY READ IS KEPT in `paper-trading-20261123/reads-20261129/` (fourteen `read-03NN.json`, each the scout's JSON
  as handed back, and the `.pieces.json` of each brief). Counts, each its own: 337: 177 claims; 338: 76; 339: 150;
  345: 94; 346: 94; 347: 73; 348: 119; 349: 125; 350: 102; 351: 127; 352: 139; 353: 40; 354: 145; 355: 38. The
  harness's token totals of the eleven of tickets 07 and 08, each its own: 69,443; 58,380; 73,330; 62,232; 71,524;
  63,296; 92,939; 97,396; 45,943; 123,197; 59,886.
- Markets head when this was written: `55812f7` on `ccr-6fa6aea4-gjc4jo` (builder 335's fifth commit; the main
  checkout stands at `d6b9fbd` for the suite). The platform's: `de2d342`. markets-data: the commit that holds this
  page. Working copies on the machine then: `/home/user/scr/markets-data` (the scratch copy), `/home/user/wt/b335`.
- BOXES MARKED IN THE THIRTIETH SESSION: 13, 06, 26. Twenty-two of the 48.
- THE MAIN SESSION'S OWN RUN OF `test_verify.py` WHOLE: Markets `b7c86be`, the data as it stood (`ad208ee9`),
  `50 passed in 1086.33s`. It is run again on the tip for ticket 09's box, because builder 335 changes `verify.py`.
- THE AUDITOR CHECK: `python3 -m tools.kgraph.auditor_called --data /home/user/markets-data` is run at the close;
  its last line is in the decisions file. It CANNOT exit 0 at this close: the eleven reads' auditors (356, 357)
  and builder 335's (336) were not made. That is the first thing the next session owes after the set-up.
- MANIFEST ENTRIES for the files this session added to `paper-trading-20261123/` are owed if the close below does
  not name them (`python3 -m tools.kgraph.manifest_check --data <data> --range ad208ee9..HEAD` lists them).
- ADDED AFTER THE FOOT ABOVE: his answers "H-L. I agree with you Yes for D. E. Only when needed": tickets 10 and 42
  NOT YET, ticket 36 AFTER the test, ticket 28 a document ONLY WHEN A TICKET NEEDS IT. Still his: F (the [figure deleted]) and
  Codex's two documents. Do not ask H, K, L, D or E again.
- THE LAST FOOT, at his word "Start new session" (Greg, 2026-11-29, thirtieth session): the session closes here.
  THE REAL WRITE WAS NOT MADE. The check suite on the scratch copy had not finished (it was in its short files'
  last three; none of the four long files had started) and is lost with the machine: run it whole again. BUILDER
  RUN 335 HAD NOT HANDED BACK and is not recorded; Markets' head on `ccr-6fa6aea4-gjc4jo` at this moment is `55812f7`
  (read from the remote): take what is pushed as its pass so far, as the foot above says. No box was marked after
  13, 06 and 26. `auditor_called` exits 1 (the line is in the decisions file). markets-data's head is the commit
  that holds this line.
- ADDED AFTER THE LAST FOOT (he asked "Can we save any of the graph files? If we need to keep this session going to
  do so then do it", Greg, 2026-11-29): (1) THE SCRATCH COPY'S GRAPH IS SAVED on its own branch of markets-data,
  `graph-scratch/first-write-20261129`, one commit `4ccbc448` on top of `72506b2c`: the fourteen files of `graph/`
  as the twenty-one commands left them (903 lines added). It is NOT the real graph and nothing reads it; it is
  there so the write is not lost with the machine. (2) THE SESSION WAS KEPT GOING for the suite: the sixteen short
  files are all in on the scratch copy (fifteen clean; `test_stage8_token_test.py` its two known failures;
  `test_stage5a_context.py` 18 and 2 expected failures, `test_live_platform.py` 9). The four long files were
  running. A line below this one says whether the real write was then made; if there is none, it was not.
- THE REAL WRITE WAS THEN MADE (2026-11-29, thirtieth session, the session kept going on his word): THE FIRST WRITE
  IS ON THE REAL GRAPH, markets-data `9ca710bc`, all twenty-one commands exit code 0; the sixteen claims of the
  second decider are registered; TICKET 30 IS MARKED (TWENTY-THREE of the 48: add 30 to the list at the top). So
  the section "THE RULE FOR A WRITE ... where the first write stands" above is DONE: do NOT make the first write
  again. What ticket 30's commands printed and the suite's counts are at the foot of `tickets-44-20261124/30.md`.
  BUILDER RUN 335 HANDED BACK AND IS RECORDED (six commits, Markets `96ded7b` to `080e5d3`, each checked in git;
  its auditor 336 is owed). Markets' head: `080e5d3`. THE NEXT SESSION'S ORDER: (1) auditors 336, 356, 357; (2) a
  builder for the four checks of `test_ingest_artifacts.py` that stand on a record that grew (30.md names them);
  (3) the main session's own runs on the tip for ticket 09 (`test_ingest_decisions.py` whole, `test_verify.py`
  whole) and its box; (4) the sixteen sealed briefs (`defend challenge-brief`), reviewer 325, auditor 326; (5) THE
  SECOND WRITE (the fourteen reads and the sixteen challenges), scratch copy and suite first; box 39. The branch
  `graph-scratch/first-write-20261129` (`4ccbc448`) is the scratch copy's graph of before the real write: kept,
  not used. [R5] of builder 335: a decision line holds only the program's file name, so the builder finds the
  whole path by the line's sha256 in the commit's tree: its reading, the main session's and his to correct.
