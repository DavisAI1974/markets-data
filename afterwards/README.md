# `afterwards/`: what is known only afterwards, kept with the daily files of trade day 2023-10-03 (placed 2026-11-30, thirty-sixth session)

Greg, 2026-11-30: "afterwards subfolder"; "I just want to make sure that everything we've done is captured and that nothing is lost".

Everything in this folder holds values that were NOT known at the tick they are lined up with (what a quote did next, how a move ended).
The test's feed never reads this folder (Markets `tools/decider/feed_rows.py`, commit `afbe310`) and stops on such a file anywhere else.
Nothing here is ever handed to a decider. PROVISIONAL AND GROSS.

- `research-after/`: the columns added to the daily rows, one line a tick (`root.research_after`; the same files as branch `research-after-20231003`).
- `research-steps/`: ticket 48's table, one line for each stored step line with everything in play at its tick and its afterwards columns (the same files as branch `research-steps-20231003`).
- `research-read/`: the read of that table for the whole trade day (the same files as branch `research-read-20231003`).
Each subfolder's own README says how it was made and from which commit.
- `start-run/`: THE START RUN (placed 2026-12-02): at the tick before the first step of every stored move, every layer, both reads of the exhaustion line, the full book by level and the MBO messages of the stretch before; its `columns-by-when-known.csv` says for every column when its value is known; its own README says how it was made.
- `stack-start/`: THE STACKING FOR THE JOB START (placed 2026-12-25, made from Markets `d7fe0a7`): each base reading with every other reading laid on it, the exceptions and the slid counts, for every stored move of the trade day; its README says which tables are kept once for the three trade days together and where.
- `layers-L1/`: THE LAYERS OF THE HISTORIC TRADES (placed 2026-12-25): one line a historic trade with every layer at its start, the full book by level and the MBO messages of the stretch before; its table of columns says when each is known.
- `cases-20261225/`: THE CASES OF THE HOLD STACKS, THE PLAN TABLES AND THE PRICE TABLES (placed 2026-12-25); its README says what each part is, who read it and the cautions of the price part.
