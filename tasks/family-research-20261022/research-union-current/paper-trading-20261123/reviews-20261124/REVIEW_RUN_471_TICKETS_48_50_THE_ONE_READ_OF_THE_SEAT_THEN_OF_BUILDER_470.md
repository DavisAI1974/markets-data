# Reviewer run 471 (Opus): tickets 48 and 50, the one read of the seat, then of builder 470's points

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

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
