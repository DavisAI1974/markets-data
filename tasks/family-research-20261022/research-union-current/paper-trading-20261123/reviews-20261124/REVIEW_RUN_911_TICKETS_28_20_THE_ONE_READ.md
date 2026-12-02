# Reviewer run 911 (Opus): tickets 28 and 20, the one read

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 4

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


## Hand-back 2 of 4

# Reviewer run 911 (Opus): tickets 28 and 20, builder 910's commits (hand-back 2)

The code read here is the take, the load, what readers are offered, the memo, the ordering and the sweep. Before 216 readers start, the main points are:
- **Take stops part way (point 18):** a reader message that holds a non-object entry beside a whole answer stops `take-all` part way. Pieces later in the deal then get no line at all.
- **Refusals live only on stdout (point 19):** take-all, load-all and plan-read write their refused, not-loaded and left-out lines to the screen, not to the deal folder.
- **H3 does not hold in real use (point 22):** the guard works only inside one pieces file, and take-all takes one piece per file.

Read in /home/user/wt/r911, detached at 43bfbdb. The checkout command in the message (`git -C /home/user/wt/r911 checkout -q --detach FETCH_HEAD`) fails with "fatal: git checkout: --detach does not take a path argument 'FETCH_HEAD'": FETCH_HEAD is kept per worktree, and the fetch ran in /home/user/Markets. I checked out 43bfbdb by id instead. Light read-only commands only: no pytest, no build. Points go on from my last number (17).

## 1. The take and the load (G2, H1, H2, H3, H6, H7)

**18. take-all stops part way on an entry that is not an object.**
- extract.py:586 (`same = [p for p in entries if p.get("piece") == w]`), :592 and :595 call `p.get` on every entry with no `isinstance` guard. Lines :578 and :582 do have the guard.
- Case: a message holds `{"pieces": [{"piece": A, ...}, "a note"]}` and A is asked for. `gone` and `dup` are both empty, so :584 is entered and `"a note".get` raises AttributeError.
- read_driver.py `take_all` (the `try` around `extract.take`) catches only `schema.Refused`, so the run stops. Taken files already written stay. Every later piece of the deal gets no line, taken or refused.
- This is the same shape reviewer 485 found in `load_all`; e61d4cd mended `load_all` (it catches `Exception`) but not `take_all`.
- Rule: every refusal leaves a record with its reason.

**19. The refusal and not-loaded lines go only to the screen.**
- `take_all` and `load_all` return lists that `main` prints. Nothing writes them into `--dir` or `--reads`.
- The plan's LEFT OUT, KEPT ON RECORD and QUOTE IN SEVERAL PLACES lines are also printed only. read_driver.py:313 returns `left_out`, and the only files written are briefs, pieces files, deal files and `docs-unread.txt` (:303-311, :546).
- The `.thrown-out.json` files are the one disposition written as a file.
- Case: plan-read `--all-unread --out D` for 216 readers leaves 1,034 LEFT OUT/KEPT lines and 429 SEVERAL lines (the builder's counts) in no file under D. They can be rebuilt only while the graph and the documents are unchanged; the builder's own words are "worked out at every plan".

**20. H1 (478d0b0).**
- extract.py:569-572: a newest cut-off message that names no piece is refused for every asked piece. The H1 check writes exactly that case (`{"pieces": [{"claims": [` cut at max_tokens).
- Not covered: the cut is noticed only when `'"piece' in rest` (:558). A message cut at max_tokens before any `"piece` text (prose, or `{"pie`) is not recorded as cut. An older answer is then taken, and nothing is printed about the newer one.
- Consequence, as the builder states it: a reader dealt P1, P2 and P3 whose P3 answer is cut before naming a piece has P1 and P2 refused too, though their answers are whole. With 3 pieces per reader, one such cut sends three pieces back to be read.

**21. A newest answer that does not parse is passed over with no record (unchanged by G2).**
- extract.py:556-561: a message that ended normally (not max_tokens) and whose JSON does not decode (a trailing comma, say) gives no block and no cut, so it never enters `found`.
- Case: a reader answers P1, then corrects P1 in a later message whose JSON is malformed. take returns the older answer, and no line names the newer message.
- Rule: no claim a reader wrote is lost without a record.

**22. H3 (478d0b0) does not reach the take as it is used.**
- extract.py:509-519 counts how many asked pieces of ONE pieces file share a range. `take` passes only that file's pieces (:602), and every pieces file `plan-read` writes holds one piece (read_driver.py:304).
- So a reader dealt `A.md#L1-L120` and `B.md#L1-L120` in two pieces files still gets the hand-back's one figure for both.
- `test_h3_...` calls `_stated_counts(real, [a, b])` directly, a pairing take-all never makes. It prints only, so nothing wrong is written to the graph.

**23. H2 (478d0b0).** extract.py:582 now counts a doubled entry only for asked pieces. Two blocks of one message naming the same piece with different claims are refused (:587-589); identical ones are taken once (:590-594). Nothing is lost there.
- :599: when several blocks are used, the written JSON keeps the top-level keys of the first used block only (`{**used[0], "pieces": kept}`). Speculation: lost only if readers put other top-level keys in a block; the brief's schema was not read.

**24. H6, H7, H8 (1979c58).** read_driver.py `thrown_out_records` keys on run, piece and claim and keeps every file record. A graph Task cancels one matching file record each. `--write-files` writes `r["index"]` (null for graph Tasks). The `[:60]`, `[:200]` and `[:300]` cuts are gone. Nothing open here.

## 2. What is offered (G3, H4, H5)

**25. Can a line now be neither offered nor listed with a reason?** In read_driver.py I found none:
- documents never read are offered whole;
- changed documents and documents read at the current commit go through `_unread_ranges` (H4, :183-195);
- every gap is either offered, LEFT OUT (blank or rule lines) or KEPT ON RECORD (short);
- documents that are not committed files are listed.

The listing is stdout only (point 19). Not read: what `extract.documents` leaves out by its SCOPE patterns.

**26. G3 (02d0fe3) sets aside lines that can carry a decision.**
- read_driver.py `_unread_ranges`: an uncited stretch of fewer than 6 words in all is not offered.
- Case: "Yes to all four" (4 words; CLAUDE.md quotes it as Greg's go on four points) on its own line between two cited lines is never offered. Its cited neighbours are `[shown]` and may not be claimed from, so the line cannot become a claim unless a neighbour stops being cited.
- It is listed (KEPT ON RECORD, with its words and reason), so it is not a silent drop.

**27. H5 (71f41f6).** A quote found in more than one place cites none of its places, and each place is listed. That can only add lines to offer.
- `test_h5_...` checks the listing only. If the change were taken out and the first place were cited again while still listed, the check would not fail: no assertion says the places' lines are absent from `cited`.
- The check reads `several[:200]`, the first 200 records of the list (a figure in a check; the standing rule says nothing is sampled).

## 3. G4, the memo (54ad5a1)

**28.** store.py:96-102 keys the memo on `_version`.
- `_version` is raised in `_load_lines` (:119) and at the end of `write` (:261).
- `withdraw_edge` (:287-296) goes through `write`.
- I found no other code that changes `_nodes` or `_edges` (a grep over tools/kgraph for outside access found none).
- Callers do not change what the memo returns: resolve.py:69 and :81 only read it; verify.py:409 returns a copy.
- Within one GraphStore object I found no write path that skips the version raise.
- Not covered by the memo: a second GraphStore, or another process, writing the same graph folder. That is the same as before G4, since tables are cached anyway.

## 4. No ranking (G5, H10, H11)

**29.** Mended: grounding.py:300-304 sorts by document, line and claim id, and :338 has no default cut. context.py:234-237 places each differ group at its first member's position (H11), and the foot is ordered by reason words (:286).

Places where a count, a match or a date still orders or cuts:
- resolve.py:77-88 `canonical`: where a surface form has two standing merges, it follows the EARLIEST written one (a pick by date). Every claim's reach in context.py goes through it. Entities, not claims, but a choice by time; `kgraph check` lists such forms.
- verify.py:332, :360-375 `open_conflicts_lines`: a budget cut with a `break` (`CONFLICT_SHARE = 0.08`) and "N more not shown". context.py:263 passes NO_LIMIT, so the text is whole today. The cut stays in the code and is in none of the builder's three lists; the H13 guard scans slices only, so it cannot see it.
- signal_packet.py:1233: "cut for want of budget (the oldest first)". The decider packet, see point 31.
- schema.py:53 still describes SUPERSEDES as "called last". The builder named this.

## 5. The sweep (H13)

**30. The "not a cut of data" list.** I disagree with none of the entries I read.
- The guard check `test_no_figure_cuts_a_message_in_the_graph_tools.py` lets a slice through on loose rules. Its ABBREVIATION regex passes any slice whose text holds `date`, `read_at`, `source_commit` or `m.group(1)`. Its rule (b) passes every `x[N:]`.
- So `lines[5:]`, dropping a list's first five, or `m.group(1)[:200]` would pass. Cuts made with a loop and `break` (verify.py:368, signal_packet.py:1380 and :1394, packet.py:183) are not scanned at all.

**31. The decider packet's own cuts: the builder's list is not complete.** Named by the builder: ROW_CHARS (:386), PLANE_ROW_CHARS (:896), the book levels (:1241), packet.py:157-188. Not named:
- signal_packet.py:1233, variable sections "cut for want of budget (the oldest first)";
- signal_packet.py:1372-1403, the fill shares (`STATE_SHARE = 0.5` at :113, `fill` at :1377-1384, `fill_state_layers` at :1387-1400, which split a share among generations);
- packet.py:165, "earlier events are not shown for want of budget (the oldest are cut first)". This falls inside the builder's 157-188, so it is covered by that range.

**32. The `continue`s left open.** I did not read each line the builder lists, so I say nothing on which of them lose a record.

## 6. The checks

**33. Would each check fail if its change were taken out?** By the builder's own record:
- **Failed first:** G1, G2 (4 of 5), H1, H2, H3, H4, H6 and H7 (2 of 5, and the index through the command), H11, G4 (the read count), G5 (2), the H13 guard.
- **Could not fail first:** G6, G7.
- **Not run against the old code:** H5. My point 27 says its check would not notice the "cites none" half being taken out.
- **No check named:** H9, H8's context half, the lift of `mentions[:6]` (extract.py:724; the guard catches the slice coming back).
- **H12:** not run on committed code.
- H3's check does not reach the use (point 22).

**34. The builder's heavy chain**, read in /home/user/tmp-pytest/chain910 while it was still running (4 of 12 files done):
- test_no_ranking: 3 passed.
- test_no_sandbox_results: 1 failed. Its two lines are test_ingest_agent_runs_ends_clean.py:3 and :25, which name the sandbox's `live-runs` folder. dfd84d2 is the mend; I did not establish which tree the chain ran on.
- test_stage4a_graph_store: 7 failed, 8 passed. test_stage4b_resolve: 1 failed, 1 passed, 3 errors. Every failing line is `RuntimeError: .../paper-trading-20261123/agent-runs.jsonl has uncommitted changes in markets-data`. The root cause is the live markets-data working copy, which the fixtures read, not G4's code.

## Open after this read

For the builder:
- extract.py:586, :592, :595: guard `p.get` against entries that are not objects, and read_driver.py `take_all`: catch any error and write a line for the piece (point 18).
- read_driver.py `take_all`, `load_all` and `plan_read` / `main` (:313, :546-566): write each run's lines (taken or refused with reason; loaded or not; LEFT OUT, KEPT and SEVERAL) into a file under `--dir` (point 19).
- extract.py:557-558: treat every max_tokens message as cut, whether or not it holds `"piece` (point 20).
- extract.py:556-561: a message that is neither a whole block nor cut but holds `"pieces"` is named, and blocks an older answer for the pieces it may hold (point 21).
- extract.py:509-519 and :602: give the H3 guard every piece of the reader's deal, not only the pieces file's; and make test_h3 go through `take` (point 22).
- test_unread_short_lines_dispositions.py `test_h5_...`: assert the places' lines are not in `cited`, and drop `several[:200]` (point 27).
- verify.py:332, :360-375: lift the conflicts budget cut, or name it in the sweep's lists (points 29 and 31).
- test_no_figure_cuts_a_message_in_the_graph_tools.py: narrow ABBREVIATION and rule (b), and scan cuts made by loop and `break` (point 30).

For the main session:
- resolve.py:77-88: `canonical` follows the earliest written merge. Whether that is a ranking is his to say (point 29).
- G3's six-word rule sets aside short decision lines, listed and not offered (point 26). Whether to read them is his word.
- The decider packet cuts not in the builder's list: signal_packet.py:1233 (oldest first) and :1372-1403 (shares) (point 31). These go to Greg with the others.
- The chain's stage4a and 4b failures come from the uncommitted agent-runs.jsonl in the live markets-data checkout (point 34).
- run_plan.py:69 still writes "the run stops and returns ..." into every plan file. Mine holds it, while the standing brief calls that sentence void.

What code cannot hold: whether a short uncited line carries meaning; whether a reader's claims mean their piece.

## Figures against the limits (run-0911.json)
- **Tool calls, the whole run:** Read 12, Grep 3, Bash 34, SubagentHandback 2. That is 51 against max_tool_calls 50: passed by 1 on this hand-back, as the standing brief says a limit is gone through.
- **Model calls and tokens:** for the harness to give.
- **Others:** sub-agents 0; graph writes 0.
- **Working copy:** /home/user/wt/r911 at 43bfbdb, kept while more may come by message.


## Hand-back 3 of 4

# Reviewer run 911 (Opus): tickets 28 and 20, read of 90e5de9 and 750a1fe (hand-back 3)

**Can a claim still be lost, taken twice or left without a line in a file? Yes, in one case.** A message whose text holds a malformed claims block BEFORE a whole block is handled as follows:
- The whole block is taken.
- The malformed block is in no line or file, because the not-parse rule reads only `rest`, the text after the last whole block (extract.py:563, :567).
- Case: one message holds a malformed P1 answer, then a whole P2 answer. When P1 is asked for, P1 is "missing" from that message, and an older P1 answer can be taken with nothing naming the newer malformed one.

I found no path that takes a claim twice. Separately, a whole answer can be set aside unloaded; that is the R20 cost below. It is named in the refusal line, which take-all now writes to a file, so it is not lost from the record.

Working copy /home/user/wt/r911, checked out at 8c74b49 by id. Light read-only commands; no pytest.

- **R18: met.**
  - Every `p.get` in `take` now has an `isinstance` guard, and an entry that is not an object is named in `also_held`.
  - read_driver.py `take_all` catches `Exception`, writes a refused line with the error's words, and goes on to the next piece.
  - Check: `test_r18_..._take_all_goes_on...` (:81).
- **R19: met for the three commands, with one broken line.**
  - take-all, load-all and plan-read each write `<kind>-<n>.jsonl` in the deal folder through `_write_log` (read_driver.py:368). The next free number is used, so nothing is written over.
  - Printed only: the `left-out` verb's lines when `--out` is not given, and the counts summary of `thrown-out` (its records are in the `.thrown-out` files).
  - Broken: read_driver.py:666 and :710 name the file as `sorted(glob('take-all-*.jsonl'))[-1]` (and the same for load-all). That sort is by text, so once `take-all-10.jsonl` exists the message names `take-all-9.jsonl`. The file is written correctly; only the printed name is wrong.
- **R20: met as stated** (extract.py:565, :581). Every message that ended at max_tokens is cut. One that names no piece, or names an asked piece, refuses the asked piece and names the older whole answer in the refusal.
  - Can it lose a whole claim? Not from the record: the transcript and the refusal line (now in take-all-n.jsonl) name it. From the graph, yes, unless the re-read writes it again. The whole answer is never loaded, and nothing ever loads it later.
  - What a reader's three pieces cost: a cut message that names no piece and is newer than all three answers sends all three back to be read. This includes any max_tokens text with no JSON at all, for example a long prose message, and a whole block followed by cut prose. A cut message between answers costs only the pieces answered before it.
- **R21: met for a malformed block that comes last in its message** (extract.py:567). It is named, and it blocks the asked piece or a piece it cannot name. Not met when the malformed block comes before a whole block in the same message (the top line).
- **R22: met.** take-all passes each reader's whole deal (`deal_of[run]`) to `_stated_counts`. `test_r22_...` (:152) goes through `extract.take` with a deal of two pieces. `extract take` run from the command line passes no deal, so it keeps the old one-file rule.
- **R-A: met.** extract.py:111-112 says the line number is the `<n>|` prefix printed at the start of the line, copied and never counted.
- **P1: met.** test_stage4a_graph_store.py and test_stage4b_resolve.py read markets-data at 40467cc7 in a scratch copy (`scratch_markets_data`). Not verified: whether that scratch copy still holds e987663f, which the stage 4b read fixture (`_read_at_commit`) asks for. If it does not, the fixture skips.
- **P2: met.** No ranking words remain in schema.py:53 or grounding.py:19. The scan in test_no_ranking.py lets through lines holding "no claim is set over another", which schema.py:53 holds, and it cuts its own report lines to 120 characters (`[:120]`).
- **What these commits broke:** read_driver.py:666 and :710, the printed file name past the 9th log.

**Open, for the builder:**
- extract.py:563-567: name a malformed block that comes before a whole block in the same message.
- read_driver.py:666 and :710: print the path `_write_log` returns, not a text-sorted glob.

**For the main session:** whether R20's refusal of a whole answer behind a max_tokens prose message should stand while 216 readers read 3 pieces each.

**Tool calls, the whole run:** Read 13, Grep 3, Bash 37, SubagentHandback 3, so 56 against max_tool_calls 50: passed by 6, and reported against. Sub-agents 0, graph writes 0.


## Hand-back 4 of 4

# Reviewer run 911 (Opus): tickets 28 and 20, read of cea078c, 81dbda8, 42dce01 and 8c7c611 (hand-back 4)

**For the readers: no.** With 741ff79, I found no path by which a claim a reader wrote is lost, taken twice, or left without a line in a file:
- X1 is closed: `_stretches` (extract.py, cea078c) names text holding `"piece` that stands before, between or after the whole blocks. When it names an asked piece, or names none, it blocks the asked piece.
- take-all's log file holds the refusal.
- What remains is over-refusal, which costs a re-read and loses nothing. Example: prose that mentions `"piece"` beside a whole block.

Working copy /home/user/wt/r911, checked out at 741ff79 by id. Light, read-only commands; no pytest.

## Not met
- **G2: an exact-string exemption misses some of Greg's own claims.** research_home.py:160 exempts only `said_by == "Greg"`.
  - The graph has 8 claims whose said_by reads `"Greg Davis, 2026-11-29, as recorded in the questionnaire file line 173 ..."` (counted with grep on /home/user/markets-data/graph/nodes/Claim.jsonl). If one of them falls in a head-line document or inside a DEC range, it is marked.
  - Where the main session's exemption goes: the same `if` at :160 in `due`, widened to `re.search(r"\bGreg\b", said_by)`, or `row["names_greg"]`, or `a.get("statement_kind") == "decision"`. Anything exempted goes to the `greg` list, which is "left" and written to the list file.
  - Else of his that could still be hidden: the 4 claims said by "Markets CLAUDE.md ... quotes Greg ..." whose own words do not name him. `names_greg` reads only text and quote.
- **G1: a claim can be marked that is not a research result.**
  - Rule (a) marks EVERY claim of a document whose head carries the line, whatever its kind: a rule, a process note, a statement of the build's state.
  - Rule (b) marks every claim whose lines fall inside a DEC range the one file names as an entry's origin, whatever its kind. Case: a range like `DEC L10396-10491` holds decisions and rules beside the result.
  - The main session's decision exemption covers only the kind `decision`.

## Met
- **G3.** MEMBER_OF is read only at:
  - platform_scope.py:70 (only `dst == SCOPE_ID`);
  - store.py:285 (only scope Entities);
  - research_home.py:207 (only links carrying `kept_in`).

  The one file's Source node is none of those, so no reader treats a marked claim as something it is not.
- **G4.** research_home.py:179-183 refuses, writing nothing, while no claim stands on the one file at its current commit. Run again with the same graph, the links come out unchanged (store.py:222) and no new list file is written. Not done: a mark is never taken back when a claim stops qualifying, for example when the head line is removed.
- **G5.** context.py:147-151 leaves marked claims out of the lines, and the foot gives a count per document. grounding.py does not read the mark, so `grounding claim` still follows a marked claim. Two notes:
  - `check_text` lists marked claims as candidates and does not say they are marked.
  - A CONTRADICTS partner of a marked claim reads "differs from c:X, which this text does not hold", without saying X is kept in the one file.
- **G6.** context.py: the chunk loop puts every unit in exactly one chunk, so no claim is left out and none is written twice. The head is worked out once and only its label changes. A part's room is `part_bytes` of claims after its head.
- **G7.** extract.py `cuts_by_bytes` puts new starts only at table rows, never at the rule row under the heads. Every line between two starts is in one piece, so no row is lost. `_table_context` gives a piece that begins inside a table the table's first two lines plus up to two caption lines, all `[shown]`. Not covered: a column head of more than two lines, and a caption of more than two lines.

## One line each
- **R27: met.** Every several-places quote is checked; `several[:200]` is gone.
- **R29: met.** verify.py `open_conflicts_lines` returns every line; CONFLICT_SHARE and the `break` are gone.
- **R30: met.** A new check names every loop that stops early, and refuses one it does not name.
- **R32: met.** A rule file that cannot be read now gets a line with the error. Earlier rows of kinds the packet has no fields for are counted by kind at the foot, still not shown; that is the decider packet's half, paused.
- **8c7c611: met.** A transcript line that does not parse is kept, counted (`unparsed_lines`) and said, and the rest of the transcript is read.

## Open after this read
- **For the builder:** research_home.py:160, the exemption widened as above.
- **For the main session:** whether rule (a) is to mark claims of every kind, and rule (b) every claim inside a range (G1).
- **What code cannot hold:** whether a claim in a range is the result itself or only stands near it.

**Tool calls, the whole run:** Read 14, Grep 3, Bash 44, SubagentHandback 4, so 65 against max_tool_calls 50: passed by 15, and reported against. Graph writes 0.

