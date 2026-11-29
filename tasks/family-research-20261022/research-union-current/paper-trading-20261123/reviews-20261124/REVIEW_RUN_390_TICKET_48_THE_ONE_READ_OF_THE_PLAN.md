# Reviewer run 390 (Opus): ticket 48, the one read of the plan

Everything below this line is the agent's own report, word for word; nothing below it is the main session's.

## Hand-back 1 of 1

# Reviewer run 390 (Opus): ticket 48, the one read of the plan

**1. The line's value at a tick that is not a trade.** The plan asks which value to read at a step's tick. `reads` (crypto_ng/tick.py:77-112) stores a read each time a sided trade arrives, and also each time trades leave the span (`trade=NONE`, :94-96). Reads stop at `until_ns` (:89), which is the end of the trade day (root/crypto_ng_tick.py:385). The stored `flow` "holds this value until the next read" (crypto_ng_tick.py:103). So the last read at or before the step's tick, carried forward, is the same as the line made again at that tick. Old trades leaving the span already have their own reads. One gap: when a trade and a quote step share a nanosecond, comparing by nanosecond alone counts a trade that sits later on the tape. The order has to be set by `position_on_tape`.

**2. The event and the after.** The docstring and `tick()` match the plan (quote_runs.py:10-16, 120-150). A step back and the next run's start can fall on one tick (:144-147). They name different runs (`run_start_position`), so "the next fact of the same run" is clear. The after always sits at a later tick. The first tick's move is not counted (:20-21, :131). A crossed book is followed as the book has it, and `gap_now` is carried (:22-23, :74). The plan writes no gap column. Runs still going at the end are listed in `open-at-the-end` (:176).

**3. How the module gets its inputs.** quote_peaks does not receive stored facts. It imports `quote_runs as Q` (quote_peaks.py:22), sets READS from in_play (:24) and makes the facts in its own process (:43). I did not read in_play. test_tape.py:120-131 bans `parquet` and `Path` in calcs, so the module cannot open the stored line files. It has to make the lines again from rows that carry trade side and size. Whether the stored rows carry those columns was not located. Importing `crypto_ng.tick` into a calc goes against CLAUDE.md:183 ("nothing in it may be imported by a calculation"). The permission at :190 names only the paper runner.

**4. The leakage gate.** leakage.py:23-45 shuffles `p`, `bv` and `sv` after index i, leaves `ts` alone, and compares only `signal_at(i)`.
- If `signal_at` looks up an array made in advance, the test can never move.
- It does not test the timestamp search, the after, the steps left or the tables.
- The plan samples about 357 ticks a trade day, about 1,486 in all, which is about 5,944 calls.
- Testing every step would be 148,585 × 4 = 594,340 calls.

**5. The rules.**
- The tables are counts in each cell, with nothing added across trade days. That is allowed by "Per-cell always" (CLAUDE.md:237).
- "Every value in order" orders the scale. It does not rank events.
- Reading the line at a quote tick is inside its stored definition (:103).
- "Flow with the step" is a sign turn, not a new line.
- The sampled gate is a sample inside a check, not in the output.
- No cost, grid or hard-coded span was found beyond the stored 20 and 60 seconds.

**Added sections.** Steps left equals the run's total `moves` (quote_runs.py:67) minus the step number, so it is known only after the run ends. It is kept out of the decider by column names only, and no code holds that. "0 when it ended here" does not cover a run still going at the last tick. Its steps left is unknown and must not be counted as 0.

**6. The count.** I added up Oct 2: ask down 8,997, ask up 8,994, bid down 8,845, bid up 8,657, total 35,493 steps in 27,010 runs. That matches the plan. The file does not say whether runs still going at the end are included (EVIDENCE_COUNTS.md:3-6).

## Open after this read

FOR THE PLAN:
- "The line at a step is the last stored read whose trade lies before the step on the tape, or whose leaving moment is at or before it."
- "Add `gap_now`."
- "`signal_at` makes the line again from the shuffled arrays. The gate does not cover the timestamp search or the after columns."
- "Steps left for a run still going: none (still going), never 0."
- "The count is checked against `STARTED + FURTHER` plus the runs still going."

FOR THE MAIN SESSION: find where the rows carry trade side and size. Compare the remade lines with the stored parquet in a check outside calcs.

FOR GREG:
- His word on importing `crypto_ng.tick` into `root/calcs` (CLAUDE.md:183, 190).
- Whether "the next price step" means the same quote only (the plan's reading) or either side.
- Whether the gate samples or covers every step.

WHAT CODE CANNOT HOLD: that a decider never reads the after or steps-left columns.

Beyond the ticket: the settle-window rule is not mentioned in the plan.

Tool calls: Bash 12.
