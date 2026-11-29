# Reviewer run 447 (Opus): ticket 45, reader one, tickets 07, 08, 09, 12, 39, 49

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Reviewer run 447 (Opus): ticket 45, reader one, tickets 07, 08, 09, 12, 39, 49

Every commit id below passed `git cat-file -e` (38 Markets, 10 markets-data). The one exception is the scratch commit 29629bb4, which is not in /home/user/markets-data. I read CLAUDE.md, AGENTS.md, README_AGENT_PROGRAM.md, builder.md and scout.md. I did not open reviewer.md or frankie-performance-auditor.md.

## 07
(1) Asked for: "each of the 30 platform rule versions is tied by fixed code to the claims read from the document it points at; the grounding check is on record with the count that have a path beside the count that still ask".
(2) In git: Markets e07e2a1, 68342ce, 7466f9b and 618ca52 (`tools/kgraph/rule_ties.py`, `tests/agent_program/test_rule_ties.py`). markets-data 7a076b93 only adds graph lines (0 deletions, apart from MANIFEST).
(3) Where they differ:
- The 13 CX versions are tied through `VERSIONS.md`, not through "the document it points at" (D1, on his word; the ticket says so).
- test_rule_ties.py:532-547 and :661 read 29629bb4 from `/home/user/scr/markets-data`. The checks skip there when it is missing, as the rule asks. But the commit "was never pushed", so the check can only run on the main session's own machine. Standing brief:114 asks that a check name a commit of the real record.
- fe06303 holds 34 checks and the main session reports "34 passed", so the scratch copy was present for that run.

## 08
(1) Asked for: "CLAUDE.md's trading rules and dipole research are claims of the graph, and the first decider's divergence condition names their claim ids".
(2) In git: markets-data 94d4f788, which only adds lines (1463 Claim lines among them).
(3) Where they differ: the condition was deleted under ticket 49 (9173ca4). Marked on his word "mark".
(4) MARKED DONE, NOT SHOWN: "the first decider's divergence condition names their claim ids" (the ticket names this itself).

## 09
(1) Asked for: "each decision of a decider and its after-the-fact record are nodes of the graph tied to the claim they bear on".
(2) In git: c19f5b3, 9e56eca, 3947029, 7484932, 2e522b3, e2910a0, b7c86be and R1-R6 (96ded7b to 080e5d3). They touch `schema.py`, `ingest_decisions.py`, `verify.py` and the manual. Each commit adds code and checks.
(3) Where they differ: there is no real Decision or Afterwards node in the real graph. Every real take reads `bears_on: none registered`.
(4) MARKED DONE, NOT SHOWN: "each decision of a decider and its after-the-fact record are nodes of the graph". The loader exists; no decision is loaded.

## 12
(1) Asked for: "from here locating and reading goes to the scout; what it returns is written to the graph by the main session; the first such run is on record".
(2) In git: 94d4f788. `graph/reads/` holds 2 files `run-0337-*`.
(3) Where they differ:
- The ticket's evidence says each hand-back is "kept word for word in `../reads-20261129/read-NNNN.json`". markets-data 214034f4 later rewrote `reads-20261129/read-0355.json` (1+/1-) and `graph/reads/run-0355-Markets-CLAUDE_MD-L382-413.json` (1+/1-), on ticket 49. For run 355, the "word for word" evidence of this box no longer stands at the tip.
- The ticket also says the main session still looks up files itself. CLAUDE.md:29 says "does not grep or bulk-read".

## 39
(1) Asked for: "a second decider that reads the dipole and exhaustion lines and the depth, registered and challenged before it is tried".
(2) In git: 2527a9a, b719c6e, 904506f, 1459049, d66c259, then P1-P5 (2b33a31, f73e78c, e026adc, 9a2e1b2, 4522869). markets-data 9ca710bc, 94d4f788 and b88b31c1. Since 4522869 the only change to the v2 files is 5d0d444, and it touches the check file only.
(3) Where they differ:
- decider_v2.py:191-202 (condition 4) skips any with-the-move trade whose 20-second line sign is against the trade side. Line 193-194 puts the rule's side in place of `sign(price_drift)`, and line 195-197 says "any aligned flow below zero is a divergence here". CLAUDE.md:397 says "the signed flow is NOT a direct direction predictor". CLAUDE.md:396 says no cut-off on the flow line is used or sought, yet zero acts as one cut on one line.
- Reviewer 382's seven open points include this. They are put to Greg, with no builder pass made.
- The decider has not been tried, and the ticket says so.

## 49
(1) Asked for: the figure "found nowhere but in his own words"; "nothing unrelated was changed"; the checks clean on the tip; what is left is named.
(2) In git:
- Markets ea0fcde..72b3208 (12 files), plus eb3352e, dbf16e7 and e76eae5.
- markets-data 214034f4.
(3) Where they differ:
- odcore/info_dipole.py, in `divergence()` at c5f8db8: `if (opposing and exhausting) or strong_div` became `if opposing and exhausting`. A read that is strongly opposing but not exhausting now returns `flip_risk` where it returned `reversal`. Per the ticket's own count, three Kalshi research programs call `divergence`. This changes how a kept measurement tool behaves (CLAUDE.md, trading rules: "The only things kept ... the dipole read (imbalance, divergence, exhaustion)").
- root/info_measure.py:70 at 370a609 moved `OPERATOR_BLOB` to a new blob. The comment says the two functions it calls are unchanged.
- 8b2f66b deleted a whole check, `test_08_3_grounding_node_shows_a_path_and_each_read_claim_it_names_has_one_too`. Its last assertion, "What grounding does NOT do", traps a behaviour of grounding (non-inference claims do not walk DERIVED_FROM) that is not tied to the figure. builder.md:40 says "Do not loosen a test"; standing brief:25 says "Never loosen a check".
- 214034f4 rewrote graph node lines in place: Claim 5+/5-, AgentRun 6/6, Evaluation 8/8, Artifact 2/2. README_AGENT_PROGRAM.md:58-59 says "The record is lines, only ever added to. A changed line is its next revision".

## Speculation (labelled)
- After 214034f4, a Claim quote that reads "[figure deleted]" no longer stands word for word in its source file at the read's commit (README:60-61). A later quote re-check would refuse it. I did not run one.

## Open after this read
- For a builder:
  - test_rule_ties.py:532-547 and :661: the check stands on an unpushed scratch commit.
  - The characterising assertion deleted at 8b2f66b (old test_rule_ties.py:484-495) should be restored against a claim that still exists.
- For the main session:
  - Whether 214034f4's in-place edits of graph lines and kept reads need a revision-line form, or Greg's word recorded as the exception, next to README:58.
  - Ticket 12's run-355 evidence after 214034f4.
- For Greg:
  - The behaviour change in odcore `divergence()`.
  - Condition 4 of decider_v2 against CLAUDE.md:396-397.
  - Tickets 08 and 09 are marked with parts of their done-lines not shown.

Limits: none passed. 24 tool calls of 50.

Tool calls by name: Read 16, Bash 8, Grep 0, Glob 0 (24, the hand-back apart).
