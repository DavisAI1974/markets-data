# Builder run 469 (Sonnet): tickets 48 and 50, the feed seated at a trade day that is not the week's first

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Builder run 469 (Sonnet): tickets 48 and 50, the feed seated at a trade day that is not the week's first

P1 to P3 are pushed to `ccr-e06e2ba0-esr681`. Tip is merge `9e5037f`, on top of my commits `0ba3470` (P1, P2) and `eb76706` (P3, P4). The merge only pulled in another run's files. No platform change was needed, so there is no `b469-platform` worktree. I ran nothing over a whole trade day.

**P1: what changed (`tools/decider/row_feed.py`)**
- `first_place()` reads the first stored place of a trade day.
- `proved_without_gap(rows, first=0)` and `stored_rows` now prove the places from that first place. They also take `to_place`.
- `first_picture()` reads the `first written row` picture, and `seat()` adds every picture order to the platform's own `Book` with `Book.apply`.
  - The entered times and the carried and written flags come from the picture.
  - Place in line follows the picture's book order.
  - `MboTape.position` and `event_start` are set to the first place.
- `RowFeed` seats when the first place is not 0. It also keeps `.stream`, `.seat_place` and `.seat_orders`.
- Trade day 2023-10-02 starts at place 0, so it takes the old path.
- **The first picture stands AFTER the first stored row's own message.**
  - On 2023-10-03 the first row (place 820252) is a cancel of order 788649666522, and that order is not in the picture.
  - `store.py:127-132` writes the picture inside the loop over rows the walk has already applied.
- So the seat already holds the first row's change. The feed hands that row on through the platform's own `apply` with action `N` (no change to the book), then puts the row's real action back on the message. The message carries `book_change_inside_the_seat=True`.

**P2: `tests/agent_program/test_row_feed_seat.py`, 12 checks, all passed**
- Each check reads at most 50 rows of 2023-10-03 from `root-rows-20231003` at `d25f871f4d59`.
- (a) The old proof from place 0 raises `PlaceGap` ("place 820252 where place 0 was due"). The feed runs 820252 to 820301.
- (b) The seated book equals the picture exactly on side, price, size and place in line, with no other order.
- (c) Best bid and best ask match all 50 stored rows, with 0 differences.
- (d) The check goes red with the seat skipped.
- Also checked: the first-picture-after-row proof, a gap after the first place still refuses, a missing picture file refuses, the proof's compare function, and the proof run from a trade day to its own first place.
- The red-first run failed with `AttributeError: no attribute 'first_place'`, not with `PlaceGap`. I did not run the old `stored_rows` against 2023-10-03 to see `PlaceGap` raised there.
- The first 35 to 50 rows of 2023-10-03 lie in the 17:00 to 18:00 ET halt, so the rows gate passes none of them. That makes the `rules_say` check there 0 ticks, with 0 rows differing.

**Existing files on tip `9e5037f`** (`test_row_feed_run.py`, `test_feed_rows.py`, `test_cl_rules_files.py`): 4 failed, 50 passed, 14 skipped. The untouched checkout at `36d7675` gave the same counts (4 failed, 50 passed, 14 skipped). The 4 failures are `ModuleNotFoundError: httpx` (starlette testclient). The skips are the missing kept record, the platform at `8cfba00` where the checks stand on `de2d342`, and the missing after-ticks part. I did not install httpx.

**P3**
- (a) `rules_say.write_table` adds `seated_from_the_first_book_picture` to the receipt for a seated trade day only. It holds:
  - the first stored place and the orders seated;
  - `ticks_where_the_platform_best_bid_or_best_ask_differs_from_the_stored_row`, with `ticks_checked` and the places of the differing ticks;
  - the same count over every row fed;
  - the P4 list.
  The 2023-10-02 receipt is unchanged.
- (b) `tools/decider/seat_proof.py` carries trade day A through the platform's book to B's first place, inclusive. It compares order by order with B's first picture and reports counts of same, different, only carried and only in the picture, plus the first-entered exchange time differing among the same orders. Every differing or one-sided order is listed individually. The output is `CALC-seat_proof-<A>-into-<B>.json`. It refuses to overwrite and prints the path, bytes and sha256 for the MANIFEST.

**Command lines for the main session** (both read all of trade day 2023-10-02, so heavy). Set `export MARKETS_DATA=/home/user/markets-data MARKETS_PLANES_GIT=/home/user/planes.git` and run from `/home/user/wt/b469` or the tip. `<OUT>` is a markets-data checkout folder.
1. Proof, 2023-10-02 into 2023-10-03: `python3 -m tools.decider.seat_proof 2023-10-02 2023-10-03 --rows-a /home/user/out/rows/20231002 --rows-b /home/user/out/rows/20231003 --platform /home/user/paper-trading-platform --out <OUT>`
2. `rules_say` for 2023-10-03: `python3 -m tools.decider.rules_say 2023-10-03 --rows /home/user/out/rows/20231003 --platform /home/user/paper-trading-platform --out <OUT>`
3. `rules_say` for 2023-10-17: `python3 -m tools.decider.rules_say 2023-10-17 --rows /home/user/out/rows/20231017 --platform /home/user/paper-trading-platform --out <OUT>`

Run 3 with the same `--platform` and `--out`, only the day and `--rows` changed.

**P4: what a picture cannot seat.** All of this starts empty at the first stored row. It is also in the receipt as `seat_cannot_hold`.
- `paper_platform/inputs.py:46-47` and `:14-17` (`Flow`): the 60 s dipole and 20 s exhaustion windows hold no earlier prints, so both read None until prints arrive.
- `inputs.py:48` with `root/calcs/quote_runs.py:102-105` (`QuoteRuns`): no quote run under way is known, so every quote starts a run at the first row.
- `inputs.py:49` with `root/calcs/leg_peaks.py:95-100` (`Legs`): the stretch, the last trade and the leg under way are unknown.
- `inputs.py:53`: `last_received` is None.
- `paper_platform/cl_facts.py:74-87` (`ClFacts`): runs, ended, levels, hump, together, pair_start, leg, stretch, reload_seen, gone, trades, fill_prices, previous_quotes and last_print are all empty. So a CL fact armed before the first row, such as a hump begun or a reload seen, is not armed.
- `cl_facts.py:327-334` (`UnsidedFacts`, the CL16 and CL17 rules): all its state is empty.
- `paper_platform/cl_rules_from_files.py:57-58` (`FileRules.pending` and `.emitted`): no signal is armed, and one already emitted can emit again.
- `tools/decider/rules_say.py:74-78` (`RulesSay`): no idea stands and no CX previous print is held. Its `ideas`, `unmonitored`, `mgr`, `p` and `hump_ends` are all empty.
- `root/book.py:55` and `:142` (`filled_in_event`, the part of an exchange event already filled), and `book.py:106-107` with `paper_platform/feed.py:63` (steps, `entered_pos`, `placed_pos` and `previous_pos` of each order): the seat gives every order the first stored place and 1 step. The first-entered and took-place times are the picture's.

**Open, and what the code cannot hold**
- The rules' and calculations' running state is warm-started by nothing, so ticks after the first row can differ from a week-long carry until each rule's state has refilled.
- Whether the carried 2023-10-02 book equals 2023-10-03's picture is for command 1 to show.
- Trade day 2023-10-17 has no earlier week rows on this machine, so `rules_say`'s count of 0 differing ticks is its only proof there.

**Tool calls:** about 38: Bash 25, Read 6, Write 2, Edit 0, Grep 0, Glob 0. I counted these roughly, not exactly.
