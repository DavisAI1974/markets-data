# Reviewer run 485 (Opus): ticket 28, the one read

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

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
