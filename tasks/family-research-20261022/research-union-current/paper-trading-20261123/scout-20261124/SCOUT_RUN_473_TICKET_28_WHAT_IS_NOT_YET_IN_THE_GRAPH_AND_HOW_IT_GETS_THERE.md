# Scout run 473 (Haiku): ticket 28, what is not yet in the graph and how it gets there

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Scout run 473 (Haiku): ticket 28, what is not yet in the graph and how it gets there

Tool calls (34): Read x9, Grep x17, Glob x4. Brief limit 40 calls; 34 used. Nothing run or written. Trade day 2023-10-18 not opened.

## A. The procedure

Code: /home/user/Markets/tools/kgraph/extract.py (module docstring lines 1-19; `main` line 575).
1. List what is read and unread:
   - `python3 -m tools.kgraph.extract plan` (main 595-599; `documents()` line 65): lists scope, lines and bytes, prints no file.
   - `python3 -m tools.kgraph.extract coverage` (`coverage()` line 533, dispatch line 615; store.write line 571): writes one Source and one Task node per document (`task:extract:<repo>:<path>`, state `done` / `open` / `not_extracted`). Writes to /home/user/markets-data/graph/nodes/Source.jsonl and Task.jsonl. A Source line means coverage has seen the file, not that it was read.
   - `recheck` (`recheck()` line 339).
   - Scope list `SCOPE` at extract.py:39-52; piece size `MAX_PIECE_LINES = 260` at line 34.
2. Read a document (extraction mode):
   - `python3 -m tools.kgraph.extract prompt --doc <repo>:<path> --out brief.txt` (main 600-607): writes brief.txt and brief.txt.pieces.json. Brief text: `BRIEF_HEAD` at extract.py:98-127.
   - `python3 -m tools.kgraph.extract load --result returned.json --run run:NNNN [--pieces brief.txt.pieces.json]` (main 608+; docstring lines 7-9): checks each claim against the file and writes Claim nodes with a SUPPORTS link. Failed claims become Task lines.
   - The `ingest_*` modules (ingest_agent_runs.py:156, ingest_artifacts.py:412, ingest_decisions.py:216, ingest_det.py:295, ingest_paper.py:395, ingest_platform.py:271) take runs, artifacts, decisions, paper and platform records, not document claims.
3. Claim schema the scout returns (extract.py:103-127): `{"pieces": [{"piece": id, "claims": [...]}]}`, JSON only. Each claim has exactly: `line_start`, `line_end`; `quote` (6 to 30 words copied exactly, rule at 111-113; checked at extract.py:238); `text`; `statement_kind` (decision, measurement, state, rule, open_question, slip, plan, definition); `inference` (boolean, checked at 247-248; true only when the document marks it as a reading); `said_by` (rule at 120-122); `said_on` (YYYY-MM-DD or null); `mentions` (at most 6).
4. Consolidation after a read (ticket 46): /home/user/Markets/tools/kgraph/consolidate.py. `main` line 335; `brief --read run:00NN --out FILE [--wide]` (342-345); `apply --read --pairs --run` (346-349); `status` (350). Rule text lines 21-29. Supersede goes through resolve.py.
5. Name merges (ticket 27): /home/user/Markets/tools/kgraph/resolve.py. `main` line 356; `rules` (363); `candidates --out` (364-365); `apply --merges --run [--min-confidence]` (366-369; docstring line 18); `supersede` (370); `undo` (375).
6. Newest earlier extraction read: run 0386 (ticket 07, Codex strategy-20261123-codex/VERSIONS.md, second piece, on Greg's go of 2026-11-29). Plan: /home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/run-plans/run-0386.json. Transcripts: .../paper-trading-20261123/transcripts/run-0386.json and run-0386.jsonl.gz. Brief: none found by name (Glob `**/*run-0386*` under research-union-current returned only those three). Runs 0387 to 0499 with "read into claims" or "extraction mode": none. The newest brief folder, run-plans/briefs-s37-20261130/, holds run-0469 to run-0474 only. Earlier extraction plans: run-0337 to 0339, 0345 to 0353, 0384 to 0386.

## C. Each document: read or not read

Source line = `nodes/Source.jsonl` (commit is in attrs). Read state = latest Task line in `graph/nodes/Task.jsonl` (line numbers below). Commit ids are 10-character prefixes of the full ids in the graph.

Handoffs and start pages (all 27 handoffs and 7 start pages listed below have a Source line):
- NEXT_SESSION_HANDOFF_20261124X.md: read, ac4e136c (Task.jsonl:16)
- NEXT_SESSION_HANDOFF_20261124W.md: read, 37e1e9d6 (:17)
- NEXT_SESSION_HANDOFF_20261124V.md: read, 845553a2 (:144)
- NEXT_SESSION_HANDOFF_20261123U.md: read, 58053fa9 (:145)
- NEXT_SESSION_HANDOFF_20261124Z.md: read, 9b8f6498 (:210)
- NEXT_SESSION_HANDOFF_20261124Y.md: read, 47dcd01e (:211)
- NEXT_SESSION_HANDOFF_20261124AA.md: read, f5e00639 (:212)
- NEXT_SESSION_HANDOFF_20261123T.md through NEXT_SESSION_HANDOFF_20261116.md (20 files: 123T, 123S, 123R, 118Q, 118P, 118O, 117N, 117M, 117L, 117K, 116J, 116I, 116H, 116G, 116F, 116E, 116D, 116C, 116B, 116): not read, latest state not_extracted (:18-39 and later lines for each).
- NEXT_SESSION_START_20261129AG.md, 20261129AF, 20261129AE, 20261124AD, 20261124AC, 20261124AB, 20261129AH: not read, not_extracted (:215-220, :228).
- NEXT_SESSION_START_20261129AI, 20261129AJ, 20261129AK, 20261129AL, 20261130AM, 20261130AN: no Source line, no Task line (searched Source.jsonl with the path pattern and Task.jsonl). Coverage has never reached them.

ROOT_GAMEPLAN_DECISIONS.md (root-redesign-20261116/):
- Read at 9d2dc38f (6,152 lines; Source.jsonl:410; Task.jsonl:40 done). Later Task lines :146, :213 and :227 state open, with read_at 9c177ef, 9d2dc38, ea6f6d9.
- Current Source line: commit 58807993 at 8,879 lines (Source.jsonl:591). Earlier Source commits: 38d2703 (:577), e37a08d (:558), c9d32a8 (:556), fffa98f (:554), c12e606 (:539).
- State open: the file changed after the read. Its sessions are the `## ` headings (grep line 6 to line 11285), from "Fifth session" (944) to "Thirty-seventh session" (11285), plus sections at 480 and earlier. Per-session coverage was not counted (needs a Claim grep by source).

FURTHER_RESEARCH_LIST.md (root-redesign-20261116/): Source.jsonl:480 (commit 1bc05929), not read, not_extracted (Task.jsonl:61).
RESEARCH_PAPER_20261123.md: Source.jsonl:462 (commit 07f6767d), not read, not_extracted (Task.jsonl:42).
STRATEGY_HANDOFF_FOR_CODEX_20261123.md: Source.jsonl:461 (commit 07f6767d), not read, not_extracted (Task.jsonl:41).
paper-trading-20261123/BRIEF_STANDING_20261124.md: Source.jsonl:594 (commit fd6f41df, 152 lines; earlier 38d2703 at :589), not read, not_extracted (Task.jsonl:225, :230).
paper-trading-20261123/to-questionnaire-what-only-greg-can-say.md: Source.jsonl:593 (commit 181cda7f, 184 lines; earlier 40cbadf at :585), not read, not_extracted (Task.jsonl:221, :229).

## B. Where the 97 unread documents are named

- No list file. The 97 appears only as a count: AGENT_BUILD_CHECKLIST_20261124.md:70 ("The other 97 documents in the reader's scope"), MISSING_PIECES_20261124.md:90 (item 28), and tickets-44-20261124/28.md:3.
- The list itself is printed, not saved: `extract plan` (extract.py:595-599) and the `documents` array of `coverage` (extract.py:570-571).
- Searches: Grep "97 (documents|unread|docs)|unread|not read yet|not read into claims" over paper-trading-20261123; Grep "extraction mode|read into claims" over run-plans; Glob NEXT_SESSION_*.md (40 files on disk in research-union-current; 34 have Source lines, 6 do not).

Not found: a per-document claim count (Claim.jsonl was not counted; it is 4,434 lines and the search would be too large for this run).

