# Reviewer run 471 (Opus): tickets 48 and 50, the one read of the seat, then of builder 470

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 4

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

## Hand-back 2 of 4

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

## Hand-back 3 of 4

# Reviewer run 471 (Opus): tickets 48 and 50, the read of builder 470's P5 to P9

I read the code with `git -C /home/user/Markets show`, and /home/user/wt/r471 was not touched. I ran no check files, because three python3 runs of other agents were on the machine. The one figure I measured comes from a light read of the stored 2023-10-02 files.

**(1) P5**
- The kind is taken from the rule file's own words.
  - `research_rules_pieces.py:66-72` reads `role` and `when_confirmed`.
  - :76-86 reads the close from `close_any`, `directional_close` or the spec's `- CLOSES` lines.
  - Each piece carries the words it was taken from.
- A close's side is decided at :132-145: it is the union of the rule's `fires` words since that rule's previous close, however long ago.
  - A close with nothing fired before it counts as `no side`.
  - A `buy+sell` word counts both on the trade's side and against it (:205).
- This rule is written only in the docstring (:19-21). The map CSV and the receipt (:213-215) do not state it.
- "The first close ends them all" is said to be the rules-say table's own reading. Its rules_say.py lines were not located, so I could not check it.

**(2) P8**
- `research_pieces_joined.py:52` counts an exit piece in any open part or at the end tick. This window is stated only in the docstring (:7-8); no output column or receipt names it.
- P5's headline figures (1,128 / 1,193 / 1,041, "last part or end tick") are not a field of any P5 output. They are the builder's own tally from the per-part columns, so the outputs cannot be used to tell the two windows apart.
- The figure 1,577 / 1,664 / 1,484 is computed as the docstring says (:163, dist > n // 3).
  - It is exactly the first part plus the middle part: 1,375 + 202, 1,427 + 237, 1,319 + 165.
  - This follows from :160-161: a piece in the first or middle part has dist >= k + 1.
  - So it is the same count as those two parts together, not a separate figure.

**(3) P9**
- **Moments 4 and 2 read at or after the moment** (`research_prebirth.py:85-87`, :160).
  - Moment 1 alone takes same-moment reads by tape position (:89-96).
  - Measured on 2023-10-02: for all 1,329 trades that begin at the trade before's end moment, moment 4 takes a 20 s line read, and a quote-run/leg tick, at or after this trade's own start position. So these values are not from before the trade's birth.
  - I did not measure moment 2 (the hump's start, which can share the start's nanosecond).
- **"The tick before the start"** (:159):
  - On those 1,329 trades it is the trade before's last open tick, so it reads inside the trade before.
  - In 1 trade (gap 1) it is the trade before's own end tick.
- **AMOUNT is not a value at its own tick.** `_thirds` (:63-70) places each value among all of that trade day's trades in the direction, later trades included. Its word therefore depends on trades after the moment.
- **Leans from fewer than every trade:**
  - The lean file states "yes" for every split (:270-271).
  - The split "there is no trade before" holds only the first trade of each day: 1 trade per day.

**(4) The lean file's "yes"**
- Prebirth `lean` (:296-300): a tie on any day gives "no: a tie", and a missing day gives "not on all three trade days".
- There is no smallest count, so counts of 1|0|0 on each of the three days give "yes".
- `research_pieces_joined.py:80-86, :119-120` behaves the same way: a tie gives "no", and there is no smallest count.

**Beyond the ticket:** the pieces receipt (:215) records the platform's path but not its commit.

## Open after this read
- For the builder:
  - `research_prebirth.py:160` with :85-87: moments 2 to 4 need the same-moment, by-position limit that moment 1 has.
  - `research_prebirth.py:63-70`: say that the amount word is placed among the whole trade day's trades, or read it from what was known at the moment.
  - `research_prebirth.py:270-271, :300`: a "yes" from the one-trade split, and from cells of any size, is stated with no count beside it.
  - `research_rules_pieces.py:213-215`: write the close-side rule into the receipt.
  - `research_pieces_joined.py:7-8`: write the exit window into the outputs.
- For the main session:
  - The check files of P5, P8 and P9 were not run by me.
  - The rules_say.py lines for how ideas close need locating.
- What code cannot hold: a moment that shares the start's nanosecond has no order except tape position.

**Tool calls:** Read 5, Grep 1, Bash 22, SubagentHandback 3 (31 for the run).

## Hand-back 4 of 4

# Reviewer run 471 (Opus): ticket 48, the read of builder 470's R1 to R5 and P10 to P12

I read at `a770720` and ran nothing over a trade day. The measures below come from light reads of /home/user/out/run470/.

**Answer first:** R1 holds for the line reads and the quote-run and leg ticks, with the check covering every trade. It does not hold for "amount placed among the day's trades", which ranks each trade against the whole trade day, later trades included. In P10, the 60 six-pair "yes" readings cannot be read as evidence: a reading unrelated to length takes on the base's lean in every cell, and moment-4 dipole side repeats the base on 1,601 of 1,794 trades.

**1. R1 to R5**
- **R1, strictly before the start:**
  - Line reads use `research_prebirth.py:94-96`, `at_before`, which takes the earlier of the moment's read and the start's read. The quote-run and leg ticks are capped at the tick before the start (:170).
  - The check (test_research_prebirth.py:108-121) asserts this for every trade of 2023-10-02, for all four moments.
  - The rule pieces in the stretch (:234) end at the tick before the start. No check asserts it.
  - The day-ranked amount word is placed among every trade of the trade day (:229-237), not read before the start. It is still laid as a reading (:280).
  - On gap-0 trades, moment 4 now equals moment 1. Measured on 2023-10-02: the dipole side at moment 4 equals the base on 1,601 of 1,794 trades.
- **R2:** met (:217-218).
- **R3:** the word is renamed and "among the trades before this one" is added. Two of P10's 60 qualifying readings are the day-ranked version ("20s flow bought/sold | end of the trade before").
- **R4:** "too few to say" applies only when a day has fewer trades than the reading has values (:327-329). Two trades for two values can still say "yes".
- **R5:** I did not read the receipt text.

**2. P10**
- The stretch runs from the trade before's stored end to this trade's stored start (research_prebirth.py:234), both set by the program. On the 1,329 trades with no gap it is empty, so a stretch reading mostly says whether the trade began the moment the trade before ended.
- `research_combine.py:114-119` `sources` returns a reading's own name, so only the BASE itself is left out (research_prebirth_combine.py:113-114). The dipole at the other moments, and its change and amounts, are laid as second pieces: the same fact twice, as `cannot` was.
- **Count by number alone:**
  - With an independent coin per leaning cell, I reckon 4.3 of 940 would qualify.
  - That is the wrong null. The base was picked because it leans the same way on all three days, and the six-pair file holds 3,309 "same way" cells against 425 "other way".
  - So a large-celled reading with few values qualifies with no information of its own. 18 of the 60 have 3 leaning cells, which is the base's values alone.
  - The READ-FIRST says neither.

**3. P11**
- "No historic trade open" uses the pieces reading: start tick to stored end tick, both counted (READ-FIRST :31-33).
- A buy+sell fire gets one line per side (:53-54), so it adds one "with" and one "against" to the same rule. When a next trade exists, one of its two "followed" lines is "yes".
- "Followed" means the next historic trade, whenever it starts (:51, :73). That stretch is not fixed before it is read, and READ-FIRST :35 says so.

**4. P12**
- The marks use ticks after the start, so they can be read at the tick. Only the parts file is by construction, and it says so.
- The circle (the program ends trades on turns of this same line) is said only in the docstring (:20). There is no READ-FIRST file, and the receipt holds only `hold_parts_note`.
- The states, exit and quote files count by thirds of the trade's own length, with no note that those parts are known only afterwards.

**5. Checks**
- The rewritten six-pairs check (03f5663, test :63-87) recounts the "here" counts independently. It takes the "found" counts from the file unchecked.
- It does not check the reading-level "yes" in second-pieces.csv (`qualifies`, :160-162).
- The old version was empty (`and False`), so nothing was tested before.

**Beyond the ticket:** fd0775d, 03f5663 and 5fae96e lack the "PROPOSED, NOT YET READ BY THE REVIEWER" subject and `[skip ci]`. 03f5663, labelled P10, also holds P11 and P12.

## Open after this read (for the builder)
- `research_prebirth_combine.py:113-114`: leave out every dipole reading at the start-shared moments. Say whether the stretch readings are the gap.
- `research_prebirth_combine.py:205`: write the base-inheritance caution into the READ-FIRST, and check `qualifies` against the six-pair file.
- `research_prebirth.py:280`: the day-ranked amount is still laid.
- `research_prebirth.py:327-329`: the "too few to say" floor.
- `research_exhaustion_hold.py:20`: put the circle into the receipt or a READ-FIRST, and mark the part counts as known only afterwards.
- test_research_prebirth.py: assert the stretch bound.

**Tool calls:** Read 5, Grep 1, Bash 30, SubagentHandback 4 (40 for the run).
