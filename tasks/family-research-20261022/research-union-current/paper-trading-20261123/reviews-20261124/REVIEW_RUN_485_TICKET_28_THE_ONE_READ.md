# Reviewer run 485 (Opus): ticket 28, the one read

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 2

# Reviewer run 485 (Opus): ticket 28, the one read

Read at 1e6f6f1 using `git show`. I ran no checks, so I made no worktree, put no lines back and ran no `git checkout`. Nothing was written and no model was called. Tool calls: Read 6, Grep 1, Bash 5, SubagentHandback 1. I stayed within every figure in run-0485.json.

**(1) take** (tools/kgraph/extract.py:422-474)
- **Checked:** which message `take` picks, against the real transcripts of runs 478-482.
- **Observed, wrong message:** the loop at :463 skips a newer JSON whose piece ids don't match and silently returns an older one that does. It doesn't name the skipped message. Its docstring says the newest JSON with a stranger piece is refused.
- **Observed, cut-off message:** a message cut at the output limit fails `raw_decode` at :422 and never enters `found`. `stop_reason` isn't read. Case: message 1 holds piece A with 3 claims, then a 150-claim answer for A is cut off. `take` writes the 3-claim message. If there is no earlier JSON, the refusal at :460 wrongly says the reader "composed its answer in its thinking".
- **Observed, repair:** there is none, so a cut-off JSON cannot parse after a repair.
- **Observed, stated count:** `take` compares the hand-back's count with nothing. In runs 478 and 482 the hand-backs are `SubagentHandback` tool_use inputs, and `take` reads only text blocks. Yet README_AGENT_PROGRAM.md:95-97 says `take` catches a wrong stated count "by refusing".

**(2) prompt --max-bytes** (extract.py:138-150)
- **Observed:** every line from first to last falls in exactly one piece. An entry over N stands alone in its own piece (:146 `if size and ...`).
- **Observed, files overwritten:** names use only the path's stem (:200) and the folder is opened with `exist_ok=True` (:715). Two `--doc` with the same stem and line range, or an earlier run's files, are overwritten without notice.

**(3) the parts** (tools/kgraph/consolidate.py)
- **One answer applied twice:** blocked across calls (:432).
- **Answer dropped, same call:** in `main`, `--part 1:a --part 1:b` builds a dict at :541, so a.json is dropped without notice.
- **Pair in no part:** refused and counted (:344).
- **Through the step with a part unanswered:** the cut is recomputed on every call from the live graph (:427), not read from the brief files. If another read is loaded or another SUPERSEDES link lands between calls, k or the part membership shifts. If k shrinks, `len(have) >= k` at :449 marks the read through the step even though pairs were never shown to any reader. Stored `parts` (:442) is never compared with the new k. The checks apply only empty answers or one refused pair, so no check recuts after a real applied link.
- **Whole-brief answer still applies:** yes. `apply` (:386-398) checks only the read's Task (:394), not the part Tasks. Case: parts 1-2 of 5 are answered, then `apply --pairs whole.json` runs. The Task is written with a smaller `candidate_pairs`. Claims whose only pair a part linked are recorded as "no candidate ... nothing to read", which is false.

**(4) what a reader is shown**
- `take`: the skipped messages above are not named.
- Brief parts: the left-out foot is only in the last part, so readers of parts 1 to K-1 do not see it.
- I found no ranking.

**Open after this read**

For the builder:
- extract.py:463: refuse, or name each newer non-matching JSON, rather than falling back to an older one.
- extract.py:422 and :460: give a cut-off message its own refusal.
- README_AGENT_PROGRAM.md:95-97: drop the claim that `take` refuses a wrong stated count, or make `take` compare against the hand-back.
- extract.py:200 and :715: refuse to overwrite an existing file.
- consolidate.py:541: refuse a repeated part number.
- consolidate.py:427 and :449: compare the recut k and part membership with the stored `parts`, and refuse on a mismatch.
- consolidate.py:394: refuse a whole-brief `apply` when part Tasks exist.

For the main session: test_stage4b_extract.py is still failing on the live markets-data working copy (as reported by builder 484).

What code cannot hold: whether a reader's JSON MEANS its piece.

Beyond the ticket: a part answered with an empty list counts as answered, the same as the whole brief.

## Hand-back 2 of 2

# Reviewer run 485 (Opus): ticket 28, read of aaa6bfd, 6064681, ddf1b60, 73e1751

**Answer first:** R1, R2, R4, R5 and R7 are met. R3 is met for display, with a case where it shows the wrong count. R6 is met except one input form. P6 writes nothing the hand steps would refuse, but `--only-unread` can leave unread lines out without saying so.

I ran `test_read_driver.py` and `test_extract_take.py` once together: 12 passed in 6.23 s. I put no lines back and wrote nothing.

**1. R1 to R7**
- **R1 (met):** a newer JSON that is passed over is named on screen.
- **R2 (met):** a cut-off message is refused (`extract.py:499`). Side effect: a cut-off LAST answer also blocks the reader's EARLIER whole answers for other pieces, and the test asserts that on purpose. With 11 readers, one cut-off answer sends all of that reader's pieces back to be read again.
- **R3 (met for display):** the stated count is printed beside the JSON's. The search at `extract.py:453` reads the first "N claims" after the line range. Case: a hand-back saying "L11028-L11110 and L11300-L11345: 80 and 70 claims" gives L11028 the count 70. It only prints, so nothing wrong is written.
- **R4 (met):** names carry a hash of the path, and nothing is overwritten.
- **R5 (met):** parts are answered against a stored cut. Still open: the cut's `claims` list is not inside `cut_sha` (`consolidate.py:417`), so editing it goes unnoticed. That list decides which later claims are accepted and which are marked "no candidate".
- **R6 (met, except):** the repeat check compares the part numbers as text (`:553`) but stores them as numbers (`:560`). So `--part 1:a --part 01:b` still drops a.json without saying so.
- **R7 (met).**

**2. P6, before the real read**
- **Nothing the hand steps refuse gets written.** `load_all` calls the same `load_result`, which refuses a run not yet recorded. A wrong run is caught by `take`'s piece-id check, because each reader is dealt different pieces.
- **It does not run `coverage` or `check`.** The main session still has to run both after `load-all`.
- **It goes on past a refused piece and lists what was not loaded.** Exception: only a refusal is caught (`read_driver.py:162`). A malformed reads file stops the run after the earlier pieces were written, and no "still not loaded" line is printed (`read_driver.py:160`).
- **Loading twice under the same run** adds nothing (tested).
- **Loading under a different run** (not measured): `load_result` reuses the id of an identical claim and writes it with the new `extracted_by`. Whether the store replaces it or refuses, I did not read.
- **`--only-unread` can leave out unread lines without saying so** (`read_driver.py:34-55`). It treats a run's lines as read from that run's first claim to its last. With the round-robin deal, reader 1's range runs through every other reader's pieces in between, so a refused piece inside it counts as read. Not needed for lines 6153-10400 unless that flag is used.
- **What `--max-bytes` bounds:** the piece's document text only, each line's bytes plus one (`extract.py:138-150`). The brief adds its head on top, and the 18,000 to 19,300 bytes plan-read prints are the whole brief. An entry larger than N stays whole, in a piece of its own.

**3. Checks that do not test what their name says**
- `test_only_unread_..._at_the_documents_current_commit` (`test_read_driver.py:88`): its "other commit" half runs without the flag, so no other commit is tested. Nothing tests the gap left inside a reader's range.
- `test_r2_..._an_older_answer_is_not_taken_in_its_place`: run 480 holds no older answer for the same piece. What it shows is the refusal of another piece's answer.

**Open after this read**
- For the builder:
  - `consolidate.py:417`: put `claims` inside `cut_sha`.
  - `consolidate.py:553`: compare part numbers as numbers.
  - `read_driver.py:34-55`: count the lines each claim actually holds, not one range a run, or print the lines it leaves out.
  - `read_driver.py:160-162`: list a piece that fails with any error as not loaded, and go on.
  - `extract.py:499`: refuse only when the cut-off message is for the pieces asked for.
  - `extract.py:453`: show the count found against each line range.
- For the main session: run `extract coverage` and `tools.kgraph check` after `load-all`. Don't use `--only-unread` until the gap is fixed.
- What code cannot hold: whether a reader's claims mean their piece.

Tool calls, this message: Bash 8. Earlier: Read 6, Grep 1, Bash 5, SubagentHandback 1.
