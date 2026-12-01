# Builder run 916 (Sonnet): ticket 48, the layers laid where a piece holds and where it does not

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Builder run 916 (Sonnet): ticket 48, the layers laid where a piece holds and where it does not

## The answer first
L1, L2 and L3 are each written, checked clean in a call before the call that committed, and pushed to `ccr-b719bb19-vz3udq`. The pushed tip is `25e3860`. I ran no whole trade day, no rules, no stretch, no decider and nothing on paper. I never opened trade day 2023-10-18 or `data/nymex_mbo/`, and wrote nothing into markets-data, the platform or the graph.

| Point | Program | Check | Result | Lines in the commit | Commit |
|---|---|---|---|---|---|
| L1 | `tools/decider/research_layers.py` | `tests/agent_program/test_research_layers.py` | 40 passed in 9.6 s | 668 + 244 | `472080f` |
| L2 | `tools/decider/research_layers_laid.py` | `tests/agent_program/test_research_layers_laid.py` | 11 passed in 44.6 s | 554 + about 190 | `a8b15f0` |
| L3 | `tools/decider/research_layers_guards.py` | `tests/agent_program/test_research_layers_guards.py` | 6 passed in 32.6 s | about 200 + about 95 | `25e3860` |

- The two merge commits (fast-forward refusals) are `d78eace` and `3ecaa94`. Their git output lines are `8d1443f..d78eace` and `e8f407a..3ecaa94`; the last push was `3ecaa94..25e3860`.
- Commit subjects follow the standing form: "PROPOSED, NOT YET READ BY THE REVIEWER: ... [skip ci]", with the attribution lines.
- Each check run was a separate call, each under 60 s, with `MARKETS_DATA=/home/user/markets-data`.
- No check was loosened. Two failures were mine, fixed once each:
  - `test_the_carried_book_equals_the_next_stored_picture_order_by_order`: the carry did not match the stored pictures (the took-place bug under "What I found").
  - `test_the_compare_codes_follow_the_floor_and_the_cross_multiplied_counts`: my own expectation was wrong, and I corrected it.
- Other fixes along the way were errors in my own code (a pandas 3 string dtype, an undefined helper name, a missing attribute). They never failed a check a second time.

## The command lines for the main session
Run them from a checkout at `25e3860`, one heavy thing at a time.

**L1** (one command for the three trade days, so `research-layers-columns.csv` covers the union of columns; the program prints each file with its line count):

`python3 -m tools.decider.research_layers --rows-root /home/user/out/rows --out <L1 folder>`

A single day is `--days 20231002` (or `20231003`, `20231017`). I do not recommend separate runs: the columns file is rewritten each time. The files to place beside the rows are `research-layers-<day>*.parquet`.

| File | 2023-10-02 | 2023-10-03 | 2023-10-17 |
|---|---|---|---|
| `research-layers-<day>.parquet` (one line a trade) | 1,794 | 1,895 | 1,672 |
| `research-layers-<day>-book.parquet` (side and level) | 707,481 | 788,026 | 772,734 |
| `research-layers-<day>-mbo.parquet` | about 280,000 (estimate) | about 290,000 (estimate) | about 255,000 (estimate) |

- **Wide-file lines:** exact, one per trade.
- **Book lines:** exact. I summed the best-to-last levels of both sides at each trade's tick from three columns of the rows files (`position_on_tape`, `bid_levels`, `ask_levels`). The deepest books were 225 bid and 232 ask levels, 248 and 214, and 264 and 279.
- **MBO lines:** an estimate from the first 50 trades, about 150 a trade. The program prints the true count.
- **Receipt and columns:** each day also writes `research-layers-<day>-receipt.json`, plus one `research-layers-columns.csv` for the run.
- **Receipt contents:** the receipt holds the stands-once proof over the whole trade day, the trades set aside (none expected), the carry's unseen-order count, and the list of readings not proved by the cut.

**L2** (writes the tables for `afterwards/layers/`; run after L1):

`python3 -m tools.decider.research_layers_laid --rows-root /home/user/out/rows --layers <L1 folder> --out <L2 folder>`

| File | Lines |
|---|---|
| `research-layers-cells.csv` | 1,091 |
| `research-layers-laid-amounts.parquet` | 1,091 x the number of amount readings |
| `research-layers-exceptions-amounts.parquet` | 1,091 x the number of amount readings |
| `research-layers-laid-words.parquet` | about 2,000 a cell on the 50-trade run, so about 2.2 million or more |
| `research-layers-exceptions-words.parquet` | same as the laid-words file |
| `research-layers-by-stretch.parquet` | about 11 a cell |
| `research-layers-readings.csv` | amount readings + word readings + a few set-aside lines |
| `research-layers-constants.csv`, `research-layers-laid-READ-FIRST.txt`, `research-layers-laid-receipt.json` | not counted |

- **Amount readings:** 12,842 on the 50-trade run. For the whole trade days I estimate about 15,000 to 17,000 (27 book fields with 25 of them amounts, times the deepest levels of 264 and 279, plus about 1,500 wide and about 1,300 MBO readings). That gives roughly 16 to 19 million lines in each amounts file. The receipt prints the exact count.
- **Heavy:** I expect minutes, and the whole-day memory is not measured.
- **Floor:** the floor of five trades is `FLOOR` in `research_layers_laid.py`, in one place.

**L3** (slides plus the construction and own-fact tables):

`python3 -m tools.decider.research_layers_guards --rows-root /home/user/out/rows --layers <L1 folder> --out <L2 folder> --slides 6`

| File | Lines |
|---|---|
| `research-layers-by-construction.csv` | one a reading, the same count as `research-layers-readings.csv` (about 14,000 on the 50-trade run) |
| `research-layers-own-facts.csv` | 108 (36 a trade day: 4 book pairs and 32 calc/MBO pairs) |
| `research-layers-slid.csv` | at most about 600 (at most 98 a slide: 6 pairs x at most 14 count lines); the 2-slide, 10-cell test run wrote 140 |
| `research-layers-slid-words.csv` | at most 84 |
| `research-layers-guards-READ-FIRST.txt`, `research-layers-guards-receipt.json` | not counted |

- **Slide passes:** it makes 7 whole layings (slide 0 and 6 slides) over all 1,091 cells. That is the heaviest command here, probably tens of minutes.
- **Option:** `--cells N` runs a part.

## Memory measured on the first 50 trades
These are `resource.getrusage` peaks from my own scripts.

| Run | Peak | Time |
|---|---|---|
| L1, 2023-10-02 | 1,072 MB | 2.0 s |
| L1, 2023-10-03 | 1,114 MB | 1.9 s |
| L1, 2023-10-17 | 1,082 MB | 1.8 s |
| L1 all three days in one process | 1,493 MB | 7.1 s |
| L2, 40 cells over the 50-trade L1 output | 1,691 MB, an upper bound (it follows L1 in the same process) | 12.3 s |
| L3, 10 cells, 2 slides | 1,577 MB | 8.4 s |

- **Whole-day L1:** I did not measure it. It reads all rows, all calc files, and 350 outside columns at the needed rows only. My estimate is 1.5 to 2.5 GB, so it is not light.
- **Reading rows from the files:** the L2 and L3 checks use `row_label` rows only for the stands-once proof. I did not read a whole trade day's rows into memory.

## Point by point

### L1: `research_layers.py` and its check
**What it does.** For each historic trade it takes the tick before the start (the row before the onset position, as `research_prebirth` does).
- **(a) Full book.** It takes the last stored picture at or before the tick and carries it through the rows by each row's `what_happened`. It writes one line a trade, side and level, every level from the best with no top-N, giving:
  - orders and size;
  - the oldest and newest age on four clocks (first entered and in its present place, each on the exchange and received clock);
  - the size and orders carried over the weekend, and entered before the written record;
  - the front order's size, age and flags at every level, so the best level's front order is level 0.
- **(b) MBO messages.** Counts and size by `action`, `side`, at the best / away / no level, and `what_happened`. Spans are side by side: since the trade before ended, 20 s, 60 s, and 50, 100, 200, 400 and 800 ticks. The wide line gives each span's length in ticks, tape trades and seconds. A combination that did not occur has no line (its count is zero, said in the docstring).
- **(c) Calculations' state.** At the tick and over each span, for the four calculations:
  - **`calc-book_totals`:** differenced over each span.
  - **`calc-quote_runs`, `calc-turn_peaks`, `calc-open_stories`:** the state at the tick, and the change over each span for their numeric columns. The own/other side words are as `research_prebirth` does them.
  - **The last `calc-resting-facts` line before the tick:** overall and for each of its four kinds.
  - **`calc-refills`, `calc-sweeps`, `calc-together`:** counts of facts lines by `fact` value over each span.
- **(d) Clock and calendar.** Seconds since the 18:00 Eastern start (both clocks), the Eastern hour and minute, the weekday of the trade day and of the tick, `in_settlement_window`, seconds to and since the settlement window, and `x06_sessions_since_front_expiry`. X06 sits only in the stands-once outside group, and I did not carry it a second time.
- **(e) Outside columns, by kind.** The kind is in each column's name.
  - **Change inside the trade day:** X02, X05, X07, X09, X10 (the weighted figures and each of the 18 cities), and X13 traded. Each carries the value at the tick, its change since the trade before ended, and its change over the last 60 seconds. Strings say "changed" or "the same".
  - **Stand once for the trade day:** X01, X03, X08, X11, X12, X06 and X13 settled. Each carries one value, marked "stands once for the trade day".
  - **X02 forecast hours:** I carried all the forecast hours, not just the first.

**How "known at its tick" is proved.** In the check, every reading for trades 0, 1, 2, 7, 19, 33 and 49 of each day is made again from copies of the stored arrays cut at the tick. The rows, the facts lines known after the tick and the tape trades after it are removed, and only a picture at or before the tick is taken. The book levels, the wide line (apart from the readings named below) and every MBO line are identical. The outside columns' `known_from_ns` is checked at or before the tick's received time for the 50 trades.

**Readings NOT proved by the cut (named in the code, the receipt and the docstring).**
1. The settlement-window times (`calendar_seconds_to_the_settlement_window_start` and `..._since_..._end`). They are read from the day's `in_settlement_window` flags, which are a schedule rather than a market reading.
2. `trade_before_had_ended_by_the_tick`, which uses the trade before's stored end.
3. The stands-once columns. They are one value, proved constant over the trade day's own rows (`row_label` = trade day) by `constant_proof`.

**Other checks in the L1 file (each on all three trade days, 50 trades each).**
- **Carry against pictures.** The carried book equals the next stored picture order by order for at least 8 consecutive stored-picture pairs per trade day (order set, side, price, size, four clocks, flags, place in line, zero unseen orders).
- **Book against the rows.** At every one of the 150 ticks the book matches the rows' own `bid/ask_total_size`, `_orders` and `_levels`, and the best price, size, orders and front size match the rows' best columns.
- **Plain second reads.** Spans and MBO counts, calculations' state and facts counts, the resting-facts line, and the clock and calendar (a `datetime` read) all equal plain pandas or `datetime` reads.

### L2: `research_layers_laid.py` and its check
**The cells.** `select_cells` picks the rows of the stored cells file that:
- hold at least 15 cell-trades on each trade day (`LAID_MIN_TRADES`); and
- have the word set exactly {toward the shortest, toward the longest}.

This gives exactly 1,091 cells. My count of readings in those cells is 148, not the 501 in your brief, so I did not reproduce 501. The check asserts 1,091, and the 464/320/307 split by seconds/ticks/trades.

**A cell's trades.**
- **How it is rebuilt.** A cell's trades come from the stored pre-birth readings. I read them from the stored `research-prebirth-trades-<day>.csv` and call `research_prebirth_combine.build_pieces`.
- **Check on all 1,091 cells.** For all three trade days the rebuilt counts by third equal the stored `cell_and_base_alone_counts`. The recomputed movement word (with the stored `movement` function) equals the stored word.
- **Unexplained counts.** The unexplained counts (208, 230 and 115 by ticks; 86, 106 and 101 by tape trades; 417, 409 and 353 by seconds) equal the brief's.

**The readings** are the wide file's columns, every level of the book as a reading of its own (`book | side | level n | field`), and every MBO count and size of every span. An amount is placed in three equal groups by place among the day's trades of the direction (later trades included, which the READ-FIRST says), with `none` kept as its own value.

**(i) the laying.** For each cell and reading it writes the values among the cell's trades on each trade day. It writes a code for each of the six ordered pairs of trade days, set side by side only where the cell moves one way on one day and the other way on the other. The comparison is cross-multiplied and uses the floor `FLOOR` (five). The codes are in `CODES`:

| Code | Meaning |
|---|---|
| 1 | more on the found trade day |
| -1 | more on the laid trade day |
| 0 | the same |
| 9 | too few to say |
| 8 | not laid for this pair |
| 7 | a trade day with no trade of the cell |

**(ii) exceptions.** Among the cell's trades by its own length measure: the unexplained against the explained, with the not-exceptions beside them, each trade day its own.

**(iii) by stretch.** Inside one trade day, the cell's trades by their third, by:
- the clock's third by place;
- the hour in Eastern;
- the settlement window;
- the cell's word for that trade day.

**What the check proves on the 50-trade run with 40 cells.**
- Every cell and reading has a row, and the four labels sum to the trades with a line.
- Trades without a line are counted per cell and day (`trades_without_a_line_*`; 0 on a whole run).
- Five readings (one clock, one span, a book level B 0 size, a book level A 5 orders, one MBO count) laid on the cells equal a plain pandas rank and count.
- The pair codes are 8 exactly where the pair's words do not differ.
- The unexplained, explained and not-an-exception counts equal the stored unexplained file.
- Each cell's `by_stretch` thirds sum to its trades.
- A constant reading is listed in `research-layers-constants.csv`.
- `run` refuses an `--out` inside the rows root.

**Listings.**
- **`research-layers-readings.csv`:** lists each reading with its kind (amount or word), `constant_on_days`, `same_fact_as` and `not_laid`. `front_order_number` is listed there as "an identifier, not a figure".
- **Wording choices:**
  - **Floor and thirds:** a value with fewer than five trades on either day says "too few to say", and an amount is placed among the whole day's trades of the direction.
  - **Stands-once:** "stands once for the trade day" is carried in the reading kind and in the READ-FIRST.

### L3: `research_layers_guards.py` and its check
- **Slides.** The thirds of each direction are `np.roll`-ed along the trades in time order by a share of the direction (`--slides` evenly spaced; slide 0 is the real results). The cells stay the same trades, and the cell's word is recomputed from the slid thirds. The whole laying is repeated and counted by code, pair and kind, plus how many cell-and-day words are toward the shortest or longest and how many pairs apply. A slide that leaves every result as it was is named "yes: this is not a slide".
- **By construction.** `research-layers-by-construction.csv` has a line for every reading with its reasons by name pattern, or "none named". The reasons are the program's end rule (20-second turns plus the wait in seconds), the 60-second start rule, the empty since-stretch for back-to-back trades, the clock and schedule, book and MBO counted three ways, and the stands-once outside figures. READ-FIRST states the same.
- **Own facts.** `research-layers-own-facts.csv` has pairs side by side on every trade. The book totals equal the sum of the book's levels on all 50 trades per trade day (0 not-the-same). The `calc-book_totals` added and pulled sizes against the MBO sums are not the same on many trades (for example 38 of 50 the same for `bid_added` since the trade before ended). I checked one case by hand: my MBO counts equal a plain sum of the rows, and the calculation's `bid_added` is a broader figure. I report the counts and call nothing a duplicate there.
- **Same fact again.** Readings identical on every trade of every trade day (and not constant on all three) get `same_fact_as` in L2's listing. They are left out of L3's slide counts, never out of the laid tables, and the number left out is in the receipt (on the 50-trade run, 6,695 amount readings and 172 word readings).
- **Check.** It covers, with 10 cells and 2 slides:
  - A slide keeps each direction's multiset of thirds and moves them by the stated roll.
  - Slide 0's codes equal the codes in the written L2 amounts table over the representative readings.
  - Slides 1 and 2 are not equal to the real results.
  - The cell words per slide and day sum to the cells.
  - Every reading has its by-construction line.
  - `run` refuses an `--out` inside the rows root.

## What I found along the way (all in the code and checks)
- **Took-place restart.** On the `lost its place` rows, the row's took-place columns still hold the place left. The new place is the row's own exchange and received time. I proved this against the stored pictures before the carry matched.
- **Stands-once proof is over `row_label` = trade day.** `x06_sessions_since_front_expiry` holds another value on the Sunday and stretch rows, so "constant" is counted over the trade day's own rows. Both counts are written.
- **Calculations at the start of the trade day.** Their columns are empty on the start-up and 5 pm to 6 pm rows, so a span never reaches back past the trade day's first row (`..._cut_at_trade_day_start`). A running total then starts at zero; a state has no earlier value, so its change is empty.
- **Back-to-back trades.** The "since the trade before ended" span is empty when the previous trade ended at the tick (most trades). It has no mbo line, and its lengths are 0.

## Open, and what code cannot hold
- **Not run whole.** None of the three programs has run on a whole trade day. The memory, time and line counts for L2 and L3 and the MBO count are estimates (labelled).
- **No tokens or wall-clock figure.** I do not have a token or wall-clock figure for my own run. I counted my calls from the transcript.
- **Speculation, labelled.** The by-construction reasons are name patterns, my reading and not a measurement. For example, "the stored program's wait is in seconds" explains why seconds readings may follow the clock partly by construction, and that is untested here.
- **Greg's 501.** My count of 148 readings in the 1,091 cells is not the 501 in the brief; I did not find what the 501 counts.
- **Working copy kept.** `/home/user/wt/b916` is still in place (branch `b916`, equal to `origin/ccr-b719bb19-vz3udq`) because I stay on the ticket for the next piece. The pytest scratch folder `/home/user/tmp-pytest/b916` is deleted.

## Tool calls by name (approximate, counted from the transcript)
- Read: 9
- Grep: 1
- Write: 3 (`research_layers.py`, `test_research_layers.py`, `research_layers_laid.py`)
- Bash: about 47. This includes the check runs, the heredoc writes of `test_research_layers_laid.py`, `test_research_layers_guards.py` and `research_layers_guards.py`, and the git commits and pushes.
- Monitor: 1 (refused: not available here)
- Against the limits file: 130 tool calls. I am under it and did not reach the model-call, token or wall-clock limits that I can see.
- Not counted: this hand-back call.

I am ready for the tables to come back by message for step 6 (again on what is still unexplained).
