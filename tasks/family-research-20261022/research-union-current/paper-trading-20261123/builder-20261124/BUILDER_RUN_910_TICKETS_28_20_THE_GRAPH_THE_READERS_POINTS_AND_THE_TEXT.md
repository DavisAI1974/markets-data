# Builder run 910 (Sonnet): tickets 28 and 20, the graph: the readers' points and the text

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 4

# Builder run 910 (Sonnet): tickets 28 and 20, the graph: the readers' points and the text

ANSWER FIRST. G1 to G7 and H1 to H13 are done and pushed to ccr-b719bb19-vz3udq; the pushed tip is 568fc95 (merge of the branch). The ten texts are built into /home/user/out/item20c/. The checks I ran clean are named per point below. What is NOT done: the whole heavy check files on my committed tip. A chain of them (/tmp/claude-0/s/chain.sh) is queued behind other agents' pytest runs (it waits for "no python3 -m pytest" and other runs kept starting) and had written no result when I handed back. The list, in order: test_no_ranking, test_no_sandbox_results, test_stage4a_graph_store, test_stage4b_resolve, test_verify, test_auditor_called, test_stage4b_extract, test_platform_scope, test_ingest_artifacts, test_defend with test_outcome, test_decider, test_stage5a_context. It writes /home/user/tmp-pytest/chain910/summary.txt, one line per file, and each file's whole output beside it. Read those; nothing in them is known to me. If my session ends, the chain may die with it.

## Plan command from my tip
`cd <a checkout of b910 or of ccr-b719bb19-vz3udq at 568fc95 or later> && MARKETS_DATA=/home/user/markets-data python3 -m tools.kgraph.read_driver --data /home/user/markets-data --platform /home/user/paper-trading-platform plan-read --all-unread --max-bytes 15500 --out <new folder> --pieces-per-reader 3 --first-run 717`
- On markets-data 40467cc7 (a scratch clone), old code: 99 documents, 14,579 lines, 580 pieces, 194 readers (the main session's plan said 193; the file set had grown).
- Same record, my tip: 132 documents (94 not read, 5 changed since read, 33 read at the current commit with lines no claim cites), 15,059 lines, 647 pieces, 216 readers.
- The live markets-data checkout had an uncommitted decisions file during my runs (source_node refused it), so compare on a clean checkout or the same commit.
- After the plan, `python3 -m tools.kgraph.read_driver left-out --all-unread` (same --data/--platform) lists every line not offered: 1,034 LEFT OUT/KEPT lines and 429 "QUOTE IN SEVERAL PLACES" lines on that record.

## Ticket 28
- G1 readers' brief (45addde, then 8d1443f).
  - Test: tests/agent_program/test_readers_brief_one_answer_a_message.py. It reads the real transcripts of readers 561 to 632 at markets-data 40467cc7: 13 readers wrote a message of several answers (566, 590, 597, 598, 602, 607, 609, 617, 619, 621, 622, 628, 632).
  - Change: `BRIEF_HEAD` in extract.py (+5 lines, "ONE PIECE, ONE MESSAGE": a tool call (Read of the next piece's brief file) stands between two answers).
  - Failed first on the brief's words.
  - MISTAKE: my 45addde was pushed with the check still failing on one phrase (a `;` chain did not stop). 8d1443f mended the wording and went out clean.
- G2 several whole blocks in one message (32c94f2). Test: test_take_blocks_in_one_message.py, on run 621's real transcript at 40467cc7 (its first message holds three whole blocks).
  - What 31c0b72 (T9) did: took one whole claims JSON holding entries for the asked pieces beside entries for other pieces and named the others (.also_held). It read only the FIRST block of a message.
  - What it did not do: take a second or third block of one message; take the whole blocks before a cut-off block.
  - Now: `_claims_blocks_of` reads every whole block. Each is taken for the piece it names, and the others are named (`blocks_in_message` is printed). A piece in two blocks of one message with different claims is refused; the same claims are taken once. A cut-off block is still refused with its reason, and the whole blocks before it are taken. A two-piece pieces file answered in two blocks is taken.
  - Failed first: 4 of 5 tests. After: with test_extract_take, test_read_driver, test_extract_pieces_by_bytes and test_manual_reading_steps, 34 passed.
- Greg's message-2 point (c): a cut-off answer is never taken as whole and never lets an older answer stand in its place (the sentence H1 mends). Where the cut falls before any piece is named, the take is refused for every asked piece, and the pieces are listed to be read again by `take-all`'s own "refused ... to be read again" line.
- G3 lines under six words (02d0fe3, merged e8f407a). Test: test_unread_short_lines_dispositions.py on the decisions file and graph at 9a224bdb.
  - My rule: an uncited stretch whose lines hold fewer than 6 words in all (counted as the loader counts a quote, `len(split())`) cannot carry a quote of six words and is not offered. Each line is kept on record with document, line, the words and the reason.
  - Where to read it: `read_driver left-out`, or the LEFT OUT lines of plan-read.
  - Why per stretch and not per single line: a quote may span lines, and offering a short line beside a longer neighbour reads it with its neighbour. If the lines must be set aside one by one, this is the one place to change.
  - "Gone back to": the disposition is worked out at every plan from the text and the claims' lines. When a neighbour stops being cited or the document changes, the stretch holds more words and is offered again. The check proves it both before and after the stretch.
  - Real record: with L6000-L9000 as one example, the lines offered before and after differ by exactly the lines given a disposition (46), and the plan's lines offered by 46.
  - Whole file (snapshot 40467cc7): 14,579 lines offered to 14,139 (440 lines, 366 non-blank, per document the difference equals the short stretches). Pieces 580 to 473 and readers 194 to 158 with G3 alone.
  - test_read_driver's old assertion that only blank/rule lines are skipped was updated to the new rule. 11 passed with test_read_driver.

## Ticket 20
- G4 (54ad5a1). `GraphStore.memo` (store.py) with a version raised by every write. `resolve._standing_merges` and `verify.dispositions_of` read their links once.
  - Check: test_build_reads_the_links_once.py on the graph at 9a224bdb. It counts the reads of RESOLVED_TO and EVALUATES (3,035 before, 1 after, failed first), and compares every canonical name and every claim's dispositions with the old rule written out as an oracle. A second test checks a write is seen. It passed, with test_stage4a_graph_store and test_stage4b_resolve: 21 passed, 1 skipped.
  - Whole texts, byte for byte, markets-data 40467cc7 as a scratch clone, built from two checkouts of the same tip before and after my G4 edit (the baseline from a second worktree, since removed). No task: 13.7 s to 9.7 s. Task "Who answers at the tick?": 300.5 s to 10.0 s. The baseline task build overlapped some of my own pytest runs.
  - `cmp` of base-notask and base-task against after-notask and after-task is equal once the single stamp line `Built by code:tools.kgraph.context@<commit>` is set equal. That line differs by the code's own commit; sha256 of the files: 3,526,032 bytes (base-notask) and 23,085 (base-task) against 3,526,044 and 23,097 (after), the 12 and 12 bytes being the stamp. Files are in /home/user/tmp-pytest/g4/.
- G5 (ecae42f, pushed in 568fc95's history). grounding.py candidates sorted (source document, line, claim id); `top` now defaults to None, so every candidate is given (no 8-cut). Checks, 3 of them, in test_grounding_document_order_and_context_words.py on the graph at 9a224bdb (failed first: 2): on a real sample the old order (most words first) differs from the new in at least 2 sentences; no platform-tied candidate is put last. context.py's docstring no longer says "called last". (schema.py:53 still reads "SUPERSEDES ... called last": it is not in what you named, so I did not touch it.) test_stage4c_grounding's own assertion that the first candidate is the best match now looks for the claim among the candidates.
- G6: already met by builder 560's f076875 (paper_runs and its call taken out of main). My check test_ingest_agent_runs_ends_clean.py (as a command, markets-data 40467cc7 in a scratch copy: exit 0, no Traceback, every run a node) passed; it could not fail first. The check needs a committed tree (the store refuses a write from uncommitted code).
- G7: already met by builder 484's T8, commit 69d3a5d, in my branch history. Check: test_later_starts_hand_kept_lines_load.py on markets-data 40467cc7. For each of runs 470, 475 and 484 (the 12 hand-kept lines) `keep --later-start` finds the kept bytes and `append --later-start` is refused with "already holds this start's line", nothing written (3 passed). Nothing mended.

## H1 to H13 (numbered in the order of reviewer 911's "For the builder" list)
- H1 (478d0b0): a newest message cut off before it names a piece is refused, with no older answer taken in its place. Failed first.
- H2 (478d0b0): a doubled entry for another piece no longer refuses the asked piece; the asked piece doubled is still refused. Failed first. test_take_blocks_in_one_message.py.
- H3 (478d0b0): `_stated_counts` gives no figure to two asked pieces that share one line range in two documents. Failed first. test_extract_take.py (14 passed).
- H4 (c319467): a document read at its current commit is still checked for uncited lines (offered, or listed with a reason). It is "read, lines no claim cites" in the plan's count. 33 of the 99 documents are in that state on the record. test_unread_documents_read_at_current_commit.py failed first; test_read_driver's oracle for that case was updated to the new rule.
- H5 (71f41f6): a quote found in more than one place cites none of them and is listed with every place (`QUOTE IN SEVERAL PLACES ...`). 381 on the decisions file at 9a224bdb. It can only add lines to offer. A test: `test_h5_...` in test_unread_short_lines_dispositions.py. I did not run it against the old code (it uses a key the old code lacks).
- H6, H7, H8 read_driver half (1979c58): the thrown-out dedupe key includes run and index (a claim twice in one file, or by two runs, is two records); write-files writes the claim's real index or null; reasons are whole (no `[:60]`, `[:200]`, `[:300]`). test_thrown_out_records_every_one.py, on the 61 real thrown-out files at 40467cc7 (231 records); 2 of 5 failed first (the dedupe and the whole reason), and the index test failed first through the command. Real data holds no folded duplicate and no long "other" reason, so those cases are the real files with one thing changed (`# change:`).
- H8 context.py half (1d3ab79): the reasons in the text's foot are ordered by reason words, not by count.
- H9 (fad3deb): `append --later-start` names the later start's `.partN` files in its later-starts.jsonl line (file, bytes, lines, sha256, byte prefix). Checks on the real files of runs 470 (2 parts) and 475 (1 part) with the hand-kept lines taken out. With test_run_record: 43 passed, 15 skipped (live transcripts of an earlier session not on this machine).
- H10 (grounding order and cut): met by my G5 (ecae42f); nothing built twice.
- H11 (1d3ab79): a "these differ" group stands at its first member's place in document order. test_context_differ_group_in_document_order.py, on the graph at 9a224bdb with one real CONTRADICTS link written (the real graph holds none). The old code failed it (6 min 48 s); the new passed.
- H12 (1d3ab79): context.py is in test_no_ranking.py's scan (`OWNED_BY_OTHERS` is empty; the check also asserts context.py, grounding.py and read_driver.py were scanned). Not run on committed code yet (in the chain).
- H13 (df97e32, 1d3ab79): the sweep. Its guard check is test_no_figure_cuts_a_message_in_the_graph_tools.py: an AST scan of tools/kgraph for every slice with a figure in it (67 found; failed first on the old tools, passes now).

### H13 hits, every one
LIFTED (commit 1d3ab79 unless noted; the guard check holds them):
- context.py:183 `[:160]` of a figure text.
- extract.py:504 `[:200]` window searched for a stated count.
- extract.py:621 `[:80]` of a piece id in a refusal.
- extract.py:724 `mentions[:6]` (the loader dropped a claim's mentions beyond six), plus the brief's "At most 6" now says "All of them". Beware: this changes new loads only.
- grounding.py: `MAX_DEPTH` (a step limit that stopped following a reading's roots; a ring is still stopped), `other[:3]`, `words[:8]` twice (df97e32).
- platform_scope.py:236 `[:110]`.
- resolve.py:134 `hits[:6]`, :302 `example[:160]`.
- defend.py:156, :246, :878 `[:80]`, `[:80]`, `[:100]`.
- schema.py:106, :147 `[:120]`.
- store.py:343 `missing[:5]`.
- auditor_called.py:237 `split()[:12]`.
- verify.py `_short` (all uses cut text to 80 or 100: now whole), :214, :219, :221, :450 `[:80]`.
- ingest_artifacts.py `current_versions_lines`: the budget cut (a tenth of the budget, "not shown for want of budget") is gone. context called it with NO_LIMIT so the text did not change. Its two checks that held the cut were rewritten to "every line at any budget".
- signal_packet.py:1249 `LEFT_OUT_NAMES_SHOWN` (20 names and "and N more": now every name).
- read_driver.py: the `[:60]`, `[:200]`, `[:300]` reasons, the dedupe keys, the index (see H6 to H8).
- grounding.py `top` (8 by default and a count for the rest): no default cut (G5).
NOT A CUT OF DATA: commit/hash/date abbreviations (defend.py:228, :329; extract.py:192, :211, :365, :372, :434, :636; ingest_artifacts.py:170, :332, :375, :382; ingest_platform.py:70, :231, :236; live.py:93, :96; rule_ties.py:129, :183, :232, :238, :352; short_page.py:48; signal_packet.py:177, :180, :184, :556; sources.py:128; context.py:65, :217), `[N:]` parses (extract.py:91, :149, :587; ingest_det.py:184; manifest_check.py; resolve.py:88 where the other merges are listed whole; run_plan.py:257; short_page.py; signal_packet.py:395, :417, :433, :487, :585, :586), byte prefixes (run_record.py:71, verify.py:51, manifest_check.py:261), `run_record.py:90 brief[:200]` (the rule that ties a transcript to a run reads the OPENING of its brief), `store.py:45 hexdigest()[:n]` (a hash's length), `verify.py:80 parts[:i]` (a path walked up), the piece sizes `extract.py` MAX_PIECE_LINES and cuts_by_bytes and context.py PART_BYTES (every line is in a piece; sizes of parts), run_plan.py and live.py's `max_*` (a run's reported figures, a poll's time).
NOT LIFTED, named for the main session (the decider packet's own, the Frankie packet half you paused): signal_packet.py:386 `ROW_CHARS` (a state row longer than 400 characters is cut and says "whole in state.json"), :896 `PLANE_ROW_CHARS`, the budgeted book levels ("cut for want of budget") and packet.py:157-188 (a packet cut to a budget, with the cut counted in its foot). They cut a text the decider reads; they change what a decider is handed and I did not change them.
`continue`s that pass a record over, reviewed, NOT changed, open: signal_packet.py:482 and :880 (`except (OSError, ValueError): continue` on a rule's specification file read: no line is written for a file that could not be read); :1148 (prior rows of a kind not in ROW_FIELDS are skipped); manifest_check.py:191, :196, :240 (malformed manifest entries skipped); ingest_det.py:283 (paths not .png/.html); short_page.py:137, :141, :177, :192. The rest of the `continue`s write a held/out line first (ingest_decisions.py, signal_packet.py:804, :847, :851, :911, :1001, :1481 to :1654, store.py:353, :382) or are plain filters (selection by trade day, by type).

## The two files that failed on bdb2c55 (message 3)
- test_stage4c_grounding.py (5 failed, 6 passed on bdb2c55). Root causes:
  - Four read the LIVE markets-data: handoff X (read at ac4e136c) and the decisions file have been added to since 1151a50b (2026-11-30), so words no longer stood at their lines, a claim "moved", and check_claim said "revise". They failed before builder 560's change as they do after it (builder 484's own report counted 4 failed on its tip for the same reason). I mended the check's record: the fixture reads markets-data at `1151a50b^` in a scratch copy (a named commit), never the live checkout.
  - The "1,200,000" one was a code/check mismatch of the old tip: the code named the figure as "1200000" (separators stripped for matching) while the check expected the sentence's own spelling. Code mended (grounding.py: a figure is named as the sentence writes it); the check was not loosened.
  - The FileNotFoundError on `saved/g.tar`: the check extracted into a folder that did not exist; it now makes it.
  - Result: 11 passed in 9.6 s with my 3 (14 passed).
- test_rule_ties.py (4 failed on bdb2c55, c2d3610). The four read markets-data ad109214 (not in this checkout): a `cx_commit` fixture now skips, saying "SKIPPED, NOT PASSED: markets-data commit ad109214... is not in ...". I found the 4th test by running it; result: 32 passed, 4 skipped.

## Tool calls (by name; counted from my own record, approximate to a few)
Bash about 150, Read 10, Write 2 (the two test files written whole; all other edits were Bash python scripts), Edit 0, Grep 0, Glob 0. The plan figure was 120 tool calls and 120 model calls; I went past both (reported against, as the standing brief says) and ran the job to its end. Tokens and wall clock are for the harness to give. I made no model call outside my own session and wrote nothing into markets-data, the platform or the real graph (scratch copies only, all under /home/user/tmp-pytest/).

## Commits (from git's output)
32c94f2 (G2), 45addde and 8d1443f (G1), 02d0fe3 (G3), merge e8f407a, ecae42f (G5/G6/G7 checks), fd23e1f (merge), 478d0b0 (H1 H2 H3), c319467 (H4), 71f41f6 (H5), 1979c58 (H6 H7 H8), 54ad5a1 (G4), fad3deb (H9), c2d3610 (rule ties), df97e32 (grounding), 1d3ab79 (H11 H12 H13 context half and the sweep), pushed tip 568fc95. One commit holds H1 to H3, and one holds H11, H12 and H13 together because they share files; two points per commit, not one each as the standing brief says.

## Open
- The heavy chain above (including test_stage5a_context, about 37 minutes at its old speed, shorter now because its whole-graph build takes 10 s).
- Ten texts: /home/user/out/item20c/question-N.txt for N = 2, 4, 6, 9, 10, 11, 12, 13, 14 and 16 (the ten builder 491 built; the question's own words are the "Task:" line of /home/user/markets-data/.../item20-20261129/question-N.txt; Q2 is not in QUESTIONS_32's table lines 20 to 35, so I took the task string from the earlier text). Built on markets-data 40467cc7 in a scratch clone, one at a time, about 7 s each, one file each (`--part-bytes 100000000`). Sizes: Q2 49,305; Q4 50,277; Q6 50,001; Q9 3,552,513 and Q16 3,552,501 (the task names nothing the graph holds, so every claim is written, which is the rule); Q10 49,852; Q11 49,481; Q12 51,881; Q13 51,664; Q14 48,788 bytes. Q11 is larger than the G4 comparison build (23,097) because verify's `_short` now gives every registered and conflict line whole. I did not read them for answers; the content test is the scouts'.
- Not mine: where ticket 20's "two sizes side by side" is read from, and the Frankie half.
- schema.py:53 "called last" in the SUPERSEDES description (not in what you named).


## Hand-back 2 of 4

Addendum to builder run 910's hand-back, from the first chain results.

1. I mended one failure of my own. test_no_sandbox_results.py failed because my G6 check named the sandbox's deleted folder in its text. Commit dfd84d2 rewords it. test_no_sandbox_results and test_ingest_agent_runs_ends_clean now pass (4 passed). The pushed tip is 43bfbdb, which is dfd84d2 merged with the branch.

2. The chain on my committed tip 568fc95 had four results when I looked. The files below ran against the live markets-data checkout, so these results are not about my code.
   - test_no_ranking: 3 passed.
   - test_no_sandbox_results: 1 failed (my G6 check, mended in 1 above), 2 passed.
   - test_stage4a_graph_store: 7 failed, 8 passed.
   - test_stage4b_resolve: 1 failed, 1 passed, 3 errors.
   - Every failure in the last two files has the same text. The live markets-data agent-runs.jsonl had uncommitted changes (the main session writing), so `source_node` refuses to read it as a source.
   - These files read the live checkout. That is the same cause as the five test_stage4c_grounding failures I pinned. I did not pin these two files. If you want them pinned to a named commit (scratch_markets_data), tell me.
   - My G4 check, test_build_reads_the_links_once, passed on the graph at 9a224bdb. In the same run test_stage4a_graph_store (7 tests) and test_stage4b_resolve passed on the clean data.

3. The rest of the chain is still running: test_verify, test_auditor_called, test_stage4b_extract, test_platform_scope, test_ingest_artifacts, test_defend with test_outcome, test_decider, then test_stage5a_context. Read /home/user/tmp-pytest/chain910/summary.txt. The whole output of each file is beside it as <file>.out.

Everything else in my hand-back stands.

## Hand-back 3 of 4

# Builder run 910 (Sonnet): tickets 28 and 20, the graph: the readers' points, G-ONE, and the rest

ANSWER FIRST. Everything is committed and pushed: `git push origin HEAD:ccr-b719bb19-vz3udq` gave `776c4fb..741ff79`. The pushed tip is 741ff79 (merge). Nothing is left only in my working copy (`git status` is empty). Every check I hold a result for passed, except 2 in `test_ingest_artifacts` (budget-era checks, below), 2 in `test_auditor_called`, 1 in `test_stage3_proposer` and one `test_stage4b_resolve` skip, each with its cause. Several of these failures were already there before my changes. After the second container restart the remaining checks were rerun through the lock.

## What is pushed
- **Earlier, in the pushed history:**
  - `32c94f2` (G2)
  - `45addde`, `8d1443f` (G1)
  - `02d0fe3` and `e8f407a` (G3)
  - `ecae42f`, `fd23e1f` (G5, G6, G7)
  - `478d0b0` (H1 to H3)
  - `c319467` (H4)
  - `71f41f6` (H5)
  - `1979c58` (H6 to H8)
  - `54ad5a1` (G4)
  - `fad3deb` (H9)
  - `c2d3610` (rule ties)
  - `df97e32` (grounding)
  - `1d3ab79` (H11 to H13)
  - `dfd84d2`
  - `750a1fe` (P1, P2)
  - `90e5de9` (R18 to R22, R-A)
- **New in this push, in the order pushed:**
  - `cea078c`: X1 (a malformed block before or between whole blocks is named and blocks the asked piece). X2 (the path `_write_log` returned is printed). R27. The `[:120]` lift in `test_no_ranking`. G-ONE point 4 (the one file's tables cut between rows).
  - `81dbda8`: G-ONE (`research_home`, the text's foot), and the large-head fix to `context.py`.
  - `42dce01`: R29, R30, R32, and the evaluations read once.
  - `8c7c611`: `run_record` keeps a transcript line that does not parse, counts it, says so, and goes on.

## Check results (each line is the run's own)

| Check file | Result | Run time |
|---|---|---|
| `test_verify.py` | 52 passed | 887.76 s |
| `test_defend.py` + `test_outcome.py` | 108 passed | 347.40 s |
| `test_platform_scope.py` | 6 passed | 17.22 s |
| `test_decider.py` | 31 passed, 19 skipped | 82.60 s |
| `test_stage5a_context.py` | 19 passed | 28.47 s (was 2,214 s on `bdb2c55`, 36 min 54 s) |
| `test_ingest_artifacts.py` | 2 failed, 28 passed | 377.95 s |
| `test_research_home_marks.py` (G-ONE) | 7 passed | 90.43 s (was over 40 min) |
| `test_no_figure_cuts_a_message_in_the_graph_tools.py`, `test_packet_names_what_it_cannot_read.py`, `test_build_reads_the_links_once.py`, `test_context_parts_with_a_large_head.py` | 7 passed together | 15.40 s |
| `test_no_ranking.py` | 4 passed | 7.44 s |
| `test_take_points_r18_to_r22.py` (with X1) | 9 passed | 0.38 s |
| `test_take_blocks_in_one_message.py` + `test_extract_take.py` | 21 passed | 0.61 s |
| `test_read_driver.py` | 8 passed | 44.20 s |
| `test_unread_short_lines_dispositions.py` (R27) | 4 passed | 31.76 s |
| `test_run_record.py` (with the unparsed-line check) | 39 passed, 15 skipped | 24.46 s |

- **Skips in `test_run_record.py`:** the live transcripts of an earlier session are not on this machine.
- **Skips in `test_decider.py`:** no `root-rows` git directory (`MARKETS_PLANES_GIT` is not set).

**The earlier chain on the older tip (different code):**
- **`test_stage3_proposer`:** 1 failed, 22 passed. The failing check is `test_one_value_is_applied_and_every_earlier_trial_is_in_the_next_brief`, on `rep["recorded"] == rep["trials"]`. Trial `exp-363fd6c01bd9` is in `trials` but not in `recorded`. The check reads the live markets-data as its data root. I did not find why the trial was not recorded, and I do not know whether it also fails on `bdb2c55`.
- **`test_auditor_called`:** 2 failed, 37 passed. These are the report lines the check trips on (details below).
- **`test_no_sandbox_results`:** my own G6 check named a sandbox folder. Fixed in `dfd84d2`; 4 passed after.
- **`test_stage4a_graph_store` and `test_stage4b_resolve`:** they failed because the live checkout had uncommitted record lines. Pinned in `750a1fe`, they gave 19 passed, 1 skipped.
- **`test_stage4b_resolve`'s skip:** the real graph has no surface form with two standing merges, and the check says so.

**Two failures I did not mend, in `test_ingest_artifacts`.** `test_session_text_is_within_its_budget_with_the_block_counted` and `test_the_block_is_counted_in_the_room_the_claims_are_chosen_from` check a token budget the text builder no longer has. Builder 491 removed it in `d4a0724`, and the head no longer prints a budget. The first asserts the text is at most 2,500 × 4 characters and gets 3,679,007. The second asserts a printed budget has the same width. They fail on code I did not change in this respect. They need rewriting or deleting by you or Greg.

**Not run on the old tree after the restart:** the failing-first run of the R32 check against the previous commit was not repeated after the first restart killed it; the old code has no line for an unreadable rule file, so the check would fail there.

## The two reports `test_auditor_called` trips on (nothing mended)
- **Run 293:** the check wants `# Performance auditor run 293` followed by a space or `(`. `AUDIT_RUN_293.md` at markets-data `59aab4a7` has exactly `# Performance auditor run 293` and nothing after it, on L1 and again on L7. The `agent-runs.jsonl` line that names it is line 403.
- **Run 486:** the check finds no `## Run N` heading in `AUDIT_RUN_486.md` at `113fed87` for 495, 498, 500, 501, 502 and 503. That commit is named by `agent-runs.jsonl` lines 836 and 837.
  - At that commit the report covers them in one range heading on L258 (`## Run 493 to 503: the eleven reading scouts ...`).
  - The same runs also appear in a table on L271 to L278 and in a list on L301 to L308.
  - They have their own `## Run N` headings (L475 to L720) in the later report at `228ff3c2`, where the check passes.

## What the 40-minute check file was, and the fix
- **The cause:** the registered-claim lines (`place`, `challenges_of`, `checks_of`) read all the EVALUATES links for each registered claim. After the lift of `_short` and of the open-conflicts budget, the head of the text holds every registered claim whole and is larger than the 40,000-byte part size. The builder cut parts to `part_bytes` minus the head, so one claim made one part. That gave 1,100 or more parts, with the head worked out afresh for each.
- **The fix:**
  - A part now holds `part_bytes` of claims after its head.
  - The head is worked out once for the build.
  - The evaluations of a claim come from one memoised index (`defend.evaluations_on`).
- **Check:** `test_context_parts_with_a_large_head.py` on the graph at 40467cc7 passed.

## G-ONE (the one research file in the graph)
- **Code:** `tools/kgraph/research_home.py`, plus the foot in `context.py`.
- **Mark:** one `MEMBER_OF` link from each marked claim to the one file's Source node. The tastytrade scope marks already use `MEMBER_OF`, and a claim stays in the graph and is not set over another. The link carries the reason in words, the entry ids, and `kept_in`.
- **Marks and command:** the claims are chosen from the files, with no typed list.
  - **Marked:** every claim of a document that carries the head line `> RESEARCH RESULTS ARE KEPT IN ONE FILE` in its first 20 lines. I read "at the commit it is read at" as the document's current commit. Also every decisions-file claim whose lines, as they stood at `81ea0221`, fall inside a `DEC L...` range the one file names.
  - **Left:** a claim said by Greg is never marked.
  - **The command:** `research_home mark` refuses before the one file is read into the graph, and writes nothing. Run again it writes no link and no new list. It prints counts by document and writes the list to a file. `research_home list` shows what would be marked.
- **Text:** a marked claim is not written as a line. The foot says how many of each document are left out, and that each is addressable by its id. Grounding gives the same answer for a marked claim as before.
- **Counts on markets-data `d83c0398`** (scratch copy):

  | Document | Marked | Greg's, left |
  |---|---|---|
  | `ROOT_GAMEPLAN_DECISIONS.md` | 867 | 110 |
  | `EVIDENCE.md` | 257 | 2 |
  | `FURTHER_RESEARCH_LIST.md` | 65 | 5 |

  - In all, 1,189 are marked and 117 are Greg's and left.
  - 1,218 decisions-file claims are left unmarked and listed with the reason. 843 were written after `81ea0221`, and 375 have a quote in more than one place at that commit.
  - The other three head-line documents (`RESEARCH_PAPER_20261123.md`, `EVIDENCE_COUNTS.md`, `OPEN_QUESTIONS.md`) have no claims in the graph.
- **Check:** `test_research_home_marks.py` builds the one file's claims in a stand-in read, because the one file is not in the real graph yet. The stand-in is three claims whose quotes are copied by code from its own lines 88 to 90, loaded as a read of that piece under `run:0018`.
- **What would hide his words, for you or Greg to decide before the command runs on the real graph:**
  - 47 marked claims name Greg in their text or quote while their `said_by` is not Greg. The list flags them as `names_greg`; I did not exempt them.
  - 20 marked claims are of kind `decision`.
  - Anything is lost only if the one file's own claims, once read, do not carry the result a marked claim carried.
- **The one file's pieces for the readers.** At its current commit `86ff7c10` the file has 1,494 lines.
  - At `--max-bytes 15500 --pieces-per-reader 3`: 9 pieces, 3 readers.
  - At `--max-bytes 6000`: 21 pieces, 7 readers. I would plan this file at 6000, since 15500 gives table pieces of about 290 rows.
- **Table rows:** 687 table rows could be quoted at an earlier commit; every row passes the loader's six-word and on-its-line test, because `|` counts as a word under `len(split())`.
  - A table over the piece size is now cut between its rows.
  - The rule line under the heads stays with them.
  - A piece that begins inside a table carries the caption and heads as `[shown]` lines.
  - This applies to other documents too, but only to an entry that is over the size on its own.

## Plans and counts for the readers
- **The plan from my tip:** plan-read counts for all unread documents, on markets-data `40467cc7`.
  - Old code: 580 pieces, 194 readers.
  - Mine: 647 pieces, 216 readers, 132 documents. 33 of those documents were read at their current commit but have lines no claim cites (H4).
- **Plan command:** `cd /home/user/wt/b910 && MARKETS_DATA=/home/user/markets-data python3 -m tools.kgraph.read_driver --data /home/user/markets-data --platform /home/user/paper-trading-platform plan-read --all-unread --max-bytes 15500 --out <new folder> --pieces-per-reader 3 --first-run 717`. Use a clean markets-data checkout.
- **G4:** one build reads the links once. A task build went from 300.5 s to 10.0 s, and the text is the same byte for byte except the `Built by code:...@<commit>` stamp line.

## Scout 917's six questions (P3 follow-up)
Counts are on markets-data `40467cc7`.

| Question | Cited source | In the graph? | Why the task did not reach it |
|---|---|---|---|
| Q6 | `AGENT_BUILD_CHECKLIST_20261124.md` lines 21-22 and 30-31 | Yes, 4 claims (`9a5105631c76`, `892697d0c235`, `d63ba404eca4`, `fadb98ae0ee1`) | The task names `check`, `HOLD`, `run`, `trial`. These claims mention only `paper_platform`, `nautilus_trader`, `databento`, `numpy` and `markets-data`. |
| Q11 | line 158 | Yes, `d19920a667cb` | It has no mentions at all, so it is not linked to "tick". |
| Q12 | lines 24 and 177 | Yes, `cb897c673a56`, `24551d80e360` | They mention `loop-trial.json` and `loop_decider.py`; the task names `decider`, `loop`, `trial`. |
| Q14 | the "Where the work stopped" table in `NEXT_SESSION_START_20261129AE.md` | The document has 0 claims, so it is not read into the graph. | Nothing to reach. |
| Q10 | rule claims `22762fb637ed`, `931e6c72c604`, `0b16fe0e28ec` | Yes, all three | `22762fb…` mentions only `ng-paper-viewer`; the other two have no mentions, so none links to "phone" or "phone page". |
| Q2 | No row in the table; the question is the Task line. | 15 claims hold "scored" with "paper" or "runs". | Four are unreachable the same way (for example "The runs are not scored…" with no mentions). |

The cause is the same throughout: reach goes only through shared entity names (`context.py` `_task_entities` and `_reach`). Questions 9 and 16 reach every claim because their words match no entity. I did not change what is reached.

## R30 to R32, and what I left
- **R31:** the decider packet's cuts are unchanged and go to Greg: ROW_CHARS, PLANE_ROW_CHARS, the fill shares at `signal_packet.py` `fill` and `fill_state_layers`, the foot's "cut for want of budget (the oldest first)", and `packet.py`'s budget.
- **R32:** two real losses are written as lines: a rule file that cannot be read, and journal rows of an unknown kind.
  - `manifest_check.py` 191, 196 and 240 lose nothing; malformed entries are reported at line 134.
  - `ingest_det.py` 283 loses nothing.
  - `short_page.py` 137, 141 and 177 lose nothing.
  - `short_page.py` 192 writes only the first sentence after a bold lead. That is a text cut I did not change (it is the short page's contract). I raise it for you.
- **R26** stands as built.
- **`schema.py` and `resolve.py`:** `schema.py` is clean of the ranking words. `resolve.py` follows the earliest written merge; I left it for Greg.

## Open, for you
- The two budget-era checks in `test_ingest_artifacts`.
- The `test_stage3_proposer` failure, the two `test_auditor_called` reports, and the 47 + 20 flagged claims before `research_home mark` runs on the real graph.

## Tool calls
Counted from my own record, to within a few: Bash about 380, Read about 14, Write 4, Edit 0, Grep 0, Glob 0 (edits were Bash scripts). I went well past the 120-call and 120-model-call figures and finished the work, as the standing brief says. I wrote nothing into markets-data or the real graph.


## Hand-back 4 of 4

# Builder run 910 (Sonnet): tickets 28 and 20, M1 and M2 of G-ONE (the last piece on my tickets in this chat)

M1 and M2 are fixed and pushed as `4642599` (push `741ff79..4642599` to ccr-b719bb19-vz3udq). `research_home` now marks 530 claims instead of 1,189. The G-ONE checks ran under heavy.lock in the foreground: `test_research_home_marks.py` gave 10 passed in 100.8 s. `test_no_figure_cuts` passed in the earlier combined run. I did not run the new M1 and M2 checks against the old code. The old module has no `left_reason`, so they would fail there with an AttributeError.

## M1, his words
A claim is now left, never marked, if any of these holds:
- its `said_by` names Greg in any form;
- its text or quote names him;
- its kind is a decision.

The check uses the real forms, "Greg Davis, 2026-11-29, as recorded ..." and "Markets CLAUDE.md ... quotes Greg ...". "Gregory" is not treated as him. Each left claim goes to the list with its reason. On the real graph, no claim whose `said_by` names Greg is marked.

## M2, only a result is marked
I take one kind as a result: `measurement`, a counted or measured figure. Every other kind is left, and so is any kind the code does not know. These are the kinds among the 1,189 claims the earlier command would mark, on markets-data `d83c0398`:

| Kind | Count | Two examples | Taken as |
|---|---|---|---|
| measurement | 530 | "Table 1 count for Oct 2, Oct 3, Oct 17, Oct 18 in lines: 53, 39, 91, 83." (and the same for 70, 111, 137, 79) | result, marked |
| state | 400 | "Where a sentence compares two pairs of counts, the pairs were compared by hand and the sentence is that comparison." / "No test of chance has been made, and each count is a lead, not a result." | left |
| plan | 80 | "The lead is to be laid properly as a piece that can be read as time moves." / "Length is to be counted also in tape trades, and the tape's speed laid as a piece of its own." | left |
| rule | 48 | "Every figure is a count of lines of one trade day, in the order Oct 2, Oct 3, Oct 17, Oct 18 (2023)." / "Nothing is added across trade days, nothing is averaged, and no share is written." | left |
| definition | 44 | "The file is the evidence behind each version, written by Claude on 2026-11-23 in the eighteenth session." / "The word none means that the trade day's receipt has no such row." | left |
| open_question | 35 | "It is unresolved how many of those third steps lie in the same exchange event as the second step (one order trading through several levels)." / "It is unresolved how many first steps are made by a fill and how many by a cancel, and what follows each." | left |
| slip | 32 | "The main session's fault: it had told builder 463 not to read the shapes it drew." / "The main session had spoken of afterwards as if it limited the research." | left |
| decision | 20 | "The outside column rows.x10_oldest_temperature_reading is set aside as naming the time, not a mechanism, until one is named." / "Taken as Greg's to correct: the trades are set in categories by how each ended." | left |

I was unsure whether `state` claims such as "No test of chance has been made, and each count is a lead, not a result" count as results. By your rule they are left.

## Counts after the mend, by document

| Document | Marked | Left for his words | Left as decisions | Left for kind |
|---|---|---|---|---|
| `ROOT_GAMEPLAN_DECISIONS.md` | 362 | 110 said_by + 36 text or quote | 18 | 451 |
| `EVIDENCE.md` | 168 | 2 said_by | 0 | 89 |
| `FURTHER_RESEARCH_LIST.md` | 0 | 5 said_by + 10 text or quote | 0 | 55 |

- **Totals:** 530 marked and 776 left. The left are 117 said by Greg, 46 naming him in text or quote, 18 decisions and 595 for kind.
- **Left for kind, by kind:** state 374, plan 73, rule 43, definition 44, open_question 31, slip 30.
- **`FURTHER_RESEARCH_LIST.md`:** it has no measurement claims, so none of it is marked, and the check now asserts that.
- **Not located:** the 1,218 decisions-file claims whose place at `81ea0221` cannot be told are still left and listed, as before.

The mark is still not run on the real graph; it waits until the one file has been read into it. Everything else in my earlier hand-back stands.

