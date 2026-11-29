# Reviewer run 422 (Opus): tickets 40, 41, 05, the one read of the plan's next build point

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Reviewer run 422 (Opus): tickets 40, 41, 05, the one read of "THE NEXT BUILD POINT"

Read-only. I ran nothing. I read only the footers of the four `rows-20231002-part*.parquet` files (820,670 rows, 408 columns, `position_on_tape` 0 to 820669). The scratch folder `/home/user/tmp-pytest/422` is deleted. No line was put back.

**1. Message fields.** `action`/`side` are stored as strings, but `feed.py:41,90-91` call `.decode` and `root/book.py:25-26` compare to bytes. So the fields must be encoded before `MboTape.apply`. There is no `instrument_id` column, and both `feed.py:40` and `paper_execution.py:239` read it (KeyError). There is no `record_index` (reference becomes `(sha, None)`, `paper_execution.py:268`) and no snapshot column (rows hold no vendor-snapshot records, `tape.py:251-258`, so snapshot=False). `MboTape` works out `period`, `in_session`, `trade_day`, `entered_levels` and the boundary itself (`feed.py:46,59,83-86,109`).

**2. Book seating.** Row 0 is at exchange time 07:05 ET Sunday. Positions run without a gap, so `MboTape.position` equals the stored position only if every row from 0 is fed. But the rows gate drops start-up and 17-18 rows (`tape.py:247`), and so does `feed_rows.py:84`: a book seated through `walk` has none of the orders entered before 18:00. On `feed.py:151-154`: the stretch ends before 00:00 UTC, so only the first file's check (against an empty book) is skipped. No queue check runs before 19:00.

**3. What `decider_v2` reads.** `lines[]` with section/source/text/row_kind/known_at_ns; signal fields side, rule, conditions, bid, ask (`:117-150`); journal rows `same_rule` and `suspend additions` (`:127-144`); `state:exhaustion`, `state:dipole`, `state:before`, `state:book:{bid,ask}:1`, or `packet.state` / `flow_lines` (`:251-314`). `sp.build` makes `state:` lines only from `question["state"]` (`signal_packet.py:1161`). With no such lines the answer is "cannot read" (`:155`). A state time that is not the signal's tick is also "cannot read" (`:168`), and a signal fired by a timer between rows has no row at its tick.

**4. Every-tick answer.** Timer signals come out of `session.py:511-518` before `engine.tick`. The trade's real close comes from the give-back exit (`paper_execution.py:315`). A rule's own close sends no order (`:321-326`).

**5. Warming and clocks.** Warming writes no journal row (`session.py:542-551`). Rule state that has armed but not confirmed carries over. The run can still be stopped by the 5.75 h limit (`session.py:232`, `run_clock.py:10`) and by the budgets (`session.py:440-443,539-541`).

**6. Gross.** Fill price and `cash` use `last_px` only (`paper_execution.py:90,99`); the fee is not in the fill row. The venue is still a fill model (queue position, liquidity consumption, `:52-55`).

**7. Averaging, caps, drops.** `feed_rows.py:549` keeps the first 20 line differences. `signal_packet.py:896-897` cuts each row's text at 110 characters, and `:1121` cuts to a budget.

## Open after this read

For the builder:
- `feed.py:40,90`, `paper_execution.py:239`: bytes for action/side, and a named source for `instrument_id`.
- `tape.py:247`, `feed_rows.py:84`: the book feed reads every row from position 0, not the gate's rows.
- `signal_packet.py:1161`: make the `state:` lines from the stored row, with the row's own `known_at_ns`. Timer-fired signals (`decider_v2.py:168`) need a stated answer.
- `feed_rows.py:440-449`: the position is read from `engine.open`. The paper position should come from `venue.holding`/`inventory` (`paper_execution.py:62,92-95`).
- `feed_rows.py:549`: keep every difference.
- `signal_packet.py:896,1121`: no cut for this question.
- `session.py:232,440`: lift the clock stop and the budgets.
- The every-tick answer is taken from the journal rows since the tick before, not from what `engine.tick` returns.

For the main session:
- The rows of the stretch are 2,271 at plan :198, against 9,699 (:70) and 9,707 (:148). These do not reconcile, and I could not count them from the footers.
- Reading start-up rows outside the gate clashes with `tape.py:234` ("never open a stored file itself"). This needs your word.
- `afterwards.py` takes only quotes and prints (`:157,179`). No "steps left" function is built.
- Gross: the fill-price figure rests on Nautilus's fill model.

Code cannot hold: CL01/CL02 cohorts are not stored, so they exist only through the platform's book.

## One line each
- The builder's checks: the packet "from a real signal of last time's journal" may need a row past the first 50 of the stretch.
- Smallest platform change: a `source=` argument at `session.py:312-316`, used in place of `HistoricalFeed` (:313). `check_prefix` (:314) and `trial.py:334-342` (`feed.week`) are not located.
- Already built, use as it is: `Walk` (known-at handing, `carried_in`, count), `question_bytes`, the tick-record timing and `kept_up`, `read_go_for`, `count_rows`/`end_of_first`, `LINES`/`differs`. Keep `MessageMaker` and `Feeder`'s second engine only as a cross-check.

Beyond the ticket: none.

Tool calls: Read 4, Bash 19, total 23 of 40 (the hand-back is not counted). Tokens: not measured.
