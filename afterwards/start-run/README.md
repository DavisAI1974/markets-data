# `afterwards/start-run/`: THE START RUN of trade day 2023-10-02, kept with its daily files (placed 2026-12-02, thirty-eighth session)

Greg, 2026-12-02: "Put them on the daily files. Another column or something. Doesn't matter to me as long as they are on there. Must survive after this session."

WHAT IT IS: at the tick before the first step of EVERY stored move of the trade day (runs of the best bid, runs of the best ask, trade legs; the moves of
`research-threads/research-moves-20231002.parquet`), one line with every layer: the calculations, the clock, the outside columns, the pre-birth readings
(the 60-second dipole, the 20-second exhaustion line, the flow), the shape of the exhaustion line (the hump under way, the hump before, the crossings of
zero), BOTH reads of the line (at the tick before the first step, and just before the first step), the full book by level and the MBO messages of the
stretch before. For the job START (the four jobs: START, DIRECTION, HOLD, EXIT). Made by Markets `tools/decider/research_layers_moves.py` at commit
`136bb70` (one trade day a command; its printout is `run-printout-20231002.txt`); the table of columns was written again with the labels corrected at `ef11275`.

WHY IT IS UNDER `afterwards/`: its lines are keyed by the move, which is known at the first step, and some of its columns are known later than the tick
(the read just before the first step; what needs the move's direction; and everything in its own `afterwards/` subfolder: how each move ended, the whole
life of the hump under way, each hump's place on the tape). The test's feed never reads `afterwards/`. `columns-by-when-known.csv` SAYS FOR EVERY COLUMN
OF EVERY FILE WHEN ITS VALUE IS KNOWN: a test, a paper run or a decider takes only the columns it calls "known at the tick before the first step". In
the book and MBO files the fields `move`, `move_direction` and `trade_side` are THE KEY OF THE LINE, not readings of the book: they are never laid
as readings (a fault of 2026-12-02 in the first stacking, corrected: the one research file, ST-07).

THE FILES: `research-layers-moves-20231002-partNNN.parquet` (the wide line of each move), `...-book-partNNN.parquet` (the book by level), `...-mbo-partNNN.parquet`
(the MBO counts by span), `...-receipt.json` (the run's own receipt: every move has its line, no order unseen, the carried book equal to the rows' totals at
every tick), `...-set-aside.csv`, `columns-by-when-known.csv`; in `afterwards/`: `research-moves-steps-20231002.parquet` (how each move ended and its steps),
`research-moves-whole-life-20231002.parquet`, `research-moves-hump-whole-life-20231002.parquet`, `research-humps-on-the-tape-20231002.parquet`,
`research-moves-open-at-the-end-20231002.csv`, the afterwards receipt and the ticks where no move starts.

NOT HERE YET: the laying and the stacking made from these files are made again after a mend and placed then. What was found is in ONE place:
markets-data `tasks/family-research-20261022/research-union-current/ALL_RESEARCH_IN_ONE_PLACE.md` (S-11 to S-17, ST-06, ST-07, M-07 to M-09). PROVISIONAL AND GROSS.
