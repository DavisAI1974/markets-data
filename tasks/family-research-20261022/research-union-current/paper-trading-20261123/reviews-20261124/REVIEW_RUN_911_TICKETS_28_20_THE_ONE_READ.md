# Reviewer run 911 (Opus): tickets 28 and 20, the one read

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Reviewer run 911 (Opus): tickets 28 and 20, the one read

Read in the working copy /home/user/wt/r911, detached at e8f407a (the FETCH_HEAD of ccr-b719bb19-vz3udq at 21:06 UTC). I read each commit with `git show` and the code at that tip. I ran no pytest and no build of the graph's text, put no lines back, and wrote nothing. The working copy stays in place because builder 910's commits are still to come by message.

The tip already holds 32c94f2 and 02d0fe3, which are 2026-12-01 commits that I take to be builder 910's or 916's. The message says not to read their work before it arrives by message, so I have not. Where they now carry a line from my list, I say so and give the line, and go no further.

## One-line commits (taken back, deleted, or already read)
- **92cdfad**: taken back by 73daf79 (its subject names 92cdfad). resolve.supersede was later deleted by 010de8f.
- **60a563c**: taken back by 73daf79 (its subject names 60a563c). consolidate.py was later deleted by 984ea17.
- **34bade5**: it changes only the consolidation files (consolidate_driver.py, CONSOLIDATION_READER_BRIEF.md, test_consolidate_driver.py), which 984ea17 deleted. Its 10-line change to test_manual_reading_steps.py and 2-line change to README_AGENT_PROGRAM.md were rewritten by 010de8f.
- **cb25c2c**: the same. Its consolidation files were deleted by 984ea17, and its README and manual-check lines were rewritten by 010de8f.
- **f8e8cb7**: its files (consolidate.py, test_consolidate_parts.py) were deleted by 984ea17. Reviewer 485 also read it at 1e6f6f1 (f8e8cb7 is an ancestor of 1e6f6f1): REVIEW_RUN_485_TICKET_28_THE_ONE_READ.md:22-26.
- **a4e9438**: already read by reviewer 485 at 1e6f6f1 (a4e9438 is an ancestor): REVIEW_RUN_485...md:11-16, "(1) take".
- **9f87062**: already read by reviewer 485 at 1e6f6f1 (9f87062 is an ancestor): REVIEW_RUN_485...md:18-20, "(2) prompt --max-bytes".
- **bfe1d44**, consolidate.py half (cut_sha now holds the claims list; part numbers compared as numbers): the file was deleted by 984ea17. Its read_driver half is read below.
- **984ea17**: a deletion only (2,059 lines across 6 files). At the tip, `ls tools/kgraph/consolidate*.py tools/kgraph/CONSOLIDATION_READER_BRIEF.md tests/agent_program/test_consolidate*.py` finds none of them.

## Ticket 28 (builder 484, and the E series)

**1. A cut-off message that names no piece blocks nothing (e61d4cd).**
- **What the code does:** e61d4cd put this at extract.py:495-507; at the tip it is extract.py:556-570 and :854, carried in 32c94f2's form. It takes the cut message's piece ids with `re.findall(r'"piece"\s*:\s*"([^"]+)"', ...)` and refuses only `if any(i in wanted for i in cut)`. When that list is empty, the message goes to `cut_off`, the loop goes on to older messages, and :854 prints "a piece it did not get to name: not this piece's answer".
- **What the docstring says:** extract.py:528-530: "an older, smaller answer is never taken in its place".
- **Concrete case:** the reader's newest message stops at max_tokens after `{"pieces": [{"claims": [ ...`, or puts `"claims"` before `"piece"`, so no piece id comes before the cut. An older message holding a whole answer for the asked piece is then written to `out`.
- **Checks:** test_t1 (run 480) and test_t7 (run 482) use cut messages that name their piece. No check holds a cut message that names none.

**2. A doubled entry for another piece refuses the asked piece (31c0b72).**
- **What the code does:** 31c0b72 computed `dup = len(set(ids)) != len(ids)` over every entry of the message. At the tip, extract.py:576 (32c94f2's form) still counts duplicates over all entries of a block, whatever piece they are for.
- **What the manual says:** 31c0b72's README line (README_AGENT_PROGRAM.md, step 3): refused "where the asked piece has no entry, has two, or the message was cut off".
- **Concrete case:** one message holds entries [A, B, B] and A is asked for. A has exactly one entry, and the message is refused as "it names a piece twice". test_t9 changes only the asked piece's own entry to doubled.

**3. Stated counts are keyed by the line range alone (69d3a5d).**
- **What the code does:** `_stated_counts` (extract.py:~496-520 at the tip; stated[r] at :512, setdefault at :514) keys each count by `L<a>-L<b>` with no document.
- **What the docstring says:** "never another piece's figure".
- **Concrete case:** with --docs-file / --pieces-per-reader (8bd9b21), one reader can be dealt `A.md#L1-L120` and `B.md#L1-L120`. A hand-back saying "L1-L120: 40 claims" gives both pieces 40. The count is only printed, so nothing wrong is written to the graph.

**4. A changed document read at its current commit is passed over by --all-unread (8bd9b21).**
- **What the code does:** read_driver.py:185, in `unread_documents`: `elif any(source_commit == now for c in cl): continue`. If any claim of a document was read at the current commit, the document gets no line, no LEFT OUT line, and no count.
- **What the rule says:** nothing is left out; ticket 28's done-line is "the documents read, or his word to leave them".
- **Concrete case:** a reader is given a document of 900 lines at its current commit, and only its first piece (L1-L200) is loaded. `--all-unread` lists L201-L900 nowhere. `--only-unread --doc` on that document would offer them (it reads lines, read_driver.py:_held_lines).

**5. A repeated quote is placed at its first occurrence (8bd9b21).**
- **What the code does:** read_driver.py:147 and :149, in `_located_lines`: `text.find(q)` and `flat.find(...)` take the first occurrence of a quote in today's text.
- **Concrete case:** a claim read at an earlier commit quotes a line that appears twice today (the same table row, or a repeated sentence), and the claim came from the second one. Today's lines at the first occurrence are counted as cited and are not offered again. The lines at the second occurrence are offered.

**6. The thrown-out listing collapses identical records (9a97158).**
- **What the code does:** read_driver.py:389 and :399 dedupe on `[piece, claim]`, with no run and no index.
- **What the rules say:** every refusal is kept with its disposition and reason; counts reconcile.
- **Concrete case:** two runs read the same piece and return the same thrown-out claim. The list holds it once, under the first run, and "by run" counts no line for the second run. The same happens to two identical claims at different indexes of one answer: they count as one.

**7. --write-files writes a made-up index (9a97158).**
- **What the code does:** read_driver.py:580 writes `"index": i for i, r in enumerate(rs)`, a position in the placed list, not the claim's index in its answer (graph Tasks carry index None).
- **Concrete case:** a graph Task for the claim at index 7 is written as index 0 in `.thrown-out.json`.

**8. Refusal reasons are pooled and printed by count (9a97158).**
- **What the code does:** read_driver.py:378-379, `_category`, pools reasons into 7 keyword labels, and any other reason under `"other: " + reason[:60]`. read_driver.py:587 prints reasons sorted by count, largest first (`key=(-x[1], x[0])`).
- **Concrete case:** two different reasons that share their first 60 characters are counted as one category. The full reason stays in each record and in the files.

**9. A claim admitted later still reads as thrown out in the graph (9a97158).**
- **What the code does:** `retry_thrown_out` (read_driver.py, the function after `thrown_out_report`) writes the admitted claim with `admitted_by_test` and `lines_as_returned`, and records the pair in `retried.json`.
- **Concrete case:** the earlier `task:thrown-out:` Task stays in the graph with its old state, and no link joins it to the admitted Claim. Nothing is replaced. The only tie between the two is `retried.json` under graph/reads.

**10. The parts of a later start are recorded nowhere (69d3a5d).**
- **What the code does:** run_record.py:428-446 keeps the earlier bytes of a later start that went on as `run-NNNN.later-start-<id>.partN.jsonl.gz`. For a later start `js` is None, so no sidecar lists the part, and `_append_later_start` (run_record.py:360) writes no field naming it.
- **Concrete case:** the part file is on disk and is listed in no sidecar and no line of later-starts.jsonl.

**11. Lines without a new point (bfe1d44, db0a67c, cf661d4).**
- **bfe1d44:** its GAP_LINES=10 rule (uncited stretches of at most 10 lines not offered again) was replaced by 8bd9b21. From then only blank and rule-only stretches are skipped, each printed with its reason (read_driver.py:71 `_RULE`).
- **db0a67c:** joins each document's widened ranges before the cut and refuses a plan that offers a line twice or leaves an unread line out. Lines shown only so an entry is whole are marked `[shown]` (extract.py:165 SHOWN_NOTE). Speculation: the loader does not refuse a claim cited on a `[shown]` line. Such a claim would be a second claim on an already-read line, not a loss.
- **cf661d4:** the checks read dec328955c and e987663f; `git cat-file -t` in /home/user/markets-data gives "commit" for both.
- **Commits named by the checks:** e987663f, dec328955c, 32962802, c4162ae1, 87b3647b and 9a224bdb, each named in its check file; the `# change:` lines are in place. Real records only, at named commits.

## Ticket 20 (builder 491: d4a0724, bdb2c55; 010de8f on grounding)

**12. Candidates for a sentence are still ordered by match and cut at 8 (010de8f).**
- **What the code does:** grounding.py:300 sorts candidates by `-len(words_carried)`; 010de8f edited this line and removed only the "superseded" key. grounding.py:272 and :334-335 then return `cands[:top]` with `top=8`, and only a count `candidates_not_shown` for the rest.
- **What the rule says:** "not by how well it matches"; no claim ordered or cut.
- **Concrete case:** `grounding text "<sentence>"` that 30 claims carry names 8 of them and gives "22" for the rest.

**13. Every "these differ" group is written before every document (d4a0724).**
- **What the code does:** context.py:234-239 appends all "differ" units first, then every single claim in document order.
- **What the docstring says:** context.py:22-23 says the order is the documents' own and ranks nothing.
- **Concrete case:** a claim at line 900 of document Z with a CONTRADICTS partner is written ahead of the first claim of document A.
- **Checks:** test_stage5a_context.py:262-281 resets nothing at a "## these differ" heading and was built on graph 12d680ef. :134-150 checks only that the heading stands over the pair. Neither check measures where the groups fall.

**14. Refusal reasons in the context foot are ordered by count (d4a0724).** context.py:288 writes "By reason" sorted by count, largest first. These are reasons, not claims; the counts are complete.

**15. Ticket 20's done-line, as far as the code carries it.**
- **Two sizes side by side:** grepping `side by side|two sizes` in context.py, test_stage5a_context.py and README_AGENT_PROGRAM.md finds nothing. `build` returns `tokens_estimated` and the parts only. I found no line that puts two sizes side by side.
- **The content test for the session start:** it is test_stage5a_context.py:336-345. It names five claim ids, read at GRAPH_COMMIT 12d680ef (:200).
- **Whether it passes:** not measured here. Auditor 914 (AUDIT_RUN_914.md, "## Run 491") records no finished run behind bdb2c55 or d4a0724. When I looked, PID 14888 was the main session's run of test_stage5a_context.py; its result has not reached me.
- **The Frankie packet half:** no code holds it.

**16. bdb2c55.**
- It deletes the SUPERSEDES check (31 lines) and reads CONTRADICTS links only (context.py:150-155). Its subject says the deleted check is replaced by a CONTRADICTS pair. That check was already in d4a0724, at test_stage5a_context.py:134-150; bdb2c55 adds none.
- At the tip, test_no_ranking.py:25 and :49 still leave context.py out of the module scan (`OWNED_BY_OTHERS = {"context.py"}`). A grep finds no SUPERSEDES in context.py at the tip.

**17. Budget and parts in d4a0724.** `--budget` is accepted and ignored (context.py:350, :357-358), and the text is cut into parts of whole claims. The foot rides the last part, and no part is trimmed to fit its size.

## Speculation (labelled)
- On 1: a reader following the brief may always write `"piece"` first. If so, the empty-list case comes up only when the cut falls right after `{"pieces": [`. I did not read the brief's wording on key order.
- On 13: at GRAPH_COMMIT 12d680ef the real graph may hold no CONTRADICTS pair between claims, which would leave the test at :262 unexposed. I did not count the pairs.

## Open after this read

For the builder:
- extract.py:556-570 (with :854): a cut-off message whose named list is empty gets its own refusal, not "not this piece's answer".
- extract.py:576: count duplicates only among the asked pieces' entries, as README step 3 says.
- extract.py:~500-520 (`_stated_counts`): key stated counts by document and range.
- read_driver.py:185: a document read at its current commit is still checked for uncited lines (as `--only-unread` does), or each one is listed with a reason.
- read_driver.py:147-149: a quote found more than once is listed with every place it is found, not given its first.
- read_driver.py:389 and :399: put run and index in the dedupe key.
- read_driver.py:580: write the claim's real index, or null.
- read_driver.py:378-379 and :587, and context.py:288: whole reasons in place of `[:60]`, and an order that is not by count.
- run_record.py:360 and :428-446: record the `.partN` files of a later start in its later-starts.jsonl line.
- grounding.py:300 and :334-335: no order by words carried and no `[:top]` cut.
- context.py:234-239: place each "differ" group at its first member's position in document order. Extend test_stage5a_context.py:262-281 to cover a group.
- test_no_ranking.py:25: context.py is in the scan now that bdb2c55 removed its link.

For the main session:
- The result of the test_stage5a_context.py run on bdb2c55 (PID 14888).
- Where ticket 20's "two sizes side by side" is to be read from: no code found holds it.
- Items 1 and 2 sit on lines last written by 32c94f2, so they pass to whoever owns that commit.

What code cannot hold: whether a reader's claims mean their piece; the Frankie packet half (held).

## Figures against the limits (run-0911.json)
- **Tool calls:** 32 of 50 (Read 10, Grep 3, Bash 18, SubagentHandback 1).
- **Model calls / tokens:** not counted by me; the harness holds both against max 700,000 tokens.
- **Others:** sub-agents 0 of 0; graph writes 0 of 0; retries 0.
- **Wall clock:** inside 5,400 s by the message's start time (not measured to the second).
- **Working copy:** /home/user/wt/r911, kept for builder 910's commits.

