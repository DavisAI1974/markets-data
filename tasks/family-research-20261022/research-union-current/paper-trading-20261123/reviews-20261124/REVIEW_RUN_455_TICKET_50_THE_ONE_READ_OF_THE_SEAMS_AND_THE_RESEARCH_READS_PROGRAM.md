# Reviewer run 455 (Opus): ticket 50, the one read of the seams and the research read's program

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Reviewer run 455 (Opus): ticket 50, the one read of the seams and the research read's program

## The seams (platform 9673556, 3714776)
- paper_execution.py:319-325: the hook returns one dict whose `action` is "stay" or "close". There is no field for a set of options or for a disposition per option. A "stay" (323) just continues and writes nothing to the journal. A trade skipped because an order is working (314) is also not journaled. Case: a tick where H1 says close, H3 says stay and the give-back has not crossed records nothing, or one close with one reason.
- paper_execution.py:201-206: `decider_call` and `give_back` exclude each other (an `elif`, and the plan must be exactly `{"decider_call": true}`). Under decider_call the give-back is never computed, so it cannot be offered as an option. Line 372: a rule's own close sends no order, and the question (316-318) does not carry that signal. Both closes are dropped from what the hook is offered. Plan section 10 names both as options.
- Lines that would have to carry the set: 316-318 (each option's reading in the question: the rule's pending close, the give-back's highest and current open profit, H1/H2/H3), 319-322 (an answer holding every option with its disposition), 323-324 (journal the stay), 314 (journal "not asked, order working"), 201-206 and 372 (give-back state and the rule's close kept alongside as options).
- Afterwards data: the question (316-318) holds rule, trade id, side, contracts, received time, reference, bid and offer. Nothing afterwards is in it. What code cannot hold: the hook is the owner's function (session.py `_timed_hold_call`), and nothing stops it reading ahead.

## research_read.py (2f6a1f0)
- Line 98 reads only `after.steps_left` as the outcome. Lines 116-118 keep every `after.` column out of what is laid (350 columns, each with a disposition). No other afterwards column reaches the outcome.
- Lines 85-86 drop every number that never goes below zero: 978 of 1,656 columns. Each one is recorded in the dispositions file, but none is laid. Case: `step_line.flow_bought_20s`, `flow_sold_20s`, `run_size`, `best_bid_size`, `bid_total_size`, `rows.size`. These are the flow and size magnitudes the plan's H1 and the magnitude staircase read. Lines 57-60 and 88 also cut the 52 signed columns down to their sign. 14 more in-play columns are not laid (structs and timestamps, line 90), among them `native-episodes.dipole`. No check pins the 978 (test_research_read.py:77-82 checks only the sign words). My put-back of line 85 to test that was refused by the permission classifier. No file was changed (git status clean).
- Nothing is averaged or ranked. Lines 215-216 and 159-160 are counts, each with its named lines.
- Set-apart (lines 100, 104-109): a line counts as set apart when no line of its (kind, start position, direction) has steps_left 0 inside the stretch. That gives line 243 (18:57:50.777, bid run down). A line whose steps_left is None, but whose move did end, gets "went on" (line 106). Speculation: line 243 shows steps_left > 0 at 18:57, so the column was counted past 19:00. That does not match "bounded at 19:00" in plan section 10.

## lay_against.py (a783cb2)
- No trade is lost. Every row of a is written (75-83) and every unused row of b (84-90).
- Pairing within a shared key follows sheet order (57-59, 68-73), and the line says so (`key_trades_in_a/b`, `matched_on`). Case: in the second pass, a trade with signal rule Z can take b's row with no signal rule, leaving a's own unlabelled trade unpaired.

## Done-line
- Written hold rule: not shown. Nothing is written, and section 10 withdrew the single rule.
- Set of options with dispositions: not shown, because of paper_execution.py:319-325 and 201-206.
- Read per cell: shown for 285 word, side and sign columns. Per trade: not shown, because the read lays step lines, not the trades of run 9c738b13.
- Claim registered and challenged: not shown.
- Laid trade by trade: tool shown (a783cb2), no run.

## Open after this read
- Builder: paper_execution.py:314, 316-325, 201-206, 372 (the set of options); research_read.py:85-86 (lay the 978 columns or give them a reading); research_read.py:106 (None steps_left).
- Main session: whether steps_left is bounded at 19:00; the per-trade read.
- Code cannot hold: what the hook reads.

Tool calls: Read 5, Grep 1, Bash 10 (1 refused).
