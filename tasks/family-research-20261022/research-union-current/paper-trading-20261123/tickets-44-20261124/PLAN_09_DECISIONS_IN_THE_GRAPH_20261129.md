# Plan for ticket 09: a decider's decisions and their after-the-fact records as nodes of the graph (2026-11-29, twenty-ninth session)

Written by the main session from scout run 311's pointers (`../scout-20261124/SCOUT_RUN_311_TICKET_09_DECISIONS.md`)
and the code it names, read at Markets `9ac0ea5`. The ticket's done-line: "each decision of a decider and its
after-the-fact record are nodes of the graph tied to the claim they bear on". Built and checked WITHOUT the
engine and the tape; shown on a real trial only at the first pass on tape (his go). Every choice marked MAIN
SESSION is the main session's reading, his to correct.

## What is so today

- A DECISION is one line of `<mailbox>/decisions.jsonl`, written by the door (`tools/decider/serve.py`, `Server.log`,
  line 286): the question's box, the action, the why, `rests_on` (the ids of the packet lines the decider named),
  by whom, the packet's sha256, what the question carried. One line a question; nothing added up.
- ITS AFTER-THE-FACT RECORD is one line made by `tools/decider/afterwards.py` (`build_lines`, line 179; fields at
  207 to 235), every line `known_only_afterwards: true`, written under a root of its own outside the mailbox
  (ticket 38's ruling). `serve.py` line 415 names the decision it belongs to (`decision-<sequence>`).
- THE GRAPH has no node type for either (`tools/kgraph/schema.py`, NODE_TYPES lines 19 to 40). The loaders
  (`ingest_platform.py` `load_run` 177, `live.py` `pass_once` 128) make Order and Fill nodes and skip every other
  journal kind; none reads a decision.
- WHO MAY SEE AN OUTCOME is one rule: `tools/kgraph/outcome.py` `may_see_outcome` (line 69) and `release` (134),
  which writes a Task of kind `outcome_release` naming the claim, its revision, the run and the records.
- A CHECK after a trial (`tools/kgraph/verify.py` `check`, line 119) answers the revision named in the release.

## What is built (one builder; one point a commit, each marked PROPOSED; the failing check first)

[1] TWO NODE TYPES ARE ADDED to `schema.py`, nothing changed or removed: `Decision` (required: `run`,
    `sequence`, `action`) and `Afterwards` (required: `run`, `sequence`, `known_only_afterwards`). No edge type is
    added: the existing `DERIVED_FROM` carries both ties (below). MAIN SESSION: two types, because a decision is
    known at its own tick and its after-the-fact record only later; one node holding both would put an outcome on
    a thing that is otherwise safe to show.
[2] A LOADER, `tools/kgraph/ingest_decisions.py` (`python3 -m tools.kgraph.ingest_decisions --data --run
    --decisions <decisions.jsonl> [--afterwards <file>] [--graph-dir]`). For each line of `decisions.jsonl` ONE
    Decision node holding the line WHOLE (every field as written, the file's sha256 and the line number), keyed by
    run and sequence; a second line for the same sequence is kept as its own revision, never dropped. Every line
    is loaded: a refused or invalid decision too, with its reason.
[3] THE TIE TO THE CLAIM. `Decision -DERIVED_FROM-> Claim` for each REGISTERED claim the decision bears on: the
    claims whose `artifact_path` is the decider program that answered (the program's identity is on the decision
    line: `serve.program_identity`, line 32) and whose text names the reason tag the decision's `why` carries (for
    example `[divergence-at-tick]`); a take on no ground bears on the program's no-ground claim. A decision that
    matches no registered claim is loaded all the same and says `bears_on: none registered`, with what was looked
    for. No tie is guessed from words other than the tag and the program.
[4] THE AFTER-THE-FACT NODE GOES THROUGH THE ONE RULE. `Afterwards -DERIVED_FROM-> Decision`, the line held whole,
    `known_only_afterwards: true` on the node. It is loaded ONLY for a decision whose claim's revision has an
    outcome release on record for that run (`outcome.releases_of`); otherwise the Decision is loaded, the
    Afterwards is HELD and the loader prints which and why. A decision that bears on no registered claim has its
    Afterwards held too. Nothing is dropped: a later load, after the release, adds it.
[5] NOTHING A DECIDER IS HANDED READS EITHER TYPE. Checks: with both node types in a scratch graph,
    `signal_packet.build` and `packet.build_packet` give the same bytes as without them, and the session text
    (`context.build`) names no Afterwards node. The leak rule stays "after-the-fact kept out of what a decider
    reads"; this is its check for the new nodes.
[6] THE CHECK AFTER A TRIAL NAMES THE NODES. Where `verify.check` writes an observation of an event that is a
    decision of the run, the observation carries the Decision node's id when that node exists (one field added,
    nothing else of a check line changed).
[7] THE MANUAL: `tools/README_AGENT_PROGRAM.md` gains the loader's paragraph; `tools/kgraph/__main__.py` its verb
    if the others are listed there.

## The checks (`tests/agent_program/test_ingest_decisions.py`), real records only

Real decisions exist without a trial: `tools/decider/replay_questions.py` puts a finished run's real signals
through the door with a program and writes a real `decisions.jsonl` (NOT A TRIAL; no engine, no tape), and
`afterwards.py` makes the after-the-fact lines from the same journal, as `test_decider_afterwards.py` does on run
`0f33fec4...`. The graph is read from git at a named markets-data commit that holds the registered claims of
`decider_v1` (a commit at or after `5cf761e2`), into the check's own scratch folder. A case the real record does
not hold (a second line for a sequence; a release on record) is a real record with exactly the named thing
changed and a `# change:` line. `test_decider.py` is never run whole.

## Then

The main session runs the check file itself, ONE reviewer read against the done-line and points [1] to [7], one
builder pass, the auditor's rows, and the box. Loading REAL decisions into the REAL graph waits for a real trial
(his go): until then the box says "built and checked without the engine", as tickets 05 and 06 do.

## Order

After the one builder pass on tickets 05 and 06 (the same files: `verify.py`, `outcome.py`), by the same builder.
