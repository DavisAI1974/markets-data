# Reviewer run 363 (Opus): tickets 07 and 08, the one read

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Reviewer run 363 (Opus): tickets 07 and 08, the one read

**1. Ticket 07, the tie.** All paths below are in /home/user/wt/b368/tools/kgraph/rule_ties.py.
- The heading match is at :106. It is a whole-word regex on any `#` heading outside a code fence (:89-100).
- A section ends at the next heading of the same or a higher level (:109).
- Each quote is looked for again with `locate_quote` in the text at the rule's commit (:121, :147).
- No model and no choice by hand.
- CL09: sections 103-130 and 206-262. Ties checked by hand at 46199c5f:
  - claim:fedc74a1c680, line 118
  - claim:026c5f28746b, line 230
  - claim:8567d2aab6dc, line 256
  - Each quote stands on its lines.
  - The case: the heading at 206 names "v1's CL09". The match at :106 cannot tell rule versions apart, so 41 of CL09's 66 ties come from a section on the v1 rule.
- CL16: section 270-289 at af2a0efa. claim:edd9bb33c03e (272), claim:01e65ff009d9 (274) and claim:7011f1738469 (282) stand on their lines.
- The ten claims set aside are split at :152-154 and listed by id in tie1.out. grounding.py:249-251 would make the version ask on them anyway. No claim drops from the count.

**2. The counts.** grounding.py:247-258 checks each tied claim in turn. The first one without a path sets the reason and adds required evidence, so one such claim makes the whole version ask. That is the check as it was built; this work did not change it (the rule_versions.py diff adds only the own/old split at :148 and :158-163).
- Measured: CL01 asks for claim:e8e14446353f (an inference). CL16 asks for claim:707bc330c364 (its words are gone from the current VERSIONS.md).
- In plain words: "20 ask" means 13 versions have no tie and 7 rest on at least one claim the graph cannot ground. It does not mean 7 have no grounded claim.

**3. Ticket 08.** The three ids stand in CLAUDE.md at b134dc4:
- claim:ad245738bc92 at 381
- claim:846735cb6005 at 382
- claim:a7602c88940d at 386

`diff` against 297dc0f5 shows only the three grounds appended. The done-line says "names", and the file names the ids, so the grounding not walking the links is outside the done-line.

claim:reg-3359f1f1bb0f is decider_v2's claim: "It carries no threshold: the smallest nonzero value counts". It covers a different set of rules (CL10 is not in it) and a 20-second exhaustion line. Resting v1 on it would make the [figure deleted] condition stand on a claim that says there is no threshold.

**4. Put-backs.** Each was followed by `git checkout -- .`; the tree is clean.
- rule_ties.py:121 `secs`→`secs[:1]`: test_07_4_each_cl_version… printed `1 failed` (AssertionError at :182). The builder said this check was not seen failing first; it notices this.
- rule_versions.py:163 `have_a_path` set to `len(rows)`: test_07_6… printed `1 failed` (:323).
- rule_ties.py:233 `holds = False and …`: test_08_1_a_claim_that_holds… printed `1 failed` (:388).
- The counts 503, 20/10 and 30 are pinned to GRAPH_AT 94d4f788 (test :23). The CL16/CL17 asks in test_07_6 (:341) depend on the VERSIONS.md in the markets-data working tree, not on a named commit.

**5. The rules.** Where a claim stands in two sections, :124 records the first section on the edge. The other sections go into `also_in_sections` (:127), but the edge at :167-171 does not carry that list. Nothing ranks, caps, samples or averages. `store.write` adds edges only; test_07_5 (:268) checks that nothing already in the graph changed.

## Open after this read
- For the builder:
  - rule_ties.py:171: the edge leaves out `also_in_sections`.
  - test_rule_ties.py:341: it reads the working-tree VERSIONS.md, not a named commit.
- For the main session:
  - Whether a heading naming "v1's CL09" should tie to CL09@1757145fa7 (rule_ties.py:106).
  - Whether to rest on reg-3359f1f1bb0f; the text is against it.
  - test_stage7f has not been run.
- What code cannot hold: the inference claims, and the CX documents, which are not read.

## Beyond the ticket
grounding does not walk DERIVED_FROM for a claim that is not an inference (test :481).

## Tool calls
Bash 10, SubagentHandback 1, others 0. /home/user/tmp-pytest/363 is deleted.
