# Plan for ticket 39: a second written decider that reads the two lines and the depth (2026-11-29, twenty-ninth session)

Written by the main session from scout run 317's pointers (`../scout-20261124/SCOUT_RUN_317_TICKET_39_SECOND_DECIDER.md`),
the first decider's own page and what its ten challenges raise (`01.md`, its foot). The ticket's done-line: "a second
decider that reads the dipole and exhaustion lines and the depth, registered and challenged before it is tried".
NOTHING HERE IS TRIED: no engine, no tape, no paper run, no loop. A trial of it is his go (tickets 40, 41).
Every choice below marked MAIN SESSION is the main session's reading, his to correct.

## What is so today (each pointer read from the code)

- The first decider is Markets `tools/decider/programs/decider_v1.py` (`decide(packet)`, line 51) with its page
  `decider_v1.md`. It reads the packet's `lines` by section (`signal`, `same_rule`, `dipoles`, `rule`) and nothing of
  the data at the signal. Its divergence skip reads the 20-second flow carried on the NEWEST DIPOLE EVENT known by
  then, which can be minutes old (its own inference 4a; the challenge says the same).
- Since ticket 38 the packet of a question carries, at the signal's own tick (`tools/kgraph/signal_packet.py`,
  `state_lines`, line 311): `state:dipole` and `state:exhaustion` (the 60-second and the 20-second line, each value
  and width), `state:tick`, `state:before` (`dipole_before`, `exhaustion_before`, `exhaustion_prior_read`),
  `state:fact:*`, `state:leg`, and one line a book level `state:book:<bid|ask>:<level>` (price, size, orders). As
  structure: `packet["state"]`, `packet["flow_lines"]`, `packet["layers"]` (`tools/decider/programs/README.md`).
  Each of those lines is known at the state's own `known_at_tape_ns`; the packet's leak check holds that.
- The door: `python3 -m tools.kgraph.defend register | challenge-brief | challenge | undefended` (defend.py lines
  407, 732, 717, 871). The loop's control file `tools/ratchet/programs/platform_decider.md` protects `decider_v1.py`
  by name; its one changeable file is `loop_decider.py`.

## What is built (one builder, as PROPOSER; one point a commit, each marked PROPOSED)

[1] `tools/decider/programs/decider_v2.py`, a NEW file beside `decider_v1.py`. Nothing of v1 is changed or removed.
    Same contract (`decide(packet)` -> action, why, rests_on; pure, standard library only, never raises).
[2] It READS, each from the packet at the signal's own tick: the exhaustion line (`state:exhaustion`), the dipole
    line (`state:dipole`), the line's earlier reads (`state:before`), and the book levels (`state:book:*`).
    `rests_on` of an answer names the ids of the packet lines it read (`state:exhaustion`, `state:book:bid:1`, ...).
    A packet with no question (no `state:` lines) is answered exactly as v1 answers it, with the reason said.
[3] WHAT IT MAY DECIDE ON THEM. Every condition rests on a sentence QUOTED from a file: a rule text of the
    platform's rule files, or Markets `CLAUDE.md`. A condition with no quoted ground is written as an INFERENCE and
    says so, as v1's are. The proposer chooses the conditions; these are the candidates the record already names:
    (a) the divergence skip of v1's condition 4, read from the 20-second line AT THE SIGNAL'S OWN TICK in place of
        the flow at an older dipole event's birth (v1's inference 4a and its challenge);
    (b) the exhaustion read v1's page left "for the next version": the 20-second line moving toward balance
        between its earlier read and now (`state:before` against `state:exhaustion`);
    (c) a read of the depth (`state:book:*`), where a quoted ground says what the depth means for an entry.
[4] NO CRYPTO NUMBER IS A THRESHOLD (MAIN SESSION, from his rule of 2026-11-23, CLAUDE.md "THE NATURAL GAS DIPOLE
    AND EXHAUSTION ARE USED FOR STRATEGY. CRYPTO DATA IS NOT IN OUR ANALYSIS": "The crypto work gives the FORMULAS
    and nothing else"). The [figure deleted] and the 65 per cent were measured on crypto markets; v2 carries neither. Where a
    ground gives no natural gas number, the condition reads a SIGN or a DIRECTION OF MOVE (against the trade's
    side or not; toward balance or not) with no number, or it is left out and named under "left out, and why".
    No number is invented.
[5] TAKE OR SKIP WHEN THE PACKET GIVES NO GROUND is on his sheet and is not settled here. v2 keeps v1's answer
    (take, as the platform runs today) in ONE named constant, so his answer changes one line.
[6] The page `tools/decider/programs/decider_v2.md`: what it skips and takes, each condition with its quoted
    ground, its inferences for him, what it cannot know, what was left out and why (v1's page is the form).
[7] The claim files, one for each condition and one for each inference, in markets-data form, written by the
    builder into a SCRATCH folder outside every repository (an agent writes nothing into markets-data), each tried
    with `defend register` on a scratch copy of the graph and registering without a refusal. Every quote cut by
    script from the file it names and checked with the tool's own quote check (v1's README says how). The main
    session copies them to `claims-20261124/decider_v2/`.
[8] The check file `tests/agent_program/test_decider_v2.py`: v2 on real questions made by the packet's own code
    from real records at a named commit, as `test_decider_v1.py` and `test_decider.py` do; no engine, no tape. A
    case the real record does not hold is a real record with exactly the named thing changed and a `# change:`
    line. The failing check first for each condition. `test_decider.py` is never run whole.
[9] `tools/ratchet/programs/platform_decider.md`: `decider_v2.py` and `decider_v2.md` are added to the protected
    list beside v1 (a new file beside them is refused by the loop already; naming it keeps the page true).

## Then, in this order (the door; none of it is a trial)

[10] THE MAIN SESSION registers the claim files on the real graph under the builder's run (the proposer), scratch
     copy first. BEFORE THE WRITE: which check files read the real graph as it stands is asked of a scout, and
     those files are run on the scratch copy that holds the write.
[11] A REVIEWER THAT IS NOT THE PROPOSER challenges each claim, given only the sealed brief the code makes
     (`defend challenge-brief`) and the files the brief cites. This is the ticket's one reviewer read.
[12] The main session applies the challenges (`defend challenge`, scratch first). `defend undefended` lists none.
     Each run has its auditor's row; `auditor_called --ticket 39` exits 0; then the box.

## What this plan does not do

It does not say v2 is better than v1, and nothing compares them: no trial has run. It does not change the loop's
one changeable file or start the loop. It revises none of v1's ten claims: v2's claims are new claims of a new
program. What the challenges of v2 raise is kept on record for the check after a trial (ticket 05).
