# Reviewer run 471 (Opus): tickets 48 and 50, the one read of the seat, then of builder 470's points

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 2

# Reviewer run 471 (Opus): tickets 48 and 50, R1 (builder 469's seat, `0ba3470` and `eb76706`)

Working copy: /home/user/wt/r471 at `eb76706`. `test_row_feed_seat.py` gave 12 passed. I put back two single lines and ran `git checkout -- .` after each; `git status` was clean both times.

**Measured against the brief and the rules**
- The order book is the week: when the first place is not 0, the book is seated from the picture at `row_feed.py:112-125`. On 2023-10-02 `first_place` returns 0, so that trade day takes the old path. I read that in the code and did not rerun the three older files. The builder's count is 4 failed, 50 passed, 14 skipped, the same as at `36d7675`; the 4 failures are a missing `httpx`.
- Rows outside the trade day: the first stored rows of 2023-10-03 and 2023-10-17 are cancels at 21:00:00.078 UTC (17:00 ET, the halt). `in_session` is False there, so `inputs.py:56-57` returns None and no rule reads them.
- Checks read real stored rows: yes, from `d25f871` (2023-10-03, the first 50 rows).
- On P2(a), the builder's own report says its first red run was an `AttributeError`, not a `PlaceGap`. The check at test:65-69 calls `proved_without_gap` on raw rows, not the feed as it was before the change.

**(1) The first row handed on as `N`** (`row_feed.py:177-183`)
- The book itself is right.
- The message's `order_change` is built from the seated book (`feed.py:61-80`). For the 2023-10-03 cancel it reads old=None, new=None, notes=[]. Handed on with its real action, the same cancel would show old = the cancelled order.
- For an add or a modify, old would equal new, so it would look as if nothing changed. `entered_levels` stays empty even if that row moved the best price.
- No rule reads this row while it lies in the halt. I was not given the line ranges of any other reader of `order_change` or `entered_levels`, so I cannot say whether one exists.
- Put-back 2 (the row applied with its real action, no `N`) turned only test:95-104 red.

**(2) What reads an order's steps or entered place**
- `row_feed.py:117` passes the first stored place as `pos`, so `entered_pos`, `placed_pos` and `previous_pos` all equal 820252 and `steps` equals 1 (`book.py:101-103`).
- `feed.py:37` puts `placed_pos` into the queue digest at each UTC date change, so `queue_sha256_before` at 00:00 UTC (20:00 ET, inside the trade day) differs from a week-long carry whenever a seated order is still resting.
- `feed.py:63,75` carry `entered_pos` in every `order_change` that touches a seated order.
- `filled_in_event` starts empty (`book.py:55`).
- I was not given locations for the readers of `steps`, `entered_pos` or `placed_pos` in quote_runs, cl_facts or the deciders.

**(3) A seat wrong in line only**
- Put-back 1: `for r in reversed(picture)` at `row_feed.py:116` gave 4 failed and 8 passed.
  - Red: test (b) at :108, the two compare checks at :156 and :164, and the own-first-place proof at :181.
  - Green: (c) best bid and ask, and the `rules_say` receipt check at :189.
- So the receipt's count (`rules_say.py:239`) compares only best bid and best ask and does not notice an error in line order.
- `seat_proof.py:58-61` with A = 2023-10-02 never calls `seat()`, because A starts at place 0. It tests the picture against the carry, not the seat. The seat's line order is held only by test (b), which compares the seat against the same picture it was seated from.
- `seat_proof` compares side, price, size and place in line, plus a count of first-entered times. It does not compare the took-place times (`placed_event`/`placed_recv`) that the seat copies from the picture.

**What the seat proves and what it cannot:** the resting orders' side, price, size, line order and first-entered and took-place times at the first place. It cannot seat entered or placed places, steps, `filled_in_event`, or any rule's running state (the builder's P4 list).

**Speculation (labelled):** the 60 s and 20 s Flow windows may be empty at 18:00 ET in a week-long carry too, since the halt rows are out of session. Whether QuoteRuns, Legs or ClFacts carry state across trade days in the engine is not located.

**Beyond the ticket:** P2(a) is not the before-change feed itself.

## Open after this read
- For the builder:
  - `rules_say.py:239`: the receipt counts best bid and best ask only. A seat wrong in line or in deeper sizes leaves it at 0.
  - `row_feed.py:177-183`: on the first row, `order_change` and `entered_levels` describe a no-change message, not the row's real action. The message carries no mark of that beyond `book_change_inside_the_seat`.
- For the main session: the readers of `order_change`, `entered_pos`, `placed_pos` and `steps` are not located. Seat-proof command 1 (in the builder's report) is yours to run.
- What code cannot hold: 2023-10-17 has no week rows on this machine, so the best bid/ask count is its only proof.

Tool calls: Read 5, Grep 1, Bash 10 (16).

## Hand-back 2 of 2

# Reviewer run 471 (Opus): tickets 48 and 50, R2 and R3 (builder 470, P1 to P4, tip `881032c`)

**Check runs** (RESEARCH_AFTER=/home/user/tmp-after, RESEARCH_OUT=/home/user/out):
- test_research_sheet.py: 16 passed. test_research_read32.py: 5 passed. test_research_tail_reads.py: 10 passed (the builder wrote 8). test_research_rules_coverage.py: 3 passed.
- I did not run test_research_combine.py. `pgrep` showed the main session's `rules_say` running on 2023-10-03 and then on 2023-10-17, so the 145 s file could not run alone. The builder's report gives 25 passed.

**(1) P1**
- The outside columns are skipped at `research_sheet.py:595` and listed as not taken at :616-618.
- Their change columns stay laid: the column name begins "change since the tick before: " (:239-241), so the regex at :581 does not match it.
- Put-back: removing `or set_aside(c.name)` at :595 turned the new check red (test_research_sheet.py:350, 1 failed, 15 passed). I ran `git checkout -- .` after it.
- The two other paths that take columns (`--lay-groups` laying a groups file stored before P1, and the loops at :292 and :498) were not located, so I do not know whether either can still take an x column.

**(2) P2, `cannot` read as `not`**
- Nothing is lost. The old `cannot` was exactly the case `not side and gaps`. That case now carries the first missing field's name at `research_rules32.py:216`, and it has more detail than the word `cannot` did.

**(2) P2, the 13 rules "without a place"**
- Their being listed is true only of the tick pair the combine reads (`research_combine.py:280-282`). It is not true of the rule at a trade's start in the platform's own table.
- I ran `research_rules_coverage` on the stored 2023-10-02 rules-say table (I ran this myself). It gives fires at a trade's own start tick of CX05 1, CX06 1, CX07 2, CX09 1, CX10 2, CX11 35, CX12 30, CX13 41 and CX14 42. CX01, CX02, CX08 and CX15 have 0.
- CX03 and CX04, which the combine counts as holding, have 0 such fires in that table.
- Even so, `NEVER_HOLDS` (`research_rules32.py:36-37`) writes it as the rule's own fact: "holds at no trade's start on this trade day".

**(3) P3**
- No figure is summed across trade days or across pairs: there is one column set per ordered pair at `research_read32.py:104-107`, and readings are listed by name (:93), not ranked.
- The scratch read's sum over the pairs, and its order by the smallest move across the three days (scratch :35-37), appear only inside the check (test :51-69). The scratch read is reproduced there, and that check passed.
- `bases_of` (:45-49) keeps only the bases stored on all three trade days and does not name the ones it drops. On the stored outputs all 9 bases are on all three days, so nothing is dropped today.

**(4) P4(c)**
- "Open" is decided by received time (`research_rules_coverage.py:61-62`): the last trade whose start moment is at or before the tick, if its end moment is at or after the tick. A tick at an end moment that is also the next trade's start goes to the next trade.
- "At own start tick" is decided by position (:78).
- The choice is stated in the module docstring (:6-7) and a comment (:59-60) only. Neither output CSV (:28-30) and no receipt says it.
- The choice carries weight: on 2023-10-02, 1,329 of 1,794 trades end at the received moment the next one starts. One tick at a trade's start moment, but before its start tick, is counted as open.

**Beyond the ticket:** the builder did not rerun the check files on the merged tip.

**Speculation (labelled):** the new missing-field reading (often `p.dipole`) may get a place in the other block and repeat the dipole's absence, as `cannot` did before.

## Open after this read
- For the builder:
  - `research_rules32.py:36-37` with `research_combine.py:379-384`: the never-holds wording claims more than the pair read can show. The rules-say table has start-tick fires for 9 of the 13 rules on 2023-10-02.
  - `research_rules_coverage.py:28-30`: the open-trade rule and the boundary choice are not written into the output.
  - `research_read32.py:45-49`: a base that is dropped is not named.
- For the main session: test_research_combine.py, run alone, and the not-located taking paths in research_sheet.
- What code cannot hold: the never-holds listing is only as good as the combine's tick pair.

I am keeping the working copy at /home/user/wt/r471 because points are left for the builder.

**Tool calls:** Read 5, Grep 1, Bash 17, SubagentHandback 2 (25 for the run).
