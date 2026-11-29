# Reviewer run 412 (Opus): tickets 40, 41, 05, the one read of the plan for the test fed from the daily sheet

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 2

# Reviewer run 412 (Opus): tickets 40, 41, 05, the one read of the plan for the test fed from the daily sheet

Everything read is at Markets 50b42f1. Nothing was run or written.

**Q1: afterwards columns a whole-row feed can reach**
- Stored rows (408 columns): `known_at.py:27` covers them all as kind `tick`, and `ROW_SECTIONS` (`:175-182`) lists 408 names across sections A to E and G. The table puts no column of the 408 at a later tick.
- `calc-research_columns`: the `leg__`, `bid_run__`, `ask_run__`, `hump__` and `hump_between_ticks__` columns are `afterwards` (`known_at.py:63-64`: "how a move or a hump ENDED is written on the tick where it BEGAN"). Plan item 1 hands "the row of every per-tick column file at that tick", and plan line 29 counts all 327 columns. Handed whole, this file leaks.
- Other per-tick layers with afterwards or out columns:
  - `dipole-peaks` `native_dipoles_known_*` (`:67`)
  - `crypto-ng-tick-tape-trades` `program_trade_under_way`, `starts_program_trade`, `ends_program_trade` (`:143`)
  - `crypto-ng-tick-turns` `what_became_of_it` (`:135`)
- In the plan, "whole row" and "no afterwards column" contradict each other for the per-tick column files.

**Q2: "at or before this tick and after the tick before"**
- For kinds `tick`, `known` and `moment` the wording matches the docstring (`known_at.py:8-12`).
- For `end` with `strict` it does not. Those rows are placed only strictly before the tick's nanosecond (`:13-15`): crypto-ng-tick-humps, research-humps, crypto-ng-tick-turns, vendor-restatements, research-trace-first-steps, peak-lives and native-episodes.
- `plane_since_layer` (`signal_packet.py:944-945`) takes mask(this tick) minus mask(previous tick), so each row is handed exactly once whichever rule applies.
- First tick: when there is no previous tick it hands everything placed so far (`:937-938`, `:944`). That is every row since 18:00 ET (`RowsPlane`, `:613-615`).
- `placed_mask` (the PlaneLayer body after `:640`) was not in the ranges handed to me. I could not check how it excludes start-up and stretch rows.
- The stretch bounds name no clock column. The gate uses exchange time (`tape.py:247`); the placing uses received time (`known_at.py:27`).

**Q3: the tick question**
- The answer set and trades recorded "each on its own" carry no fill model and no fee.
- `plane_row_text` cuts text at `PLANE_ROW_CHARS` (`signal_packet.py:895-898`). If the feeder uses `plane_lines`, that is a cap.
- Layers that are not parquet are "kept as recorded, not read" (`:845-848`). The plan does not name that layer drop as a gap.

**Q4: the hash guard**
- The door accepts only a question with an int `sequence` and a `journal` path (`serve.py:327-329`). It always builds through `sp.build` (`:80`, `:334`), which serves signals only and cuts to a budget.
- Without a journal row, `state_matches_journal` is None (`:96`), so the guard at `:336-337` cannot fire.
- `plane_state` already records each layer's sha256 (`signal_packet.py:854`).

**Q5: item 5**
- The decisions file (lines 9549-9555) records that Greg replaced item 5: "uses the 32 initial rules". It also says a section is added at the plan's foot and that this reviewer is told by message. The plan I read ends at line 89 with no such section, and no message reached me.
- `decider_v2.py:114-116` answers cannot-read when there is no signal line. Where the 32 rules stand as code was not located; that is scout 414's job.

**Measured against the done-lines**
- 40 says "first pass on tape … one question's state beside the journal". The plan has no tape and no journal row.
- 41 says "the platform change on Codex's branch". The plan pushes nothing to the platform.
- 05 says "shown on a real trial at the first pass on tape".
- Greg's words (decisions file, lines 9450-9452) back the shift away from the tape.

**Beyond the ticket**
- `rows_for_calculations` globs a folder (`tape.py:223`), but the rows are in a git dir (`/home/user/planes.git`).

**Open after this read**
- For the plan:
  - Filter each column file through `ka.split` and drop `afterwards` and `out` before handing.
  - Say "strictly before" for the strict `end` entries.
  - Name the clock column that bounds the stretch.
  - Say what the first question carries (18:00 to 18:30).
  - Name the door change, since `serve.py:327` refuses the tick question.
  - Add Greg's item-5 section.
- For Greg:
  - Do the done-lines of 40, 41 and 05 stand, or are they reworded for a test with no tape?
  - Is the guard kept as a sha256 of the stored row?
  - Does the challenge order of ticket 39 apply to the 32-rule decider?
- What code cannot hold: how the 32 rules fire with no engine (not located).

Tool calls: Read 9, Grep 2, Bash 3 (14 in total; the limit of 30 was not passed).

## Hand-back 2 of 2

# Reviewer run 412 (Opus): tickets 40, 41, 05, the one read of the plan for the test fed from the daily sheet (addendum: the section "CHANGED ON HIS WORDS")

I read the plan's last 25 lines (lines 87 to 111). My earlier hand-back on Q1 to Q4 stands. I did not re-read anything I already held.

**Q5 as replaced: what of the row the 32 rules do not read**

Per that section, the rules read five things from the row: the print, the best bid and offer, the reported side, the exchange event, and the two natural gas lines. The rule code itself was not handed to me (scout 414 is locating it), so this list is only the plan's own words laid against `known_at.py` at 50b42f1.

**The 408 stored row columns (`ROW_SECTIONS`, `known_at.py:175-182`)**

| Section | Columns | What the rules read | Count not read |
|---|---|---|---|
| A, the native tape | 16 | `price`, `size`, `side`, `action`, `ends_exchange_event` | 11 (for example `order_number`, `flags`, `send_delay_ns`, `sequence_number`) |
| B, our labels | 8 | perhaps `exchange_event` | 7 or 8 |
| C, what this tick did | 23 | none | all 23 (order life, `orders_ahead_before`, `size_ahead_before`, rested times, `left_line_*`) |
| D, the book at this tick | 31 | `best_bid`, `best_ask` | 29 (totals, orders and levels on each side, best-level sizes, front-of-line times, `touched_*`) |
| E, change-of-state marks | 7 | none | all 7 |
| G, the 13 outside data points | 323 | none | all 323 (positioning, grid, weather, storage, curve, forecasts, expiry) |

The column counts are from `ROW_SECTIONS`. G is 408 minus the other five sections (85).

**The other layers**

The known-at table places 50 entries at a tick. Under the plan's list the rules read only the two lines, `crypto-ng-tick-line-20s` and `crypto-ng-tick-lean-60s` (`known_at.py:119-120`). That leaves unread:
- `info-measure` (`:123`)
- the 16 per-tick `calc-*` files (`:29-60`)
- the non-afterwards columns of `calc-research_columns` (`:61`)
- all 15 `-facts`/`-before`/`-ahead` layers (`:73-102`)
- `book-pictures` (`:153`), which is the whole book at a tick
- the humps, moves, turns, restatements and trace layers (`:125-159`)

**Against the rule "all the data depth is looked at to decide"**

- If the rules are the decider's whole ground, the depth columns (D's sizes and levels, `book-pictures`, `calc-book_totals`, `calc-resting*`) reach the question but no answer can rest on them.
- So the plan's item 1 ("the tick's own row whole") would hand data that nothing reads.
- The plan names this list as a gap the test is to show. It does not say the decider reads the depth.

**The plan's cross-check**

The plan compares the rules fed from rows with the first trial's 217 opening and 217 closing signals. The decisions file (line 9428) records that those signals came from 19 of the 32 rules. The other 13 rules fired nothing on that stretch, so the cross-check cannot test them there.

**Open after this read (added)**

- **For the plan:**
  - Say that the depth and outside columns are handed and not read by the rules, and record them as the gap, per tick.
  - Name which of `exchange_event` (B) and `ends_exchange_event` (A) is "the exchange event".
  - Say which stored layers are "the two lines".
- **For Greg:** may the decider's ground be the 32 rules alone, or must something read the depth at each tick?
- **What code cannot hold here:** what the rules read, until scout 414 locates them.

Tool calls: Read 9, Grep 2, Bash 4 (15 in total, against a limit of 30).
