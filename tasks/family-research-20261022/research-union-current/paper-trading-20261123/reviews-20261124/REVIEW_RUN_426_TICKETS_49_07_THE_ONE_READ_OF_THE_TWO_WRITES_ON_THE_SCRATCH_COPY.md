# Reviewer run 426 (Opus): tickets 49 and 07, the one read of the two writes on the scratch copy

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Reviewer run 426 (Opus): tickets 49 and 07, the one read of the two scratch writes

Commits are copied from `git log`: 57bfe6c3, fff33f3f, 29629bb4. Scratch copy: /home/user/scr/markets-data. Nothing was changed and no put-back was made.

**Write one (57bfe6c3..fff33f3f)**
1. 40 files. In the word-diff of every file except the two MANIFEST.json files, 273 chunks were removed and 273 added. Of the removed chunks, 21 are 16-hex `content_sha` values and 252 are the figure (226 hyphen-signed, 24 minus-signed, 2 regex-escaped). Of the added chunks, 21 are hex and 252 are "[figure deleted]", some with punctuation around them. In the two manifests only `bytes`/`sha256` lines changed (37 pairs). No other word changed.
2. No other figure with the same digits was touched: every removal sits in flow-read text. The decisions file and 49.md are not in the diff. Greg's wording is unchanged at 49.md:3, NEXT_SESSION_START_20261129AJ.md:5 and ROOT_GAMEPLAN_DECISIONS.md:9483.
3. The figure is still beside flow words in two places in text records: paper-rules/20261109/recovery/model_source_audit/info_dipole_pinned.py:118 and :134. I did not open the 20 hits in claude-independent-research-20261113/tick-cases/*.json. The other hits are measured values in ledger/events/csv data.
4. Fields that still vouch for the old bytes (Artifact.jsonl and Evaluation.jsonl at fff33f3f):
   - Artifact `sha256` (and `bytes`): 2 (condition-4.json, inference-4b.json)
   - Evaluation `brief_sha256`: 16
   - Evaluation `reproducibility` strings: 24
   - Evaluation `input_hash` holding an old `content_sha`: 3
   - Source nodes: 0. Printed sha256 values in briefs: 0. graph/MANIFEST.json does not list graph/reads/.

   `check_all` (store.py:357-392), verify.py and grounding.py compare none of these fields. defend.py:470-480 would add "other_bytes" to the 2 Artifacts if those claim files are registered again. It records them and does not refuse.
5. store.py:208-212 hashes {id, type, attrs} and counts an identical later write as "unchanged" only if it matches the last `content_sha`. If the old value had been kept, the same write would add a duplicate revision. Each line keeps its old `rev`, `written_by` and `written_at`, so the line was replaced in place, not added as a new revision.

**Write two (fff33f3f..29629bb4)**
6. Nothing was removed outside graph/MANIFEST.json (30 lines). Lines added:

   | File | Lines added |
   |---|---|
   | DERIVED_FROM | 555 |
   | MENTIONS | 351 |
   | PRODUCED | 251 |
   | SUPPORTS | 251 |
   | EVALUATES | 60 |
   | Claim | 251 |
   | Entity | 67 |
   | Evaluation | 60 |
   | AgentRun | 52 |
   | Source | 3 |
   | reads | 237 |

7. Codex EVIDENCE.md at ad109214 has 34 lines and three headings (lines 1, 9, 21), none naming a CX rule. The CX headings are in VERSIONS.md. So rule_ties.py:103-111/155 must return "no heading" for all 13 CX versions. The claims loaded from VERSIONS.md tie nothing, because no CX rule file names that document. All 503 ties carry `run:0368`, a thirty-first-session builder (agent-runs.jsonl:616) that did not make them. The writer is `code:tools.kgraph.rule_ties@3e21540ad5`. The run that executed the tie is the main session's.
8. The 7 tied versions that still ask are not caused by the closed-scope set-aside (rv-check.txt):
   - CL01, CL02, CL06, CL13, CL14 rest on an inference claim.
   - CL16, CL17 rest on claims whose "quoted words are no longer in" the document.

   On record: own platform 30 checked, 10 have a path, 20 need evidence. That is the pair of counts the done-line asks for. The record also holds 30 old-runner versions (0 have a path); 60 Evaluations were written, not 30.
9. Against the done-line:
   - Tied by fixed code: 17 of 30 are met, 13 CX are not.
   - "Read from the document it points at": met for the 17. For the 13 CX, the document is read but has no section for them.
   - Grounding counts on record: met (10 have a path, 20 still ask).

**Speculation (labelled)**
- Each version's grounding reason names a single claim out of up to 66 ties, so grounding may judge by one claim.

**Open after this read**
- For the main session:
  - Decide what `run` the 503 ties carry before the real write.
  - Account for the 33 `sha256` entries changed in the paper MANIFEST against 32 changed paper files. I have not reconciled this.
  - The two lines in info_dipole_pinned.py are outside write_one's list.
  - The 45 stale hash fields above stay as they are unless the write handles them.
- What code cannot hold: no check compares Artifact or Evaluation hashes to the files. A line replaced in place keeps its original writer and timestamp.
- Nothing is left for the builder.

Tool calls: Read 5, Bash 20 (25 in total; one Bash failed on a jq parse error). Wall clock and tokens are under the limits by my reading; the harness holds the true figures.
