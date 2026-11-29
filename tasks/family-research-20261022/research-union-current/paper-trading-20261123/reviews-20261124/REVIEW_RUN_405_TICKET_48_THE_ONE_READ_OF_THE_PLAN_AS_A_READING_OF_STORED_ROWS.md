# Reviewer run 405 (Opus): ticket 48, the one read of the plan written again as a reading of stored rows

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Reviewer run 405 (Opus): ticket 48, the one read of the plan written again as a reading of stored rows

Read-only. I read four footers (no row opened) from planes.git `360fdaa`: move_steps-facts has 78,468 rows and 32 columns; research-moves has 33,131 (33,128 ended plus 3 still going); research_columns part000 has 328 columns; rows part000 has 408. Scratch folder /home/user/tmp-pytest/405 is deleted.

**Q1, how a move ends.** A quote run ends only at `quote_runs.py:140-142`: the best price moved against the run, so a step back. A leg ends only at `leg_peaks.py:118-127`: a print opposite to `stretch_price`, which equals `leg.price` after every step (`:122`, `:128-131`). A missing best price raises an error (`quote_runs.py:122-124`); it does not end a move. AGAINST therefore always means the price went the other way. A move still going at the last tick has no closing line, so `none`.

**Q2, is the row the same moment for every layer.** The step line holds the state once its tick is done (`move_steps.py:87-95`), and the in-play research columns hold the reading standing at that tick (`research_columns.py:104-114`, `research_threads.py:157-169`). Two written-early cases, both kept afterwards by `known_at.py:63`:
- `hump_between_ticks__*` sits on the tick before the hump's own moment (`research_columns.py:169-175`).
- `leg__/bid_run__/ask_run__*` sit on the first step (`:142-144`).

The gate drops rows (`tape.py:243-248`), so a per-tick file must be joined by `position_on_tape`, not by row index.

**Q3, where the program lives.** `Walk` never yields afterwards columns (`feed_rows.py:117`, `:167`), so `after.<layer>.*` must be read on its own. `_per_tick_rows` (`:181-192`) loads every per-tick layer for the whole trade day as Python dicts. Speculation: at about 800k ticks and 328 research columns, that may pass 15 GB. Walk's fact placing (`:216-224`, `:244-250`) is the part worth reusing.

**Q4, which columns hold steps in all.** `leg__steps_in_all`, `bid_run__steps_in_all` and `ask_run__steps_in_all` are on the first-step row only (`research_columns.py:142-144`, one per tick per kind, `:131`). They give steps left for step 1 alone (steps in all minus 1). From step 2 on, the subtraction is needed, or a read of step 1's row (`first_step_position`, which for a leg is not `move_start_position`).

**Q5, the leakage rule.** The assertion as written checks only each column's kind, and every column of the step's own row passes that by construction. A real check compares each value's own placing key to (received, position), as `feed_rows.py:216-224` does. `odcore/leakage.py` was not located for me, so I did not read it. The ticket's replacing done-line asks for "the leakage rule held"; the first done-line asked for "the gate on record".

**Q6, averaging, pooling, capping, ranking or a dropped layer.** Nothing is averaged, pooled, capped or ranked. The layer drop is below.

**The layer rule against "no data layer dropped".** It breaks it for "everything in play at the step". The plan lays the 19 per-tick layers. Not laid, with the column each is tied to a tick by:
- the 17 `known` layers: `known_position` / `known_received_time_ns`
- `crypto-ng-tick-tape-trades`: `position_on_tape`
- `book-pictures`: `picture_position`
- `research-moves`: `end_position`
- `research-trace-first-steps`: `first_step_position`
- `leg-renders-index`: `ended_known_position`
- `trade-legs-6pm-to-8pm-trades`: `event_end_position`
- by received time only, which needs a tie rule like `standing`:
  - `crypto-ng-tick-humps` and `research-humps`: `ended_received_ns`
  - `crypto-ng-tick-turns`: `marked_received_ns`
  - `vendor-restatements`: `received_time_ns`
  - `peak-lives`: `known_received_time_ns`/`end_received_time_ns`
  - `native-episodes`: `emitted_at_recv_ns`

The 3 `moment` layers reach the row only as the `flow` value and the `info_` columns.

**The subtraction.** It is right for both cases asked about, if it is keyed per step line on (move, `move_start_position`):
- A leg's closing line carries the old `leg.first` (`leg_peaks.py:106`); the new leg starts at `stretch_first` (`:128`), so the starts differ and the directions differ.
- A run that ends and starts at one tick gives two lines with different starts (`quote_runs.py:141-143`).
- Uniqueness is already checked (`research_threads.py:226-229`).

## Open after this read
- Builder:
  - lay the placed layers above, by their own columns (plan :159-161 against `known_at.py:23-24`);
  - join per-tick files by position (`tape.py:243-248`);
  - make the leakage assertion compare each value's key, not its kind (plan :169-170);
  - read `after.*` outside `Walk` (`feed_rows.py:117`).
- Main session: whether `odcore/leakage.py` applies to a table with no entries; the memory of a whole-trade-day `Walk`.
- Beyond the ticket: none.

Tool calls: Read 4, Bash 16.
